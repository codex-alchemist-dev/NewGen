"""Druid V2 round 6 (proposed; model estimates). Run: python3 round6.py > round6.txt"""
import numpy as np
# relative native throughput vs power, from round3/stack_hwtd.py (fps / fps at 22 W)
PW = np.array([3, 5, 8, 10, 12, 15, 18, 22]); RF = np.array([19.6, 33.1, 52.3, 65.4, 71.9, 81.8, 88.8, 97.6]) / 97.6
rel = lambda w: float(np.interp(w, PW, RF))
N22 = 47.7 * 4.03 * 22 / 39            # Cyberpunk Ultra 1080p median band at 22 W [C round 5]
K_Q = 0.578; C_XESS = 0.80e-3          # [C round 5] render-time factor at Quality, XeSS cost at 1080p
modes = {"Quality": K_Q, "Balanced": K_Q * ((1/1.7**2)/(1/1.5**2))**0.69, "Performance": K_Q * ((1/4)/(1/1.5**2))**0.69}
V1_INF = (3.0, 5.0)                    # [S] V1 XMX4E "3-5W during inference" at 2.4 GHz / 357 mV
SCALE = (0.262/0.357)**2               # [C] energy per op scales with V^2 at the V2 point
PX = [p * SCALE for p in V1_INF]
print("1. XeSS AT FIXED POWER, XMX power netted out (Cyberpunk Ultra 1080p, median band)")
print(f"   XMX4E active power at V2 voltage: {PX[0]:.1f}-{PX[1]:.1f} W (V1 3-5 W x {SCALE:.2f}); using the high end")
for W in (8, 15, 22):
    nat = N22 * rel(W)
    out = []
    for m, k in modes.items():
        fps = nat
        for _ in range(100):
            ws = W - PX[1] * C_XESS * fps          # shader power left after XMX's average draw
            tn = 1 / (N22 * rel(ws))
            fps = 1 / (k * tn + C_XESS)
        gross = 1 / (k / nat + C_XESS)
        out.append(f"{m} {fps:.0f} (+{(fps/nat-1)*100:.0f}%; was {gross:.0f}, XMX avg {PX[1]*C_XESS*fps:.2f} W)")
    print(f"   {W:>2} W: native {nat:.0f} -> " + "; ".join(out))

print("\n2. 1440p SCALING SENSITIVITY (fps_1440 = fps_1080 x 1.778^-e)")
for e in (0.6, 0.7, 0.8, 0.9, 1.0):
    print(f"   e = {e}: factor {1.778**-e:.3f}; Cyberpunk Ultra 22 W median {N22*1.778**-e:.0f} fps; "
          f"lowest run (F1 25 Ultra, 30 on B390) {30*4.03*22/39*1.778**-e:.0f} fps")

print("\n3. BATTERY LIFE, gaming (hours). Druid power-cut in 2D menus and loading screens (residual 3.7 mW)")
REST = {8: dict(cpu=4.0, display=3.0, zam=1.0, other=1.5), 15: dict(cpu=6.0, display=3.0, zam=1.6, other=1.5)}  # [A] W
import sys
MENU = float(sys.argv[1]) if len(sys.argv) > 1 else 0.15   # [A] share of session time in 2D menus and loading screens
MENU_2DKR = 0.10       # [A] W, 2D Kanvas drawing the menu
for W in (8, 15):
    rest = sum(REST[W].values())
    play = W + rest
    menu_cut = 0.0037 + MENU_2DKR + rest - REST[W]["zam"] * 0.8 - REST[W]["cpu"] * 0.5   # [A] CPU half, ZAM 20% in menus
    menu_awake = W * 0.6 + rest - REST[W]["zam"] * 0.8 - REST[W]["cpu"] * 0.5                  # [A] same CPU/ZAM as the cut case; Druid clock-gated at 60% drawing the menu
    avg_cut = (1 - MENU) * play + MENU * menu_cut
    avg_awake = (1 - MENU) * play + MENU * menu_awake
    fps = N22 * rel(W)
    print(f"   GPU {W} W (Cyberpunk Ultra 1080p ~{fps:.0f} fps): platform {play:.1f} W in play; menus {menu_cut:.1f} W cut vs {menu_awake:.1f} W awake")
    for wh in (60, 75, 99):
        print(f"      {wh} Wh: {wh/avg_cut:.1f} h with power-cut, {wh/avg_awake:.1f} h without (+{(avg_awake/avg_cut-1)*100:.0f}%)")
