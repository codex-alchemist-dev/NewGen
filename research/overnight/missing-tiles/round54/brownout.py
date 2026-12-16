"""Round 54: PW5+PH5 headroom vs the loads that exist on battery under V1, and ownership vs tile-tech items.
V1: 599HF on battery = Supersaver 0.05 W / Efficiency 0.3 W; Balanced 6 W and Performance 10 W are charger-only.
V1: V8 HyperBOOST 'requires external PSU + cooler, auto-disabled the instant the system goes on battery' (SKU/X9-599HKX).
Round 11 base: phone 1S at 10 % / 0 C -> I_max 6.2 A (19 W); R implied ~0.08 ohm. Ageing and cold multipliers are (A)."""
Vocv,Vmin=3.5,3.0   # 10 % SoC (A, as r11)
R0=(Vocv-Vmin)/6.2
L=["# Round 54 numbers\n","| Battery state | R (ohm) | I_max (A) | P_max at terminal (W) |","|---|---|---|---|"]
cases={"new, 10 %, 0 C (r11)":1.0,"aged 80 % SoH, 10 %, 0 C (A: R x1.6)":1.6,"aged, 10 %, -20 C (A: R x3.5)":3.5}
pm={}
for k,m in cases.items():
    R=R0*m; I=(Vocv-Vmin)/R; P=I*Vmin; pm[k]=P
    L.append(f"| {k} | {R:.3f} | {I:.1f} | {P:.1f} |")
loads={"V1 Efficiency 0.3 W + 5G uplink peak 4 W (A) + flash 3 W (A)":7.3,
       "If question 14 adds a 5 W on-battery gaming profile: 5 + 4 + 3":12.0}
L.append("")
for ln,w in loads.items():
    s="; ".join(f"{k.split(',')[0] if False else k}: {'OK' if pm[k]>=w else 'BROWNOUT'} ({pm[k]:.1f} vs {w} W)" for k in cases)
    L.append(f"{ln} ({w} W): {s}")
out="\n".join(L); open('round54/brownout.out','w').write(out+"\n"); print(out)
