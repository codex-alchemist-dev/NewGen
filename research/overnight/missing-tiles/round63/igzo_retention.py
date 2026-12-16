# Round 63: retention-error model for Kache's IGZO 2T0C gain-cell tiers.
# Published anchors: imec IEDM 2021 >1e3 s retention, >100 s at 14 nm gate length, >1e11 endurance.
# No published data on spatial clustering (arXiv 2610.16255: "not identifiable").
# (A) lognormal retention, median 100 s at hot Tj (the conservative 14 nm figure), sigma in decades swept.
# (A) Kache IGZO capacity 2 GB on X9, refresh energy 10 fJ/bit (read + write-back).
import math
from math import comb, erfc, log10, sqrt
def p_fail(t, med=100.0, sig_dec=0.5):
    z=(log10(t)-log10(med))/sig_dec; return 0.5*erfc(-z/sqrt(2))
def tail(n,p,k):   # P(>=k errors in n bits)
    s=0.0
    for i in range(k, min(n,k+6)+1): s+=comb(n,i)*p**i*(1-p)**(n-i)
    return s
lines=2*2**30//64; bits=lines*512
print(f"Kache IGZO (A): {lines/1e6:.1f} M lines")
print("target (A): < 1e-7 uncorrectable lines/h per device (~100 FIT)")
print("crossover: TEC-QED beats per-word SECDED for independent errors when p < ~2e-3")
for sig in (0.3,0.5,0.7):
  for tref in (0.064,0.25,1.0,4.0):
    p=p_fail(tref,sig_dec=sig)
    w=tail(72,p,2); sec=-math.expm1(8*math.log1p(-w)) if w>1e-12 else 8*w; tec=tail(559,p,4)
    ev=lines/tref
    print(f"sig {sig} dec, tREF {tref:5.3f}s: p={p:.1e}  uncorrectable lines/h  SECDED {sec*ev*3600:.1e}  TEC-QED {tec*ev*3600:.1e}  refresh {bits/tref*10e-15*1e3:.2f} mW, slots {lines/tref/1e6:.0f} M line-ops/s")
print("clustering: with 8-way column interleave (standard SRAM SER practice), a k<=8-cell physical cluster gives 1 bit per line -> both codes survive;")
print("  without interleave a 4-cell cluster kills TEC-QED, 2 cells kill per-word SECDED; whole-row faults kill both -> row sparing at test + scrub")
