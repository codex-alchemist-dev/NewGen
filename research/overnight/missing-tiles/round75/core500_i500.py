# Round 75: Start-here set on Core 500 (C9-594H) and Core i500 (I9-594HX), V1 SKU pages.
# C9-594H: Core 500, 9 cores, ZAM 72 GB, L4 "~8 MB SRAM + 3 GB", fanless, Supersaver 0.5 / Efficiency 1.7 / Balanced 9 / Performance 15 W, Unleashed not available.
# I9-594HX: Core i500, 16 cores, DDR6 256 GB, no ZAM, L4 "~12 MB SRAM + 4 GB", Supersaver 0.5 / Efficiency 1.8 / Balanced 64 / Performance 115 W, Unleashed not available.
# DDR6 (Wevolver JEDEC preview, Nov 18 2026): 96 DQ, "DDR6 ECC lines are not public", status "in development".
skus=[("C9-594H",9,1.7,[3]),("I9-594HX",16,1.8,[4,12])]
for name,cores,eff,gbs in skus:
    for gb in gbs:
        lo,hi=0.44*gb,4.4*gb
        print(f"{name}: IGZO {gb} GB at 0.2 s = {lo:.1f}-{hi:.1f} mW = {lo/eff/10:.2f}-{hi/eff/10:.2f} % of Efficiency {eff} W")
    cs=74*cores/372
    print(f"{name}: MF1 {cs:.1f} core-s/day, {cs/0.2:.0f} scans; TH2 pad: none (no Unleashed, no V8)")
print(f"C9-594H Q17 chipkill: ~{72*0.10:.1f} GB of 72 GB ZAM; B1 rides ZAM ECC")
print(f"I9-594HX B1 on DDR6: ECC layout not public -> non-ECC DDR6 needs carve-out {256*16/512:.0f} GB of 256 GB (3.1 %) + 16 KB tag cache (round 73);")
print("  ECC DDR6 (if DDR5-like 8 check bits per 32 data) -> tags fit only by repacking SEC-DED into a wider code, as in round 62")
