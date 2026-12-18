"""HWTD decision quality vs an offline oracle (round 4, Dec 17 2026).

Synthetic traces, not captured traces. Every class parameter below is an
assumption, chosen to be plausible relative figures for the five V1 core
classes. Results are a model, not a measurement.

Model
- Epoch T = 100 us. Each thread-epoch has a kind: latency, throughput,
  memory-bound (the three V1 thread kinds) or sleep, and a work amount u
  (fraction of T on a UHE core).
- Placing a thread-epoch on class c takes time t = u*T/perf[c][kind] and
  energy E = P[c][kind]*t. Per-epoch cost = E*t (EDP). Sleep epochs cost 0
  and keep the previous class.
- Migration between classes costs E_mig and t_mig. Moving from an LP Island
  class (UHE, LPE) to a compute-tile class (UHP, DP, SPE) also pays the tile
  wake energy (section 3a, about 10 uJ) unless the thread was already there.
- Oracle: exact minimum of sum(EDP) + migration cost over the whole trace,
  with full knowledge. Solved as an ILP (scipy milp / HiGHS) with per-epoch
  class capacity constraints. When capacities are slack the ILP separates per
  thread and equals a per-thread Viterbi DP; the script checks that the two
  agree on a slice.
- HWTD policy: predicts the next epoch's kind (accuracy ACC, else repeats the
  last kind), picks the lowest expected cost class for the predicted kind,
  and migrates only if the predicted gain beats the migration cost.
- OS-tick baseline: sees the kind only every 10 epochs (1 ms tick) and uses
  the same cost rule on that stale kind.
- Misplacement: policy class differs from the oracle class on a non-sleep
  thread-epoch. Reported per 1,000 decisions (non-sleep thread-epochs).
"""
import os
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

CLASSES = ["UHP", "DP", "SPE", "UHE", "LPE"]
LP_ISLAND = {3, 4}
KINDS = ["lat", "thr", "mem"]
# perf relative to UHE on a latency-kind thread (assumptions)
PERF = np.array([
    # lat  thr  mem
    [2.0, 1.8, 1.1],   # UHP Solar Eclipse
    [1.6, 2.0, 1.1],   # DP Sunset Cove
    [0.7, 0.9, 0.8],   # SPE Venusmont
    [1.0, 1.0, 0.9],   # UHE Lunar Eclipse
    [0.5, 0.5, 0.6],   # LPE Darkmont
])
# active power, W (assumptions); memory-bound phases stall, so 0.6x
P_ACT = np.array([6.0, 4.0, 0.6, 1.0, 0.25])
P_KIND = np.array([1.0, 1.0, 0.6])
CAP = np.array([32, 48, 288, 16, 16])  # X9 units (DP counted per SMT thread)
# Round 11 (Dec 18): family audit. FAMILY selects the largest V1 SKU of a family
# (skus.json core rows; DP counted per SMT thread). Absent classes cost "infinity".
FAMILIES = {
    "x9":         [32, 48, 288, 16, 16],  # X9-598HK, Xeon 500
    "ultra":      [8, 8, 36, 4, 4],       # U9-594H, Core Ultra 500
    "i500":       [8, 16, 0, 0, 0],       # I9-596F, Core i500 (UHP + DP only)
    "core500":    [0, 0, 0, 4, 5],        # C9-594H, Core 500 (0 compute tiles)
    "atom":       [0, 0, 0, 2, 6],        # A7-573U, Atom 500
    "atom_ultra": [0, 0, 0, 2, 8],        # P7-574DX, Atom Ultra 500
}
FAMILY = os.environ.get("FAMILY", "x9")
CAP = np.array(FAMILIES[FAMILY])
ABSENT = CAP == 0
PERF = np.where(ABSENT[:, None], 1e-6, PERF)
PARK = 3 if CAP[3] else int(np.argmax(CAP > 0))  # where a sleeping thread is parked
T = 100e-6
E_MIG, T_MIG = 5e-6, 2e-6       # J, s (refill 1-5 uJ, section 3a)
E_TILE_WAKE = 10e-6             # J (section 3a)
ACC = 0.90                      # HWTD kind-prediction accuracy (assumption)
TICK = 10                       # OS tick in epochs (1 ms)
RNG = np.random.default_rng(17)


LAT_DEADLINE = 0.5 * T  # latency-kind work must finish in half an epoch (frame budget)
MISS_PENALTY = 10.0


def epoch_cost(c, kind, u):
    t = u * T / PERF[c, kind]
    e = P_ACT[c] * P_KIND[kind] * t
    edp = e * t
    if kind == 0 and t > LAT_DEADLINE:
        # deadline miss on a latency-kind epoch: 10x EDP penalty (assumption),
        # unless no class can meet it
        fastest = u * T / PERF[:, 0].max()
        if fastest <= LAT_DEADLINE:
            edp *= 1 + MISS_PENALTY
    return edp, e, t


def mig_cost(a, b):
    """Migration cost in EDP units (J*s) from class a to b."""
    if a == b or a < 0:
        return 0.0
    e = E_MIG + (E_TILE_WAKE if (a in LP_ISLAND and b not in LP_ISLAND) else 0.0)
    return e * T_MIG + E_MIG * T  # energy*time of the move + refill over an epoch


def make_thread(n, probs, u_range, stick=0.85):
    """Markov phase trace: kind index 0..2, or 3 = sleep."""
    kinds = np.empty(n, dtype=int)
    k = RNG.choice(4, p=probs)
    for i in range(n):
        if RNG.random() > stick:
            k = RNG.choice(4, p=probs)
        kinds[i] = k
    u = RNG.uniform(*u_range, size=n)
    return kinds, u


def scenario(name, n_epochs=1000):
    th = []
    if name == "game+stream+compile":
        th.append(make_thread(n_epochs, [0.55, 0.05, 0.15, 0.25], (0.4, 0.9)))  # game main
        th += [make_thread(n_epochs, [0.10, 0.50, 0.25, 0.15], (0.3, 0.8)) for _ in range(5)]  # game workers
        th += [make_thread(n_epochs, [0.05, 0.75, 0.15, 0.05], (0.5, 0.9)) for _ in range(4)]  # stream encode
        th += [make_thread(n_epochs, [0.05, 0.60, 0.30, 0.05], (0.6, 1.0)) for _ in range(32)]  # compile
    elif name == "video call+office":
        th.append(make_thread(n_epochs, [0.30, 0.05, 0.05, 0.60], (0.1, 0.5)))  # UI
        th.append(make_thread(n_epochs, [0.10, 0.40, 0.10, 0.40], (0.1, 0.3)))  # audio
        th += [make_thread(n_epochs, [0.05, 0.35, 0.40, 0.20], (0.2, 0.6)) for _ in range(2)]  # video pipe
        th += [make_thread(n_epochs, [0.15, 0.05, 0.10, 0.70], (0.05, 0.3)) for _ in range(2)]  # office bg
    elif name == "battery idle+notifications":
        th += [make_thread(n_epochs, [0.04, 0.0, 0.01, 0.95], (0.02, 0.15), stick=0.95) for _ in range(4)]
    return th


def cost_table(kinds, u):
    n = len(kinds)
    C = np.zeros((n, 5))
    for i in range(n):
        if kinds[i] < 3:
            for c in range(5):
                C[i, c] = epoch_cost(c, kinds[i], u[i])[0]
    return C


def viterbi(C):
    n = C.shape[0]
    M = np.array([[mig_cost(a, b) for b in range(5)] for a in range(5)])
    D = C[0].copy()
    back = np.zeros((n, 5), dtype=int)
    for i in range(1, n):
        tot = D[:, None] + M
        back[i] = tot.argmin(0)
        D = tot.min(0) + C[i]
    path = np.empty(n, dtype=int)
    path[-1] = D.argmin()
    for i in range(n - 1, 0, -1):
        path[i - 1] = back[i, path[i]]
    return path, D.min()


def ilp_oracle(threads, n, prev=None):
    """Joint ILP with capacity constraints; x[t,i,c] binary, m[t,i,a,b] move vars."""
    nt = len(threads)
    Cs = [cost_table(k[:n], u[:n]) for k, u in threads]
    M = np.array([[mig_cost(a, b) for b in range(5)] for a in range(5)])
    if prev is not None:
        for t, C in enumerate(Cs):
            C[0] += M[prev[t]]
    nx = nt * n * 5
    pairs = [(a, b) for a in range(5) for b in range(5) if a != b]
    nm = nt * (n - 1) * len(pairs)
    cvec = np.concatenate([np.concatenate([C.ravel() for C in Cs]),
                           np.tile([M[a, b] for a, b in pairs], nt * (n - 1))])
    rows, lo, hi = [], [], []

    def xi(t, i, c):
        return (t * n + i) * 5 + c

    def mi(t, i, p):
        return nx + (t * (n - 1) + i) * len(pairs) + p

    nrows = nt * n + nt * (n - 1) * len(pairs) + n * 5
    A = lil_matrix((nrows, nx + nm))
    r = 0
    for t in range(nt):
        for i in range(n):  # one class per epoch
            for c in range(5):
                A[r, xi(t, i, c)] = 1
            lo.append(1); hi.append(1); r += 1
        for i in range(n - 1):  # m_ab >= x[i,a] + x[i+1,b] - 1
            for p, (a, b) in enumerate(pairs):
                A[r, mi(t, i, p)] = 1; A[r, xi(t, i, a)] = -1; A[r, xi(t, i + 1, b)] = -1
                lo.append(-1); hi.append(np.inf); r += 1
    for i in range(n):  # capacity per class per epoch
        for c in range(5):
            for t in range(nt):
                A[r, xi(t, i, c)] = 1
            lo.append(0); hi.append(CAP[c]); r += 1
    integ = np.concatenate([np.ones(nx), np.zeros(nm)])
    scale = 1.0 / cvec[cvec > 0].min()  # HiGHS tolerances are absolute: rescale to O(1)
    res = milp(cvec * scale, constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=integ, bounds=Bounds(0, 1),
               options={"mip_rel_gap": 1e-6, "time_limit": 300})
    x = np.round(res.x[:nx]).astype(int).reshape(nt, n, 5)
    return res.fun / scale, res.status, x.argmax(2)


def policies(th, mode, rng):
    """Run HWTD or OS-tick placement for all threads jointly, respecting capacity.
    Latency-kind threads choose first each epoch (V1: UI and latency outrank)."""
    nt, n = len(th), len(th[0][0])
    out = np.full((nt, n), -1, dtype=int)
    cur = np.full(nt, -1)
    seen = np.zeros(nt, dtype=int)
    for i in range(n):
        pred = np.empty(nt, dtype=int)
        for t, (k, u) in enumerate(th):
            if mode == "hwtd":
                pred[t] = k[i] if rng.random() < ACC else (k[i - 1] if i else k[i])
            else:
                if i % TICK == 0:
                    seen[t] = k[i]
                pred[t] = seen[t]
        used = np.zeros(5, dtype=int)
        order = sorted(range(nt), key=lambda t: (pred[t] != 0, t))
        for t in order:
            k, u = th[t]
            if pred[t] == 3 or k[i] == 3:
                out[t, i] = cur[t] if cur[t] >= 0 else PARK
                cur[t] = out[t, i]; used[cur[t]] += 1
                continue
            costs = np.array([epoch_cost(c, pred[t], u[i])[0] for c in range(5)])
            costs[used >= CAP] = np.inf
            best = int(costs.argmin())
            keep = cur[t] >= 0 and used[cur[t]] < CAP[cur[t]] and \
                costs[cur[t]] - costs[best] <= mig_cost(cur[t], best)
            cur[t] = cur[t] if keep else best
            out[t, i] = cur[t]; used[cur[t]] += 1
    return out


def realised(kinds, u, path):
    total, prev = 0.0, -1
    for i in range(len(kinds)):
        if kinds[i] < 3:
            total += epoch_cost(path[i], kinds[i], u[i])[0]
        total += mig_cost(prev, path[i]) if prev >= 0 else 0.0
        prev = path[i]
    return total


def oracle(th, window=100):
    """Exact per-thread DP when capacity is slack; otherwise windowed joint ILP
    (each window starts from the previous window's classes)."""
    paths = [viterbi(cost_table(k, u))[0] for k, u in th]
    occ = np.zeros((len(th[0][0]), 5), dtype=int)
    for pth in paths:
        occ[np.arange(len(pth)), pth] += 1
    if (occ.max(0) <= CAP).all():
        return np.array(paths), "per-thread DP (capacity slack, equals ILP)"
    n = len(th[0][0])
    out = np.zeros((len(th), n), dtype=int)
    prev = None
    for w0 in range(0, n, window):
        sub = [(k[w0:w0 + window], u[w0:w0 + window]) for k, u in th]
        _, st, p = ilp_oracle(sub, len(sub[0][0]), prev)
        assert st == 0, st
        out[:, w0:w0 + window] = p
        prev = p[:, -1]
    return out, f"joint ILP, {window}-epoch windows (capacity binds)"


def run():
    th = scenario("video call+office", 40)
    ilp = ilp_oracle(th, 40)[0]
    dp = sum(viterbi(cost_table(k, u))[1] for k, u in th)
    print(f"check: ILP {ilp:.4e}  per-thread DP {dp:.4e}  rel diff {abs(ilp-dp)/dp:.1e}")
    for name in ["game+stream+compile", "video call+office", "battery idle+notifications"]:
        th = scenario(name)
        opath, how = oracle(th)
        res = {}
        for mode in ["hwtd", "os"]:
            pp = policies(th, mode, np.random.default_rng(5))
            tot = mis = dec = 0
            o = 0.0
            for t, (k, u) in enumerate(th):
                o += realised(k, u, opath[t]); tot += realised(k, u, pp[t])
                for i in np.nonzero(k < 3)[0]:
                    dec += 1
                    co = epoch_cost(opath[t, i], k[i], u[i])[0]
                    cp = epoch_cost(pp[t, i], k[i], u[i])[0]
                    mis += cp > co * 1.01
            res[mode] = (100 * (tot - o) / o, 1000 * mis / dec)
        print(f"{name}: {len(th)} threads, {dec} decisions, oracle = {how}")
        print(f"  EDP gap: HWTD {res['hwtd'][0]:.1f}%  OS-tick {res['os'][0]:.1f}%")
        print(f"  misplacements per 1,000 (costing >1% more than oracle): HWTD {res['hwtd'][1]:.0f}  OS-tick {res['os'][1]:.0f}")


if __name__ == "__main__":
    run()
