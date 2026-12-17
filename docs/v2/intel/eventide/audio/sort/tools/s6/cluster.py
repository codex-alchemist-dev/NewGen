"""S6 source clustering: how many clusters (voices) do N sources need at a given angle and distance tolerance?
Greedy leader clustering, nearest source first (loudest under 1/r). A source joins a cluster if its direction from the
listener is within THETA of the cluster leader and its distance is within a ratio R (R=1.26 -> 2 dB of 1/r level).
Deterministic: same input order and thresholds give the same clusters on every tier (V1's same-behaviour rule)."""
import numpy as np, sys
rng = np.random.default_rng(1)
def scene(name, n):
    if name == 'urban':   # street crowd, traffic, rain hits: uniform over a 200 m radius disk, 0.3-3 m up (some facades to 20 m)
        r = 200*np.sqrt(rng.random(n)); a = rng.random(n)*2*np.pi; y = np.where(rng.random(n) < .8, .3+2.7*rng.random(n), 20*rng.random(n))
        p = np.c_[r*np.cos(a), y-1.6, r*np.sin(a)]
    else:                 # museum: 120 x 56 m of vaulted halls, listener in the middle
        p = np.c_[rng.random(n)*120-60, .3+2.4*rng.random(n)-1.6, rng.random(n)*56-28]
    d = np.linalg.norm(p, axis=1); keep = d > .5; return p[keep], d[keep]
def cluster(p, d, theta_deg, ratio):
    u = p/d[:, None]; order = np.argsort(d); ct = np.cos(np.radians(theta_deg)); leaders = []
    for i in order:
        for (j, uj, dj) in leaders:
            if u[i] @ uj >= ct and max(d[i], dj)/min(d[i], dj) <= ratio: break
        else: leaders.append((i, u[i], d[i]))
    return len(leaders)
print(f"{'scene':7s} {'sources':>7s} {'theta':>6s} {'ratio':>6s} {'clusters':>8s} {'merge x':>7s}")
for name in ('museum', 'urban'):
    for n in (256, 1024, 4096):
        p, d = scene(name, n)
        for th, R in ((2, 1.12), (5, 1.26), (10, 1.41)):
            k = cluster(p, d, th, R); print(f"{name:7s} {len(d):7d} {th:5d}d {R:6.2f} {k:8d} {len(d)/k:6.1f}x")
