# Round 70: "Start here" set on docked X7-579HKX (1,100 W Unleashed, V1 SKU page).
# V1 SKU page: 204 physical cores / 216 threads, 16 UHP (Solar Eclipse), V8 on 8 UHP (8-40 ms), ZAM 1 TB at 5,500 GB/s,
#   L4 "~32 MB SRAM + 3 GB". Round 22: X7 docked peak ~80-87 C (budget arithmetic, not HotSpot). Kept V2 ladder: ~15.9 TB/s sustained.
P=1100.0; Tj=87.0; Tmax=105.0
eff=0.946; loss=P/eff-P; k=0.034   # (A) X9-derived K per W of regulator loss; X7 not floorplanned
TjA4=Tj+loss*k
print(f"A4+R4-5 at 1,100 W: loss {loss:.0f} W, {P/eff/48:.1f} A at 48 V, Tj ~{TjA4:.1f} C (X9: 114 W, 44 A, 98.6 C)")
for name,bw in (("V1 5.5 TB/s",5.5e12),("kept-V2 15.9 TB/s",15.9e12)):
    print(f"B1 at {name}: {bw/64/1e9:.0f} G lines/s, compares {bw/64*0.1e-12*1e3:.1f} mW, 0 extra ZAM traffic; DBG1 8 GB/s spill = {8e9/bw*100:.3f} % of ZAM BW")
print("IGZO refresh scales per GB: ~0.44-4.4 mW per GB at 0.2 s (round 63); X7's V2 IGZO room is not set (V1 L4 = 3 GB)")
cores=204; core_s=74*cores/372
print(f"MF1: {core_s:.0f} core-s/day, {core_s/0.2:.0f} scans/day, UHP 16 of {cores} -> {core_s/0.2*16/cores:.0f} UHP scans/day; V8 rule unchanged")
R=0.0023
for name,t in (("no A4",Tj),("with A4",TjA4)):
    print(f"TH2 abort line at 1,100 W ({name}): R > {R+(Tmax-t)/P:.4f} K/W = {(R+(Tmax-t)/P)/R:.1f}x nominal (X9: 3.2x / 2.4x)")
print(f"TH2 nominal dT at 1,100 W: {P*R:.2f} K; round-66 50 % gap rise scales to {14.21*P/2000:.1f} K -> {Tj+14.21*P/2000:.1f} C ({TjA4+14.21*P/2000:.1f} with A4)")
