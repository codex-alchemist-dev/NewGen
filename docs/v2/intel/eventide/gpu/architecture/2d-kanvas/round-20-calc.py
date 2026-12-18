"""Round 20: review challenges. (1) Video credited against a power-cut Druid that also uses Display planes (MPO).
(3) External-monitor ratio restated on the internal-panel basis (damage-proportional drive at 45 pJ/px counted)."""
KACHE, ZAM = 0.4e-12, 1.8e-12
SRC = 3840*2160; WIN = 2560*1440; FPS = 60
read_zam = SRC*1.875*8*ZAM*FPS; read_k = SRC*1.875*8*KACHE*FPS
plane_rd = WIN*1.875*8*KACHE*FPS          # Display plane reads the decoded frame (scaled in the plane scaler, D42)
link = WIN*10*4e-12*FPS                    # electrical panel link, damage = the window, 10 bit/px on the wire
drive = WIN*45e-12*FPS                     # SDR drive, window only (internal NewGen panel)
CTL = 0.2; ctl_px = 0.12*WIN; ctl_hz = 10  # controls/captions: ~12% of the window, ~10 updates/s while shown
def k_ctl(): return CTL*(ctl_px*ctl_hz*(5.6e-12+8e-12) + ctl_hz*20e-9)
def d_ctl(): return CTL*(ctl_px*ctl_hz*142e-12 + ctl_hz*(0.5e-6+4*39e-9+0.1e-6))
print("== Video hour, 4K60 in a 2560x1440 window, both compositors use a Display plane for the video (MPO)")
for src, tag in ((read_zam, "MFX -> ZAM"), (read_k, "MFX -> Kache ring")):
    shared = src + plane_rd
    k = shared + k_ctl() + 0.26e-3
    d = shared + d_ctl() + 3.7e-3
    ks, ds = k + link + drive, d + link + drive
    print(f"  {tag:18}: shared {shared*1e3:5.1f} mW | 2DKR {k*1e3:5.1f} mWh, Druid {d*1e3:5.1f} mWh -> {d/k:.2f}x compositor+memory;"
          f" system (+link {link*1e3:.1f} + drive {drive*1e3:.1f} mW) {ks*1e3:5.1f} vs {ds*1e3:5.1f} -> {ds/ks:.2f}x")
print(f"  of the Druid excess, warm-cut residual is {3.7-0.26:.2f} mW and control redraws {(d_ctl()-k_ctl())*1e3:.2f} mW")
print(f"  if HWTD deep-cuts Druid during a video (D15 deep 1.7 mW): 2DKR saves {(1.7-0.26):.2f} mW")

print("\n== External 4K144 day restated on the internal-panel basis (monitor drive counted at 45 pJ per damaged px)")
day = {'browse': (120, 0.08, 3), 'office': (40, 0.01, 3), 'video': (48, 0.5, 2)}
px = SRC
drv = sum(px*d*hz*45e-12*h for hz, d, h in day.values())
for name, k, dd in (("Panel Replay + inline DSC (round 19)", 0.077, 0.490), ("Compressed Hold in Kache", 0.386, 0.774)):
    print(f"  {name:38}: SoC only {dd/k:.1f}x; with monitor drive {drv:.3f} Wh: {(dd+drv)/(k+drv):.1f}x")
print("  internal NewGen panel, round 17 basis (panel link + SDR drive counted): 4.8x")
