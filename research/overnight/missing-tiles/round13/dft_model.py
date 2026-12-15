"""Round 13 test/debug/manufacturing. A = assumption, G = V1/public. Proposed only."""
print("== Compound package yield vs known-good-die (KGD) test ==")
y=0.98   # V1 hub: '>98% Tile yield rate' (14A-E); used for every tile here (A; 04A tiles likely lower)
for name,n in (("Atom A3 (13 tiles, V1)",13),("Core Ultra HX (18, V1)",18),("X9-599HKX (24, V1)",24)):
    raw=y**n
    for cov in (0.95,0.99,0.999):
        esc=(1-y)*(1-cov)
        print(f"{name}: no KGD {raw*100:.1f} %; KGD coverage {cov*100:.1f} % -> {(1-esc)**n*100:.2f} % good packages")
print("Bond yield (A): 99.9 %/hybrid-bond interface, X9 ~30 interfaces -> "+f"{0.999**30*100:.1f} %")
print()
print("== In-field scan budget (Intel IFS SAF: core offline up to 200 ms, G kernel doc) ==")
for name,cores in (("Atom (3 UHE + 16 LPE, A)",19),("X9 (372 cores, V1 TD page)",372)):
    t=cores*0.2
    print(f"{name}: whole-chip scan sweep {t:.0f} s of core-time per day = {t/86400*100:.3f} % of one core-day")
print()
print("== FOveros lane margin test ==")
lanes=448e12/112e9   # V1 448 Tbps; A: 112 Gbps/lane
print(f"448 Tbps / 112 Gbps per lane ~ {lanes:.0f} lanes (A) -> eye-margin sweep at 1 ms/lane = {lanes*1e-3:.0f} s serial, ~{lanes*1e-3/64*1e3:.0f} ms with 64 parallel monitors")
print()
print("== Trace hub ==")
print("Cross-tile trace at 8 GB/s (A) = 0.00014 of FOveros 448 Tbps -> fits in-band; 64 MB ring in Kache = 8 ms window")
