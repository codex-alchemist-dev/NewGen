"""Druid V2 D390 game performance-per-watt build-up, round 2 (proposed; estimates, not measurements).

Baseline: Arc B390, Cyberpunk 2077 1080p Ultra, 47.7 fps with the GPU near 39 W (Notebookcheck B390 analysis).
Target: RTX 5060 Laptop ~77.5 fps (0.498 fps/W x 155.7 W, same source) -> at 22 W = 3.52 fps/W = 2.88x B390.
Goal (coordinator/Lumen): >= 10% headroom over the target, i.e. >= 3.17x.

D10 is sized with the 06E alpha-power model from docs/v2/intel/nodes/06E/ELECTRICAL.md section 7h:
f = K (V - Vt)^alpha / V, alpha = 1.3, Vt = 0.12 V, f(0.30 V) = 2 GHz  (slope ~7.8 MHz/mV at 0.30 V).
Power per design point = dynamic (n * f * V^2) + leakage (n * V * I_leak, I_leak held constant: conservative,
since DIBL lowers I_leak as V falls). Leakage share at the V1 point is an explicit input.
Run: python3 ppw_buildup.py  -> prints tables, writes ppw_buildup.svg
"""
B390_FPS, B390_W, TARGET_FPS, D390_W = 47.7, 39.0, 77.5, 22.0
base = B390_FPS / B390_W
target_x = TARGET_FPS / D390_W / base
ALPHA, VT = 1.3, 0.12
_g = lambda V: (V - VT) ** ALPHA / V
K = 2.0 / _g(0.30)
f_of = lambda V: K * _g(V)

def v_for(f, lo=0.1201, hi=1.5):
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f_of(m) < f else (lo, m)
    return (lo + hi) / 2

V1_CORES, V1_CLK = 14, 2.4
def wide_gain(n, leak_share):
    """PPW gain of n cores at the same throughput as V1's 14 cores at 2.4 GHz."""
    fn = V1_CLK * V1_CORES / n
    v1, vn = v_for(V1_CLK), v_for(fn)
    dyn = (1 - leak_share) * (n * fn * vn**2) / (V1_CORES * V1_CLK * v1**2)
    leak = leak_share * (n / V1_CORES) * (vn / v1)
    return 1 / (dyn + leak), fn, vn

LEAK = 0.30   # conservative leakage share near threshold (Lumen used 20%)
g20, f20, v20 = wide_gain(20, LEAK)

common = [
  ("V1 D390 (+58%)", 1.58, "V1 page claim."),
  ("D1 16 MB L2", 1.08, "DRAM+fabric ~25% of GPU power; traffic -30%."),
]
d4_typ = ("D4 Kachelraster + tile elimination (typical title)", 1.15,
          "Shading -15% on a 50% share (Elementalist V1: ~40% less overdraw) + bandwidth -35% on the ~17% memory share left after D1.")
d4_floor = ("D4 floor (worst title: depth prepass, ~no overdraw)", 1.03,
            "Overdraw saving ~0; binning still keeps blend/RT traffic on-chip: ~-15% of the ~17% memory share.")
tail = [
  ("D2 lane-group gating", 1.01, "Trace: +4-11 pts gateable lane-cycles over V1."),
  ("Micro-voltage steps (approved 06E)", 1.12,
   "VOLTAGE margin: closed-loop setpoint 1-2 mV above each island's measured Vmin instead of a fixed guard band "
   "(process/temperature/ageing margin ~6% of V) -> ~0.88x dynamic power."),
  ("Per-island regulators (approved)", 1.06,
   "CONVERSION loss only: >90% (Intel C2VR) vs ~85% board regulation. No voltage margin counted here, so no overlap "
   "with the micro-voltage step. Efficiency at D10's lower V/high current is unsized."),
  (f"D10 wide-and-slow 20 cores @ {f20:.2f} GHz, {v20*1000:.0f} mV ({int(LEAK*100)}% leakage)", round(g20, 2),
   "06E alpha-power model; extra cores power-gated on light frames (per-core gating) so they add no leakage there."),
]
extras = [
  ("RT compression into Kache", 1.03,
   "Lossless colour compression (~40% on colour traffic, ~30% of memory traffic) plus render targets held in Kache "
   "instead of ZAM. Not on Atom (no Kache)."),
]

def run(chain):
    m, rows = 1.0, []
    for n, x, why in chain:
        m *= x
        rows.append((n, x, m, m * base * D390_W, why))
    return rows

g20i, _, _ = wide_gain(20, 0.20)
inversa_lib = ("Inversa low-leakage library in the shader array (leakage share 30% -> 20%)", round(g20i / g20, 3),
   "06E Inversa steep switching (SS ~44 mV/dec estimate, ELECTRICAL.md open item 2) cuts Ioff at the same Vt; "
   "re-runs D10 at a 20% leakage share. Area of Inversa cells vs standard 06E cells unsized.")

paths = {
  "Typical title": common + [d4_typ] + tail,
  "Worst title (D4 floor)": common + [d4_floor] + tail,
  "Worst title + RT compression into Kache": common + [d4_floor] + tail + extras,
  "Worst title + Kache RT compression + Inversa library": common + [d4_floor] + tail + extras + [inversa_lib],
  "Typical title + Kache RT compression + Inversa library": common + [d4_typ] + tail + extras + [inversa_lib],
}

if __name__ == "__main__":
    print(f"target {target_x:.2f}x B390; +10% margin needs {target_x*1.1:.2f}x")
    print("\nD10 sizing (06E model):")
    for n in (16, 18, 20, 24):
        for ls in (0.2, 0.3):
            g, fn, vn = wide_gain(n, ls)
            print(f"  {n} cores @ {fn:.2f} GHz, {vn*1000:.0f} mV, leakage {int(ls*100)}%: x{g:.2f}, area +{round((n/14-1)*100)}%")
    for name, chain in paths.items():
        rows = run(chain)
        print(f"\n{name}:")
        for n, x, c, fps, _ in rows:
            print(f"  {n:72s} x{x:4.2f}  cum {c:4.2f}  {fps:5.1f} fps @22W")
        c = rows[-1][2]
        print(f"  => {c:.2f}x B390, {c/target_x*100-100:+.0f}% vs 5060 Laptop-class target")
    # chart: final multiplier per path + reference lines
    W, top, bh, gap, L = 900, 50, 24, 14, 380
    rows_all = [(n, run(ch)[-1][2]) for n, ch in paths.items()]
    rows_all.insert(0, ("V1 D390 (+58%)", 1.58))
    rows_all.insert(0, ("Arc B390", 1.0))
    H = top + len(rows_all) * (bh + gap) + 40
    xmax = 4.0; sx = lambda v: L + (W - L - 60) * v / xmax
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="13">',
           '<text x="10" y="24" font-size="15" font-weight="bold">Druid D390 V2: game perf/W vs Arc B390 (Cyberpunk 2077 1080p Ultra)</text>']
    y = top
    for n, c in rows_all:
        out += [f'<text x="{L-8}" y="{y+bh-7}" text-anchor="end">{n}</text>',
                f'<rect x="{L}" y="{y}" width="{sx(c)-L:.1f}" height="{bh}" fill="#6FE3A6"/>',
                f'<text x="{sx(c)+6:.1f}" y="{y+bh-7}">{c:.2f}x · {c*base*D390_W:.0f} fps @ 22 W</text>']
        y += bh + gap
    for v, lab, col in [(target_x, "5060 Laptop-class @ 22 W", "#d33"), (target_x*1.1, "+10% margin", "#d93")]:
        out += [f'<line x1="{sx(v):.1f}" y1="{top-8}" x2="{sx(v):.1f}" y2="{y}" stroke="{col}" stroke-dasharray="4 3"/>',
                f'<text x="{sx(v)+4:.1f}" y="{y+16}" fill="{col}">{lab} ({v:.2f}x)</text>']
    out.append('</svg>')
    open("ppw_buildup.svg", "w").write("\n".join(out))
