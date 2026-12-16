# PW5/PH5 audit: terminal power limit P = Vmin*(Vocv-Vmin)/R, with a pack protection current cap.
# Anchors: Battery University phone pack "ca. 130 mOhm" (older cell, 50 mOhm cell); batterydesign: non-cell parts add "10mOhm to 30mOhm".
# Cold/low-SoC multipliers are A.
def p(voc,vmin,R,icap=None):
    I=(voc-vmin)/R
    if icap: I=min(I,icap)
    return I, I*vmin
print("Phone 1S, 10 % SoC, 0 C (Vocv 3.50, Vmin 3.00)")
for lab,R in (("r11 base 0.080",0.080),("modern low-R pack 25C 0.05 x1.6 cold",0.08),("BU pack 0.13 x1.0",0.13),("BU pack 0.13 x1.6 cold",0.208)):
    I,P=p(3.5,3.0,R); print(f"  {lab:<38} R={R:.3f}  I={I:4.1f} A  P={P:5.1f} W")
print("Laptop 4S 70 Wh, 10 % SoC, 0 C (Vocv 14.0, Vmin 12.0)")
for lab,rc in (("r11 base (15 mOhm/cell incl. parts)",None),("cells 25 mOhm x1.6 + 20 mOhm parts",0.025),("cells 40 mOhm x1.6 + 20 mOhm parts",0.040),("cells 40 mOhm x2.5 + 30 mOhm parts",0.040)):
    if rc is None: R=0.060
    else:
        m=2.5 if "x2.5" in lab else 1.6; parts=0.030 if "30 mOhm" in lab else 0.020; R=4*rc*m+parts
    I,P=p(14.0,12.0,R); Ic,Pc=p(14.0,12.0,R,icap=10.0)
    print(f"  {lab:<38} R={R:.3f}  I={I:4.1f} A  P={P:5.0f} W   with 10 A pack cap (A): {Pc:4.0f} W")
print("V1 X9 on battery: Supersaver 0.5 W, Efficiency 5.7 W only (Balanced 55 W / Performance 176 W = ADAPTER; V8 off on battery).")
