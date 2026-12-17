"""Round 5 (Dec 17 2026): how good must LPNPU phase forecasting be for the
video call + office case? Model on synthetic traces, not a measurement.

Sweeps per-epoch kind-forecast accuracy and forecast horizon (epochs ahead the
LPNPU forecasts each thread's kind). The policy is receding-horizon: each
epoch it runs a Viterbi over the forecast window from its current class and
takes only the first step. With a perfect, full-length forecast it equals the
oracle. The oracle is the exact
per-thread DP from placement_oracle.py (capacity is slack in this workload).

Also measures what two realistic predictors reach on the traces:
- online first-order Markov predictor (counts per thread),
- period detector for traces with a frame rhythm (video at 30 fps = 333
  epochs per frame is too coarse here, so the periodic trace uses a 10 ms
  audio/packet rhythm = 100 epochs).
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placement_oracle as po

N = 1000


def forecast(k, i, h, acc, rng):
    """Forecast kinds for epochs i..i+h-1: right with prob acc, else persistence."""
    out = []
    for j in range(i, min(i + h, len(k))):
        out.append(k[j] if rng.random() < acc else k[max(i - 1, 0)])
    return out


MIG = np.array([[po.mig_cost(a, b) for b in range(5)] for a in range(5)])


def run_policy(th, acc, h, rng):
    """Receding-horizon placement: each epoch, run a Viterbi over the forecast
    window starting from the current class, and take only the first step."""
    paths = []
    for k, u in th:
        cur, path = -1, np.empty(len(k), dtype=int)
        for i in range(len(k)):
            if k[i] == 3:
                path[i] = cur if cur >= 0 else 3
                cur = path[i]
                continue
            f = forecast(k, i, h, acc, rng)
            C = np.zeros((len(f), 5))
            for j, kk in enumerate(f):
                if kk < 3:
                    C[j] = [po.epoch_cost(c, kk, u[min(i + j, len(u) - 1)])[0] for c in range(5)]
            D = C[0] + (MIG[cur] if cur >= 0 else 0.0)
            first = np.arange(5)
            for j in range(1, len(f)):
                tot = D[:, None] + MIG
                arg = tot.argmin(0)
                first = first[arg]
                D = tot.min(0) + C[j]
            cur = int(first[D.argmin()])
            path[i] = cur
        paths.append(path)
    return paths


def score(th, opaths, paths):
    o = p = 0.0
    mis = dec = 0
    for (k, u), op, pp in zip(th, opaths, paths):
        o += po.realised(k, u, op); p += po.realised(k, u, pp)
        for i in np.nonzero(k < 3)[0]:
            dec += 1
            mis += po.epoch_cost(pp[i], k[i], u[i])[0] > po.epoch_cost(op[i], k[i], u[i])[0] * 1.01
    return 100 * (p - o) / o, 1000 * mis / dec


def markov_accuracy(th):
    hit = tot = 0
    for k, _ in th:
        cnt = np.ones((4, 4))
        for i in range(1, len(k)):
            if k[i] < 3:
                tot += 1
                hit += cnt[k[i - 1]].argmax() == k[i]
            cnt[k[i - 1], k[i]] += 1
    return hit / tot


def periodic_trace(period=100, jitter=0.03, rng=None):
    """Video-call-like thread with a fixed rhythm: each period repeats one kind
    pattern; jitter = chance an epoch deviates."""
    pat = rng.choice(4, size=period, p=[0.10, 0.35, 0.35, 0.20])
    k = np.array([pat[i % period] if rng.random() > jitter else rng.choice(4) for i in range(N)])
    return k, rng.uniform(0.2, 0.6, size=N)


def period_accuracy(th, period=100):
    hit = tot = 0
    for k, _ in th:
        for i in range(period, len(k)):
            if k[i] < 3:
                tot += 1
                hit += k[i - period] == k[i]
    return hit / tot


def main():
    th = po.scenario("video call+office", N)
    opaths = [po.viterbi(po.cost_table(k, u))[0] for k, u in th]
    print("video call + office (Markov-phase synthetic trace)")
    print(f"  online Markov predictor accuracy on this trace: {100*markov_accuracy(th):.1f}%")
    HS = [1, 4, 10, 20, 40]
    print("  acc   " + "   ".join(f"h={h} gap / mis" for h in HS))
    for acc in [0.88, 0.90, 0.95, 0.97, 0.99, 1.00]:
        row = []
        for h in HS:
            g, m = score(th, opaths, run_policy(th, acc, h, np.random.default_rng(11)))
            row.append(f"{g:5.1f}% {m:4.0f}")
        print(f"  {acc:.2f}  " + "   ".join(row))
    rng = np.random.default_rng(23)
    pth = [periodic_trace(rng=rng) for _ in range(6)]
    print(f"periodic (10 ms rhythm) trace: period-detector accuracy {100*period_accuracy(pth):.1f}%, "
          f"Markov {100*markov_accuracy(pth):.1f}%")


if __name__ == "__main__":
    main()
