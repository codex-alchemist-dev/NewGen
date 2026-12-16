# Round 34: 2DKR speculation loop vs physical limits (proposed, research only)
# V1: 16 overlay layers, 8K60 per output, ~0.8 W peak (16 layers, 8K, HDR), <1 W active, <0.1 W idle.
px8k=7680*4320; fps=60
def bw(layers,Bpp,cover=1.0): return px8k*fps*layers*Bpp*cover   # bytes/s read
E={"ZAM (1.2 pJ/bit)":1.2e-12,"Kache SRAM tier (~0.1 pJ/bit, assumption)":0.1e-12,"Kache IGZO tier (~0.3 pJ/bit, r82 upper)":0.3e-12}
print("Layer read bandwidth and energy at 8K60 (+ output write 8 B/px once):")
for name,L,Bpp,cov in (("V1 worst: 16 full-screen FP16 layers",16,8,1.0),
                       ("16 full-screen 10-bit (4 B) layers",16,4,1.0),
                       ("typical desktop: 16 layers, 25% avg cover, 4 B",16,4,0.25),
                       ("+ lossless UI compression 2.5x",16,4/2.5,0.25),
                       ("+ damage-only (K4): 5% of lines change per frame",16,4/2.5,0.25*0.05)):
    b=bw(L,Bpp,cov)+px8k*fps*8*(0.05 if "damage" in name else 1)
    s=f"{name:52s} {b/1e9:7.1f} GB/s"
    for en,e in E.items(): s+=f" | {en.split(' (')[0]} {b*8*e:6.3f} W"
    print(s)
# Glass unit line/column buffers (K1): 3 box passes, vertical uses column accumulators
w=7680; print(f"\nK1 vertical box accumulators: {w*4*4*3/1e3:.0f} KB (4 ch x 32-bit x 3 passes) -> SRAM, fine")
# Liquid-Glass refraction: displaced sampling needs a 2D tile cache; displacement <= d px needs 2d+tile lines
for d in (16,64):
    print(f"K1 refraction, max displacement {d:3d} px: {(2*d+32)*w*8/1e6:5.2f} MB line window (FP16) -> {'fits' if (2*d+32)*w*8<4e6 else 'needs Kache'} in a 4 MB local buffer")
# K2 vector text: coverage accumulation per scanline
print(f"K2 per-scanline coverage accumulator: {w*4/1e3:.0f} KB; 8K text at 1 Gglyph-px/s ~ 32 adds/px -> {1e9*32*0.2e-12*1e3:.1f} mW at 0.2 pJ/add")
