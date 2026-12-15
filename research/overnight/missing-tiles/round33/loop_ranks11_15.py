"""Round 33 numbers (A = assumption)."""
L=["# Round 33 numbers\n"]
# TH4 on the canon VC-fin dock: T_v = 25 + P/160 (air side 1/160 K/W). +45 % heat removal at the same noise -> air-side R / 1.45
for P in (1100,2000):
    rise=P/160; new=rise/1.45
    L.append(f"TH4 dock at {P} W: air-side rise {rise:.1f} K -> {new:.1f} K with masked fans (+45 % heat removal, r12 A) = {rise-new:.1f} K lower at the die.")
# P1 vs B1: ECC-class spare bits per 64 B line
spare=64  # DDR5-like 12.5 % (A)
for ecc,name in ((11,'SEC-DED'),(32,'chipkill-class')):
    need=ecc+16+28
    L.append(f"ECC budget per 64 B line ({spare} spare bits, A): {name} {ecc} + B1 tags 16 + P1 MAC 28 (A) = {need} -> {'fits' if need<=spare else 'does NOT fit'}")
# P1 as a separate table for PSM spill regions only
for mb in (16,256):
    lines=mb*2**20/64; tbl=lines*(28+56)/8/2**20
    L.append(f"P1 separate MAC+counter table for {mb} MB of PSM-protected memory: {tbl:.1f} MB (28-bit MAC + 56-bit counter per line, A), no ECC bits used.")
open('loop_ranks11_15.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
