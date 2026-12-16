# Round 82: refresh energy basis reconciliation (missing-tiles r63 vs tile-tech R18-3)
GB = 2**30*8
def mw(gb, pj, hz): return gb*GB*pj*1e-12*hz*1e3
print("Capacity  basis(pJ/bit)  tREF  -> mW")
for name, gb in [("X9/U9 V2 room 12 GB",12),("U9/i500 V1 L4 4 GB",4),("C9 L4 3 GB",3),("IPU 1 GB",1),("R18-3 64 MB",64/1024),("R18-3 256 MB",0.25)]:
    for pj in (0.01,0.1,0.3):
        for t in (0.2,1.0):
            print(f"{name:22s} {pj:5.2f} {t:4.1f}s {mw(gb,pj,1/t):9.3f}")
print()
for sku, budget_w in [("U9-594H Efficiency",2.5),("I9-594HX Efficiency",1.8),("C9-594H Efficiency",1.7),("Supersaver",0.5)]:
    for gb in (1,3,4,12):
        lo, hi = mw(gb,0.01,5), mw(gb,0.3,5)
        print(f"{sku:20s} {gb:2d} GB @0.2s: {lo:6.1f}-{hi:6.1f} mW = {lo/budget_w/10:5.2f}-{hi/budget_w/10:5.2f} %")
print()
for pj in (5.0,5.2,6.0): print(f"Atom tag-cache day cost at {pj} pJ/bit: {0.8*pj/5:.2f} %")
