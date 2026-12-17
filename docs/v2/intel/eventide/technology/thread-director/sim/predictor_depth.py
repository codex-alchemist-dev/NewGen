"""Round 6 (Dec 17 2026): real predictors, accuracy versus forecast depth, and
forecast-horizon placement on gaming and compile traces. Model on synthetic
traces, not a measurement.

Predictors (per thread, history only, no foreknowledge):
- Markov: first-order transition counts; a d-step forecast follows the most
  likely chain from the last observed kind.
- Period: smooths the history with a 5-epoch majority filter, scores every lag
  P in [10, 250] over the last 1,000 epochs on active epochs only, with +-2
  epoch tolerance (rescanned every 100 epochs), and takes the shortest lag
  within 0.03 of the best score (> 0.8 needed). Forecasts re-anchor the phase
  each epoch (shift in [-3, 3] that best aligns the last 40 epochs).
- Hybrid: uses the period forecast only while its tracked hit rate over the
  horizon (exponentially weighted, 1/64) beats Markov's.

Forecast-horizon placement (P10) uses the forecasts at h = 10 (1 ms), in two
forms: with this epoch's kind known (V1 HWTD classifies on the fly, <100 ns into
a 100 us epoch) and forecast only (classification a full epoch late).
References: "reactive" = last kind repeated (persistence); "perfect" = truth.
Oracle: exact per-thread DP from placement_oracle.py (capacity slack; checked).
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placement_oracle as po

N = 2000           # epochs (200 ms)
H = 10             # 1 ms horizon
DEPTHS = [1, 2, 5, 10, 20]
MIG = np.array([[po.mig_cost(a, b) for b in range(5)] for a in range(5)])


# ---------------- traces ----------------
def rhythm_thread(rng, period, segments, jitter=0.03, u=(0.3, 0.8)):
    """segments: list of (kind, fraction of period). Jitter: per-epoch chance of
    a random kind, plus +-2 epoch phase wobble per frame."""
    k = np.empty(N, dtype=int)
    i = 0
    while i < N:
        wob = rng.integers(-2, 3)
        for kind, frac in segments:
            ln = max(1, int(round(frac * period)) + (wob if kind == 3 else 0))
            k[i:i + ln] = kind
            i += ln
            if i >= N:
                break
    k = k[:N]
    flip = rng.random(N) < jitter
    k[flip] = rng.choice(4, size=flip.sum())
    return k, rng.uniform(*u, size=N)


def markov_thread(rng, probs, stick, u):
    k = np.empty(N, dtype=int)
    s = rng.choice(4, p=probs)
    for i in range(N):
        if rng.random() > stick:
            s = rng.choice(4, p=probs)
        k[i] = s
    return k, rng.uniform(*u, size=N)


def gaming(rng):
    # 60 fps on battery with Druid: 16.7 ms frame = 167 epochs.
    # CPU render thread: game logic (latency) -> draw submission (throughput)
    # -> memory-bound culling -> wait on Druid (sleep).
    th = [rhythm_thread(rng, 167, [(0, 0.20), (1, 0.15), (2, 0.10), (3, 0.55)], u=(0.4, 0.9))]
    # audio thread, 10 ms packets
    th.append(rhythm_thread(rng, 100, [(1, 0.10), (3, 0.90)], u=(0.1, 0.3)))
    # 4 job-system workers, frame-locked but noisier
    th += [rhythm_thread(rng, 167, [(3, 0.20), (1, 0.25), (2, 0.15), (3, 0.40)], jitter=0.10)
           for _ in range(4)]
    return th


def compile_build(rng):
    # 24 compiler processes: long throughput / memory-bound phases, no rhythm;
    # plus 1 linker-like latency thread near the end and 1 build-driver thread.
    th = [markov_thread(rng, [0.05, 0.60, 0.30, 0.05], 0.97, (0.6, 1.0)) for _ in range(24)]
    th.append(markov_thread(rng, [0.60, 0.10, 0.20, 0.10], 0.95, (0.5, 1.0)))
    th.append(markov_thread(rng, [0.20, 0.05, 0.05, 0.70], 0.90, (0.05, 0.2)))
    return th


def video(rng):
    # rhythmic video call: 30 fps video (333 epochs) + 10 ms audio, plus office
    th = [rhythm_thread(rng, 333, [(1, 0.15), (2, 0.15), (3, 0.70)], u=(0.2, 0.6)),
          rhythm_thread(rng, 100, [(1, 0.12), (3, 0.88)], u=(0.1, 0.3)),
          rhythm_thread(rng, 333, [(0, 0.05), (3, 0.95)], u=(0.1, 0.5))]
    th += [markov_thread(rng, [0.15, 0.05, 0.10, 0.70], 0.85, (0.05, 0.3)) for _ in range(3)]
    return th


# ---------------- predictors ----------------
class Hybrid:
    def __init__(self):
        self.cnt = np.ones((4, 4))
        self.P = None
        self.acc = {"markov": 0.5, "period": 0.0}
        self.pending = []

    def markov_forecast(self, last, d):
        out, s = [], last
        for _ in range(d):
            s = int(self.cnt[s].argmax())
            out.append(s)
        return out

    @staticmethod
    def smooth(h, w=5):
        """Majority filter: removes one-epoch flips before period work."""
        h = np.asarray(h)
        if len(h) < w:
            return h
        pad = np.pad(h, w // 2, mode="edge")
        win = np.lib.stride_tricks.sliding_window_view(pad, w)
        return np.array([np.bincount(x, minlength=4).argmax() for x in win])

    def find_period(self, hist):
        """Score each lag over the last 1,000 epochs of the smoothed history,
        counting only epochs where the thread is active at either end (so long
        sleeps cannot make a trivial lag look periodic) and allowing a +-2 epoch
        phase tolerance for frame wobble. The shortest lag within 0.03 of the
        best score wins (so 2P never beats P). Needs a score above 0.8."""
        h = self.smooth(hist[-1000:])
        self.pscore = 0.0
        if len(h) < 120:
            return None
        n, sc = len(h), {}
        for P in range(10, min(250, n // 2)):
            x = np.arange(P + 2, n - 2)
            act = (h[x] != 3) | (h[x - P] != 3)
            if act.sum() < 30:
                continue
            m = np.zeros(len(x), dtype=bool)
            for s in range(-2, 3):
                m |= h[x - P + s] == h[x]
            sc[P] = m[act].mean()
        if not sc:
            return None
        best = max(sc.values())
        self.pscore = best
        if best <= 0.8:
            return None
        return min(P for P, v in sc.items() if v >= best - 0.03)

    def period_forecast(self, hist, d):
        """Project the last period forward, re-anchoring the phase each epoch:
        shift delta in [-3, 3] that best aligns the last 40 epochs with the
        period before (frame wobble drifts the phase by up to 2 epochs/frame)."""
        P = self.P
        if P is None or len(hist) < P + 50:
            return None
        h = list(self.smooth(hist[-(P + 50):]))
        n = len(h)
        best, dl = -1, 0
        for dd in range(-3, 4):
            m = sum(h[n - 40 + t] == h[n - 40 + t - P + dd] for t in range(40))
            if m > best:
                best, dl = m, dd
        for _ in range(d):
            h.append(h[len(h) - P + dl])
        return [int(x) for x in h[-d:]]

    def forecast(self, hist, d):
        mf = self.markov_forecast(hist[-1], d)
        pf = self.period_forecast(hist, d)
        self.pending.append((mf[:H], pf[:H] if pf is not None else None))
        if len(self.pending) > H:
            self.pending.pop(0)
        # the period forecast is used only while its own tracked hit rate over
        # the horizon beats Markov's (stops false periods on non-rhythmic work)
        if pf is not None and self.acc["period"] > self.acc["markov"]:
            return pf
        return mf

    def update(self, hist, i, new):
        # score every pending forecast (made 0..H-1 epochs ago) at this epoch,
        # active epochs only, as exponentially weighted hit rates (alpha 1/64)
        if new < 3:
            for age, (mf, pf) in enumerate(reversed(self.pending)):
                if age < len(mf):
                    self.acc["markov"] += (float(mf[age] == new) - self.acc["markov"]) / 64
                    hit = pf is not None and pf[age] == new
                    self.acc["period"] += (float(hit) - self.acc["period"]) / 64
        self.cnt[hist[-1], new] += 1
        if i % 100 == 0:
            self.P = self.find_period(hist + [new])


def evaluate(th, mode="hybrid", correct=False):
    """Return accuracy per depth (non-sleep targets), and placement paths at H."""
    hit = {d: 0 for d in DEPTHS}
    tot = {d: 0 for d in DEPTHS}
    paths = []
    for k, u in th:
        pr = Hybrid()
        hist = [int(k[0])]
        cur, path = -1, np.empty(N, dtype=int)
        path[0] = 3 if k[0] == 3 else 3
        for i in range(1, N):
            f = pr.forecast(hist, max(DEPTHS))
            if mode == "perfect":      # reference: true future kinds
                f = [int(k[min(i + j, N - 1)]) for j in range(max(DEPTHS))]
            elif mode == "reactive":   # reference: last kind repeated
                f = [hist[-1]] * max(DEPTHS)
            fp = list(f)
            if correct:
                # V1 HWTD classifies a thread on the fly (<100 ns into a 100 us
                # epoch), so this epoch's kind is known; forecasts plan the rest
                fp[0] = int(k[i])
            for d in DEPTHS:
                j = i + d - 1
                if j < N and k[j] < 3:
                    tot[d] += 1
                    hit[d] += f[d - 1] == k[j]
            # placement for epoch i using forecasts of i..i+H-1 (actual k[i] known
            # at dispatch is NOT used: the thread's kind this epoch is the forecast)
            if k[i] == 3:
                path[i] = cur if cur >= 0 else 3
                cur = path[i]
            else:
                fh = fp[:H]
                C = np.zeros((len(fh), 5))
                for jj, kk in enumerate(fh):
                    if kk < 3:
                        C[jj] = [po.epoch_cost(c, kk, u[min(i + jj, N - 1)])[0] for c in range(5)]
                D = C[0] + (MIG[cur] if cur >= 0 else 0.0)
                first = np.arange(5)
                for jj in range(1, len(fh)):
                    tot_ = D[:, None] + MIG
                    first = first[tot_.argmin(0)]
                    D = tot_.min(0) + C[jj]
                cur = int(first[D.argmin()])
                path[i] = cur
            pr.update(hist, i, int(k[i]))
            hist.append(int(k[i]))
        paths.append(path)
    acc = {d: hit[d] / max(tot[d], 1) for d in DEPTHS}
    return acc, paths


def score(th, paths):
    o = p = 0.0
    mis = dec = 0
    for (k, u), pp in zip(th, paths):
        op = po.viterbi(po.cost_table(k, u))[0]
        o += po.realised(k, u, op); p += po.realised(k, u, pp)
        for i in np.nonzero(k[1:] < 3)[0] + 1:
            dec += 1
            mis += po.epoch_cost(pp[i], k[i], u[i])[0] > po.epoch_cost(op[i], k[i], u[i])[0] * 1.01
    return 100 * (p - o) / o, 1000 * mis / dec


def main():
    rng = np.random.default_rng(29)
    for name, gen in [("gaming (Druid + CPU render thread, 60 fps)", gaming),
                      ("compile / build", compile_build),
                      ("video call (rhythmic)", video)]:
        th = gen(rng)
        print(name)
        for mode in ["hybrid", "reactive", "perfect"]:
            acc, paths = evaluate(th, mode, correct=True)
            g, m = score(th, paths)
            _, praw = evaluate(th, mode, correct=False)
            g2, m2 = score(th, praw)
            print(f"  {mode:8s} accuracy by depth: " + ", ".join(f"d={d}: {100*acc[d]:.1f}%" for d in DEPTHS))
            print(f"           P10 h={H}, this epoch classified on the fly: EDP gap {g:.1f}%, "
                  f"misplacements {m:.0f}/1,000; forecast only: {g2:.1f}%, {m2:.0f}/1,000")


if __name__ == "__main__":
    main()
