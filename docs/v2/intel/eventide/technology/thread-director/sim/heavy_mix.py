"""Round 12 (Dec 18 2026): X9 under a heavy mixed load, HWTD vs an OS 1 ms tick,
in user terms: game frame time, encode fps, and joules and seconds per compile job.

Load on X9 (FAMILY=x9, 400 hardware-thread slots): a 60 fps game (render thread,
audio, 4 job workers: round-6 rhythm traces), 8 x264 encode threads (real
callgrind kinds, unpaced) and 300 gcc cc1 threads (real kinds, random offsets):
314 threads, 3,695 epochs (370 ms). Both policies share capacity jointly;
latency-kind threads choose first (V1). HWTD knows the kind this epoch with
99% accuracy (on-the-fly classification; real code measured <0.5 misses per
1,000); the OS acts on the kind it saw at its last 1 ms tick.
Per-epoch time = work / class speed, energy = class power x time (round-4
assumptions in placement_oracle.py), plus migration energy.
"""
import numpy as np
import placement_oracle as po
import predictor_depth as pd
import real_traces as rt

N = 3695


def build(rng):
    pd.N = N
    t = rt.load()
    g = pd.gaming(rng)                       # render, audio, 4 workers
    x = t["ffmpeg_x264_encode"]
    enc = [(np.roll(np.resize(x, N), rng.integers(len(x))), np.full(N, 0.9)) for _ in range(8)]
    cc = [t["gcc_cc1_lvm"], t["gcc_cc1_lparser"], t["gcc_cc1_lcode"]]
    comp = []
    for i in range(300):
        s = cc[i % 3]
        comp.append((np.roll(np.resize(s, N), rng.integers(len(s))), np.full(N, 0.9)))
    return g + enc + comp, len(x), [len(c) for c in cc]


def account(th, paths):
    T, E = [], []
    for (k, u), p in zip(th, paths):
        tt = np.zeros(N); ee = np.zeros(N); prev = -1
        for i in range(N):
            if k[i] < 3:
                _, e, t = po.epoch_cost(p[i], k[i], u[i]); tt[i] = t; ee[i] = e
            if prev >= 0 and p[i] != prev:
                ee[i] += po.E_MIG + (po.E_TILE_WAKE if (prev in po.LP_ISLAND and p[i] not in po.LP_ISLAND) else 0)
            prev = p[i]
        T.append(tt); E.append(ee)
    return T, E


def main():
    rng = np.random.default_rng(41)
    th, lx, lcc = build(rng)
    out = {}
    for mode in ["hwtd", "os"]:
        po.ACC = 0.99
        paths = po.policies(th, mode, np.random.default_rng(5))
        T, E = account(th, paths)
        k0 = th[0][0]
        frames = N // 167
        ft = [T[0][f * 167:(f + 1) * 167].sum() * 1e3 for f in range(frames)]
        miss = [(T[0][f * 167:(f + 1) * 167][k0[f * 167:(f + 1) * 167] == 0] > po.LAT_DEADLINE).any()
                for f in range(frames)]
        fps = [30 * (N / lx) / T[6 + j].sum() for j in range(8)]
        cj = [E[14 + j].sum() * (lcc[j % 3] / N) for j in range(300)]
        cs = [T[14 + j].sum() * (lcc[j % 3] / N) for j in range(300)]
        tot_e = sum(e.sum() for e in E)
        lat = np.concatenate([t[k == 0] for t, (k, _) in zip(T[:6], th[:6])])
        print(f"      game latency phases: p99 {np.percentile(lat, 99)*1e6:.0f} us, over budget {np.mean(lat > po.LAT_DEADLINE)*100:.1f}%")
        out[mode] = dict(ft50=np.median(ft), ft99=np.percentile(ft, 99), miss=np.mean(miss) * 100,
                         fps=np.mean(fps), cj=np.mean(cj), cs=np.mean(cs), e=tot_e)
        o = out[mode]
        print(f"{mode:4s}: game render CPU per frame p50 {o['ft50']:.2f} ms, p99 {o['ft99']:.2f} ms, "
              f"frames with a missed latency phase {o['miss']:.0f}%; encode {o['fps']:.0f} fps/thread; "
              f"compile job {o['cj']*1e3:.1f} mJ, {o['cs']*1e3:.1f} ms CPU; total {o['e']:.2f} J over 370 ms")
    h, o = out["hwtd"], out["os"]
    print(f"HWTD vs OS: frame p99 {o['ft99']/h['ft99']:.2f}x lower, encode {h['fps']/o['fps']:.2f}x fps, "
          f"compile {o['cj']/h['cj']:.2f}x fewer J and {o['cs']/h['cs']:.2f}x faster, total energy {o['e']/h['e']:.2f}x")


if __name__ == "__main__":
    main()


def light():
    """Same accounting on the round-10 real-code mixes (few threads, capacity slack)."""
    global N
    for name, th in rt.workloads().items():
        N = len(th[0][0]); pd.N = N
        r = {}
        for mode in ["hwtd", "os"]:
            po.ACC = 0.99
            T, E = account(th, po.policies(th, mode, np.random.default_rng(5)))
            lat = np.concatenate([t[k == 0] for t, (k, _) in zip(T, th)])
            r[mode] = (sum(e.sum() for e in E), sum(t.sum() for t in T), np.percentile(lat, 99) * 1e6,
                       np.mean(lat > po.LAT_DEADLINE) * 100)
        h, o = r["hwtd"], r["os"]
        print(f"{name}: energy {o[0]/h[0]:.2f}x lower with HWTD ({h[0]*1e3:.0f} vs {o[0]*1e3:.0f} mJ), "
              f"CPU time {o[1]/h[1]:.2f}x shorter; latency-phase p99 {h[2]:.0f} vs {o[2]:.0f} us; "
              f"latency phases over budget {h[3]:.1f}% vs {o[3]:.1f}%")
