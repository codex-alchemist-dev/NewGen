# Display tile V2 figure check (round 1). All numbers PROPOSED unless marked V1.
W,H=16384,9600          # V1 Display page 16K (generator uses 15360)
px=W*H
print("px per frame 16384x9600 = %d (%.1f Mpx)"%(px,px/1e6))
print("V1 claim 16384x9600@1200x96bit = 4.7 Tbps ; recomputed = %.2f Tbps"%(px*1200*96/1e12))
print("same at 15360x9600 = %.2f Tbps"%(15360*9600*1200*96/1e12))
print("96-bit frame size = %.3f GB"%(px*96/8/1e9))
pcie_raw_x16=64*16 # Gb/s per direction, PCIe 6.0
print("PCIe6 x16 raw per dir = %d Gb/s = %d GB/s ; x16x3 = %d Gb/s"%(pcie_raw_x16,pcie_raw_x16/8,3*pcie_raw_x16))
pcie7=128*16
print("PCIe7 x16x3 raw per dir = %d Gb/s"%(3*pcie7))
link=3*pcie_raw_x16*1e9
need=px*1200*96
print("compression needed to fit link at 16K1200 96b = %.1f:1"%(need/link))
# VR case: 2 x 8K@1200 96b
vr=2*7680*4320*1200*96
print("VR 2x8K@1200 96b = %.2f Tbps vs link 3.07 Tbps"%(vr/1e12))
# refresh on demand blocks
B=64
blocks=(W//B)*(H//B)
print("64x64 blocks per frame = %d ; damage bitmap = %.1f KB"%(blocks,blocks/8/1024))
# energy per full scan: 6 subpixel drives per pixel (RGB + MCY triangles), 1 pJ/drive PROPOSED
E_drive=1e-12
E_frame=px*6*E_drive
for hz in [1200,240,60,1,1/60,1/300]:
    print("refresh %.5f Hz -> drive power %.4f W (full-screen)"%(hz,E_frame*hz))
print("full frame drive energy = %.3f mJ"%(E_frame*1e3))
# link energy 0.3 pJ/bit PROPOSED
E_bit=0.3e-12
print("link power at full 16K1200 96b, compressed 6:1 = %.2f W"%(need/6*E_bit))
# damage 5% full-desktop -> link and drive
for d in [0.05,0.01,0.0]:
    print("damage %.0f%%: link %.3f W, drive %.4f W at 1200Hz-equivalent"%(d*100,need/6*E_bit*d,E_frame*1200*d))
# hold storage retention: droop budget 1 LSB of 10-bit per hold interval
lsb=1/1024
for T in [60,300]:
    print("hold %d s -> refresh %.5f Hz, max leakage fraction/s %.2e"%(T,1/T,lsb/T))
# compose ops: 16 planes, 5% damage at 1200 Hz
ops=px*16*1200*0.05
print("compose alpha ops/s (16 planes, 5%% damage, 1200 Hz) = %.2e ; at 0.5 pJ/op = %.3f W"%(ops,ops*0.5e-12))
# damage-to-photon: one full frame at 1200 Hz
print("one frame at 1200 Hz = %.3f ms"%(1000/1200))
# band scan of one 64-row block band
print("64-row band scan at 1200Hz = %.2f us"%(64/H/1200*1e6))

# ---- Round 1 addendum (coordinator): hold past 60 s; power at static, 1 Hz, 60 Hz
# Panel classes are PROPOSED assumptions, not V1 figures.
PANELS = {
    "phone-class (1080x2400, 6.1in)": (1080, 2400),
    "laptop-class (3840x2400, 16in)": (3840, 2400),
    "16K-class (16384x9600)":          (16384, 9600),
}
print("--- power by panel class (1 pJ/drive, 6 drives/px, PROPOSED)")
for name,(w,h) in PANELS.items():
    e_frame = w*h*6*1e-12
    row = ", ".join("%g Hz=%.3g W" % (hz, e_frame*hz) for hz in (1, 60))
    print("%s: static=0 W; %s" % (name, row))
print("--- hold stretch (leakage budget 1 LSB of 10-bit)")
for T in (60, 300, 600, 1200):
    print("hold %5d s -> keep-alive %.5f Hz, leakage <= %.2e /s" % (T, 1/T, (1/1024)/T))

# =====================================================================
# Round 2 (coordinator challenge): panel-side wake, longer hold, panel
# link, HDR zones, multi-panel, tile budget. All PROPOSED unless marked
# "real" (a published figure) or "V1".
# =====================================================================
print("\n=== ROUND 2 ===")
LINE = 1/1200/9600                      # s per line at 1200 Hz, 9600 lines

# --- D11 rework: idle -> first line, split by side ---------------------
# real (Linux intel_alpm.c, eDP spec values): ALPM fast wake parts
eDP_fast_wake = 20 + 4 + 8 + 10          # tfw_exit + phy_wake + preamble + io buffer (us)
eDP_auxless   = 12 + 0.8 + 0.18 + 50     # P2->P0 + LFPS + silence + tPHY establishment (us)
print("real eDP ALPM fast-wake ~%d us ; AUX-less ALPM ~%.0f us (+CDS)" % (eDP_fast_wake, eDP_auxless))
soc_hot, soc_deep   = 1, 50              # display-tile timing gen: clock ungate / PLL relock (us)
link_hot, link_deep = 40, 65             # iDP fast wake (CDR held) / AUX-less class (us)
pan_hot, pan_deep   = 10, 50             # panel TCON: ungate (PLL locked) / PLL relock to link (us)
hot  = max(soc_hot, link_hot, pan_hot) + LINE*1e6
deep = max(soc_deep, link_deep) + pan_deep + LINE*1e6
print("idle->first line HOT  = %.1f us (SoC %d | link %d | panel %d, parallel)" % (hot, soc_hot, link_hot, pan_hot))
print("idle->first line DEEP = %.1f us (link %d then panel relock %d)" % (deep, link_deep, pan_deep))
for hz in (60, 120, 240):
    print("legacy PSR-class TCON resync ~1 frame at %d Hz = %.2f ms" % (hz, 1000/hz))

# --- D13 in-pixel hold: past 60 s ---------------------------------------
E16 = 16384*9600*6*1e-12                 # J per full 16K frame (1 pJ/drive, 6 drives/px)
for T, tag in ((1000, "IGZO gain-cell hold (imec >1e3 s real)"), (3600, "SRAM-in-pixel scrub, 1/h")):
    print("%s: keep-alive %.5f Hz, 16K keep-alive power %.2f uW, leakage <= %.1e /s"
          % (tag, 1/T, E16/T*1e6, (1/1024)/T))

# --- D16 / D17 panel link ------------------------------------------------
PX16 = 16384*9600
full = PX16*96*1200                      # b/s, 16K@1200 96-bit
iDPL_fibre = 16*112e9*4*2                # 16 lambda x 112 GBd x 16-QAM x 2 pol
print("iDP-Light per fibre = %.1f Tbps ; 2 fibres = %.1f Tbps ; 16K1200 96b = %.1f Tbps ; headroom %.0f%%"
      % (iDPL_fibre/1e12, 2*iDPL_fibre/1e12, full/1e12, (2*iDPL_fibre/full-1)*100))
lanes = [(1, 64e9), (4, 256e9), (16, 1024e9), (48, 3072e9)]
def lane_step(bps):
    if bps == 0: return "0 (parked)"
    for n, cap in lanes:
        if bps <= cap: return n
    return None

# --- scenario table: 16K-class panel ------------------------------------
# (name, damage fraction, rate Hz)
SCEN = [("static desktop", 0.0, 0), ("typing/cursor", 0.005, 120), ("24 Hz video in 25% window", 0.25, 24),
        ("scrolling page", 0.60, 240), ("full-screen game", 1.0, 1200)]
print("--- 16K scenarios (drive 1 pJ/drive; compose 16 planes 0.5 pJ/op; link elec 4 pJ/b @VRV2 6:1; iDP-Light 0.5 pJ/b uncompressed)")
for name, d, hz in SCEN:
    eq = d*hz                            # full-frame-equivalent refresh rate
    drive = E16*eq
    comp = PX16*16*eq*0.5e-12
    bits = PX16*96*eq
    el = bits/6*4e-12; lt = bits*0.5e-12; ltc = bits/6*0.5e-12
    n = lane_step(bits/6)
    print("%-26s eqHz=%7.2f drive=%.4f W compose=%.4f W link-elec=%.3f W (x%s lanes) iDP-Light=%.3f W (VRV2: %.3f W)"
          % (name, eq, drive, comp, el, n, lt, ltc))

# --- D18 zone-locked block grid (XCD-LED V1: 128x64 dimming zones) ------
for W in (15360, 16384):
    zw, zh = W/128, 9600/64
    bw, bh = zw/2, zh/2
    print("width %d: zone %gx%g px ; zone-locked block %gx%g ; blocks %d ; bitmap %.1f KB ; band %.2f us"
          % (W, zw, zh, bw, bh, (W/bw)*(9600/bh), (W/bw)*(9600/bh)/8/1024, bh*LINE*1e6))
zones = 128*64*2
print("zone hints: %d values x 16 b = %.0f KB per full refresh" % (zones, zones*2/1024))
hi, lo, peak = 0.02, 1000, 21000         # 2% zones at V1 single-layer peak, rest <=1000 nits
print("zone solve illustrative backlight power vs global peak: %.0f%% lower" % ((1-(hi*peak+(1-hi)*lo)/peak)*100))

# --- D21-D23 multi-panel -------------------------------------------------
vr = 2*7680*4320*1200*96
print("stereo 2x8K@1200 96b = %.2f Tbps ; with VRV2 6:1 = %.2f Tbps" % (vr/1e12, vr/6/1e12))
print("genlock skew target 1 line = %.1f ns" % (LINE*1e9))
ext8k = 7680*4320*240*30; ext4k = 3840*2160*240*30
print("8K@240 30-bit = %.0f Gbps (UHBR20 80 Gbps raw -> needs ~%.1f:1 DSC) ; 4K@240 30-bit = %.1f Gbps"
      % (ext8k/1e9, ext8k/77.37e9, ext4k/1e9))

# --- D24 tile budget: SRAM at Intel 18A macro density 38.1 Mb/mm2 (real) --
def mm2(MB): return MB*8/38.1
rb16 = 16384*64*12/6/1e6; rb4k = 3840*64*12/6/1e6
print("replay buffer 16K %.2f MB = %.2f mm2 ; 4K %.2f MB = %.3f mm2 ; 1x16K+5x4K = %.2f mm2"
      % (rb16, mm2(rb16), rb4k, mm2(rb4k), mm2(rb16)+5*mm2(rb4k)))

# =====================================================================
# Round 3: in-pixel hold leakage/area, link pJ/bit + PCIe fallback,
# static row, keypress budget, Event Scan vs band deadline, arbiter.
# =====================================================================
import math
print("\n=== ROUND 3 ===")
for W in (16384, 15360):
    print("16K check %d x 9600 x 1200 x 96 = %.2f Tbps ; D17 28.67 Tbps margin %.2fx"
          % (W, W*9600*1200*96/1e12, 28.672e12/(W*9600*1200*96)))

# --- D13 leakage budget -------------------------------------------------
cells = 16384*9600*6
C, VFS = 5e-15, 5.0                      # storage node (est.) and drive swing (est.)
lsb = VFS/1024
Q = C*lsb
for T in (60, 1000):
    I = Q/T
    print("hold %4d s: per-cell leak <= %.1e A (%.0f zA) ; x %.3g cells = %.2e A total ; %.2e W at %.0f V"
          % (T, I, I*1e21, cells, I*cells, I*cells*VFS, VFS))
k = 8.617e-5
I25 = 1e-24                              # real: CAAC-IGZO ~1 yA/um (JSAP 2019), 1 um width
for Ea in (0.5, 0.8, 1.0):
    f = math.exp(Ea/k*(1/298.15-1/333.15))
    I60 = I25*f
    print("Ea %.1f eV: 25->60 C x%.0f ; I60 = %.1e A ; margin vs 1000 s budget %.0fx ; hold at 1 LSB = %.1e s"
          % (Ea, f, I60, (Q/1000)/I60, Q/I60))
# area / aperture at 16K on an 18-inch laptop panel (V1 XCD-LED: 15360x9600, ~1026 PPI)
pitch = 25.4e3/1026                      # um
pix = pitch**2; sub = pix/6
print("pixel pitch %.2f um ; pixel %.0f um2 ; per subpixel %.0f um2" % (pitch, pix, sub))
for name, a in (("planar 2T (2 x 12 um2)", 24), ("vertical-channel 2T (2 x 4 um2)", 8)):
    print("%s: %.1f%% of subpixel" % (name, a/sub*100))
side = math.sqrt(sub); bm = 1.5
print("black-matrix border %.1f um on %.1f um subpixel = %.1f um2 available under BM"
      % (bm, side, side**2-(side-bm)**2))

# --- link pJ/bit, codec ratios, PCIe fallback --------------------------
PX16 = 16384*9600
raw96 = PX16*1200*96; raw60 = PX16*1200*60
p6, p7 = 3.072e12, 6.144e12
for pj in (2, 4, 6):
    print("electrical %d pJ/b x 3.02 Tbps (VRV2 6:1) = %.1f W" % (pj, raw96/6*pj*1e-12))
print("panel-native 60-bit (6 x 10-bit, V1 XCD-LED) 16K@1200 = %.2f Tbps" % (raw60/1e12))
print("ratio needed on PCIe6 x48: 96b %.1f:1 ; 60b %.2f:1 ; PCIe7: 96b %.2f:1 ; 60b %.2f:1"
      % (raw96/p6, raw60/p6, raw96/p7, raw60/p7))
print("real anchors: DSC 3:1 (3.75:1 HDR) visually lossless ; VDC-M up to 5:1")
print("60b + VRV2 6:1 = %.2f Tbps -> %.1f W at 4 pJ/b" % (raw60/6/1e12, raw60/6*4e-12))

# --- static row --------------------------------------------------------
print("static: panel Hot 1.2 mW / Deep 40 uW + hold 0.94 uW ; tile timing Hot 0.5 mW / Deep 10 uW")
print("static totals: Hot %.2f mW ; Deep %.1f uW" % (1.2+0.5, 40+0.94+10))

# --- keypress budget at 1000 Hz scan -----------------------------------
L1000 = 1/1000/9600
band = 75*L1000
steps = [("input to 2DKR (X3, IO tile figure)", 100), ("2DKR glyph render + compose of 1-4 blocks (Kanvas to confirm)", 100),
         ("display tile encode + arbiter grant", 10), ("link wake Hot (overlapped with the two steps above)", 0),
         ("transfer 4 blocks 64x75 @ 96b over x1 lane 64 Gb/s", 4*64*75*96/64e9*1e6),
         ("Priority Band Insert: one band slot at 1000 Hz", band*1e6), ("pixel write + shutter (V1 250 kHz panel step)", 4)]
tot = sum(s for _, s in steps)
for n, s in steps: print("  %-62s %7.1f us" % (n, s))
print("  total (Hot, band insert) = %.0f us" % tot)
print("  if instead waiting for a top-to-bottom scan: worst +%.0f us -> %.0f us ; average +%.0f us"
      % (1000, tot-band*1e6+1000, 500))
print("  if Deep standby: link wake 65 + panel relock 50 not overlapped beyond 200 us render -> +%d us" % (max(0, 115-200)))

# --- D23 arbiter (V1 FOveros 2.0: 448 Tbps aggregate, 0.08 pJ/bit) ----
outs = [("internal 16K@1200", 16384*9600*1200), ("ext 8K@240 #1", 7680*4320*240), ("ext 8K@240 #2", 7680*4320*240),
        ("ext 4K@240 #1", 3840*2160*240), ("ext 4K@240 #2", 3840*2160*240), ("ext 4K@240 #3", 3840*2160*240)]
tot_px = sum(p for _, p in outs)
for n, p in outs: print("  %-18s %7.1f Gpx/s" % (n, p/1e9))
print("  all six full motion = %.1f Gpx/s" % (tot_px/1e9))
blend = 1.0e12
print("  plane cores 1.0 Tblend/s -> %.2f planes avg at all-six full motion ; %.2f W at 0.5 pJ/op" % (blend/tot_px, blend*0.5e-12))
rd = tot_px*4*32
print("  fabric read, 4 planes x 32-bit source = %.1f Tbps = %.1f%% of 448 Tbps ; %.2f W at 0.08 pJ/b" % (rd/1e12, rd/448e12*100, rd*0.08e-12))
print("  arbiter window = band %.2f us at 1200 Hz ; grant <= 100 ns ; 6 outputs x 128 bands = %d slots per frame" % (75/1200/9600*1e6, 6*128))

# =====================================================================
# Round 4: project-wide rules applied to the display tile
# (30-year life / FIT, soft errors, temperature, security). PROPOSED.
# =====================================================================
print("\n=== ROUND 4 ===")
hours30 = 30*365.25*24
print("30 years = %.0f h ; chip 0.1%% cumulative = %.2f FIT ; 14A-E share 0.8 FIT (Francis)" % (hours30, 0.001/hours30*1e9))
disp_fit = 0.10
print("display tile proposed %.2f FIT = %.1f%% of 14A-E share ; cumulative failure over 30 y = %.4f%%"
      % (disp_fit, disp_fit/0.8*100, disp_fit*1e-9*hours30*100))
# ECC on SRAM buffers
for name, mm in (("replay buffers, all six outputs", 0.96), ("replay buffers, external only (D26)", 0.96-0.44)):
    print("SECDED (72,64) +12.5%%: %s %.2f -> %.2f mm2" % (name, mm, mm*1.125))
# IGZO hold at 85 C panel
Q = 5e-15*5/1024
for Ea in (0.5, 0.8, 1.0):
    f = math.exp(Ea/k*(1/298.15-1/358.15))
    I = 1e-24*f
    print("85 C, Ea %.1f eV: x%.0f, I %.1e A, margin vs 1000 s %.0fx" % (Ea, f, I, (Q/1000)/I))
# band CRC readback
print("band CRC readback: 128 bands x 32 bit = %d B per panel per check" % (128*4))
# twin timing PLL
print("twin timing PLL: 2 x 0.02 mm2 (estimate) ; switchover <= 1 frame at 1200 Hz = %.3f ms" % (1000/1200))

# =====================================================================
# Round 5: more display technology (gamut fold, cadence, present-at-band,
# cursor plane, writeback, LUT stage). PROPOSED.
# =====================================================================
print("\n=== ROUND 5 ===")
def mm2_of_bytes(B): return B*8/38.1e6        # Intel 18A macro density (real)
lut3 = 33**3*3*2                               # 33^3 entries, 3 outputs, 16-bit
print("gamut fold 3D LUT 33^3 x 3 x 16b = %.0f KB per RGB output ; 5 outputs = %.2f MB = %.3f mm2"
      % (lut3/1024, 5*lut3/1e6, mm2_of_bytes(5*lut3)))
mac = 18 + 24
for name, pr in (("8K@240", 7680*4320*240), ("4K@240", 3840*2160*240), ("16K@1200", 16384*9600*1200)):
    print("  fold on %-8s %5.1f Gpx/s x %d MAC = %.0f GMAC/s -> %.0f mW at 0.2 pJ/MAC" % (name, pr/1e9, mac, pr*mac/1e9, pr*mac*0.2e-12*1e3))
band = 75/1200/9600
for fps in (23.976, 24, 25, 29.97, 50, 59.94):
    print("  cadence %.3f fps: frame %.3f ms ; 1200/fps = %.2f scans ; on-demand error <= 1 band = %.4f%%"
          % (fps, 1000/fps, 1200/fps, band/(1/fps)*100))
print("present-at-band: wait avg %.2f us, worst %.2f us (vs fixed 1200 Hz scan avg %.0f us, worst %.0f us)"
      % (band/2*1e6, band*1e6, 1/1200/2*1e6, 1/1200*1e6))
for px in (128, 256):
    print("cursor %dx%d at 32-bit = %.0f KB ; spans <= %d bands of 75 rows" % (px, px, px*px*4/1024, math.ceil(px/75)+1))
print("8 kHz mouse report every %.0f us ; cursor display share = 29.0 us (D25)" % (1e6/8000))
for name, bps in (("4K60 30-bit", 3840*2160*60*30), ("8K60 30-bit", 7680*4320*60*30), ("16K@120 30-bit", 16384*9600*120*30)):
    print("writeback %-15s %.1f Gbps raw ; at 5%% damage %.2f Gbps" % (name, bps/1e9, bps*0.05/1e9))
lut1 = 4096*6*2
print("1D LUT 4096 x 6 ch x 16b = %d KB per output ; 6 outputs = %.0f KB = %.3f mm2" % (lut1/1024, 6*lut1/1024, mm2_of_bytes(6*lut1)))

# =====================================================================
# Round 6: uniformity/aging maps, external-output compression, plane
# fences across GPU tiles. PROPOSED.
# =====================================================================
print("\n=== ROUND 6 ===")
blkmap = 32768*6*2
print("block gain map 32,768 blocks x 6 primaries x 16b = %.0f KB = %.3f mm2" % (blkmap/1024, mm2_of_bytes(blkmap)))
perpix = 16384*9600*6
print("per-subpixel 8-bit map would be %.2f GB (not on tile)" % (perpix/1e9))
age = 128*64*2*4
print("aging counters 8,192 zones x 2 layers x 32b = %.0f KB" % (age/1024))
dp_payload = 77.37e9
for name, w, h, hz in (("8K@240", 7680, 4320, 240), ("4K@240", 3840, 2160, 240), ("5K@240", 5120, 2880, 240)):
    raw = w*h*hz*30
    dsc8 = w*h*hz*8
    print("%s 30-bit %.1f Gbps ; DSC 8 bpp (3.75:1, real HDR figure) %.1f Gbps ; fits UHBR20 77.37: %s ; HDMI 2.2 96: %s"
          % (name, raw/1e9, dsc8/1e9, dsc8 <= dp_payload, dsc8 <= 96e9))
print("plane fences: 16 planes x 6 outputs = %d slots ; signal via HWTD path <= 100 ns ; band window %.2f us"
      % (16*6, 75/1200/9600*1e6))
# --- D13 decay curve and HWTD refresh trigger -------------------------
Qlsb = 5e-15*5/1024
def I_at(Tc, Ea, base=1e-24):
    return base*math.exp(Ea/k*(1/298.15-1/(Tc+273.15)))
print("decay (LSB drift, linear: I*t/Q_LSB), Ea 0.8 eV; nominal 1 yA cell and 100x tail cell")
for Tc in (25, 60, 85):
    row = []
    for t in (1, 10, 100, 1000, 10000):
        row.append("%g s: %.1e/%.1e" % (t, I_at(Tc,0.8)*t/Qlsb, I_at(Tc,0.8,1e-22)*t/Qlsb))
    print("  %d C  " % Tc + " | ".join(row))
for Tc in (25, 60, 85):
    for Ea in (0.8, 1.0):
        t = 0.5*Qlsb/I_at(Tc, Ea, 1e-22)
        print("  trigger %d C Ea %.1f: 0.5 LSB on 100x tail at %.2e s -> refresh every %.0f s" % (Tc, Ea, t, min(1000, t)))

# =====================================================================
# Round 7: D40 fences x Quick Scan link modes (new-pages PR 578),
# D38 map storage + yearly update energy, HDR small-window peak path.
# PROPOSED.
# =====================================================================
print("\n=== ROUND 7 ===")
LANE = 64e9                                   # PCIe 6.0 lane rate (V1 x16x3)
BANDS = 9600//75                              # zone-locked bands per frame (D18)
PANEL_BAND = 1/1200/BANDS                     # panel row-band time at 1200 Hz
print("bands per frame %d ; panel band time %.2f us" % (BANDS, PANEL_BAND*1e6))
for W in (16384, 15360):
    print("16K width %d, PCIe 6.0:" % W)
    for mode, bits, ratio in (("96-bit raw", 96, 1.0), ("iDP-Pack 60-bit lossless", 60, 1.0),
                              ("iDP-Pack + coding 3.7:1", 60, 3.7)):
        fb = W*9600*bits/ratio
        for lanes in (48, 16):
            t = max(fb/(lanes*LANE), 1/1200)
            slot = t/BANDS
            print("  %-26s x%-2d frame %.2f Gbit scan %.3f ms band slot %.2f us max full-frame %4.0f fps"
                  % (mode, lanes, fb/1e9, t*1e3, slot*1e6, 1/t))
blk = 64*75*96
print("D25 insert during Quick Scan: block link time %.2f us + panel band %.2f us = %.2f us added to the scan"
      % (blk/(48*LANE)*1e6, PANEL_BAND*1e6, (blk/(48*LANE)+PANEL_BAND)*1e6))
print("fence compares per scan: %d bands x 16 planes = %d" % (BANDS, BANDS*16))

# --- D38 storage and update energy per year (estimates marked) ------
gain = 32768*6*2; cnt = 8192*2*4
print("D38 gain map %.0f KB, counters %.0f KB" % (gain/1024, cnt/1024))
DRAM = 5e-12; SRAM = 0.1e-12                 # J/bit, estimates
NOR = 0.7e-6                                  # J/byte program+erase, typical SPI NOR datasheet class (estimate)
blk_px = 64*75*12
print("lazy fetch: 12 B gains per block vs %.1f KB pixels = %.3f%% ; one block %.2f nJ ; full map %.1f uJ"
      % (blk_px/1024, 12/blk_px*100, 12*8*DRAM*1e9, gain*8*DRAM*1e6))
on_s = 8*3600*365
upd = cnt*8*2*SRAM*1200
print("counters worst case (all zones, every frame at 1200 Hz): %.0f uW -> %.2f J/yr at 8 h/day" % (upd*1e6, upd*on_s))
ck = cnt*NOR
for per_day in (8+10,):
    print("counter checkpoint to panel NOR: %.0f mJ each ; %d/day -> %.0f J/yr = %.0f mWh/yr"
          % (ck*1e3, per_day, ck*per_day*365, ck*per_day*365/3.6))
    w30 = per_day*365*30
    print("  30-yr writes %d ; over 8 rotating slots %d per slot (NOR 100k endurance)" % (w30, w30//8))
rec = gain*8*3*DRAM
print("gain recompute daily in DRAM: %.0f uJ -> %.1f mJ/yr" % (rec*1e6, rec*365*1e3))
retain = (gain+cnt)*8*10e-12
print("for contrast, keeping both maps in retention SRAM at 10 pW/bit: %.0f uW (vs panel Deep 41 uW)" % (retain*1e6))

# --- HDR small-window peak (XCD-LED V1: 18 in, 16:10, 10K sustain, 21K peak) --
d = 18*0.0254; w = d*16/math.hypot(16,10); h = d*10/math.hypot(16,10); A = w*h
print("XCD-LED 18in 16:10: %.1f x %.1f cm, %.4f m2 ; zone %.1f mm2" % (w*100, h*100, A, A/8192*1e6))
for frac in (0.01, 0.02, 0.10):
    lm = math.pi*4000*A*frac
    print("  4,000 nit %2.0f%% window: %4.0f zones, %.0f lm -> %.2f-%.2f W panel light at 80-30 lm/W (estimate)"
          % (frac*100, 8192*frac, lm, lm/80, lm/30))
bg = math.pi*200*A*0.9
print("  rest at 200 nit (90%%): %.0f lm -> %.2f-%.2f W" % (bg, bg/80, bg/30))
print("hint traffic worst 32 KB x 1200 Hz = %.0f Mbps -> %.2f mW at 4 pJ/bit" % (32768*8*1200/1e6, 32768*8*1200*4e-12*1e3))
print("hint lead: zone row 150 lines = 2 bands = %.2f us at 1200 Hz" % (2*PANEL_BAND*1e6))
print("block-max sideband: 32,768 x 16b = %.0f KB per full plane" % (32768*2/1024))
print("pulse 25%% at 4,000 nit average needs %d nit instantaneous (tandem above 10K, V1)" % (4000*4))
upd10 = cnt*8*2*SRAM*10
print("counters at 10 Hz accumulation (hint engine averages each zone over 100 ms): %.2f uW -> %.1f J/yr" % (upd10*1e6, upd10*on_s))

# =====================================================================
# Round 8: external panels (third-party DP/HDMI monitors), HWTD power
# curve, Quick Scan degradation. PROPOSED. PHY and DRAM pJ/bit are estimates.
# =====================================================================
print("\n=== ROUND 8 ===")
for hz in (144, 240, 360, 480, 540):
    s = 1/hz
    print("monitor max %3d Hz: Quick Scan %.2f ms ; saved vs classic at 60 fps %.1f ms, at 120 fps %.1f ms"
          % (hz, s*1e3, (1/60-s)*1e3, max(0, (1/120-s))*1e3))
# DP link configs: payload Gbps per lane (HBR3 8b/10b, UHBR 128b/132b)
DP = [("HBR3", 6.48), ("UHBR10", 9.67), ("UHBR13.5", 13.06), ("UHBR20", 19.34)]
LINE = {"HBR3": 8.1, "UHBR10": 10, "UHBR13.5": 13.5, "UHBR20": 20}
PHY = 3e-12
def fit(gbps):
    best = None
    for name, p in DP:
        for lanes in (1, 2, 4):
            if p*lanes >= gbps:
                line = LINE[name]*lanes
                if best is None or line < best[2]:
                    best = (name, lanes, line)
    return best
for name, w, h, hz in (("4K60", 3840, 2160, 60), ("4K144", 3840, 2160, 144), ("4K240", 3840, 2160, 240),
                       ("5K120", 5120, 2880, 120), ("8K60", 7680, 4320, 60), ("8K240", 7680, 4320, 240)):
    raw = w*h*hz*30*1.03/1e9          # ~3% blanking with reduced-blanking timing (estimate)
    dsc = w*h*hz*8*1.03/1e9
    fr, fd = fit(raw), fit(dsc)
    def s(f): return "none" if f is None else "%s x%d (%.0f Gbps line, PHY %.0f mW)" % (f[0], f[1], f[2], f[2]*1e9*PHY*1e3)
    print("%-6s raw %.1f Gbps -> %s ; DSC 8bpp %.1f Gbps -> %s" % (name, raw, s(fr), dsc, s(fd)))
DRAM = 5e-12
for name, w, h in (("4K", 3840, 2160), ("8K", 7680, 4320)):
    for hz in (48, 60):
        r30 = w*h*30*hz*DRAM; r8 = w*h*8*hz*DRAM
        print("static %s re-scan at %d Hz: memory read 30-bit %.0f mW, DSC-stored 8 bpp %.0f mW" % (name, hz, r30*1e3, r8*1e3))
print("DSC-stored last frame: 4K %.1f MB, 8K %.1f MB" % (3840*2160*8/8/1e6, 7680*4320*8/8/1e6))

# --- Laptop XCD-LED panel power (coordinator priority ask, round 8) ---
# Model: P = light + refresh + electronics. All efficiency figures are estimates.
print("\n--- laptop panel power ---")
chain = {"blue GaN WPE": 0.55, "QD conversion (QY x Stokes)": 0.80, "backlight to QD apertures": 0.70,
         "MEMS shutter open aperture": 0.60, "cover glass": 0.96, "LED driver": 0.90}
eta_opt = 1.0
for k, v in chain.items(): eta_opt *= v
LER = 300.0                      # lm per optical W, narrow RGB primaries at D65 (estimate)
eta = eta_opt*LER
print("chain %.3f -> %.0f lm/W ; LCD reference ~20 lm/W (polariser + colour filter)" % (eta_opt, eta))
GAIN = 1.5                       # MLA forward gain vs Lambertian, wide mode (estimate)
def area(diag_in):
    d = diag_in*0.0254; return (d*16/math.hypot(16,10))*(d*10/math.hypot(16,10))
def light(diag, nits, apl, z, r=0.0, gain=GAIN, e=eta):
    f = apl + (z-apl)*(1-r)
    return math.pi*nits*area(diag)*f/gain/e
RES = {"16K 15360x9600": 15360*9600, "8K 7680x4800": 7680*4800, "4K 3840x2400": 3840*2400}
def refresh(px, hz_eq, ew): return px*6*hz_eq*ew
cases = [("office, light docs", 200, 0.40, 0.90, 3.0, 1),
         ("office, dark mode", 200, 0.20, 0.70, 3.0, 1),
         ("video full screen 24 fps", 300, 0.25, 0.45, 24.0, 4),
         ("static (0 Hz)", 200, 0.40, 0.90, 0.0, 1)]
for diag in (16, 14):
    print("%d in: area %.4f m2 ; full white 300 nit light %.2f W" % (diag, area(diag), light(diag, 300, 1, 1)))
    for res, px in RES.items():
        for name, nits, apl, z, hz, nrw in cases:
            base = light(diag, nits, apl, z) + refresh(px, hz, 50e-12) + 0.10
            # routes: recycling r=0.5, 15 pJ low-swing + charge share, native-res write (4K source), AM zone drive 30 mW + Meridian 20 mW
            nrw_f = 1 if px <= RES["4K 3840x2400"] else (nrw if res.startswith("16K") else min(nrw, 2))
            rt = light(diag, nits, apl, z, r=0.5) + refresh(px, hz, 15e-12)/nrw_f + 0.05
            print("  %-15s %-26s base %.2f W (light %.2f, refresh %.3f) ; routes %.2f W ; + narrow mode gain 2: %.2f W"
                  % (res, name, base, light(diag, nits, apl, z), refresh(px, hz, 50e-12), rt,
                     rt - light(diag, nits, apl, z, r=0.5) + light(diag, nits, apl, z, r=0.5, gain=2.0)))
px16 = RES["16K 15360x9600"]
print("16K full-screen refresh at 1200 Hz: %.1f W at 50 pJ, %.1f W at 15 pJ, %.2f W at round-2's 1 pJ"
      % (refresh(px16, 1200, 50e-12), refresh(px16, 1200, 15e-12), refresh(px16, 1200, 1e-12)))
print("FRC at 250 kHz, 10%% of subpixels toggling, 15 pJ: %.0f W (so FRC stays off for SDR)" % (px16*6*0.1*250e3*15e-12))
print("discrete LED driver quiescent 16,384 channels x 20 uW = %.0f mW" % (16384*20e-6*1e3))

# =====================================================================
# Round 9: laptop panel day energy, ambient-adaptive nits, 16K full-motion
# drive by rate (C15 context). PROPOSED, estimates as in round 8.
# =====================================================================
print("\n=== ROUND 9 ===")
day = [("office light docs", 5, 200, 0.40, 0.90, 3.0, 1), ("office dark mode", 1, 200, 0.20, 0.70, 3.0, 1),
       ("video 24 fps", 2, 300, 0.25, 0.45, 24.0, 4)]
for res in ("16K 15360x9600", "4K 3840x2400"):
    px = RES[res]
    b = r = 0.0
    for name, hrs, nits, apl, z, hz, nrw in day:
        b += hrs*(light(16, nits, apl, z) + refresh(px, hz, 50e-12) + 0.10)
        f = nrw if res.startswith("16K") else 1
        r += hrs*(light(16, nits, apl, z, r=0.5) + refresh(px, hz, 15e-12)/f + 0.05)
    print("16in %s 8-h day (5 h docs, 1 h dark, 2 h video): baseline %.2f Wh, routes %.2f Wh, avg %.2f / %.2f W" % (res, b, r, b/8, r/8))
for lux, nits in ((50, 100), (300, 200), (500, 250), (1000, 350)):
    print("ambient %4d lux -> %d nits: office docs light (routes) %.2f W" % (lux, nits, light(16, nits, 0.40, 0.90, r=0.5)))
px = RES["16K 15360x9600"]
for hz in (60, 120, 240, 480, 1200):
    print("16K full-motion drive at %4d Hz: %.1f W at 15 pJ, %.1f W at 50 pJ" % (hz, refresh(px, hz, 15e-12), refresh(px, hz, 50e-12)))

# --- D45 Panel Scroll Store (2D Kanvas X9, round 16) -------------------
print("\n--- D45 scroll store ---")
px4 = 3840*2400; hz = 1000
link_full = 82.9e9*4e-12; link_ss = 6.8e9*4e-12; store = 82.9e9*0.5e-12
drive = refresh(px4, hz, 15e-12)
print("4K 1 kHz scroll: link %.0f -> %.0f mW (4 pJ/bit), store read %.0f mW, panel drive %.0f mW at 15 pJ (unchanged)"
      % (link_full*1e3, link_ss*1e3, store*1e3, drive*1e3))
print("  total %.2f W -> %.2f W (%.2fx)" % (link_full+drive, link_ss+store+drive, (link_full+drive)/(link_ss+store+drive)))
for mb in (2, 11):
    print("  store %d MB retention at 10 pW/bit: %.2f mW (power-gated when not scrolling)" % (mb, mb*8e6*10e-12*1e3))

# =====================================================================
# Round 10: panel drive energy per frame, agreed basis with 2D Kanvas.
# Basis: writes = damaged pixels x subpixels actually driven.
#   SDR (Puretone white from RGB layer, MCY shutters parked, P8): 3 writes/px
#   wide-gamut / HDR using both layers: 6 writes/px
# Energy per write: 15 pJ route (P5), 50 pJ baseline. Round 2's 1 pJ retired.
# =====================================================================
print("\n=== ROUND 10 ===")
for name, w, h in (("4K 3840x2160", 3840, 2160), ("4K laptop 3840x2400", 3840, 2400), ("16K 15360x9600", 15360, 9600)):
    for wp in (3, 6):
        for e in (15e-12, 50e-12):
            print("  %-20s %d writes/px %2.0f pJ: full frame %7.1f uJ ; at 1 kHz %.2f W"
                  % (name, wp, e*1e12, w*h*wp*e*1e6, w*h*wp*e*1e3))
print("2DKR's ~50 uJ per 4K frame = %.2f pJ per subpixel at 6 writes (round 2's 1 pJ basis)" % (50e-6/(3840*2160*6)*1e12))
d = 3840*2400*3*1000*15e-12
print("D45 at SDR basis: link 332 + drive %.0f mW = %.0f mW -> 27 + 41 + %.0f = %.0f mW (%.2fx)"
      % (d*1e3, 332+d*1e3, d*1e3, 68+d*1e3, (332+d*1e3)/(68+d*1e3)))

# --- Round 10b: round 8 laptop totals restated on the 3-write SDR basis --
print("\n--- laptop totals, SDR 3 writes/px ---")
def refresh3(px, hz, ew): return px*3*hz*ew
for diag in (16, 14):
    for res in ("16K 15360x9600", "8K 7680x4800", "4K 3840x2400"):
        px = RES[res]
        for name, nits, apl, z, hz, nrw in cases:
            base = light(diag, nits, apl, z) + refresh3(px, hz, 50e-12) + 0.10
            nrw_f = 1 if px <= RES["4K 3840x2400"] else (nrw if res.startswith("16K") else min(nrw, 2))
            rt = light(diag, nits, apl, z, r=0.5) + refresh3(px, hz, 15e-12)/nrw_f + 0.05
            nm = rt - light(diag, nits, apl, z, r=0.5) + light(diag, nits, apl, z, r=0.5, gain=2.0)
            print("  %d in %-15s %-26s base %.2f W ; routes %.2f W ; + narrow %.2f W" % (diag, res, name, base, rt, nm))
    for res in ("16K 15360x9600", "4K 3840x2400"):
        px = RES[res]; b = r = 0.0
        for name, hrs, nits, apl, z, hz, nrw in day:
            b += hrs*(light(diag, nits, apl, z) + refresh3(px, hz, 50e-12) + 0.10)
            f = nrw if res.startswith("16K") else 1
            r += hrs*(light(diag, nits, apl, z, r=0.5) + refresh3(px, hz, 15e-12)/f + 0.05)
        print("  %d in %s 8-h day: baseline %.2f Wh, routes %.2f Wh (avg %.2f / %.2f W)" % (diag, res, b, r, b/8, r/8))

# =====================================================================
# Round 12: 16K@1200 full-motion SDR panel drive under 3 W (C15 route).
# Panel 15360 x 9600, 16:10. Base: 15 pJ per write at random-data average
# (column energy C*V*|dV|, random mean |dV| = 1/3 FS), 3 writes per SDR px.
# =====================================================================
print("\n=== ROUND 12 ===")
W, H, HZ = 15360, 9600, 1200
base = W*H*3*HZ*15e-12
print("base 16K@1200 SDR drive (15360x9600, 16:10): %.2f W ; line time %.1f ns" % (base, 1/HZ/H*1e9))
# measured row-to-row coherence on two 1920x1080 Blender renders in repo (toolbox die-render):
meas = {"hero_preview_1920": 0.042, "closeup_preview": 0.122}
coh = 0.20                                    # design factor, >= 1.6x the worst measured
print("measured coherence factor (mean |dV| / random): %s ; design %.2f" % (meas, coh))
gate = 92160*1e-15*15**2*H*HZ                 # row line: 92,160 crossings x 1 fF, 15 V IGZO gate swing (estimates)
print("gate lines: %.1f nJ per row -> %.2f W at 1200 Hz" % (92160*1e-15*15**2*1e9, gate))
steps = [("B row-to-row coherence (content)", coh), ("E dual-ended split columns (half C, 2x line time)", 0.5),
         ("A charge recycling on the residual swing", 0.7), ("D skip unchanged blocks (segmented gates, typical game)", 0.7)]
p = base
for name, f in steps:
    p *= f
    print("  after %-55s x%.2f -> %.2f W" % (name, f, p))
print("typical total incl. gate: %.2f W" % (p+gate))
worst = base*0.5*0.7
print("noise-like content (coherence 1.0, no block skip): %.2f W + gate %.2f = %.2f W" % (worst, gate, worst+gate))
print("  HWTD rate pick to hold 3.0 W on noise content: %.0f Hz" % (HZ*(3.0-gate)/worst))
for fps in (240, 480, 720, 1200):
    print("  rendered %4d fps (held between frames, XS1): typical %.2f W, noise %.2f W" % (fps, p*fps/HZ+gate*fps/HZ, worst*fps/HZ+gate*fps/HZ))
print("E' 8 in-panel column segments: line time %.0f ns, column C /8" % (1/HZ/H*1e9*8))

# =====================================================================
# REPORT (final consolidation): figures restated on current bases.
# Width default 15360 x 9600 (C1 proposed default).
# =====================================================================
print("\n=== REPORT ===")
W, H = 15360, 9600
ka6 = W*H*6*15e-12/1000.0
print("keep-alive at 1,000 s, 6 writes x 15 pJ: %.1f uW ; static refresh side = TCON Deep 40 uW + keep-alive = %.0f uW" % (ka6*1e6, 40+ka6*1e6))
print("96-bit = 6 x 16-bit channels: %d bits ; panel-native 6 x 10 = %d bits" % (6*16, 6*10))
print("16K@1200 at 15360: 96-bit %.2f Tbps, 60-bit %.2f Tbps ; PCIe 6.0 x48 3.072 Tbps -> ratio %.2f:1 / %.2f:1"
      % (W*H*1200*96/1e12, W*H*1200*60/1e12, W*H*1200*96/3.072e12, W*H*1200*60/3.072e12))
print("D17 margin at 15360: %.2fx" % (28.7e12/(W*H*1200*96)))
vr = 2*7680*4320*1200
print("C9 stereo 2x8K@1200: 96-bit %.2f, 60-bit %.2f Tbps -> on PCIe 6.0 x48 needs %.2f:1 (lossless-first)" % (vr*96/1e12, vr*60/1e12, vr*60/3.072e12))
area = {"damage tracker + bitmap (D1/D18)": 0.12, "replay buffers, 5 x 4K external, with ECC (D12/D29)": 0.58,
        "plane cores (D3)": 0.80, "zone hints (D19)": 0.05, "counters/hooks/genlock (D10/D21)": 0.02,
        "telemetry sensors (D7/D20)": 0.02, "gamut fold LUTs (D32)": 0.23, "writeback DMA (D36)": 0.05,
        "1D LUTs (D37)": 0.06, "gain/aging maps (D38)": 0.083, "twin timing PLL (D28)": 0.04,
        "MIP scalers (D42)": 0.15, "DSC encoders, 5 external outputs (D39, estimate 0.03 each)": 0.15}
tot = sum(area.values())
for k, v in area.items(): print("  %-58s %.3f mm2" % (k, v))
print("V2 additions total %.2f mm2 = %.1f%% of V1's 4.2 x 4.8 = %.1f mm2 box" % (tot, tot/20.16*100, 20.16))
# --- Review challenges (REPORT) ----------------------------------------
print("\n--- review challenges ---")
L6 = 48*64e9
for name, bits, ratio in (("96-bit raw", 96, 1), ("iDP-Pack 60-bit lossless", 60, 1), ("iDP-Pack + coding 3.46:1", 60, 3.46)):
    fb = W*H*bits/ratio
    print("game scanout 15360x9600 %-26s frame %.2f Gbit, scan %.3f ms, band slot %.2f us" % (name, fb/1e9, max(fb/L6, 1/1200)*1e3, max(fb/L6, 1/1200)/128*1e6))
# keep-alive energy at 85 C, 180 s
full6 = W*H*6*15e-12
print("keep-alive full rewrite (6 writes, 15 pJ, random-data upper bound) %.1f mJ ; every 180 s = %.0f uW ; every 1,000 s = %.1f uW ; with coherence 0.2: %.0f uW at 180 s"
      % (full6*1e3, full6/180*1e6, full6/1000*1e6, full6*0.2/180*1e6))
print("keep-alive step: <= 0.5 LSB of 10-bit = %.3f%% of code range ; rewrite rate %.4f Hz" % (0.5/1023*100, 1/180))
# 16K@120 game
fps = 120
drv_typ = W*H*3*fps*15e-12*0.2*0.5*0.7*0.7 + 0.24*fps/1200
drv_noise = W*H*3*fps*15e-12*0.5*0.7 + 0.24*fps/1200
comp = W*H*2*fps*5.6e-12
for name, bits, ratio, pj in (("PCIe 6.0, iDP-Pack lossless", 60, 1, 4e-12), ("PCIe 6.0, iDP-Pack + 3.46:1", 60, 3.46, 4e-12),
                              ("iDP-Light 96-bit raw", 96, 1, 0.5e-12)):
    rate = W*H*bits/ratio*fps
    print("16K@120 game link %-28s %.2f Tbps -> %.2f W" % (name, rate/1e12, rate*pj))
print("16K@120 drive typical %.3f W, noise %.2f W ; compose 2 planes at 5.6 pJ %.2f W ; Quick Scan saves %.1f ms vs classic" % (drv_typ, drv_noise, comp, (1/120-1/1200)*1e3))
print("16K@1200 link: 60-bit coded to fill x48 = 3.07 Tbps x 4 pJ = %.1f W (2-6 pJ: %.1f-%.1f W) ; iDP-Light raw 96-bit %.1f W, VRV2 6:1 %.2f W"
      % (3.072e12*4e-12, 3.072e12*2e-12, 3.072e12*6e-12, W*H*1200*96*0.5e-12, W*H*1200*96/6*0.5e-12))
print("4.78 Tbps = 2 x 8K@1200 at 60-bit (stereo VR), not 16K")
for name, rows, hz in (("8K120 oxide 1G1D (SID 2019)", 4320, 120), ("16K@1200 single-ended", 9600, 1200), ("E dual-ended halves", 4800, 1200), ("E' 8 segments", 1200, 1200), ("16 segments", 600, 1200)):
    print("line time %-30s %.3f us" % (name, 1/(rows*hz)*1e6))

# ============================================================
print("\n=== ROUND 15: link bracket, 16K@120 bit cuts, the 0.833 ms path, hub ledger ===")
W15, H15 = 15360, 9600
PX15 = W15 * H15
# Published energy per bit (sources in README round 15)
E_SRC = [
    ("112G DSP PAM-4 transceiver, 5nm, ISSCC 2023 (switch, long reach)", 4.63),
    ("112G PAM-4/NRZ transceiver, 280 mW, 5nm (low-power IO)", 280e-3 / 112e9 * 1e12),
    ("UCIe 1.0 standard package target", 0.5),
    ("UCIe 1.0 advanced package target", 0.25),
]
for n, e in E_SRC:
    print("  %-66s %.2f pJ/bit" % (n, e))
def tbps(hz, bits, ratio=1.0, frac=1.0):
    return PX15 * bits * hz * frac / ratio / 1e12
steps = [
    ("96-bit raw", tbps(120, 96)),
    ("iDP-Pack 60-bit", tbps(120, 60)),
    ("+ DSC-class 3:1 visually lossless", tbps(120, 60, 3.0)),
    ("+ unchanged blocks held in panel (x0.7, game)", tbps(120, 60, 3.0, 0.7)),
    ("+ foveated scan-out (gaze panels only, x0.156)", tbps(120, 60, 3.0, 0.7 * 0.156)),
]
print("16K@120 link power by cut, at 4.63 / 2.5 / 0.5 / 0.25 pJ/bit:")
for n, t in steps:
    print("  %-48s %.3f Tbps -> %5.2f / %5.2f / %5.3f / %5.3f W" % (n, t, t * 4.63, t * 2.5, t * 0.5, t * 0.25))
print("  foveation fraction: 5%% full + 25%% at 1/4 + 70%% at 1/16 = %.3f (estimate)" % (0.05 + 0.25 / 4 + 0.70 / 16))
print("  desktop, 5%% of blocks damaged per frame, 3:1: %.4f Tbps -> %.1f mW at 2.5 pJ" % (tbps(120, 60, 3.0, 0.05), tbps(120, 60, 3.0, 0.05) * 2.5e3))
# Which path makes 0.833 ms (1/1200 s) for a full-change 16K frame
T = 1 / 1200
need60 = PX15 * 60 / T / 1e12
need96 = PX15 * 96 / T / 1e12
print("0.833 ms needs %.2f Tbps at 60-bit, %.2f Tbps at 96-bit" % (need60, need96))
for n, cap in [("PCIe 6.0 x48", 3.072), ("PCIe 7.0 x48", 6.144), ("iDP-Light 2 fibres", 28.7)]:
    print("  %-20s %.2f Tbps: needs %.2f:1 at 60-bit ; at 3:1 full-change scan = %.3f ms" % (n, cap, need60 / cap, PX15 * 60 / 3 / (cap * 1e12) * 1e3))
print("  PCIe 6.0 at 3:1 makes 0.833 ms when unchanged blocks >= %.0f%%" % ((1 - 3.072 / (need60 / 3)) * 100))
f_bits = PX15 * 60 / 3.46
for n, e in [("4.63 pJ", 4.63), ("4 pJ", 4.0), ("2.5 pJ", 2.5)]:
    print("  PCIe 6.0 path, 3.46:1, %s: %.2f W at 120 fps, burst %.1f W for the 0.833 ms scan" % (n, f_bits * 120 * e * 1e-12, 3.072e12 * e * 1e-12))
print("  iDP-Light path, raw 96-bit, 0.5 pJ: %.2f W at 120 fps, burst %.1f W during the scan" % (PX15 * 96 * 120 * 0.5e-12, need96 * 1e12 * 0.5e-12))
# Hub ledger tie-in
full6 = PX15 * 6 * 15e-12
full3 = PX15 * 3 * 15e-12
k4 = 3840 * 2400 * 3 * 15e-12
print("hub ledger, panel at 0 Hz: TCON Deep 40 uW + keep-alive %.1f uW (<=60 C, 1,000 s) / %.0f uW (85 C, 180 s) / %.0f uW (85 C, coherence 0.2)" % (full6 / 1000 * 1e6, full6 / 180 * 1e6, full6 * 0.2 / 180 * 1e6))
print("  panel refresh side 53 / 114 / 55 uW vs U7 deep idle 4.6-13.7 mW -> %.1f-%.1f%% at worst" % (0.114 / 13.7 * 100, 0.114 / 4.6 * 100))
print("  what refresh on demand saves vs 60 Hz self-refresh on a static screen: 16K %.0f mW, 4K (3840x2400) %.1f mW (SDR, 15 pJ)" % (full3 * 60 * 1e3, k4 * 60 * 1e3))
print("  70 Wh, 16K static screen, light 0.47 W: refresh at 60 Hz would cost %.0f h of %.0f h" % (70 / 0.47 - 70 / (0.47 + full3 * 60), 70 / 0.47))

# ============================================================
print("\n=== ROUND 16: V1 SKU audit (Francis rejected the earlier pitch, Dec 18) ===")
# V1 SKU pages, Display Engine rows (Intel/Eventide/SKU/*/index.html)
# SUPERSEDED by ROUND 17: the SKU pages were generated; the family pages win (Francis, Dec 18).
# The per-panel figures below stay valid as panel classes; the SKU names and PCIe 7.0 do not.
TIERS = [
    ("Tier 1: Atom, Atom Ultra, Core 500, Core i500, Core Ultra U/V/H", 2, 5120, 2880, 240, "PCIe 6.0", 3.072),
    ("Tier 2: Core Ultra HX, Xeon 7 HX, Xeon 9 598HK", 4, 7680, 4320, 480, "PCIe 6.0", 3.072),
    ("Tier 3: Xeon 9 597HX, 599HKX", 6, 15360, 9600, 1200, "PCIe 7.0", 6.144),
]
for n, d, w, h, hz, link, cap in TIERS:
    px = w * h
    raw = px * 96 * hz / 1e12
    scan = 1e3 / hz
    band = 64 / (h * hz) * 1e6 if h < 9600 else 75 / (h * hz) * 1e6
    share = 10 + 7.2 + band + 4
    echo = 0.14 - 0.029 + share / 1e3
    selfref = px * 3 * 15e-12 * 60 * 1e3
    print("%s: %d displays, %dx%d@%d, %s" % (n, d, w, h, hz, link))
    print("   96-bit full motion %.2f Tbps (link %.2f Tbps, %.0f%% of link) ; Quick Scan %.3f ms ; row time %.3f us" % (raw, cap, raw / cap * 100, scan, 1e6 / (h * hz)))
    print("   keypress display share %.1f us (band slot %.1f us) ; echo path %.3f ms ; through app %.3f-%.3f ms" % (share, band, echo, echo + 0.11, echo + 0.15))
    print("   refresh on demand saves vs 60 Hz self-refresh on a static screen: %.1f mW (SDR, 15 pJ)" % selfref)
# Tier 3 on its own SKU link (PCIe 7.0 x48 = 6.144 Tbps)
P = 15360 * 9600
for n, b in [("96-bit raw", 96), ("iDP-Pack 60-bit", 60)]:
    print("tier 3 game scan-out on PCIe 7.0, %-16s %.3f ms" % (n, P * b / 6.144e12 * 1e3))
print("tier 3: 0.833 ms needs %.2f:1 at 60-bit on PCIe 7.0 ; full-motion 1200 Hz link filled 6.144 Tbps x 2.5-4.63 pJ = %.1f-%.1f W (4 pJ %.1f W) ; at 3.46:1 %.1f W at 4 pJ" % (P*60*1200/6.144e12, 6.144*2.5, 6.144*4.63, 6.144*4, P*60*1200/3.46/1e12*4))
print("tier 3 stereo 2x8K@1200: 60-bit 4.78 Tbps fits PCIe 7.0 raw ; 96-bit 7.64 Tbps needs %.2f:1" % (7.64/6.144))
# Memory for Compressed Hold (E3): Kache Kore present on Core 500, Core i500, Core Ultra, Xeon; Atom has none (LPDDR6X)
for n, pj in [("Kache Kore (Core 500, i500, Ultra, Xeon)", 0.4), ("LPDDR6X (Atom, Atom Ultra; no Kache Kore)", 5.0)]:
    print("E3 hold re-read, 4K 8.3 MB at 48 Hz, %-44s %.1f mW" % (n, 8.3e6 * 8 * 48 * pj * 1e-12 * 1e3))

# ============================================================
print("\n=== ROUND 17: family pages win over generated SKU pages (Francis, Dec 18) ===")
# V1 family pages (Intel/Eventide/Family/*/index.html) set no display count, resolution, rate or link.
# So figures go by PANEL CLASS; the link is the Display page's iDP 1.0 over PCIe 6.0 x16x3 (C4).
L6 = 3.072e12
for n, w, h, hz in [("5K @ 240 Hz", 5120, 2880, 240), ("8K @ 480 Hz", 7680, 4320, 480), ("16K @ 1200 Hz", 15360, 9600, 1200)]:
    px = w * h
    print("%-14s full-motion 60-bit %.2f Tbps = %.0f%% of PCIe 6.0 x48 ; scan %.3f ms" % (n, px * 60 * hz / 1e12, px * 60 * hz / L6 * 100, 1e3 / hz))
P = 15360 * 9600
print("16K on PCIe 6.0: raw 96-bit %.3f ms, 60-bit %.3f ms ; 0.833 ms needs %.2f:1" % (P*96/L6*1e3, P*60/L6*1e3, P*60*1200/L6))
print("C9 stereo 2x8K@1200: 60-bit 4.78 Tbps needs %.2f:1 on PCIe 6.0 ; raw 96-bit 7.64 Tbps fits iDP-Light (28.7 Tbps)" % (4.78e12 / L6))
print("Family facts used: Atom/Atom Ultra LPDDR6X, no Kache Kore, LPNPU only ; Core 500 ZAM, LPNPU + low-power HNPU ;")
print("  Core i500 DDR6, no NPU, no LP Island ; Core Ultra ZAM (+DDR6), HNPU + LPNPU ; Xeon Kache Kore named. E3 hold copy:")
print("  Kache Kore where present (1.3 mW at 4K 48 Hz), else main memory (LPDDR6X 15.9 mW).")

# ============================================================
print("\n=== ROUND 18: Francis's decisions (Dec 18) ===")
# Decided: C1 15360x9600 ; C4 PCIe 6.0 x16x3 + iDP-Pack + coding ; D17 iDP-Light added as the 16K option ;
# C15/C17 split columns ; C11 every family can drive 16K@1200 ; Panel Replay required for Xe-sync certification ;
# D32 Gamut Fold DROPPED (RGB outputs use a native RGB-only mode).
area18 = dict(area)
area18.pop("gamut fold LUTs (D32)")
t18 = sum(area18.values())
print("V2 additions without D32: %.2f mm2 = %.1f%% of the 20.2 mm2 box" % (t18, t18 / 20.16 * 100))
ka = 15360 * 9600 * 6 * 15e-12  # both layers, random-data upper bound (as round 2-12)
print("headline sub-line check: tile 0 W ; panel refresh side 40 uW TCON + %.0f uW keep-alive (<=60 C, every 1,000 s) = %.0f uW ; 85 C (every 180 s) %.0f uW ; wake 40 us Hot / 115 us Deep"
      % (ka / 1000 * 1e6, 40 + ka / 1000 * 1e6, 40 + ka / 180 * 1e6))

# ============================================================
print("\n=== ROUND 19: hold and drive recomputed on V1's real XCD-LED (MEMS shutters, not IGZO) ===")
# V1 XCD-LED: "MEMS Micro-Shutter Array — 16K Native ... Operates per-pixel"; drive circuits on 06E,
# "<0.3nA/um gate leakage", "Sub-uW idle per shutter cluster", "consume essentially zero power when shutters are held open".
# Shutters read as analog light valves holding their level (binary PWM at 250 kHz would cost ~18 W on a static screen).
NP = 15360 * 9600
print("shutters (per pixel): %.1f M" % (NP / 1e6))
print("hold, leakage estimate 0.3 nA/um x 0.1 um x 1 V per shutter: %.1f mW" % (NP * 0.3e-9 * 0.1 * 1 * 1e3))
for n, lab in [(8192, "cluster = backlight zone (128x64)"), (30720, "cluster = 64x75 block")]:
    print("hold, V1 bound <1 uW per cluster, %s: < %.1f mW" % (lab, n * 1e-6 * 1e3))
print("binary PWM at 250 kHz (rejected reading): %.0f W on a static screen at 1 pJ, half toggling" % (NP * 250e3 * 0.5 * 1e-12))
for C, V in [(5e-15, 5), (10e-15, 10), (20e-15, 15)]:
    E = C * V * V
    print("shutter write C %2.0f fF, %2d V: %.3f pJ ; 16K full-motion 1200 Hz drive %.3f W" % (C * 1e15, V, E * 1e12, NP * 1200 * E))
print("line time: 06E drivers per cluster address shutters in parallel; a 64x75 cluster has 833 us per frame at 1200 Hz (11 us per 64-shutter row)")
print("switching: 250 kHz native implies <= 4 us; ILCE-0 MEMSLV says <0.4 ms -> wake %.0f us, keypress %.2f ms if 0.4 ms applies" % (40 - 4 + 400, 0.14 - 0.004 + 0.4))
