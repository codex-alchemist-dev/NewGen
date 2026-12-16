"""Round 11 power delivery / battery / charging. A = my assumption, G = public/V1. Proposed only."""
print("== X9 laptop on one USB-C EPR input (240 W max, G: USB PD 3.1+) ==")
pkg=176; vr=0.90; plat=25; epr=240   # V1 Performance 176 W; A: VR eff, platform rest
sys=pkg/vr+plat; head=epr-sys
print(f"Performance: package {pkg} W -> system ~{sys:.0f} W; EPR headroom for charging {head:.0f} W")
wh=70   # V1 SKU/X9-599HKX "70 Wh representative pack" (r46 fix; was 99)
print(f"{wh} Wh pack at {head:.0f} W: ~{wh/head:.1f} h (CC-equivalent) -> charging effectively pauses under Performance")
print(f"2x EPR inputs (480 W): {480-sys:.0f} W free -> 1C ({wh} W) charge alongside full Performance")
print()
print("== Phone: charge + compute share one skin budget ==")
skin=5.0   # round 7 PH3: ~5 W sustainable at 45 C skin (A-derived)
for pchg in (30,55,80):
    cp=pchg*(1-0.975)  # A: charge-pump loss 97.5 %
    i=pchg/7.7; batt=i*i*0.025   # A: 2S pack 7.7 V, 25 mOhm
    loss=cp+batt
    print(f"{pchg} W charge: heat in phone ~{loss:.1f} W -> SoC can keep {max(0,skin-loss):.1f} W of the ~{skin} W skin budget")
print("V1 Performance on charger is 10 W (Atom Ultra) -> needs PW3 charge-aware arbitration")
print()
print("== Fuel gauge -> PH5 brownout limit ==")
for name,voc,vmin,r in (("phone 1S, 10% SoC, 0 C",3.50,3.00,0.080),("phone 1S, 50% SoC, 25 C",3.80,3.00,0.030),("laptop 4S, 10% SoC, 0 C",14.0,12.0,0.060)):
    imax=(voc-vmin)/r; p=imax*vmin
    print(f"{name}: Imax {imax:.1f} A -> {p:.0f} W at the terminal (A: R from impedance tracking)")
print()
print("== GaN power stage (Intel DrGaN, IEDM 2023, G) ==")
for p in (176,2000):
    si=p/0.88; gan=p/0.92  # A: 48V->Vcore Si two-stage 88 % vs GaN 92 %
    print(f"{p} W load: Si {si-p:.0f} W loss vs GaN {gan-p:.0f} W loss -> saves {si-gan:.0f} W")
print("2 kW at 48 V into the dock contacts: 41.7 A (A4: ~84 balls in-package)")
