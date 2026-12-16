# Round 88: temperature-compensated IGZO refresh (reuses round 86 refresh+scrub logic)
# Median retention at 25 C (imec RT data: >100 s at 14 nm, >1,000 s headline; G) scaled by Arrhenius (A: Ea 0.4-0.7 eV;
# 0.55 eV ~ halving every ~12 C near 60-90 C). sigma 0.5 decades (A). 12 GB, TEC-QED, 100 FIT target (round 63).
import math
from math import comb, erfc, log10, sqrt
k=8.617e-5
def med_at(m25,Ea,T): return m25*math.exp(Ea/k*(1/(T+273.15)-1/298.15))
def p_fail(t, med, s): return 0.5*erfc(-((log10(t)-log10(med))/s)/sqrt(2))
def tail(n,p,kk):
    if p>=1: return 1.0
    if p<1e-3: return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(kk,kk+7))
    return max(0.0,1-sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(kk)))
GB=12; lines=GB*2**30//64; bits=lines*576; target=1e-7; N=559
def ok(q,S): return tail(N,q,4)*lines/S*3600 < target
E_in=0.049; E_x=0.15; s=0.5
grid=[10**(-5+i*0.02) for i in range(0,400)]
def optimum(med):
    best=None
    for tr in grid:
        p=p_fail(tr,med,s)
        if not ok(p,tr): break
        Smax=None
        for S in grid:
            if S<tr: continue
            if ok(min(1,(S/tr)*p),S): Smax=S
            else: break
        if Smax is None: continue
        pc=(bits/tr*E_in + bits/Smax*(E_in+E_x))*1e-9
        if best is None or pc<best[0]: best=(pc,tr,Smax)
    return best
print("T(C) case             m25   Ea   median(s)  refresh  scrub   12 GB mW")
for T,case in ((40,"Supersaver"),(60,"light load"),(85,"176 W (B6c ~84-90)"),(95,"2 kW VC-fin (~95)")):
    for m25 in (100,1000):
        for Ea in (0.4,0.55,0.7):
            m=med_at(m25,Ea,T); b=optimum(m)
            print(f"{T:4d} {case:18s} {m25:5d} {Ea:4.2f} {m:9.2f}  {b[1]:7.3g} {b[2]:7.3g} {b[0]:9.1f}")
