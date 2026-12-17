"""Round 10: vector rasteriser, glyph cache (measured), multi-monitor scheduling, accessibility ops.
Glyph data: measure/glyphs.json.gz (Playwright, 1920x1080 @2x, every visible non-space glyph on 14 pages; wikipedia
returned <1k glyphs and is skipped). Run from this folder."""
import gzip, json, math
CLK = 1.25e9

print("== (a) Vector rasteriser: sparse strips in hardware ==")
BND_PX_CLK, SPAN_PX_CLK, SEG_CLK = 4, 8, 1          # boundary coverage, solid span fill, flattened segments per clock per engine
E_BND, E_SPAN = 8.0, 4.0                             # pJ/px (round 6 K2 figure; opaque fill figure)
# GPU compute rasteriser (Vello-style) on Druid, per output pixel: ~50 ops x 1.28 pJ (V1 Druid 22 W / 17.2 TFLOPS)
# + ~8 B output write and ~16 B tile/ptcl traffic through L2 at ~1.5 pJ/B  -> ~100 pJ/px
E_GPU_DRUID = 50*1.28 + 24*1.5
E_GPU_ELEM  = 50*1.28*1.15 + 24*1.5
def shape(name, P, A):
    """P perimeter px, A area px; sparse strips: each boundary crossing occupies a 4x4 tile -> ~4 boundary px per perimeter px"""
    bnd = min(A, 4*P); span = A - bnd
    e_hw = bnd*E_BND + span*E_SPAN
    t_hw = max(bnd/BND_PX_CLK, span/SPAN_PX_CLK, P/SEG_CLK/4)/CLK
    print(f"{name:34} boundary {bnd/A:5.0%}  HW {e_hw/A:4.1f} pJ/px  {t_hw*1e6:7.2f} us/engine   GPU Druid {E_GPU_DRUID:.0f} pJ/px  ratio {E_GPU_DRUID/(e_hw/A):4.1f}x")
for name,r in [("icon circle 48 px",24),("avatar circle 160 px",80)]:
    shape(name, 2*math.pi*r, math.pi*r*r)
shape("rounded-rect button 400x96", 2*(400+96), 400*96)
shape("card 1200x800 rounded", 2*(1200+800), 1200*800)
shape("full-screen 4K SVG, 20k px edges", 20000, 3840*2160)
print(f"peak: boundary {BND_PX_CLK*CLK/1e9:.0f} Gpx/s, spans {SPAN_PX_CLK*CLK/1e9:.0f} Gpx/s, {SEG_CLK*CLK/1e9:.2f} G segments/s per engine")
print(f"4K full-screen vector redraw: {3840*2160/(SPAN_PX_CLK*CLK)*1e3:.2f} ms/engine (span-bound); X9 has 4 engines")

print("\n== (b) Glyph cache, measured on real pages ==")
d = json.load(gzip.open('measure/glyphs.json.gz'))
size = lambda f: float(f.split('|')[-1].replace('px',''))
kb = lambda s: 4.6*(s/18.67)**2                      # 4.6 KB per glyph-phase at 14 pt (18.67 CSS px) x2, scales with area
seen=set(); T=[0,0,0]
print(f"{'page':16}{'glyphs':>8}{'unique':>7}{'page hit':>9}{'1st screen':>11}{'uniq':>6}{'raster us':>10}{'KB analytic':>12}{'KB w/ MSDF>48px':>16}")
for n,g in d.items():
    if len(g) < 1000: continue
    keys=[(a,c,p) for a,c,p,_ in g]; u=set(keys); s1=[k for k,(_,_,_,r) in zip(keys,g) if r==0]; u1=set(s1)
    small=sum(kb(size(a)) for a,c,p in u if size(a)<=48); big=len({(a,c) for a,c,p in u if size(a)>48})*12
    T[0]+=len(keys); T[1]+=len(u); T[2]+=len(u-seen); seen|=u
    print(f"{n:16}{len(keys):>8}{len(u):>7}{1-len(u)/len(keys):>9.1%}{len(s1):>11}{len(u1):>6}{len(u1)*50e-3:>10.1f}{small+sum(kb(size(a)) for a,c,p in u if size(a)>48):>12.0f}{small+big:>16.0f}")
print(f"all pages: {T[0]} glyphs, page-cold hit {1-T[1]/T[0]:.1%}, warm across pages {1-T[2]/T[0]:.1%}")
print("cold start per first screen: <=660 new glyphs x 50 ns = 33 us on one core, x 2.3 nJ = 1.5 uJ")
print("shaping (measured, measure/shape.py, uharfbuzz, 1 cloud core 2.3 GHz incl. Python): 5.9-9.0 M glyphs/s")
print(f"  largest page 43,794 glyphs -> {43794/5.9e6*1e3:.1f} ms; largest first screen 1,715 glyphs -> {1715/5.9e6*1e3:.2f} ms")

print("\n== (c) Three panels, own scan clocks ==")
CORE = 10e9; LINES=16
outs=[("internal 4K 240 Hz",3840,2160,240),("external 8K 120 Hz",7680,4320,120),("external 4K 60 Hz",3840,2160,60)]
tot=0
for n,w,h,hz in outs:
    rate=w*h*4*hz; tot+=rate
    band_t=LINES/h/hz; band_work=LINES*w*4/CORE; u=band_work/band_t
    print(f"{n:20} full redraw {rate/1e9:5.1f} G layer-px/s, band period {band_t*1e6:5.1f} us, band work {band_work*1e6:5.1f} us/core, util {u:.2f}, cores {math.ceil(u)}")
print(f"total {tot/1e9:.1f} G layer-px/s = {tot/CORE:.2f} cores; partitioned: 8K->2 cores (0.80 each), 4K240->1 (0.80), 4K60->shares (0.20): 4 cores worst case")
print(f"typical 8% damage: {tot*0.08/CORE:.2f} cores -> 1 core")
lead_bytes=sum(w for _,w,_,_ in outs)*LINES*12/1e6
print(f"lead buffers {lead_bytes:.2f} MB at 12 B/px vs one 16K output {16384*16*12/1e6:.2f} MB")

print("\n== (d) Accessibility ==")
L4K=3840*2160*4*120
print(f"full-screen zoom via per-layer scaler: +1.5 pJ/layer-px -> {L4K*1.5e-12*1e3:.1f} mW at 4K120 x 4 layers (full redraw); with K1 damage ~8%: {L4K*0.08*1.5e-12*1e3:.2f} mW")
lens=600*400*4*120
print(f"lens magnifier 600x400 (device px) recomposed at zoom, 4 layers, 120 Hz: {lens*15e-12*1e3:.2f} mW")
print("colour filters / high-contrast / invert / greyscale: same 6x6 matrix + 1D LUT stage as HDR tone-map, already on: +0 pJ")
