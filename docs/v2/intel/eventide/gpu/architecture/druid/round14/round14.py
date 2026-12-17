"""Druid V2 round 14: a WebGL canvas inside a 2D Kanvas desktop (estimates, proposed).
Run: python3 round14.py > results.txt.  Tags: [C] carried, [A] assumed."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/round13')
ALPHA, VT = 1.3, 0.12
g = lambda V: (V - VT) ** ALPHA / V; K = 2.0 / g(0.30); f_of = lambda V: K * g(V)
V22 = 0.2622; F22, N, LEAK = 1.68, 20, 0.10
KD = 22 * (1 - LEAK) / (N * F22 * V22 ** 2); KL = 22 * LEAK / (N * V22)
VF = 0.20; FF = f_of(VF); P_FLOOR = N * (KD * FF * VF * VF + KL * VF)      # all 20 cores at the floor
UNCORE = 0.04                                   # [C round 13]
WORK_CP = 20 * 1.68 / (47.7 * 4.03 * 22 / 39)  # core-GHz-s per Cyberpunk Ultra 1080p frame [C]
WAKE_WARM, WARM_CORE = 0.5e-6, 39e-9            # [C] D15 cut+wake; 5b shader warm per core
RES_WARM, RES_DEEP = 3.7e-3, 1.7e-3             # [C] residual, 85 C
PIX1080 = 1920 * 1080
WEBGL_FULL = 0.01                               # [A] WebGL work per full 1080p frame, share of a Cyberpunk Ultra frame (round 13)
SUBMIT_US = 20                                  # [A] browser + driver submit per frame, CPU side, same in all cases

def frame(work, fps, resid, extra_wake=0.0):
    t = work / (N * FF); T = 1 / fps
    E = WAKE_WARM + N * WARM_CORE + extra_wake + t * (P_FLOOR + UNCORE) + (T - t) * resid
    return E * fps, t, E

CANVAS = {"640x360 animated ad / widget": 640 * 360, "1280x720 map or browser game": 1280 * 720,
          "1920x1080 full-window WebGL": PIX1080}
print(f"Floor: 20 cores {FF:.2f} GHz at {VF*1000:.0f} mV = {P_FLOOR:.2f} W (+{UNCORE*1000:.0f} mW uncore)\n")
print("1. CANVAS ONLY (V1 routing: DWM -> 2DKR, WebGL's D3D/Vulkan -> Druid), warm-cut between frames")
for name, px in CANVAS.items():
    w = WEBGL_FULL * WORK_CP * px / PIX1080
    for fps in (60, 120):
        P, t, E = frame(w, fps, RES_WARM)
        ov = (WAKE_WARM + N * WARM_CORE) / E
        print(f"   {name:30s} {fps:>3} Hz: Druid {P*1000:6.1f} mW, renders in {t*1e6:6.0f} us, wake+warm {ov*100:4.1f}% of frame energy")
print()
print("2. BETWEEN FRAMES: warm-cut vs deep-cut with the PLL pre-woken from the display tile's next vsync")
for name, px in CANVAS.items():
    w = WEBGL_FULL * WORK_CP * px / PIX1080
    a = frame(w, 60, RES_WARM)[0]; b = frame(w, 60, RES_DEEP, extra_wake=2e-3 * 2e-6)[0]   # [A] PLL 2 mW for a 2 us pre-wake
    print(f"   {name:30s} 60 Hz: warm {a*1000:6.1f} mW, deep + pre-wake {b*1000:6.1f} mW ({(1-b/a)*100:4.1f}% less), added latency 0 (PLL locked before the rAF callback)")
print()
print("3. STATIC OR SLOW CANVAS (page redraws only on change; 2DKR keeps the last surface on its overlay layer)")
RES_OFF = 0.05e-3          # [A] full power-cut: power-switch leakage only; HWTD sensing is shared telemetry
L2_REFILL_J, L2_REFILL_US = 0.16e-3, 75   # [C] round 3 section 5: L2 refill from ZAM
L2_BREAKEVEN_S = 0.24                     # [C] retention 0.7 mW hot vs refill
w = WEBGL_FULL * WORK_CP * 1280 * 720 / PIX1080
for upd in (60, 10, 1, 0):
    if upd == 0:
        print(f"   1280x720 canvas, no redraws: Druid fully cut (L2 dropped), {RES_OFF*1000:.2f} mW"); continue
    gap = 1 / upd
    if gap < L2_BREAKEVEN_S:
        P = frame(w, upd, RES_DEEP)[0]; how = "deep-cut, L2 retained"
    else:
        P = frame(w, upd, RES_OFF, extra_wake=L2_REFILL_J)[0]; how = f"full cut, L2 dropped; cold wake ~1.6 us + up to {L2_REFILL_US} us L2 refill on the redraw"
    print(f"   1280x720 canvas redrawn {upd:>2}x per second: Druid {P*1000:6.2f} mW ({how})")
