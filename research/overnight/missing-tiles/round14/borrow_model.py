"""Round 14 cross-NewGen borrow pass: back-of-envelope numbers.
All inputs are quoted from NewGen pages on main (read-only) or V1 Eventide pages,
except where marked ASSUMPTION."""
G=1e9; T=1e12
# ---- Link: V1 iDP 1.0 = PCIe 6.0 x16x3, V1 Display tile: "768 Gbps aggregate theoretical peak"
link=768*G
print("== XB2: XCD-LED input (AV2 over eDP 2.5 over PCIe 6.0 x16x3)")
w,h=15360,9600; hz=125_000; bpc=10; ch=3   # XCD-LED: "16K @ 125 kHz @ 10-bit"; AV2 carries a 3-ch frame, Meridian splits to 6 primaries
raw=w*h*hz*bpc*ch   # 15360 x 9600 px x 125,000 Hz x 10 bit x 3 ch (XCD-LED page figures)
print(f" raw 16K@125kHz 10-bit 3ch = {raw/T:,.0f} Tbps -> needs {raw/link:,.0f}:1 average over 768 Gbps")
for content_hz in (240,1200):     # V1 iDP max refresh 1200 Hz; ASSUMPTION renderer delivers new frames at this rate
    new=w*h*content_hz*bpc*ch
    print(f" if only {content_hz} Hz of frames are new: {new/T:.2f} Tbps -> {new/link:.1f}:1 on new frames; repeats coded as skip frames")
skip_bytes=64   # ASSUMPTION: an AV2 all-skip frame + headers ~64 B
print(f" skip-frame overhead at 125 kHz: {hz*skip_bytes*8/G:.3f} Gbps (negligible)")
print(" -> feasible only as a temporal-redundancy encoder: <=7:1 on changed frames (visually-lossless class), skip the rest")
print("== XB1: CRT-VR Puretone + Skip-Scan feeder")
bits_dot=6*10   # RGBMCY 10-bit per dot (ASSUMPTION)
dots_s=link/bits_dot
print(f" link carries {dots_s/G:.1f} G visited dots/s at 60 b/dot ({dots_s/2/G:.1f} G per eye)")
full_eye=24000*24000   # ASSUMPTION square 24K per eye (project memory: 22-24K per eye)
for hzv in (226,800,2400):
    per=dots_s/2/hzv
    print(f"  {hzv:>5} Hz: {per/1e6:6.1f} M dots/eye/frame = {per/full_eye*100:5.2f}% of a 24K x 24K field")
ops_dot=30   # ASSUMPTION tetrahedral 3D-LUT interp + recruitment clamp
print(f" Puretone LUT mapping at link-max dot rate: {dots_s*ops_dot/T:.2f} Tops (tiny vs any GPU; the point is a hard deadline, not throughput)")
lut=33**3*6*2
print(f" 33^3 x 6-ch x 16-bit LUT = {lut/1024:.0f} KB SRAM")
print("== XB4: alpha0 Hexa RAW into IPU 8.2")
px=16384*12288; bytes_px=6*2
fr=px*bytes_px
print(f" one Hexa RAW frame = {fr/G:.2f} GB; 30 fps = {fr*30/G:.1f} GB/s raw")
tb6=160/8*G; tb6b=240/8*G   # V1: TB6 160 Gbps sym / 240 boost
print(f" V1 TB6 = {tb6/G:.0f} GB/s ({tb6b/G:.0f} boost): live tether at {tb6/fr:.1f} fps ({tb6b/fr:.1f} boost) uncompressed; ~2:1 lossless -> {2*tb6/fr:.1f} fps")
print(f" card import at alpha0 CFexpress ~14 GB/s: {fr/(14*G):.2f} s per frame of data")
print(" demosaic is skipped (all 6 channels per site); 6x6 colour matrix = 36 MAC/px vs Bayer demosaic ~50-200 op/px -> the spectral path is cheaper per pixel")
print("== XB7: wH105 Wi-Fi 7 Direct audio (96 kHz / 24-bit, sub-2 ms)")
br=96000*24*2
print(f" stereo payload {br/1e6:.2f} Mbps; 2 ms budget holds {0.002*96000:.0f} samples/ch per packet window")
