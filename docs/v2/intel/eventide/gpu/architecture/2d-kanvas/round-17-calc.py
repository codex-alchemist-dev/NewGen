"""Round 17: the desktop day restated with the latest unit models, and with the panel side shown separately.
Same day mix and Druid model as round 12 (Druid D15: 0.5 uJ wake, 3.7 mW residual, 142 pJ/layer-px, 3 W while composing).
2DKR updated to rounds 13-15: retained 0.26 mW (round 13 derivation), leakage only while busy at 5 mW/mm2 of the powered
blocks (1 core + front end + 2 pipes, round 13 per-core gating) instead of round 12's 80 mW, wake 20 nJ, 5.6 pJ/layer-px (L5).
Panel side (Display tile figures): damage-only link at 10 bit/px on the wire (iDP-Pack 6:1), 4 pJ/bit electrical or
0.5 pJ/bit iDP-Light; panel drive 15 pJ per subpixel write x 3 writes (SDR) = 45 pJ/px of damage (Display PR 643 agreed basis; 6 writes for HDR; D1's 1 pJ is retired). The panel side is the same for every compositor."""
KACHE, HOP, B = 0.4e-12, 0.0097e-12, 12
PJ_V2, PJ_V1, PJ_D = 5.6e-12, 25e-12, 142e-12
K_RET, K_LEAK_W, K_RATE, K_WAKE = 0.26e-3, 0.005*(2.45+0.9+2*0.35), 10e9, 20e-9
V1_AWAKE, V1_RET = 0.08, 0.005
D_AWAKE, D_RATE, D_WAKE, D_RES = 3.0, 20e9, 0.5e-6, 3.7e-3
def mem(px, l, hz, d, r): return px*l*d*hz*B/r*8*KACHE + px*d*hz*B*8*HOP
def v2(px, l, hz, d, r, ex):
    lp = px*l*d
    return hz*(lp*PJ_V2 + K_LEAK_W*lp/K_RATE + K_WAKE) + K_RET + mem(px, l, hz, d, r) + ex
def v1(px, l, hz, d, r, ex):
    lp = px*l
    return hz*(lp*PJ_V1 + V1_AWAKE*lp/K_RATE + K_WAKE) + V1_RET + mem(px, l, hz, 1.0, 2.0) + ex
def druid(px, l, hz, d, r, ex):
    lp = px*l*d
    return hz*(max(lp*PJ_D, D_AWAKE*lp/D_RATE) + D_WAKE) + mem(px, l, hz, d, r) + px*d*B*2*8*KACHE*hz + ex + D_RES
def panel(px, hz, d, lpj): return px*d*hz*(10*lpj + 45e-12)
day = {'browse': (4, 120, 0.08, 3.3, 3), 'office': (3, 40, 0.01, 3.3, 3), 'video': (3, 48, 0.5, 3.3, 2)}
for rn, px in (('4K', 3840*2160), ('16K', 16384*9600)):
    t = {'V2 2DKR': 0, 'V1 2DKR': 0, 'Druid': 0, 'panel, electrical': 0, 'panel, iDP-Light': 0}
    print(f"== {rn} (mW per activity)")
    for n, (l, hz, d, r, h) in day.items():
        ex = px*0.5*1.875*24*8*KACHE*hz/hz if n == 'video' else 0     # round 12's video source read term
        ex = px*0.5*1.875*24*8*KACHE if n == 'video' else 0
        w = {'V2 2DKR': v2(px, l, hz, d, r, ex), 'V1 2DKR': v1(px, l, hz, d, r, ex), 'Druid': druid(px, l, hz, d, r, ex),
             'panel, electrical': panel(px, hz, d, 4e-12), 'panel, iDP-Light': panel(px, hz, d, 0.5e-12)}
        for k in t: t[k] += w[k]*h
        print(f"  {n:7}" + "".join(f"  {k} {w[k]*1e3:7.1f}" for k in w))
    print("  8 h   " + "".join(f"  {k} {t[k]:.3f} Wh" for k in t))
    for pk in ('panel, electrical', 'panel, iDP-Light'):
        print(f"  compositor only: Druid/V2 {t['Druid']/t['V2 2DKR']:.1f}x, V1/V2 {t['V1 2DKR']/t['V2 2DKR']:.1f}x | with {pk}: "
              f"Druid/V2 {(t['Druid']+t[pk])/(t['V2 2DKR']+t[pk]):.1f}x, V1/V2 {(t['V1 2DKR']+t[pk])/(t['V2 2DKR']+t[pk]):.1f}x")
