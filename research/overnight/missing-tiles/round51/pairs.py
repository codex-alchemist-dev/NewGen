"""Round 51: my items with their tile-tech pairs. Inputs: r18 c1_rerun.out (C1 full keeps 0.84 GB KV in Kache, IGZO room 12 GB on
Core i500/Ultra/X9, 9 GB Core 500 top, 1.5 GB Core 500 low); tile-tech C58 (K2 quota steps 3-6 %), C15 (K6 ~1.5x hot, ~2.8x cold),
C60 (E3: 20/40 % slack -> -36/-64 % GPU dynamic energy, upper bound); r24 D1 panel savings. (A) = assumption."""
L=["# Round 51 numbers\n","## C1 + K2 Kache Lanes + K6 compressed residency"]
kv=0.84
for fam,room in (("Core 500 low",1.5),("Core 500 top",9.0),("Core i500/Ultra/X9",12.0)):
    share=kv/room*100
    L.append(f"{fam}: C1 KV {kv} GB = {share:.0f} % of IGZO room -> K2 quota {int(-(-share//4.5))} step(s) of ~4.5 % (C58 steps 3-6 %)")
for comp in (1.0,1.1):
    L.append(f"K6 on FP4 KV at {comp}x (A: quantized KV is near-incompressible) -> KV footprint {kv/comp:.2f} GB; do NOT apply K6's 1.5-2.8x to KV")
L.append("K6 still helps C1 indirectly: other clients' compressible data shrinks ~1.5-2.8x, so the KV lane costs them less room.")
L.append("\n## D1 refresh governor + Jank Ledger (A1') + E3 frame-deadline DVFS")
for fps_cut in (0.0,0.5):
    for e3 in (0.36,0.64):
        comb=1-(1-fps_cut)*(1-e3)
        L.append(f"render-frame cut {fps_cut*100:.0f} % (D1 lowers refresh, renders track it) x E3 {e3*100:.0f} % -> GPU render energy -{comb*100:.0f} % (upper bound; multiplicative, not additive)")
L.append("Round 24's D1 savings (phone 0.31, 594H 1.12, X9 1.21 Wh/day) are PANEL watts only; the render-side cut above is new and separate, so no double counting with E3.")
L.append("\n## A9 camera privacy + I3 sensor-side AI webcam")
L.append("I3 covers only an internal webcam with an IMX500-class stacked sensor; A9 (0.08 mm2, IPU/PSM) gates every other camera: phone rear cameras, CAM1 ports, USB/TB cameras.")
out="\n".join(L); open('round51/pairs.out','w').write(out+"\n"); print(out)
