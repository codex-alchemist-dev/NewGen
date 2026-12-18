"""IPU V2 (per-tile) calculator. Every number in IPU-V2.md new sections comes from here.
Tags: [S] sourced, [D] derived, [A] estimate made here."""
import math
LANE = 0.6e9                      # px/s per ISP lane (IP-1)
print("== IP-14 Handheld Super-Res 201 MP ==")
base, n = 50.1, 16                # alpha-1 class sensor [S], 16 frames like Sony PSMS [S]
out = base*4                      # 2x linear => 4x pixels [D]
raw_in = base*n
print(f"output {out:.1f} MP; input {raw_in:.1f} Mpx; raw bytes 16-bit {raw_in*2/1000:.2f} GB (Sony ARQ ~2 GB [S])")
e = raw_in*1e6*250e-12 + out*1e6*600e-12          # 250 pJ/px align+merge [A], 600 pJ/px ISP (IP-10)
t = (raw_in+out)*1e6/(4*LANE)
print(f"energy {e:.2f} J; time on 4 lanes {t:.2f} s; capture at 30 fps {n/30:.2f} s")
for mp in (32,48,64):
    print(f"  {mp} MP camera -> {mp*4} MP super-res")
print("== IP-15 Puretone Capture (RGBCMY mosaic) ==")
bayer = 1/3; rgbcmy = (3*(1/3)+3*(2/3))/6
print(f"mean filter transmission Bayer {bayer:.3f}, RGBCMY {rgbcmy:.3f}, gain {rgbcmy/bayer:.2f}x = +{math.log2(rgbcmy/bayer):.2f} stop")
print("== IP-16 Foveated + motion-adaptive ISP (XR, 2 x 9 MP, 120 Hz) ==")
px = 2*9e6*120
full = px*180e-12
frac = 0.05*1 + 0.25*0.5 + 0.70*0.25   # stage1 full, stage2 interlaced, stage3 2x2 [A, CRT-VR stages]
print(f"pixel rate {px/1e9:.2f} Gpx/s; ISP at 180 pJ/px {full*1e3:.0f} mW; foveated fraction {frac:.2f} -> {full*frac*1e3:.0f} mW (-{(1-frac)*100:.0f}%)")
print(f"motion mode all stage 3 (0.25): same ISP power carries {1/0.25:.0f}x frame rate; 2x2 binned readout halves rows -> 8.33/2 = {8.33/2:.2f} ms -> {1000/(8.33/2):.0f} Hz sensor limit")
print("== IP-13 Event Fusion ==")
rgb, epitch_ratio = 35.6, (4.88/1.22)**2      # Sony ISSCC 2023 [S]
print(f"event pixels {rgb/epitch_ratio:.2f} MP (1 per {epitch_ratio:.0f} RGB px); event frame period at 10 kHz {1e3/1e4:.2f} ms")
for rate in (10e6, 100e6, 1e9):
    print(f"  event lane at {rate/1e6:.0f} Mev/s x 50 pJ/ev [A] = {rate*50e-12*1e3:.1f} mW")
print(f"slow motion: 30 fps base -> 960 fps synthesized = x{960/30:.0f}")
m2p = 0.10 + 0.05 + 0.10 + 0.10     # event frame + late warp [A] + display tunnel (V1 <100us) + panel response
print(f"XR motion-to-photon with event late warp: {m2p:.2f} ms (scene content stays 3.39 ms)")
print("== IP-17 Global shutter (round 9 check, sensitivity line corrected) ==")
for conv in (0.5,1.0,2.0):
    base_ = conv + 24e6*16/200e9*1e3 + 0.32 + 0.21
    print(f"  conv {conv}: {base_:.2f} / {base_+0.42:.2f} / {base_+0.83:.2f} ms (+0.5 exp: worst {base_+0.83+0.5:.2f})")
print(f"  max conversion for worst <=5 ms: {5-(1.92+0.32+0.21+0.83+0.5):.2f} ms")
print("== Core i500 1080p30 call path (no NPU, no BionzXR; MFX fallback encode) ==")
px = 1920*1080*30
vf = lambda v: (v/0.45)**2
rx = px*10*6.25e-12                  # round 8 receiver line
isp = px*180e-12*vf(0.25)            # round 8 C1+C2
enc045 = px*2.3e-9*0.7               # call-preset energy reused for MFX fallback encode [A], no ROI (no mask without an NPU)
for lab, enc in (("MFX encode on 06E Vmin 0.25 V", enc045*vf(0.25)), ("MFX encode at 0.45 V reference", enc045)):
    print(f"  {lab}: rx {rx*1e3:.1f} + ISP {isp*1e3:.1f} + seg 0 + encode {enc*1e3:.1f} = {(rx+isp+enc)*1e3:.1f} mW")
