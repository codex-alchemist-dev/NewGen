# Round 71: Start-here set on the U9-594H laptop (V1 SKU page: Core Ultra 500, 56 cores / 60 threads, 8 UHP,
# ZAM 512 GB at 4,125 GB/s, L4 "~20 MB SRAM + 4 GB", 70 Wh; Supersaver 0.5 W / Efficiency 2.5 W fanless on battery;
# Balanced 14 W passive, Performance 25 W fan, adapter; Unleashed "Not available", v8 false -> no thermal-gate pad).
wh=70.0
bw=4125e9; print(f"B1 at full ZAM BW: {bw/64/1e9:.0f} G lines/s, {bw/64*0.1e-12*1e3:.1f} mW (only at full traffic)")
q17=512*0.10; print(f"Q17 chipkill: ~{q17:.0f} GB of 512 GB usable lost (or ~11 % more raw bits)")
for gb,label in ((4,"V1 L4 4 GB"),(12,"round 51 V2 IGZO room 12 GB")):
    lo,hi=0.44*gb,4.4*gb
    print(f"IGZO refresh {label}: {lo:.1f}-{hi:.1f} mW at 0.2 s = {lo/2500*100:.2f}-{hi/2500*100:.2f} % of Efficiency 2.5 W, {lo/500*100:.1f}-{hi/500*100:.1f} % of Supersaver if left live")
cores=56; cs=74*cores/372; scans=cs/0.2; e_scan=0.2*3.0   # (A) 3 W per core under IFS stress
print(f"MF1: {cs:.1f} core-s/day, {scans:.0f} scans, ~{scans*e_scan/3600:.4f} Wh/day = {scans*e_scan/3600/wh*100:.3f} % of pack if run on battery")
print("TH2: no Unleashed, no V8 -> no thermal-gate dock pad; the dock ramp gate (r61/65-67) does not apply. In-chassis TIM/VC monitoring still applies (fanless).")
print("DBG1: off unless armed -> 0 W; Kache ring 64 MB when armed = 1.6 % of 4 GB L4")
print("A3: agents sleep with tiles -> ~0.05 mW in standby = 0.01 % of Supersaver 0.5 W")
