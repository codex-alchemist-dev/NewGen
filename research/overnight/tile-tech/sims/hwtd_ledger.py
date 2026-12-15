# Round 6 T2-bold: Dispatch Ledger absorbs routine wakeups (A: 90%) in ~10 ns; directors see the rest. 372 cores, 8 directors x 60 ns.
import numpy as np, heapq, importlib.util, sys
spec=importlib.util.spec_from_file_location("hq","/mnt/project-files/research-overnight/tile-tech/sims/hwtd_queue.py")
src=open(spec.origin).read().split("cores=372")[0]; exec(src)
for per_core in (3e5,1e6):
    for absorb in (0.0,0.9,0.97):
        rate=372*per_core*(1-absorb); util=rate*60e-9/8
        if util>=0.98: print(f"{per_core:8.0f}/s/core absorb {absorb:.2f}: director util {util:.2f} unstable"); continue
        p=sim(rate,8,60e-9,n=300000)
        print(f"{per_core:8.0f}/s/core absorb {absorb:.2f}: director util {util:.2f} p99 {p[1]:.0f} ns p99.9 {p[2]:.0f} ns (ledger hits ~10 ns)")
