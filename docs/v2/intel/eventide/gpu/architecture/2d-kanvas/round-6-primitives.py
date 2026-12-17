# 2DKR round 6: native primitive figures and "why no 3D axis". All estimates; assumptions in round-6-2dkr-native.md.
GHz=1.25
# per Kanvas Core
blit=8*GHz            # Gpx/s
print("glyph cache blit", blit, "Gpx/s/core")
g_px=24*16            # visible px of a 14-pt glyph at 2x
cov=16*GHz            # coverage px/s (G) for new glyphs
print("new glyphs/s/core (M):", cov*1e9/(32*32)/1e6)
print("text 16K screen of cached glyphs: glyphs", (16384//8)*(9600//18), " time ms on 8 cores:", (16384//8)*(9600//18)*g_px/(8*blit*1e9)*1e3)
print("energy per cached glyph nJ:", g_px*4e-3, " new glyph nJ:", g_px*(4+2)*1e-3)
# vector engine (1 per 4 cores): 4 px/clk analytic coverage
vec=4*GHz; print("vector Gpx/s per engine", vec, " pJ/px ~8")
print("rounded-rect window 2560x1600 @2x? time us on 1 engine:", 2560*1600/(vec*1e9)*1e6)
# blur: 16 quarter-res px/clk, dual Kawase 4 passes
bq=16*GHz; 
for n,(w,h) in {'4K':(3840,2160),'16K':(16384,9600)}.items():
    q=w*h/16*4; print(n,"full-screen backdrop blur ms:", q/(bq*1e9)*1e3, " inline need G/s at 60Hz:", q*60/1e9)
print("blur pJ per full-res px ~", 6)
# scroll as tile offset: revealed strip only
for n,(w,hz,dy) in {'4K1000 4px/frame':(3840,1000,4),'16K60 40px/frame':(16384,60,40)}.items():
    lp=w*dy*4; print(n,"layer-px per frame", lp, " mW:", lp*15e-12*hz*1e3)
# front-buffer racing: lead window
for n,(h,hz) in {'4K1000':(2160,1000),'16K60':(9600,60),'8K240':(4320,240)}.items():
    line=1/hz/h; print(n,"16-line lead us", 16*line*1e6, " mean scan wait ms", 1/hz/2*1e3)
# why no 3D axis: per layer-pixel compose, 6-ch FP16
druid_op=22/17.2e12*1e12   # pJ/FLOP at D390 full load (V1: 22 W, 3584 sh x 2.4 GHz x2)
print("Druid pJ/op", druid_op)
ops=24
for n,(pjop,tex) in {'Druid':(druid_op,15),'Elementalist':(druid_op*1.5,20)}.items():
    rmw=24*8*0.5     # target read-modify-write 24 B in L2 at ~0.5 pJ/bit
    tot=ops*pjop+tex+rmw; print(n,"dynamic pJ/layer-px", round(tot), "(ALU",round(ops*pjop),"tex",tex,"RMW",round(rmw),")")
rate=3840*2160*4*120
print("4K120, 4 layers: layer-px/s", rate/1e9)
for n,(pj,floor) in {'2DKR':(15,0.0),'Druid':(24*druid_op+15+96,3.0),'Elementalist':(24*druid_op*1.5+20+96,5.0)}.items():
    print(n, "W dynamic", round(rate*pj*1e-12,3), " + floor", floor)
