"""Round 21: review challenges from the coordinator (Dec 18).
(1) Video system ratio: 2DKR's own always-on floor, a fully-off Druid charged to the 2DKR system, content rate.
(2) System split itemised: panel (link + drive), memory (ZAM or Kache), Display tile, compositor.
(3) Scroll per frame at 120/240/1,000 Hz; keypress-to-photon while scrolling, with speculative echo.
(4) One basis for the 4.8x (internal panel) and 4.9x (external, internal basis) desktop-day ratios.
Inputs: round 14/15/16/20 models, Display PR 643 drive basis, Druid notes (cut residual warm 3.7 / deep 1.7 mW,
fully cut with L2 dropped ~0.05 mW)."""
KACHE, ZAM = 0.4e-12, 1.8e-12
SRC = 3840*2160; WIN = 2560*1440; SCR = 3840*2160

# ---------- (1) + (2) video ----------
def video(fps_content, panel_hz, mem, k_floor, d_floor, druid_off_in_2dkr=0.05e-3):
    rd = SRC*1.875*8*(ZAM if mem == "ZAM" else KACHE)*fps_content       # MFX output read by the plane
    disp = WIN*1.875*8*KACHE*panel_hz*0 + WIN*1.875*8*KACHE*fps_content  # Display plane read+scale (D42), only new frames
    link = WIN*10*4e-12*fps_content                                        # refresh on demand: link and drive only on new frames
    drive = WIN*45e-12*fps_content
    ctl = 0.2; ctl_px = 0.12*WIN; hz = 10
    k_c = ctl*(ctl_px*hz*(5.6e-12+8e-12) + hz*20e-9) + k_floor + druid_off_in_2dkr
    d_c = ctl*(ctl_px*hz*142e-12 + hz*(0.5e-6+4*39e-9+0.1e-6)) + d_floor
    shared = {"panel link": link, "panel drive": drive, "memory (MFX frame read)": rd, "Display tile (plane read/scale)": disp}
    return shared, k_c, d_c
print("== (1)+(2) Video hour, 4K source in a 2560x1440 window, video on a Display plane in BOTH systems (mW)")
cases = [("60 fps, ZAM, floors as round 20",            60, "ZAM",   0.26e-3, 3.7e-3),
         ("60 fps, Kache ring, floors as round 20",     60, "Kache", 0.26e-3, 3.7e-3),
         ("60 fps, Kache ring, 2DKR floor 0.06 mW",     60, "Kache", 0.06e-3, 3.7e-3),
         ("30 fps content, Kache ring, 0.06 mW",        30, "Kache", 0.06e-3, 3.7e-3),
         ("24 fps film, Kache ring, 0.06 mW",           24, "Kache", 0.06e-3, 3.7e-3),
         ("24 fps film, Kache ring, Druid deep 1.7 mW", 24, "Kache", 0.06e-3, 1.7e-3)]
for name, f, m, kf, df in cases:
    sh, k, d = video(f, f, m, kf, df)
    S = sum(sh.values())
    print(f"  {name:44} shared {S*1e3:5.2f} | 2DKR own {k*1e3:4.2f} vs Druid own {d*1e3:4.2f} | system {(S+k)*1e3:5.2f} vs {(S+d)*1e3:5.2f} -> {(S+d)/(S+k):.2f}x")
sh, k, d = video(24, 24, "Kache", 0.06e-3, 3.7e-3)
print("\n  split, 24 fps film, Kache ring (mW):", ", ".join(f"{a} {b*1e3:.2f}" for a, b in sh.items()),
      f", 2DKR {k*1e3:.2f} (incl. Druid fully off 0.05), Druid composing-system own {d*1e3:.2f}")
S = sum(sh.values())
print(f"  ceiling with a zero-power compositor: {(S+d)/S:.2f}x. The shared path, not 2DKR, sets the ratio.")
print("  2DKR floor 0.26 -> 0.06 mW: the retained-rail regulator (0.20 mW) is dropped by sharing the chip's 06E always-on regulator")
print("  (Kache is retained on that rail anyway). Retention-only island: damage table 0.002 + micro-core 0.05 (clock-gated to")
print("  ~0.01 between damage events, HWTD wakes it on damage) + flops 0.01 -> ~0.02-0.06 mW.")

# ---------- (3) scroll per frame ----------
print("\n== (3) Scroll per frame, 4K SDR, scroll speed 2 screens/s (4,320 rows/s), electrical link, whole display path (uJ)")
HOP = 0.0097e-12; W = 3840
def plane_soc(px, cr=5):
    lp = px*1.2
    return lp*5.6e-12 + 0.004*lp/1e12 + lp*12/cr*8*KACHE + px*12*8*HOP
def strip(rows): return W*rows*(8e-12+5.6e-12+12/5*8*KACHE)
DRV = SCR*3*15e-12
for hz in (120, 240, 1000):
    rows = 4320/hz
    store = plane_soc(SCR*0.08) + strip(rows) + (SCR*0.08 + W*rows)*10*4e-12 + SCR*0.92*10*0.4e-12 + SCR*0.5e-12
    plane = plane_soc(SCR) + strip(rows) + SCR*10*4e-12
    druid = 2214.9e-6 + SCR*10*4e-12
    print(f"  {hz:4} Hz: Druid {(druid+DRV)*1e6:6.0f} | 2DKR+plane {(plane+DRV)*1e6:5.0f} | 2DKR+Scroll Store {(store+DRV)*1e6:5.0f}"
          f" (drive {DRV*1e6:.0f} of it) -> {(druid+DRV)/(store+DRV):.1f}x;  per screen {(store+DRV)*hz/2*1e3:5.1f} mJ, power {(store+DRV)*hz*1e3:5.1f} mW")

print("\n== (3b) Keypress to photon while a scroll is running (ms, fast input path; Display share 0.029 ms)")
for hz in (120, 240, 1000):
    T = 1000/hz
    print(f"  {hz:4} Hz: (a) caret in a fixed field (chat box) while content scrolls: echo as override block, Event Scan -> 0.14"
          f" | (b) caret inside the scrolling surface: echo placed at the origin the curve gives for that band's scan time -> 0.14"
          f" | (c) key that itself scrolls (Enter at the bottom): app commit 0.26 + full rescan to caret row:"
          f" waiting {0.26+T/2+0.95*T:.2f}, scan on demand {0.26+0.95*T:.2f}")

# ---------- (4) one basis ----------
print("\n== (4) Desktop day, one basis: compositor + its memory + panel link + panel drive (damage x 45 pJ SDR)")
print("  internal 4K panel: 2DKR 0.046 + panel 0.055 = 0.101 Wh vs Druid 0.43 + 0.055 = 0.485 Wh -> 4.8x (round 17/PR 645)")
k, d, drv = 0.077, 0.490, 0.029
print(f"  external 4K144: 2DKR {k} + monitor drive {drv} = {k+drv:.3f} Wh vs Druid {d} + {drv} = {d+drv:.3f} Wh -> {(d+drv)/(k+drv):.1f}x")
print("  external SoC-side 0.077 Wh already includes link PHY + DSC encode (the internal row's 'panel link' term).")

# ---------- (1b) damage-aware video and the waterfall ----------
print("\n== (1b) Damage-aware video: MFX skip map (zero-motion skip blocks) + letterbox -> K1 damage on the video plane")
print("   Only changed 64x64 tiles are read, sent and driven (panel partial update). Assumed changed fraction 0.6:")
print("   2.39:1 film letterbox in a 16:9 window = 25% never changes; zero-motion skip ~15% more (talking heads higher, action lower).")
def video_dmg(f, mem, kf, df, frac):
    sh, k, d = video(f, f, mem, kf, df)
    return sum(sh.values())*frac, k, d
for f, df, tag in ((60, 3.7e-3, "60 fps, Druid warm-cut 3.7"), (24, 3.7e-3, "24 fps, Druid warm-cut 3.7"),
                   (24, 1.7e-3, "24 fps, Druid deep-cut 1.7"), (24, 0.05e-3, "24 fps, Druid fully off 0.05 (controls hidden)")):
    S, k, d = video_dmg(f, "Kache", 0.06e-3, df, 0.6)
    print(f"  {tag:46}: system {(S+k)*1e3:5.2f} vs {(S+d)*1e3:5.2f} mW -> {(S+d)/(S+k):.2f}x (same levers on both sides)")
print("\n== (1c) Waterfall, system mW, one hour of film in a window (each step names whose lever it is)")
steps = []
sh, k, d = video(60, 60, "ZAM", 0.26e-3, 3.7e-3, 0); steps.append(("Druid + Display plane, ZAM, 60 Hz (round 20 baseline)", sum(sh.values())+d))
steps.append(("compositor -> 2DKR (2DKR)", sum(sh.values())+k))
sh, k, d = video(60, 60, "Kache", 0.26e-3, 3.7e-3); steps.append(("MFX -> Kache ring (Kache/MFX)", sum(sh.values())+k))
sh, k, d = video(60, 60, "Kache", 0.06e-3, 3.7e-3); steps.append(("2DKR floor 0.26 -> 0.06 mW (2DKR)", sum(sh.values())+k))
sh, k, d = video(24, 24, "Kache", 0.06e-3, 3.7e-3); steps.append(("panel at content rate, 24 fps (Display, V1 refresh on demand)", sum(sh.values())+k))
S, k, d = video_dmg(24, "Kache", 0.06e-3, 3.7e-3, 0.6); steps.append(("damage-aware video, K1 on the plane (2DKR + Display)", S+k))
for n, v in steps: print(f"  {v*1e3:6.2f}  {n}")
print(f"  whole path {steps[0][1]/steps[-1][1]:.1f}x lower than the round 20 Druid baseline (levers not all 2DKR's)")
print("\n== (1d) Druid floor under HWTD's own policy: controls shown 20% of the hour (warm-cut 3.7), hidden 80% (fully off 0.05)")
S, k, d = video_dmg(24, "Kache", 0.06e-3, 0.2*3.7e-3 + 0.8*0.05e-3, 0.6)
print(f"  24 fps, damage-aware: system {(S+k)*1e3:.2f} vs {(S+d)*1e3:.2f} mW -> {(S+d)/(S+k):.2f}x")
