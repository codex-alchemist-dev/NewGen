"""Round 12 (Dec 18 2026): gating and wake per family, HWTD vs an OS-only baseline.

Event-driven model of the CPU islands that carry light work (typing, video
playback, scrolling, idle with notifications). It reports average island
power (mW) and the wake latency each event sees.

Policies
- OS-only (today's practice): the OS idle governor picks a C-state at idle entry
  (TEO/menu style: deepest state whose target residency fits the predicted idle).
  The prediction is min(next armed timer, median of the last 8 idle intervals).
  Exit latencies and residencies are Linux intel_idle's Alder Lake-L table
  (C1 1/1 us, C1E 2/4 us, C6 170/500 us, C8 200/600 us, C10 230/700 us).
- HWTD (V2): the island is cut when predicted idle > break-even (P3), with
  island wake 2 us (assumption, anchored to Druid's 1.6 us deep wake, round 3).
  Prediction = next timer (the timer deadline is hardware visible) or the
  round-6 rhythm detector for periodic device events; otherwise the median.
- HWTD + pre-wake (lever): for an event the predictor expects (timer, vsync,
  audio DMA, a detected rhythm), the island starts waking 2 us early, so the
  event sees 0 latency. Random events (keystrokes, network) still see 2 us.

Assumptions (labelled; not on the node sheets): island leakage when clock-gated
UHE 4 mW, LPE 1 mW, DP 10 mW, UHP 12 mW (P3's 10-15 mW for big domains);
a cut island keeps 2% (retention); E_cycle = 2 uF x 0.4^2 V + refill =
1.3 uJ (LP) / 2.3 uJ (big). Active energy is the same for every policy and is
left out, so the figures are the idle-management power only.
Keystroke intervals: lognormal, mean 238.7 ms, SD 111.6 ms (Dhakal et al.,
CHI 2018, 136 M keystrokes).
"""
import numpy as np

RNG = np.random.default_rng(12)
DUR = 20.0  # s per workload

OS_STATES = [("C1", 1e-6, 1e-6, 1.00), ("C1E", 2e-6, 4e-6, 0.80),
             ("C6", 170e-6, 500e-6, 0.02), ("C8", 200e-6, 600e-6, 0.02),
             ("C10", 230e-6, 700e-6, 0.02)]  # name, exit, residency, leak fraction
HW_WAKE = 2e-6
ISLAND = {"UHE": (4e-3, 1.3e-6), "LPE": (1e-3, 1.3e-6), "DP": (10e-3, 2.3e-6), "UHP": (12e-3, 2.3e-6)}
# island that carries light work per family (largest SKU of each, V1 skus.json)
FAMILY_ISLAND = {"Atom / Atom Ultra": "LPE", "Core 500": "LPE", "Core i500": "DP",
                 "Core Ultra 500": "LPE", "Xeon 500": "LPE"}


def lognorm(mean, sd, n):
    s2 = np.log(1 + (sd / mean) ** 2)
    return RNG.lognormal(np.log(mean) - s2 / 2, np.sqrt(s2), n)


def workloads():
    """Each event: (time s, busy s, predictable?, is_timer?)."""
    w = {}
    # typing: keystroke -> 1.0 ms of work + caret blink timer every 530 ms
    t = np.cumsum(lognorm(0.2387, 0.1116, 200)); t = t[t < DUR]
    ev = [(x, 1.0e-3, False, False) for x in t]
    ev += [(x, 0.1e-3, True, True) for x in np.arange(0.53, DUR, 0.53)]
    w["typing"] = ev
    # video playback 30 fps (MFX decodes; CPU 0.5 ms per frame) + 10 ms audio packets
    ev = [(x, 0.5e-3, True, False) for x in np.arange(0, DUR, 1 / 30)]
    ev += [(x + 0.003, 0.05e-3, True, False) for x in np.arange(0, DUR, 0.010)]
    w["video playback"] = ev
    # scrolling: 1 s flings at 120 Hz (2 ms CPU per frame), reading pauses 2-8 s
    ev, x = [], 0.0
    while x < DUR:
        ev += [(x + k / 120, 2e-3, k > 0, False) for k in range(120)]
        x += 1 + RNG.uniform(2, 8)
    w["scroll / browse"] = ev
    # idle with notifications: 1 Hz timer + Poisson network wakes at 2/s
    ev = [(x, 0.2e-3, True, True) for x in np.arange(0, DUR, 1.0)]
    ev += [(x, 0.3e-3, False, False) for x in np.cumsum(RNG.exponential(0.5, 60)) if x < DUR]
    w["idle + notifications"] = ev
    return {k: sorted(v) for k, v in w.items()}


# Package domain (fabric + memory to self-refresh + LP island), per family (assumptions):
# awake floor = V1 "Minimum Assured Power (Supersaver)" (Atom 0.05 W; Core 500, Ultra, Xeon 0.5 W;
# i500 has no figure, 0.5 W taken), cut residual 10% (memory self-refresh, always-on),
# E_cycle 20 uJ (Atom) / 100 uJ (others), HWTD package wake 5 us.
PACKAGE = {"Atom / Atom Ultra": (0.050, 20e-6), "Core 500": (0.5, 100e-6), "Core i500": (0.5, 100e-6),
           "Core Ultra 500": (0.5, 100e-6), "Xeon 500": (0.5, 100e-6)}
PKG_WAKE = 5e-6
PKG_RESID = 0.10


def run(events, island, policy, pkg=None, held=False):
    """island: name in ISLAND, or None with pkg=(floor W, E_cycle J) for the package domain.
    held: OS keeps the package shallow during deadline work (device latency tolerance below
    the 230 us exit), modelled as no deep state for that workload."""
    if pkg is None:
        leak, ecyc = ISLAND[island]; resid = 0.02; wake = HW_WAKE
    else:
        leak, ecyc = pkg; resid = PKG_RESID; wake = PKG_WAKE
    t_be = ecyc / (leak * (1 - resid))
    hist, energy, lat = [], 0.0, []
    timers = [e[0] for e in events if e[3]]
    for i in range(len(events) - 1):
        t0, busy, _, _ = events[i]
        nxt, _, pred_ok, is_timer = events[i + 1]
        idle = nxt - (t0 + busy)
        if idle <= 0:
            continue
        nt = min([x for x in timers if x > t0 + busy], default=1e9) - (t0 + busy)
        med = float(np.median(hist[-8:])) if hist else 1e-3
        if policy == "os":
            guess = min(nt, med)
            st = OS_STATES[0]
            for s in OS_STATES:
                if s[2] <= guess and not (held and s[3] < 0.5):
                    st = s
            deep = st[3] < 0.5
            frac = resid if deep else st[3]
            energy += leak * frac * idle + (ecyc if deep else 0.0)
            lat.append(st[1])
        else:
            # HWTD knows timers and detected rhythms; random events fall back to the median
            guess = idle if pred_ok else min(nt, med)
            if guess > t_be:
                energy += leak * resid * idle + ecyc
                hidden = policy == "hwtd+prewake" and pred_ok
                lat.append(0.0 if hidden else wake)
            else:
                energy += leak * idle
                lat.append(0.0)
        hist.append(idle)
    return energy / DUR * 1e3, np.array(lat) * 1e6  # mW, us


def main():
    W = workloads()
    print("idle-management power (mW) and wake latency seen by events (us, mean / p99)")
    rows = []
    for fam, isl in FAMILY_ISLAND.items():
        for name, ev in W.items():
            r = {}
            for pol in ["os", "hwtd", "hwtd+prewake"]:
                mw, lat = run(ev, isl, pol)
                r[pol] = (mw, lat.mean(), np.percentile(lat, 99))
            rows.append((fam, isl, name, r))
            o, h, p = r["os"], r["hwtd"], r["hwtd+prewake"]
            print(f"{fam:18s} {isl:3s} {name:22s} OS {o[0]:6.3f} mW lat {o[1]:6.1f}/{o[2]:6.1f} | "
                  f"HWTD {h[0]:6.3f} mW lat {h[1]:4.2f}/{h[2]:4.2f} | pre-wake lat {p[1]:4.2f}/{p[2]:4.2f}")
    print()
    print("package domain (mW): OS best case / OS held shallow during deadline work / HWTD + pre-wake; wake us mean/p99")
    for fam, pk in PACKAGE.items():
        for name, ev in W.items():
            held = name in ("video playback", "scroll / browse")
            ob, lob = run(ev, None, "os", pk)
            oh, loh = run(ev, None, "os", pk, held=held)
            hp, lhp = run(ev, None, "hwtd+prewake", pk)
            rows.append((fam, "pkg", name, {"os": (ob, lob.mean(), np.percentile(lob, 99)),
                                            "os_held": (oh, loh.mean(), np.percentile(loh, 99)),
                                            "hwtd+prewake": (hp, lhp.mean(), np.percentile(lhp, 99))}))
            print(f"{fam:18s} {name:22s} OS {ob:7.2f} / held {oh:7.2f} / HWTD {hp:7.2f} mW | "
                  f"OS lat {lob.mean():5.1f}/{np.percentile(lob,99):5.1f}  HWTD {lhp.mean():4.2f}/{np.percentile(lhp,99):4.2f}")
    return rows


if __name__ == "__main__":
    main()
