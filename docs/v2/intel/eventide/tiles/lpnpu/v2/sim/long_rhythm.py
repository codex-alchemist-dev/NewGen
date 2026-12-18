"""LPNPU V2 (Dec 18 2026): Long-Rhythm forecaster for HWTD.
Same synthetic traces, seed and scoring as the HWTD round-6 model
(technology/thread-director/sim/predictor_depth.py). The only change is the
period search: the HWTD predictor scans lags 10-250 epochs (1-25 ms); the LPNPU
forecaster, which has the compute to spare, scans 10-LMAX epochs. Model on
synthetic traces, not a measurement."""
import sys, os
import numpy as np
TD = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  "../../../../technology/thread-director/sim")
sys.path.insert(0, os.path.abspath(TD))
import predictor_depth as pdp

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 500


class LongRhythm(pdp.Hybrid):
    def find_period(self, hist):
        h = self.smooth(hist[-1000:])
        self.pscore = 0.0
        if len(h) < 120:
            return None
        n, sc = len(h), {}
        for P in range(10, min(LMAX, n // 2)):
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


def main():
    rng = np.random.default_rng(29)
    traces = [("gaming", pdp.gaming(rng)), ("compile", pdp.compile_build(rng)),
              ("video call", pdp.video(rng))]
    for name, th in traces:
        for label, cls in [("HWTD hybrid (lags <=250)", pdp.Hybrid),
                           (f"LPNPU long-rhythm (lags <={LMAX})", LongRhythm)]:
            pdp.Hybrid_saved = pdp.Hybrid
            orig = pdp.Hybrid
            pdp.Hybrid = cls
            try:
                acc, paths = pdp.evaluate(th, "hybrid", correct=True)
                g, m = pdp.score(th, paths)
            finally:
                pdp.Hybrid = orig
            print(f"{name:10s} {label:32s} " +
                  "  ".join(f"d{d}:{100*acc[d]:5.1f}%" for d in pdp.DEPTHS) +
                  f"  | EDP gap {g:.1f}%  mis {m:.0f}/1000", flush=True)


if __name__ == "__main__":
    main()
