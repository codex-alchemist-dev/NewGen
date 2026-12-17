"""Round 11: (1) vector engines 1/2/4 vs area; (2) browser page load, first byte -> final pixel, 2DKR vs Druid.
Glyph counts measured (measure/glyphs.json.gz, rows 0-1 = first screen + one screen of raster-ahead margin)."""
import gzip, json
print("== (1) Vector engines ==")
ENG_MM2 = 1.2            # per engine at 14A-E (round 2 area table, range 1.0-1.5)
RATE = 10e9              # span-bound px/s per engine (round 10)
cases = [("4K240 full vector redraw",3840*2160,240),("8K120",7680*4320,120),("16K60 (16384x9600)",16384*9600,60)]
print(f"{'engines':>8}{'area mm2':>9}" + "".join(f"{c[0]:>28}" for c in cases))
for n in (1,2,4):
    row=f"{n:>8}{n*ENG_MM2:>9.1f}"
    for _,px,hz in cases:
        t=px/(RATE*n); row+=f"{t*1e3:>14.2f} ms ({t*hz:>5.0%} frame)"
    print(row)
print("energy per pixel is the same at any engine count; idle engines are HWTD power-gated (static ~0)")

print("\n== (2) Page load, first byte -> final pixel (display work only) ==")
d = json.load(gzip.open('measure/glyphs.json.gz'))
SCR = 3840*2160; SCREENS = 2; LOAD_S = 1.5; PAINTS = 8; PAINT_DAMAGE = 0.5; LAYERS = 4
IMG_FRAC = 0.30; OVERDRAW = 2.0
# 2DKR (pJ/px or nJ/glyph): rounds 6, 7, 10
K = dict(glyph_new=2.3e-9, glyph_blit=1.5e-9, fill=4.2e-12, img=3e-12, comp=15e-12, floor=0.08)
# Druid: raster ~100 pJ/px (round 10 model), glyph raster ~10x 2DKR, image sample+write ~50 pJ/px, composite ~142 pJ/layer-px (round 6), floor 3 W (V1)
D = dict(glyph_new=23e-9, glyph_blit=None, fill=100e-12, img=50e-12, comp=142e-12, floor=3.0)
def load(p, g):
    gl=[k for k in g if k[3] in (0,1)]; uniq=len({(a,c,ph) for a,c,ph,_ in gl})
    px=SCR*SCREENS
    text = uniq*p['glyph_new'] + (len(gl)*p['glyph_blit'] if p['glyph_blit'] else len(gl)*(18.67*2)**2*0.35*p['fill'])
    fill = px*OVERDRAW*p['fill']; img = px*IMG_FRAC*p['img']
    comp = PAINTS*PAINT_DAMAGE*SCR*LAYERS*p['comp']
    dyn = text+fill+img+comp
    return dyn, dyn + p['floor']*LOAD_S, len(gl), uniq
print(f"{'page':16}{'glyphs':>7}{'uniq':>6}{'2DKR dyn mJ':>12}{'Druid dyn mJ':>13}{'x':>6}{'2DKR +floor mJ':>15}{'Druid +floor mJ':>16}{'x':>6}")
tot=[0,0,0,0]
for n,g in d.items():
    if len(g)<1000: continue
    k=load(K,g); dr=load(D,g)
    tot=[tot[0]+k[0],tot[1]+dr[0],tot[2]+k[1],tot[3]+dr[1]]
    print(f"{n:16}{k[2]:>7}{k[3]:>6}{k[0]*1e3:>12.2f}{dr[0]*1e3:>13.1f}{dr[0]/k[0]:>6.0f}{k[1]*1e3:>15.0f}{dr[1]*1e3:>16.0f}{dr[1]/k[1]:>6.0f}")
m=13; print(f"{'mean':16}{'':>13}{tot[0]/m*1e3:>12.2f}{tot[1]/m*1e3:>13.1f}{tot[1]/tot[0]:>6.0f}{tot[2]/m*1e3:>15.0f}{tot[3]/m*1e3:>16.0f}{tot[3]/tot[2]:>6.0f}")
print(f"floors over {LOAD_S}s: 2DKR 14A-E {K['floor']*LOAD_S*1e3:.0f} mJ (Q5 split 06E ~{0.03*LOAD_S*1e3:.0f} mJ), Druid {D['floor']*LOAD_S*1e3:.0f} mJ")
