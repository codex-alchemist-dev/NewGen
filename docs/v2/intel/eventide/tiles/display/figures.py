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
