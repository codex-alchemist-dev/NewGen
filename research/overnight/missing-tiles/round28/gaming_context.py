"""Round 28: phone gaming energy CONTEXT for brief question 14 (Atom Ultra 9 599HF). No Druid design proposals
(Druid V2 is Francis's own topic). V1 numbers + energy arithmetic only. (G)=V1/public, (A)=assumption.
V1: 599HF D390 'Min 0.3W standby, max ~3W active'; Druid page 'Min active 3W (single EU)', 'Max active 22W (D390, full load)',
per-shader EU gating, 32-step clock ladder; Balanced 6 W / Performance 10 W are charger-only; battery profiles 0.05 / 0.3 W.
XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 run on HNPU + Xe5 (V1); Atom Ultra has no HNPU and no Elementalist.
Round 19 heavy day: 1.5 h gaming at SoC 5.0 + display 1.5 + Wi-Fi 0.3 + streaming 0.11 W.
"""
BATT=18.5
HEAVY_ALL=24.07        # round 27: heavy day with every proposal on
G_H=1.5; SOC=5.0; OTHER=1.5+0.3+0.11
gaming_wh=G_H*(SOC+OTHER); rest=HEAVY_ALL-gaming_wh
need=HEAVY_ALL-BATT
L=["# Round 28 gaming context\n",
f"Heavy day with all proposals: {HEAVY_ALL:.1f} Wh vs {BATT} Wh pack -> over by {need:.1f} Wh. Gaming is {gaming_wh:.1f} Wh of it ({G_H} h x {SOC+OTHER:.2f} W).",
f"(1) Gaming SoC watts that would fit 1.5 h: {SOC-need/G_H:.2f} W (vs {SOC} W assumed; -{need/G_H/SOC*100:.0f}%).",
f"(2) Gaming time that fits at {SOC} W SoC: {(BATT-rest)/(SOC+OTHER)*60:.0f} min.",
f"(3) Gaming time that fits at V1's ~3 W D390 cap + ~1 W rest-of-SoC (A): {(BATT-rest)/(4.0+OTHER)*60:.0f} min.\n",
"## Generic lever arithmetic (illustrative multipliers, A; not Druid proposals)",
"| Levers applied | Druid W | NPU W | Rest of SoC W | SoC total | Fits 1.5 h? | Minutes that fit |","|---|---|---|---|---|---|---|"]
DRUID=3.0; RESTW=2.0
cases=[("V1-ish baseline (Druid at ~3 W cap)",1,0,1),
("Frame cap 90 -> 60 fps (V1 VRR + TD DVFS pre-scale exist)",0.67,0,0.85),
("Render at ~0.5x pixels + temporal upscale (upscaler home on Atom: unstated in V1)",0.6,0.2,0.95),
("Both of the above",0.4,0.2,0.8),
("Both + 2x frame generation (render 30, show 60)",0.22,0.35,0.7)]
for n,dm,npu,rm in cases:
    s=DRUID*dm+npu+RESTW*rm; fits=rest+G_H*(s+OTHER)<=BATT
    L.append(f"| {n} | {DRUID*dm:.2f} | {npu:.2f} | {RESTW*rm:.2f} | {s:.2f} | {'yes' if fits else 'no'} | {(BATT-rest)/(s+OTHER)*60:.0f} |")
L.append(f"\nDisplay alone is {1.5*G_H:.2f} Wh of the gaming block; Wi-Fi + streaming {0.41*G_H:.2f} Wh.")
open('gaming_context.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
