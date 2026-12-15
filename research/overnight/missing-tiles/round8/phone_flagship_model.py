"""Round 8: phone-flagship lens on camera / display / audio. All numbers are
estimates (A = my assumption, G = grounded public figure). Proposed only."""
G=1e9
print("== CAMERA ingest (per sensor) ==")
cases={ # name: (Mpix, fps, bits)
 "200MP full-res burst (S26U/FindX9Pro tele class)":(200,10,10),
 "48MP full-res ZSL (iPhone 17 Pro class)":(48,30,10),
 "12MP binned 4K120 video":(12.6,120,10),
 "front 18MP @30 (Dual Capture)":(18,30,10)}
tot=0
for k,(mp,f,b) in cases.items():
    r=mp*1e6*f*b/G; tot+=r; print(f"{k}: {r:.1f} Gbps")
print(f"4-stream worst case concurrency ~{tot:.0f} Gbps (A: all at once)")
cphy_trio=8*2.28   # Gsps * bits/symbol (MIPI C-PHY 2.x class, G-ish)
print(f"C-PHY trio ~{cphy_trio:.1f} Gbps -> {tot/cphy_trio:.1f} trios; 3-trio port = {3*cphy_trio:.0f} Gbps")
pj_cphy=1.5e-12  # A: receive-side energy/bit
print(f"Rx PHY power at {tot:.0f} Gbps @1.5 pJ/b: {tot*G*pj_cphy*1e3:.0f} mW")
print()
print("== ZSL ring in IPU's V1 256 MB SRAM ==")
for mp in (12,48,200):
    fb=mp*1e6*10/8/1e6
    print(f"{mp} MP RAW10 frame {fb:.0f} MB -> {int(256//fb)} frames in 256 MB")
print()
print("== Neural video denoise (Nightography-class) ==")
for name,px,fps in (("4K60",3840*2160,60),("4K120",3840*2160,120)):
    for kops in (20,50):
        print(f"{name} @{kops} kOP/px: {px*fps*kops*1e3/1e12:.1f} TOPS")
print("V1 LPNPU 88 TOPS <1.5 W -> ~59 TOPS/W; 25 TOPS ~0.42 W (A: linear)")
print()
print("== DISPLAY link for a phone panel ==")
w,h,hz,bpp=2868,1320,120,30
r=w*h*hz*bpp/G; print(f"6.3in 2868x1320@120 30bpp: {r:.1f} Gbps (DSC 3:1 -> {r/3:.1f})")
pcie6_lane=64  # GT/s
for lanes in (16,1):
    print(f"PCIe6 x{lanes}: {pcie6_lane*lanes} Gbps raw")
pj_pcie=4e-12; pj_mipi=1.5e-12  # A, active
print(f"Link power at {r:.1f} Gbps: PCIe6-class {r*G*pj_pcie*1e3:.0f} mW vs MIPI-class {r*G*pj_mipi*1e3:.0f} mW (A pJ/b)")
print(f"But x16 lane idle/L0s floor, A 5 mW/lane -> x16 {16*5} mW vs x1 5 mW")
print()
print("== Always-on display at 1 Hz with panel self-refresh ==")
p_2dkr_static=0.1   # V1: <0.1 W static desktop
p_wake=0.3; t_wake=0.010; per_min=1  # A: 2DKR+DE active 0.3 W for 10 ms once a minute
avg=p_wake*t_wake*per_min/60
print(f"V1 static path (2DKR <0.1 W) worst: 100 mW; PSR+1/min refresh: {avg*1e6:.0f} uW SoC side")
wh=18.5
print(f"18.5 Wh: 100 mW -> {wh/0.1:.0f} h; savings vs PH1 budget ~10 mW is decisive")
print()
print("== AUDIO capture path ==")
mics,fs=4,48000
macs=mics*fs*256  # 256-tap beamformer per mic (A)
print(f"4-mic 256-tap beamform: {macs/1e6:.0f} MMAC/s -> ~{macs*2e-12*1e3:.2f} mW at 2 pJ/MAC (A)")
print("Wind/voice-isolation NN on GNA: V1 GNA active 45 mW (G-V1)")
print("FOA ambisonic encode (4ch): trivial matrix, <0.1 mW (A)")
print()
print("== HAPTICS waveform engine ==")
fs_h=8000; print(f"8 kHz haptic stream + audio-sync: {fs_h*64/1e6:.2f} MMAC/s, ~0 mW; area <0.05 mm2 on 14A-E (A)")
