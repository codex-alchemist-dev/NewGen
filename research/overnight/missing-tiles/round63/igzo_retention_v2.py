# Round 63 rev (coordinator check): 12 GB IGZO (round 51: C1's 0.84 GB = 7 % of IGZO room), energy swept,
# tREF sized from the tail (max tREF meeting the target), not DRAM habit.
import math
from math import comb, erfc, log10, sqrt
def p_fail(t, med=100.0, s=0.5):
    return 0.5*erfc(-((log10(t)-log10(med))/s)/sqrt(2))
def tail(n,p,k): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,k+7))
def sec(p): w=tail(72,p,2); return -math.expm1(8*math.log1p(-w)) if w>1e-12 else 8*w
GB=12; lines=GB*2**30//64; bits_phys=lines*(512+64)    # data+check bits read and restored
target=1e-7
print(f"IGZO capacity {GB} GB = {lines/1e6:.0f} M lines; refresh moves {bits_phys/8/1e9:.1f} GB per pass incl. ECC")
for med in (100.0,1000.0):
  for s in (0.3,0.5,0.7):
    row=[]
    for name,f in (("TEC-QED",lambda p:tail(559,p,4)),("SECDED",sec)):
        best=None
        for i in range(0,500):
            t=10**(-4+i*0.01)
            if f(p_fail(t,med,s))*lines/t*3600 < target: best=t
            else: break
        row.append((name,best))
    t=row[0][1]
    pw=" / ".join(f"{bits_phys/t*e*1e-12*1e3:.1f}" for e in (0.01,0.05,0.1))
    print(f"median {med:5.0f} s, sigma {s}: max tREF TEC-QED {row[0][1]:.3g} s, SECDED {row[1][1] if row[1][1] is None else round(row[1][1],4)} s; refresh at TEC tREF (0.01/0.05/0.1 pJ/bit) = {pw} mW")
for e in (0.01,0.05,0.1):
    print(f"at 64 ms: {bits_phys/0.064*e*1e-12*1e3:.0f} mW at {e} pJ/bit ({bits_phys/0.064/8/1e9:.0f} GB/s)")
