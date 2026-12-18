"""Round 12 (Dec 18 2026): worst trace and worst window, not the average.

"Ideal" = offline oracle: per thread, the exact minimum of total EDP plus
migration cost over the whole trace, with full knowledge of every future kind
and work amount (Viterbi DP; equals the capacity-constrained ILP when capacity
is slack, 1.7e-16 apart). HWTD = round-6 hybrid predictor, P10 1 ms plan,
current epoch classified on the fly. Reports, per family (FAMILY=):
whole-trace gap per thread, and the worst 1 ms (10-epoch) and 10 ms window.
Real traces: callgrind windows (gcc cc1, x264, SQLite, Lua). Synthetic round-6
traces (gaming, video call) are included as the stress cases.
"""
import numpy as np
import placement_oracle as po
import predictor_depth as pd
import real_traces as rt


def per_epoch(k, u, path):
    c = np.zeros(len(k)); prev = -1
    for i in range(len(k)):
        if k[i] < 3:
            c[i] += po.epoch_cost(path[i], k[i], u[i])[0]
        if prev >= 0:
            c[i] += po.mig_cost(prev, path[i])
        prev = path[i]
    return c


def window_worst(cp, co, w):
    if len(cp) < w:
        return 0.0
    k = np.ones(w)
    sp, so = np.convolve(cp, k, "valid"), np.convolve(co, k, "valid")
    ok = so > 0
    return float(((sp[ok] - so[ok]) / so[ok]).max() * 100)


def main():
    rng = np.random.default_rng(29)
    sets = dict(rt.workloads())
    sets["gaming 60 fps (synthetic, round 6)"] = pd.gaming(rng)
    sets["video call (synthetic, round 6)"] = pd.video(rng)
    for name, th in sets.items():
        pd.N = len(th[0][0])
        _, paths = pd.evaluate(th, "hybrid", correct=True)
        worst_t, w1, w10 = [], 0.0, 0.0
        for (k, u), pp in zip(th, paths):
            op = po.viterbi(po.cost_table(k, u))[0]
            cp, co = per_epoch(k, u, pp), per_epoch(k, u, op)
            worst_t.append((cp.sum() - co.sum()) / co.sum() * 100)
            w1 = max(w1, window_worst(cp, co, 10)); w10 = max(w10, window_worst(cp, co, 100))
        print(f"{name}: threads {len(th)}; whole-trace gap per thread worst {max(worst_t):.2f}% "
              f"(mean {np.mean(worst_t):.2f}%); worst 1 ms window {w1:.1f}%; worst 10 ms window {w10:.1f}%")


if __name__ == "__main__":
    main()
