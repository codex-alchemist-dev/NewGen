"""Round 10 (Dec 18 2026): the scheduler model on traces of REAL program code.

Source: traces/callgrind_windows.csv. Real binaries (GCC 13 cc1 compiling three
Lua 5.4.6 source files, SQLite 3.45.1 running a query mix, FFmpeg/libx264
encoding 30 frames, the Lua 5.4.6 interpreter running a script) were run under
Valgrind callgrind with cache and branch simulation, dumping counters every
100,000 basic blocks (about 0.5-1.6 M instructions per window).

Limits (stated, not hidden):
- Real instruction streams and real cache/branch behaviour; simulated caches
  (callgrind's model), not a hardware PMU (this container exposes none).
- Thread timing is NOT captured: callgrind runs one thread at a time. Threads
  are combined into workloads below, and the video thread is paced at 30 fps
  by spreading its windows evenly over 30 frames.
- Kind per window, from the counters (rule, stated):
    memory-bound   if D1 misses >= 20 or LL misses >= 1 per 1,000 instructions
    latency-bound  else if branch mispredicts >= 12 per 1,000 instructions
    throughput     otherwise
- Epochs: a window of Ir instructions covers ceil(Ir / 600k) epochs of 100 us
  (600k = 1.5 IPC x 4 GHz x 100 us on a UHE core, assumption), work u = 0.9.
- Class costs, migration costs, oracle and policies are those of
  placement_oracle.py and predictor_depth.py, unchanged.

"Ideal" = the offline oracle: with perfect knowledge of every future epoch's
kind and work, the class path that minimises total EDP plus migration cost for
each thread (exact per-thread Viterbi DP; capacity is slack in these runs).
No online scheduler can beat it. Gap = (policy - ideal) / ideal.
"""
import csv, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placement_oracle as po
import predictor_depth as pd

EPOCH_INSTR = 600_000
HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    w = {}
    with open(os.path.join(HERE, "traces", "callgrind_windows.csv")) as f:
        for r in csv.DictReader(f):
            w.setdefault(r["program"], []).append(r)
    out = {}
    for p, rows in w.items():
        kinds = []
        for r in rows:
            ir = int(r["Ir"]); d1 = int(r["D1_misses"]) * 1000 / ir
            ll = int(r["LL_misses"]) * 1000 / ir; bm = int(r["branch_mispredicts"]) * 1000 / ir
            k = 2 if (d1 >= 20 or ll >= 1) else (0 if bm >= 12 else 1)
            kinds += [k] * int(np.ceil(ir / EPOCH_INSTR))
        out[p] = np.array(kinds)
    return out


def tile(k, n):
    return np.resize(k, n)


def workloads():
    t = load()
    u = lambda n: np.full(n, 0.9)
    # compile: three cc1 processes side by side, trimmed to the shortest
    cc = [t["gcc_cc1_lvm"], t["gcc_cc1_lparser"], t["gcc_cc1_lcode"]]
    n = min(len(x) for x in cc)
    compile_ = [(x[:n], u(n)) for x in cc]
    # video: x264 paced at 30 fps (333 epochs per frame), plus SQLite looped
    x = t["ffmpeg_x264_encode"]; per = int(np.ceil(len(x) / 30))
    vk = []
    for f in range(30):
        seg = list(x[f * per:(f + 1) * per])
        vk += seg + [3] * (333 - len(seg))
    vk = np.array(vk); n = len(vk)
    video = [(vk, u(n)), (tile(t["sqlite_queries"], n), u(n))]
    # interactive: Lua script + SQLite, looped to 2,000 epochs
    n = 2000
    inter = [(tile(t["lua_script"], n), u(n)), (tile(t["sqlite_queries"], n), u(n))]
    return {"compile (3 x gcc cc1, real)": compile_,
            "video encode 30 fps + SQLite (real)": video,
            "Lua script + SQLite (real)": inter}


def mispredict_cost(th, paths):
    """Average extra EDP and energy of a misplaced epoch versus the ideal."""
    rel, de = [], []
    for (k, u), pp in zip(th, paths):
        op = po.viterbi(po.cost_table(k, u))[0]
        for i in np.nonzero(k < 3)[0]:
            c_p, e_p, _ = po.epoch_cost(pp[i], k[i], u[i])
            c_o, e_o, _ = po.epoch_cost(op[i], k[i], u[i])
            if c_p > c_o * 1.01:
                rel.append(c_p / c_o - 1); de.append(e_p - e_o)
    return (np.mean(rel) * 100 if rel else 0.0, np.mean(de) * 1e6 if de else 0.0, len(rel))


def os_tick(th):
    return list(po.policies(th, "os", np.random.default_rng(1)))


def score_paths(th, paths):
    return pd.score(th, paths)


def main():
    for name, th in workloads().items():
        pd.N = len(th[0][0])
        mix = np.bincount(np.concatenate([k for k, _ in th]), minlength=4) / sum(len(k) for k, _ in th)
        print(f"{name}: {len(th)} threads x {pd.N} epochs; kinds lat/thr/mem/sleep = "
              + "/".join(f"{100*m:.0f}%" for m in mix))
        acc, p_h = pd.evaluate(th, "hybrid", correct=True)
        g, m = score_paths(th, p_h)
        rc, de, nmis = mispredict_cost(th, p_h)
        print("  hybrid forecast accuracy: " + ", ".join(f"d={d}: {100*acc[d]:.1f}%" for d in pd.DEPTHS))
        print(f"  HWTD (P10, classified on the fly): gap to ideal {g:.2f}%, misplaced {m:.0f}/1,000; "
              f"a misplaced epoch costs +{rc:.0f}% EDP, {de:+.1f} uJ vs ideal")
        _, p_r = pd.evaluate(th, "reactive", correct=True)
        g2, m2 = score_paths(th, p_r)
        print(f"  persistence forecast: gap {g2:.2f}%, misplaced {m2:.0f}/1,000")
        p_os = os_tick(th)
        g3, m3 = score_paths(th, p_os)
        rc3, de3, _ = mispredict_cost(th, p_os)
        print(f"  OS 1 ms tick: gap {g3:.1f}%, misplaced {m3:.0f}/1,000; misplaced epoch +{rc3:.0f}% EDP, {de3:+.1f} uJ")


if __name__ == "__main__":
    main()
