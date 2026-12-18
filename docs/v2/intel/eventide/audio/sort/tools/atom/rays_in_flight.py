"""SoRT V2 rev 3.2 (d): lane utilisation with k rays in flight (Monte Carlo, one lane).
Each node/leaf visit takes t = 3.85 ns (0.26 G visits/s). A visit misses S5 with probability p and its ray then waits
L ns (LPDDR6X loaded latency; 'tail' draws L from a shifted exponential with the same mean, so 1 in 20 waits > 3x mean).
Bursts: after a miss, the same ray's next visit misses again with probability q (zone refills arrive as runs).
Utilisation = busy time / elapsed time. Usage: python3 rays_in_flight.py"""
import random, heapq
def sim(k,p,L,q=0.0,tail=False,n=400000,seed=1):
    rnd=random.Random(seed); t=3.85; now=0.0; busy=0.0
    ready=[(0.0,i) for i in range(k)]; heapq.heapify(ready); last=[False]*k
    for _ in range(n):
        rt,i=heapq.heappop(ready); now=max(now,rt); now+=t; busy+=t
        miss = rnd.random() < (q if last[i] else p) if q else rnd.random()<p
        last[i]=miss
        w = (L*0.4 + rnd.expovariate(1/(L*0.6))) if (miss and tail) else (L if miss else 0)
        heapq.heappush(ready,(now+w,i))
    return busy/now
print("p = share of visits that miss S5 (0.59% = worst 1x scene, 1.12% = urban 3x)")
print(f"{'p':>6s} {'L ns':>5s} {'burst q':>7s} {'tail':>5s} | {'k=1':>6s} {'k=2':>6s} {'k=4':>6s}")
for p in (0.0059,0.0112):
    for L in (50,100,200):
        for q,tail in ((0,False),(0.3,True)):
            u=[sim(k,p,L,q,tail) for k in (1,2,4)]
            print(f"{p*100:5.2f}% {L:5d} {q:7.1f} {str(tail):>5s} | "+' '.join(f"{x:6.3f}" for x in u))
