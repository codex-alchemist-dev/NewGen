"""Round 15: scroll, Expose and Snap as Display planes (Display D3 plane cores, D40 fences), and the Block Max sideband.
Unit models are round 14's. New: Display plane-core blend 0.5 pJ per pixel-plane (Display D3, PROPOSED there), plane-core
leakage at the same 5 mW/mm2 of powered blocks over Display's ~0.8 mm2 of plane cores, scaler 1 pJ per output px (estimate).
The blend cost is the open question: Display says 0.5 pJ, 2DKR uses 5.6 pJ per layer-px. Both are run."""
KACHE, LINK = 0.4e-12, 0.0097e-12
K_PJ, K_RAST, K_LEAK, K_WAKE, K_RATE = 5.6e-12, 8e-12, 0.005, 20e-9, 10e9
CORE, FRONT, PIPE = 2.45, 0.9, 0.35
D_PJ, D_P, D_RATE, D_WAKE = 142e-12, 3.0, 20e9, 0.5e-6 + 4*39e-9 + 0.1e-6
P_LEAK_W = 0.005*0.8                        # Display plane cores (0.8 mm2), powered only while blending
P_RATE = 1.0e12                             # Display D23: plane cores sized at 1.0 T blends/s; gated between bands like 2DKR
SCR = 3840*2160
def link(px): return px*12*8*LINK
def rd(px, cr): return px*12/cr*8*KACHE      # read compressed layer pixels from Kache
def r14_frame(lp, cr):                       # round 14: 2DKR composes every layer pixel
    t = lp/K_RATE
    return lp*K_PJ + K_LEAK*(CORE+FRONT+2*PIPE)*t + K_WAKE + rd(lp, cr) + link(SCR)
def plane_frame(lp, cr, blend, hz, extra=0.0):
    return lp*blend + P_LEAK_W*lp/P_RATE + rd(lp, cr) + link(SCR) + extra
print("== 1. Scroll as a Display plane, 4K, 4,320 px/s; per frame (uJ) and per screen scrolled (mJ)")
print("   compression: 5:1 (round 14, conservative) and 52.7:1 (round 6 measured median, 14 real pages)")
lp = SCR*1.2
for cr in (5, 52.7):
    for hz in (1000, 120):
        frames = 2160/4320*hz
        strip = 3840*4320/hz                               # revealed rows per frame
        k_strip = strip*(K_RAST+K_PJ) + strip*12/cr*8*KACHE   # raster + write into the tall surface
        k_strip += K_WAKE/(hz/10)             # 2DKR wakes 10x per second for a raster-ahead batch
        old = r14_frame(lp, cr)
        for blend, tag in ((0.5e-12, "Display 0.5 pJ"), (K_PJ, "blend at 5.6 pJ")):
            new = plane_frame(lp, cr, blend, hz, extra=k_strip)
            d_strip = strip*D_PJ + D_WAKE/(hz/10)
            dru = plane_frame(lp, cr, blend, hz, extra=d_strip)
            print(f"  {cr:>5}:1 {hz:4} Hz {tag:15}: round 14 {old*1e6:6.1f} uJ -> plane {new*1e6:6.1f} uJ ({old/new:3.1f}x); "
                  f"per screen {old*frames*1e3:5.1f} -> {new*frames*1e3:5.1f} mJ; 2DKR own {k_strip*1e6:5.2f} uJ; Druid+plane {dru*frames*1e3:5.1f} mJ ({dru/new:4.2f}x)")
print(f"  2DKR raster load: {3840*4320/1e6:.1f} Mpx/s = {3840*4320/K_RATE:.2%} of one core; hard fling 50,000 px/s = {3840*50000/K_RATE:.1%}")
for cr in (5, 52.7):
    print(f"  tall surface, 1 screen above + 1 below + visible = 3 screens: {3*SCR*12/cr/2**20:5.1f} MB in Kache at {cr}:1")
print("  panel drive (Display D1, 6 pJ/px) is the same in every path:", f"{SCR*6e-12*1e6:.0f} uJ per frame")

print("\n== 2. Planes a scrolling browser needs (per output; Display D3 gives 16)")
need = [("desktop/wallpaper",1),("taskbar",1),("browser chrome (tabs, toolbar)",1),("page scroll surface",1),
        ("nested scroller (code block, side panel, map)",2),("sticky header (origin = max(pin, content pos))",1),
        ("fixed elements (floating button, cookie bar, chat bubble)",2),("cursor (D35)",1),("trusted top plane (D31)",1)]
for n,c in need: print(f"  {c}  {n}")
print("  total", sum(c for _,c in need), "of 16")

print("\n== 3. Expose (8 windows, 250 ms) and Snap (1 window, 200 ms) as scaled planes")
N=8
mip_src = 8*1.5e6*(1/4+1/16)                   # 2DKR builds 1/2 and 1/4 mips of each window once (MIP chain past 1/1)
once = mip_src*(K_PJ) + SCR*6e-12 + 2*K_WAKE  # mips + blurred, dimmed background, once at the start
for cr in (5, 52.7):
  for hz in (1000,120):
    frames=0.25*hz; win=0.7*SCR; lp=SCR+win
    for blend, tag in ((0.5e-12,"Display 0.5 pJ"),(K_PJ,"blend at 5.6 pJ")):
        new = lp*blend + win*1e-12 + P_LEAK_W*lp/P_RATE + rd(SCR + 1.5*win, cr) + link(SCR)
        t = lp/(2*K_RATE) if lp*hz>K_RATE else lp/K_RATE; cores = 2 if lp*hz>K_RATE else 1
        old = lp*K_PJ + win*1.5e-12 + SCR*6e-12 + K_LEAK*(cores*CORE+FRONT+(N+1)*PIPE)*t + K_WAKE + rd(lp,cr) + link(SCR)
        print(f"  Expose {cr:>5}:1 {hz:4} Hz {tag:15}: {old*frames*1e3:6.2f} -> {(new*frames+once)*1e3:6.2f} mJ ({old*frames/(new*frames+once):3.1f}x)")
for cr in (5, 52.7):
  for hz in (1000,120):
    frames=0.2*hz; dmg=0.75*SCR; lp=dmg*2
    for blend, tag in ((0.5e-12,"Display 0.5 pJ"),(K_PJ,"blend at 5.6 pJ")):
        new = lp*blend + 0.5*SCR*1e-12 + P_LEAK_W*lp/P_RATE + rd(lp*1.25, cr) + link(dmg)
        t=lp/K_RATE
        old = lp*K_PJ + 0.5*SCR*1.5e-12 + K_LEAK*(CORE+FRONT+2*PIPE)*t + K_WAKE + rd(lp,cr) + link(dmg)
        print(f"  Snap   {cr:>5}:1 {hz:4} Hz {tag:15}: {old*frames*1e3:6.2f} -> {(new*frames+0.5*1.5e6*0.3125*K_PJ)*1e3:6.2f} mJ")
LB = 2*3840*12
print(f"  Display scaler with MIP planes: bilinear, 2 line buffers per plane = {LB/1024:.0f} KB; 8 scalable planes on the internal output = {8*LB/2**20:.2f} MB"
      f" = {8*LB/2**20*0.21:.2f} mm2 at Display's D24 density (0.21 mm2/MB)")

print("\n== 4. Block Max sideband (Display PR 602): one 16-bit max per 64 x 75 block, sent with the D40 fence")
for name,w,h in (("4K",3840,2160),("16K",16384,9600)):
    blocks = -(-w//64)*-(-h//75); kb = blocks*2/1024
    print(f"  {name}: {blocks:,} blocks = {kb:.1f} KB per full plane; at 1,000 Hz full damage {blocks*2*8*1000/1e6:.1f} Mbit/s,"
          f" {blocks*16*0.08e-12*1000*1e6:.2f} uW on FOveros 2.0 (V1 0.08 pJ/bit)")
px16 = 16384*9600
print(f"  compute if not taken from codec metadata: 6 channel compares per px at ~0.02 pJ = {px16*6*0.02e-12*1e6:.1f} uJ per full 16K plane write "
      f"(vs {px16*K_PJ*1e6:.0f} uJ to compose it: {6*0.02e-12/K_PJ:.1%})")
print(f"  max-pyramid for scaled planes (+1/3): 16K {(16384//64)*(9600//75)*2*4/3/1024:.0f} KB")
