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
