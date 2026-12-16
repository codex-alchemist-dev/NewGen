# Round 86 part 2: does tail-sized tREF (round 63) need correction on every refresh?
# Round 63's criterion counts failures within ONE tREF window, which assumes each refresh
# writes back CORRECTED data. A plain in-array 2T0C refresh rewrites what it reads, so a
# decayed bit stays flipped and flips accumulate until a correcting scrub.
# Compare: (a) correct on every refresh (global path through the line ECC engine),
#          (c) cheap in-array refresh every t_r + correcting scrub every S.
import math
from math import comb, erfc, log10, sqrt
def p_fail(t, med, s): return 0.5*erfc(-((log10(t)-log10(med))/s)/sqrt(2))
def tail(n,p,k):
    if p>=1: return 1.0
    if p<1e-3: return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,k+7))
    return max(0.0,1-sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k)))
GB=12; lines=GB*2**30//64; bits=lines*(512+64); target=1e-7; N=559
def ok(q,S): return tail(N,q,4)*lines/S*3600 < target
E_in = {"low":0.018,"central":0.049,"high":0.197}      # pJ/bit, in-array (refresh_energy.py)
E_glob_extra = 0.15                                     # S: global path + decoder, mid of 0.1-0.2
grid=[10**(-3+i*0.02) for i in range(0,250)]
for med,s in ((100,0.5),(1000,0.5),(100,0.3),(1000,0.7)):
    # (a) correct every refresh, at round 63's TEC tREF
    tT=None
    for t in grid:
        if ok(p_fail(t,med,s),t): tT=t
        else: break
    print(f"median {med} s, sigma {s}: TEC tREF {tT:.3g} s")
    for k,e in E_in.items():
        pa=bits/tT*(e+E_glob_extra)*1e-9
        best=None
        for tr in grid:
            if tr>tT: break
            p=p_fail(tr,med,s)
            # largest S (multiple of tr) meeting target with accumulated flips q=(S/tr)*p
            Smax=None
            for S in grid:
                if S<tr: continue
                if ok(min(1,(S/tr)*p),S): Smax=S
                else: break
            if Smax is None: continue
            pc=(bits/tr*e + bits/Smax*(e+E_glob_extra))*1e-9
            if best is None or pc<best[0]: best=(pc,tr,Smax)
        print(f"  E_in {k:7s}: (a) correct-every-refresh {pa:7.1f} mW | (c) in-array every {best[1]:.3g} s + scrub every {best[2]:.3g} s = {best[0]:7.1f} mW")
