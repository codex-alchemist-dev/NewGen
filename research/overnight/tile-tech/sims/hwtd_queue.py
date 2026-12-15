#!/usr/bin/env python3
"""HWTD decision latency under load: V1 says <100 ns decisions for 372 CPU cores; decided V2 = ~8 director cores on X9.
Discrete-event M/D/c: Poisson scheduling events, fixed service S per decision, c director cores, FIFO. Reports p50/p99/p99.9 total latency.
Event rates: per-core 10k/s typical (wakeups, migrations, DVFS asks), 100k/s storm (A)."""
import numpy as np, heapq
def sim(rate, c, S, n=400000, seed=1):
    rng=np.random.default_rng(seed); t=np.cumsum(rng.exponential(1/rate,n))
    free=[0.0]*c; heapq.heapify(free); lat=np.empty(n)
    for i,a in enumerate(t):
        f=heapq.heappop(free); st=max(a,f); done=st+S; heapq.heappush(free,done); lat[i]=done-a
    return np.percentile(lat,[50,99,99.9])*1e9
cores=372
for per_core in (1e4,1e5,3e5):
    for c,S in ((1,60e-9),(8,60e-9),(8,90e-9)):
        rate=cores*per_core; util=rate*S/c
        if util>=0.98: print(f"{per_core:8.0f}/s/core  c={c} S={S*1e9:.0f} ns: util {util:.2f} -> unstable"); continue
        p=sim(rate,c,S)
        print(f"{per_core:8.0f}/s/core  c={c} S={S*1e9:.0f} ns: util {util:5.2f}  p50 {p[0]:6.1f}  p99 {p[1]:6.1f}  p99.9 {p[2]:6.1f} ns")
