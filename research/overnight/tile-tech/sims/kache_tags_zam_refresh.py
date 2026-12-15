"""First-principles numbers for Kache Kore tags and ZAM refresh overhead."""
GB=2**30
cap=4*GB
print("== Kache Kore 4 GB tag storage ==")
for name,line,sector,tagbits in [("64B lines, per-line tags",64,64,30),("2KB pages, 64B sectors (Footprint-style)",2048,64,24),("4KB pages, 64B sectors",4096,64,23)]:
    n=cap//line; per=tagbits+ (line//sector)*2  # valid+dirty per sector
    tot=n*per/8
    print(f"{name:45s} entries {n/1e6:8.2f} M  tag+state {tot/2**20:8.1f} MB  ({tot/cap*100:.2f}% of data)")
print("\n== DRAM refresh overhead vs temperature (DDR5-class 32 Gb die, tRFC~410 ns) ==")
tRFC=410e-9
for T,tREFI in [("<=85C",3.9e-6),("85-95C",1.95e-6),("95-105C (2x again)",0.975e-6),("105-115C (extrapolated)",0.49e-6)]:
    print(f"{T:26s} tREFI {tREFI*1e6:5.2f} us  bank-busy fraction {tRFC/tREFI*100:5.1f}%")
print("(per-bank / same-bank refresh hides part of this; all-bank figure is the upper bound)")
print("\n== ZAM per-module check vs real HB3DM (Saimemory/Intel, VLSI 2026) ==")
real_bw=5.3; real_cap=10
print(f"real: {real_cap} GB, {real_bw} TB/s per 9-layer module (171 mm2)")
print(f"floorplan decision: 8 modules x 128 GB, ~42 TB/s -> {42/8:.2f} TB/s/module (matches real), capacity x{128/real_cap:.1f} real")
