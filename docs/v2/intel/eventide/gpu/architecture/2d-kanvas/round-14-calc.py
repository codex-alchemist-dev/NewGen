"""Round 14: video in a window, smooth scrolling at 1,000 Hz, window snapping / Expose. Same unit models as rounds 12-13.
2DKR: 5.6 pJ/layer-px (L5), video plane scale+convert ~3 pJ/px of window, leakage 5 mW/mm2 of powered blocks only,
retained 0.26 mW, wake ~20 nJ. Druid: ~142 pJ/layer-px, awake at 3 W while composing at ~20 G layer-px/s, wake 0.5 uJ,
shader warm 39 nJ/core x >=4 cores (Druid PR 565), hold ~0.1 uJ, warm-cut residual 3.7 mW (D15).
Memory: Kache 0.4 pJ/bit, ZAM 1.8 pJ/bit; 2DKR -> Display tile hop over FOveros 2.0, 9.7 fJ/bit at 12 B/px (round 16: this is the on-package hop, not the panel link; the panel link and drive are outside these figures). Same reads for both units where the work is the same."""
KACHE, ZAM, LINK = 0.4e-12, 1.8e-12, 0.0097e-12
K_PJ, K_VID, K_LEAK_MM2, K_RET, K_WAKE, K_RATE = 5.6e-12, 3e-12, 0.005, 0.26e-3, 20e-9, 10e9
CORE, FRONT, PIPE = 2.45, 0.9, 0.35
D_PJ, D_P, D_RATE, D_WAKE, D_RES = 142e-12, 3.0, 20e9, 0.5e-6 + 4*39e-9 + 0.1e-6, 3.7e-3
def kanvas_frame(lp, pipes, cores=1, extra_pj=0.0):
    t = lp/(K_RATE*cores)
    return lp*K_PJ + extra_pj + K_LEAK_MM2*(cores*CORE+FRONT+pipes*PIPE)*t + K_WAKE, t
def druid_frame(lp, extra_pj=0.0):
    dyn = lp*D_PJ + extra_pj
    return max(dyn, D_P*lp/D_RATE) + D_WAKE
def link(px): return px*12*8*LINK

print("== 1. One hour of 4K60 YouTube in a 2560x1440 window on a 4K panel (panel at 60 Hz, K8)")
SRC = 3840*2160; WIN = 2560*1440; FPS = 60
read_src = SRC*1.875*8*ZAM                 # MFX writes decoded 10-bit 4:2:0 frames to ZAM; read once per frame (same for all paths)
for share_ctl, label in [(0.0, "video only"), (1.0, "controls/captions over the video")]:
    layers = 1 + share_ctl                 # video, plus UI overlay over the window when shown
    lp = WIN*layers
    k, t = kanvas_frame(lp, pipes=int(layers), extra_pj=WIN*K_VID)
    k += read_src + link(WIN)
    d = druid_frame(lp, extra_pj=WIN*40e-12) + read_src + link(WIN) + WIN*12*2*8*KACHE   # + YUV sample/convert in shader, + RT write/readback
    print(f"  {label:34} 2DKR {k*FPS*1e3+K_RET*1e3:6.1f} mW   Druid compose {d*FPS*1e3+D_RES*1e3:6.1f} mW   ratio {(d*FPS+D_RES)/(k*FPS+K_RET):.1f}x   (src read {read_src*FPS*1e3:.1f} mW in both)")
CTL = 0.2   # controls or captions visible 20% of the time
def hour(fr_ctl):
    out = {}
    for name in ("2DKR", "Druid"):
        tot = 0
        for share, w in ((0.0, 1-fr_ctl), (1.0, fr_ctl)):
            lp = WIN*(1+share)
            if name == "2DKR":
                e, _ = kanvas_frame(lp, pipes=int(1+share), extra_pj=WIN*K_VID); e += read_src + link(WIN); p = e*FPS + K_RET
            else:
                e = druid_frame(lp, extra_pj=WIN*40e-12) + read_src + link(WIN) + WIN*12*2*8*KACHE; p = e*FPS + D_RES
            tot += p*w
        out[name] = tot
    return out
h = hour(CTL)
# Display-plane overlay (MPO): video goes straight to a Display tile plane, compositor idle while no UI overlaps it
mpo = read_src*FPS + link(WIN)*FPS
mpo_mixed = (1-CTL)*(mpo + D_RES) + CTL*h["Druid"]
print(f"  hour, controls/captions 20% of the time: 2DKR {h['2DKR']*1e3:.0f} mWh, Druid compose {h['Druid']*1e3:.0f} mWh ({h['Druid']/h['2DKR']:.1f}x)")
print(f"  Druid + Display-plane overlay (MPO) when nothing overlaps, Druid compose when UI shows: {mpo_mixed*1e3:.0f} mWh ({mpo_mixed/h['2DKR']:.2f}x)")
print(f"  of which video source read from ZAM is {read_src*FPS*1e3:.0f} mW in every path (decode in MFX not counted)")

print("\n== 2. Smooth scrolling, energy per scrolled screen (4K, one screen = 2160 px)")
SCR = 3840*2160
for hz, speed in ((1000, 4320), (120, 4320)):
    frames = 2160/speed*hz
    lp = SCR*1.2                            # scrolled content layer over the whole screen + ~20% static chrome over it
    rev = 3840*speed/hz                     # newly revealed strip per frame (from the raster-ahead margin in Kache)
    k, t = kanvas_frame(lp, pipes=2)
    k += SCR*1.2*12/5*8*KACHE + link(SCR)   # layer reads (5:1 conservative), full-screen link: every pixel moved
    d = druid_frame(lp) + SCR*1.2*12/5*8*KACHE + link(SCR) + SCR*12*2*8*KACHE
    print(f"  {hz:4} Hz, {speed} px/s: {frames:.0f} frames/screen; 2DKR {k*1e6:6.1f} uJ/frame ({k*hz*1e3:5.0f} mW), {k*frames*1e3:5.1f} mJ/screen | Druid {d*1e6:6.1f} uJ/frame ({d*hz*1e3:5.0f} mW), {d*frames*1e3:6.1f} mJ/screen | {d/k:.0f}x ; core busy {t*hz:.0%}")
print("  correction to round 6: '4K1000 at 4 px/frame 0.9 mW' counted only the revealed strip. Every pixel moves while scrolling,")
print("  so the whole screen is recomposed and sent each frame. K7's offset move saves the re-raster, not the recomposition.")

print("\n== 3. Window animations")
# Expose: 8 windows animate from their places into a grid over 250 ms; background blurred/dimmed (K3)
N = 8; DUR = 0.25
for hz in (1000, 120):
    frames = DUR*hz
    win_px = 0.7*SCR                        # windows' scaled area on screen, mean over the animation
    lp = SCR + win_px                       # background + windows
    blur = SCR*6e-12                        # K3 backdrop blur, full res equivalent
    cores = max(1, -(-int(lp*hz) // int(K_RATE)))
    k, t = kanvas_frame(lp, pipes=N+1, cores=cores, extra_pj=win_px*1.5e-12 + blur)
    k += lp*12/5*8*KACHE + link(SCR)
    d = druid_frame(lp, extra_pj=win_px*10e-12 + SCR*30e-12) + lp*12/5*8*KACHE + link(SCR) + SCR*12*2*8*KACHE
    print(f"  Expose {N} windows, {hz} Hz: {frames:.0f} frames, {cores} Kanvas Core(s); 2DKR {k*frames*1e3:5.2f} mJ per animation ({k*hz*1e3:4.0f} mW) | Druid {d*frames*1e3:6.1f} mJ ({d*hz*1e3:5.0f} mW) | {d/k:.0f}x")
# Snap: one window (half screen) slides and scales into its slot over 200 ms; scaled snapshot (layer scaler), app re-lays out once at the end
for hz in (1000, 120):
    frames = 0.2*hz; dmg = 0.75*SCR        # old + new area swept per frame, mean
    lp = dmg*2
    k, t = kanvas_frame(lp, pipes=2, extra_pj=0.5*SCR*1.5e-12); k += lp*12/5*8*KACHE + link(dmg)
    d = druid_frame(lp, extra_pj=0.5*SCR*10e-12) + lp*12/5*8*KACHE + link(dmg) + dmg*12*2*8*KACHE
    print(f"  Snap 1 window, {hz} Hz: {frames:.0f} frames; 2DKR {k*frames*1e3:5.2f} mJ ({k*hz*1e3:4.0f} mW) | Druid {d*frames*1e3:6.1f} mJ ({d*hz*1e3:5.0f} mW) | {d/k:.0f}x")
print("  layer pipes: 16 per tile (V1) -> up to ~13 windows animate as their own layers (plus background, taskbar, cursor);")
print("  more windows are pre-flattened in groups (L3) for the duration of the animation.")

print("\n== Lever: MFX decodes into a Kache ring (3 x 15.5 MB 10-bit 4K frames) instead of ZAM")
read_k = SRC*1.875*8*KACHE
d_read = (read_src-read_k)*FPS
print(f"  source read {read_src*FPS*1e3:.1f} -> {read_k*FPS*1e3:.1f} mW in every path; hour: 2DKR {(h['2DKR']-d_read)*1e3:.1f} mWh, "
      f"Druid compose {(h['Druid']-d_read)*1e3:.0f} mWh ({(h['Druid']-d_read)/(h['2DKR']-d_read):.1f}x), MPO mix {(mpo_mixed-d_read)*1e3:.0f} mWh ({(mpo_mixed-d_read)/(h['2DKR']-d_read):.1f}x)")
