"""Round 16: can the panel shift its own rows while scrolling, so only the revealed strip crosses the panel link?
Inputs from the Display tile README (v2-docs): panel drive 1 pJ per subpixel drive x 6 (D1); electrical panel link 4 pJ/bit
after coding (D27), iDP-Light 0.5 pJ/bit (D17); iDP-Pack 60-bit panel-native pixels (D27) coded 6:1 -> 10 bit/px on the wire.
In-Pixel Hold = IGZO 2T0C gain cell per subpixel (D13). 2DKR/Display plane figures from round 15 (Display 0.5 pJ blend, Kache 5:1).
NOTE: rounds 12-15 used 9.7 fJ/bit for the 2DKR -> Display hop over FOveros 2.0. That is right for that hop; the PANEL link and
panel drive were never in 2DKR's figures (they are the same in every path). They are added here because this round targets them."""
KACHE, HOP = 0.4e-12, 0.0097e-12
W, H = 3840, 2160; SCR = W*H; SUB = 6
WIRE_BITS = 10                        # iDP-Pack 60-bit coded 6:1
LINKS = {"electrical iDP (4 pJ/bit)": 4e-12, "iDP-Light (0.5 pJ/bit)": 0.5e-12}
DRIVE = SCR*SUB*1e-12                 # every pixel changes while scrolling: same in every option
BLEND = 5.6e-12                       # Display PR 624: D3 0.5 pJ is blend-only; 5.6 pJ is like-for-like (X7 settled)
def plane_soc(px, cr=5):              # round 15 plane path: Display reads + blends + hop
    lp = px*1.2
    return lp*BLEND + 0.004*lp/1e12 + lp*12/cr*8*KACHE + px*12*8*HOP
def strip_2dkr(rows): return W*rows*(8e-12+5.6e-12+12/5*8*KACHE)
print(f"panel drive per 4K frame, every option: {DRIVE*1e6:.0f} uJ (not counted below)\n")
print("== A. Shift inside the pixel array (IGZO 2T0C, D13)")
cols = W*SUB; rows_s = H*1000
print(f"  A1 analog copy row to row: a value moves through up to {H} copies in one full-screen scroll. Each charge-share copy")
print(f"     loses accuracy; 10-bit needs < 1/1024 total error, so each copy must be better than {1/1024/H*1e6:.2f} ppm. Not buildable. Rejected.")
adc = 5e-15*1024 + 1e-12        # 10-bit SAR at 5 fJ/step + read-line charge ~1 pJ
print(f"  A2 read every subpixel back (read TFT -> column ADC, 10-bit), rewrite k rows up: {cols:,} column ADCs at {rows_s/1e6:.2f} MS/s each at 1 kHz;")
print(f"     readout {adc*1e12:.1f} pJ per subpixel = {SCR*SUB*adc*1e6:.0f} uJ per 4K frame, on top of the drive.")
print("  A3 SRAM-in-pixel (phones, D13): digital, exact copy; a 60-bit neighbour bus per pixel, ~50 fJ per bit moved:")
print(f"     {SCR*60*50e-15*1e6:.0f} uJ per 4K-equivalent frame; phone 1080x2400: {1080*2400*60*50e-15*1e6:.1f} uJ. Small panels only.\n")
print("== B. Panel Scroll Store in the TCON (PSR2-class panel frame store + a row-origin register, VGA/Amiga hardware-scroll lineage)")
print("   Display sends the scroll surface's new strip and an origin; the TCON drives rows from its store at the origin.")
print("   Fixed/sticky overlays: Display composes those blocks (it has the content under them) and sends them as override blocks.")
F_OV = 0.08                          # overlays (sticky header, fixed elements, cursor) cover ~8% of the screen
for hz in (1000, 120):
    rows = 4320/hz; frames = 2160/4320*hz
    for lname, lpj in LINKS.items():
        r15 = plane_soc(SCR) + SCR*WIRE_BITS*lpj + strip_2dkr(rows)
        for e_t, tname in ((0.4e-12, "store 0.4 pJ/bit"), (1.0e-12, "store 1.0 pJ/bit")):
            soc = plane_soc(SCR*F_OV) + strip_2dkr(rows)
            wire = (SCR*F_OV + W*rows)*WIRE_BITS*lpj
            tcon = SCR*(1-F_OV)*WIRE_BITS*e_t + SCR*0.5e-12          # read store + decode
            ps = soc + wire + tcon
            print(f"  {hz:4} Hz {lname:26} {tname}: round 15 + link {r15*1e6:6.1f} uJ/frame ({r15*frames*1e3:5.1f} mJ/screen)"
                  f" -> Panel Scroll {ps*1e6:6.1f} uJ ({ps*frames*1e3:5.1f} mJ/screen), {r15/ps:3.1f}x; link {wire*1e6:5.1f} uJ, TCON {tcon*1e6:5.1f} uJ")
for cr, tag in ((6, "6:1"), (52.7, "52.7:1 measured median")):
    for screens in (1.1, 2, 3):
        print(f"  store size at 4K, {screens} screens, {tag}: {SCR*60*screens/cr/8/2**20:5.1f} MB")
print(f"  16K: one screen at 6:1 = {16384*9600*60/6/8/2**20:.0f} MB")
print(f"\n  link traffic while scrolling at 1 kHz: full screen {SCR*WIRE_BITS*1000/1e9:.1f} Gbit/s -> strip + 8% overlays {(SCR*F_OV+W*4.32)*WIRE_BITS*1000/1e9:.2f} Gbit/s"
      f" ({1/(F_OV+W*4.32/SCR):.0f}x less); the link can park (D6) between bursts.")

# ---- Reconciled with Display PR 635 (D45): panel drive is 15 pJ per subpixel write (50 pJ baseline), 6 writes per pixel,
# not D1's 1 pJ. Display's 1.29x uses a 3840x2400 panel, store reads at 0.5 pJ/bit and no compositor term; here 3840x2160,
# store 0.4 pJ/bit, compositor included. Whole display path per frame and per screen scrolled, 1 kHz, electrical link.
print("\n== Reconciled with Display D45: whole display path, 4K 1 kHz, electrical link")
paths = {"Druid composes (round 14)": 2214.9e-6 + SCR*WIRE_BITS*4e-12,
         "2DKR composes (round 14)": 160.1e-6 + SCR*WIRE_BITS*4e-12,
         "2DKR + Display plane (round 15)": 140.3e-6 + SCR*WIRE_BITS*4e-12,
         "2DKR + Panel Scroll Store (round 16)": 73.4e-6}
for wpj in (15e-12, 50e-12):
    drv = SCR*SUB*wpj
    print(f"  panel drive {wpj*1e12:.0f} pJ per write: {drv*1e6:.0f} uJ per frame")
    base = paths["2DKR + Display plane (round 15)"] + drv
    for k, v in paths.items():
        print(f"    {k:38} {(v+drv)*1e6:7.0f} uJ/frame  {(v+drv)*500*1e3:7.0f} mJ/screen  store gain vs plane {base/(v+drv):.2f}x")
print(f"  same at 120 Hz (60 frames per screen), drive 15 pJ: store {(73.4e-6+SCR*SUB*15e-12)*60*1e3:.0f} mJ/screen vs 1 kHz {(73.4e-6+SCR*SUB*15e-12)*500*1e3:.0f}")
