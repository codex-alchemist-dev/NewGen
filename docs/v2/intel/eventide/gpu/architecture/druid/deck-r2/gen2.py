import json, os
D='#0F1620'; D2='#17212E'; L='#F4F2EC'; T='#36B7A8'; A='#E9A23B'; SOFT='#B9C7CF'; INK='#1B2430'; MUTE='#4A5563'
slides=[]
def S(id, cls, body, notes=''):
    slides.append(id)
    open(f'project2/slides/{id}.html','w').write(f'<section id="{id}" class="{cls}" data-transition="fade">\n{body}\n<aside>{notes}</aside>\n</section>\n')

def hbars(rows, maxv, width=1100, h=52, gap=18, color=T, unit='', label_w=460, top=0, fmt='{:g}'):
    out=[]; y=top
    for r in rows:
        name,val=r[0],r[1]; c=r[2] if len(r)>2 else color; txt=r[3] if len(r)>3 else (fmt.format(val)+unit)
        w=max(4,int(width*val/maxv))
        out.append(f'<p class="bl" style="position:absolute;left:0;top:{y+8}px;width:{label_w-24}px">{name}</p>')
        out.append(f'<div class="bar" style="position:absolute;left:{label_w}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>')
        out.append(f'<p class="bv" style="position:absolute;left:{label_w+w+16}px;top:{y+8}px;width:340px">{txt}</p>')
        y+=h+gap
    return '\n'.join(out), y

# 1 cover
S('cover','dark',f'''<p class="eyebrow">Intel · Eventide · Arc Druid · V2 report, revision 2</p>
<h1 class="hero">Arc Druid V2</h1>
<p class="lede">Efficiency, redefined — again. Xe4E on Intel 06E, its own instruction set, cut whenever there is no 3D.</p>
<div class="bigstats">
<div class="stat"><p class="num">~4.0×</p><p class="cap">perf per watt vs Arc B390 (worst title, ZAM and Kache families)</p></div>
<div class="stat"><p class="num">108 fps</p><p class="cap">Cyberpunk 2077 Ultra 1080p at 22 W</p></div>
<div class="stat"><p class="num">7.6 fps/W</p><p class="cap">flat from 0.5 W to ~9 W</p></div>
<div class="stat"><p class="num">0.4–3.2 µs</p><p class="cap">fully cut to first frame</p></div>
</div>
<p class="foot">Every family assumption checked against the V1 SKU pages. Every item is proposed. Francis decides. Dec 18 2026.</p>''','Status: every item proposed; defaults for open non-node questions marked proposed.')

# 2 identity
S('identity','light',f'''<h2>What Druid is, and what V2 keeps</h2>
<div class="cols3">
<div class="card"><h3>V1 identity</h3><p>“Efficiency, redefined.”<br>“the maximum useful work per milliwatt”</p><p class="small">Eventide’s power-efficient GPU: Xe4E on Intel 06E.</p></div>
<div class="card"><h3>Francis’s rules</h3><p>Own Xe4E instruction set, not Xe5.<br>Druid : Elementalist = Lunar : Solar.<br>Nothing may add latency.</p></div>
<div class="card accent"><h3>Never kept on</h3><p>“no 3d? Only the 2dkr actually needs to run.”</p><p class="small">HWTD power-cuts Druid whenever there is no 3D work. V1’s “always-on” means always available.</p></div>
</div>
<div class="flowrow">
<p class="pill">Desktop / UI → 2D Kanvas</p><x-shape kind="arrow-right" style="background:{T};width:64px;height:32px"></x-shape>
<p class="pill">3D appears → HWTD wakes Druid (~0.3 µs warm)</p><x-shape kind="arrow-right" style="background:{T};width:64px;height:32px"></x-shape>
<p class="pill">3D ends → Druid cut (~0.05 mW)</p>
</div>''','V1 routing: DWM to 2DKR; D3D/Vulkan to Druid.')

# 3 specs
rows=[('Xe4E cores / shaders','20 / 5,120','16 / 4,096','12 / 3,072','8 / 2,048'),
('V1 cores (generator)','14','12','10','7'),
('Sustained clock','1.68 GHz · 22 W','1.55 GHz · 15 W','1.60 GHz · 12 W','1.60 GHz · 8 W'),
('Boost / floor','2.4 GHz / 1.05 GHz','2.4 / 1.05','2.4 / 1.05','2.4 / 1.05'),
('FP32','17.2 TF','12.7 TF','9.8 TF','6.6 TF'),
('XMX4E · INT4','160 · ~553 TOPS','128 · ~408','96 · ~316','64 · ~211'),
('RTU4 (BVH8) · L2','80 · 16 MB','64 · 12 MB','48 · 8 MB','32 · 6 MB'),
('Envelope','3–22 W','2–15 W','1.5–12 W','1–8 W'),
('CP2077 Ultra 1080p','108 fps','80 fps','62 fps','41 fps')]
tr=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)
S('lineup','light',f'''<h2>Lineup: four dies, cores in sets of four</h2>
<table class="spec"><tr><th></th><th>D390</th><th>D360</th><th>D330</th><th>D310</th></tr>{tr}</table>
<p class="note">Default (proposed): generator names; D14 Stacked Islands needs core counts in multiples of 4. API: DirectX 13, Vulkan 1.4, OpenCL 3.1. Own Druid tile on 06E.</p>''','Q2/Q3 defaults; Francis may change names and lead clock.')

# families
famrows=[('Atom 500','D310–D390','LPDDR6X-9800 · 58.8 GB/s','none','no HNPU','≤ ~3 W'),('Atom Ultra 500','D330–D390','LPDDR6X-9800','none','no HNPU','≤ ~3 W'),('Core 500','D310–D390','ZAM · 4,125 GB/s','0.5–3 GB','low-power HNPU','to ~15 W pkg'),('Core i500','D310–D390 (not F)','DDR6-9000 · 216 GB/s','1–4 GB','no NPU','DDR6 cap'),('Core Ultra 500','D310–D390','ZAM + DDR6','2–4 GB','HNPU 256T','3–22 W'),('Core Xeon 500','D390','ZAM + DDR6','3–4 GB','HNPU 256T','3–22 W')]
ft=''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a,b,c,d,e,f in famrows)
S('families','light',f'''<h2>Six families, three memory systems</h2>
<table class="spec"><tr><th>Family</th><th>Druid dies</th><th>Memory (V1)</th><th>Kache bLLC</th><th>NPU</th><th>Druid range</th></tr>{ft}</table>
<p class="note">From the V1 SKU pages. Atom has no ZAM, no Kache Kore and no HNPU. Core i500 has no ZAM and no NPU. LPDDR6 channel 24 bit; DDR6 DIMM 96 bit.</p>''','round 18')

# 4 PPW waterfall
steps=[('V1 D390 (+58%)',1.58),('D1 16 MB L2',1.08),('D4 binning',1.03),('D2 lane groups',1.01),('06E micro-voltage',1.12),('D14 Stacked Islands',1.086),('D10 wide and slow',1.855),('Leakage, +43% area',0.914),('RT compression in Kache',1.03),('D17 + D18',1.07)]
c=1; bars=[]; x=0; bw=136; gap=12; H=600; mx=4.4
for i,(n,f) in enumerate(steps):
    prev=c; c*=f
    lo,hi=(0,c) if i==0 else (min(prev,c),max(prev,c))
    col=T if f>=1 else A
    if i==0: col='#7C8B96'
    top=int(H-hi/mx*H); hh=max(4,int((hi-lo)/mx*H))
    bars.append(f'<div class="bar" style="position:absolute;left:{x}px;top:{top}px;width:{bw}px;height:{hh}px;background:{col}"></div>')
    bars.append(f'<p class="wv" style="position:absolute;left:{x}px;top:{top-40}px;width:{bw}px">{c:.2f}×</p>')
    bars.append(f'<p class="wl" style="position:absolute;left:{x}px;top:{H+12}px;width:{bw}px">{n}<br>×{f}</p>')
    x+=bw+gap
ty=int(H-2.88/mx*H)
bars.append(f'<div style="position:absolute;left:0;top:{ty}px;width:{x}px;border-top:3px dashed {A}"></div>')
bars.append(f'<p class="bv" style="position:absolute;left:0px;top:{ty-44}px;width:560px;text-align:left;color:{A}">RTX 5060 Laptop-class target 2.88×</p>')
S('ppw','dark',f'''<h2>Perf per watt: 1.58× to 4.03× vs Arc B390</h2>
<div style="position:relative;width:1664px;height:740px;margin-top:24px">{''.join(bars)}</div>''','Worst-title chain; leakage drawn in amber as a loss. Conservative line 3.4x; best band 4.72x.')

# conservative ladder
steps=[('Low case of every step',3.05,'#7C8B96'),('Prove D10 voltage fit',3.29,T),('Prove leakage ≤10%',3.42,T),('Prove D1 L2 hit rate',3.55,T),('Prove 06E micro-voltage',3.68,T),('Prove Kache RT compression',3.79,T),('Prove D17 + D18',3.90,T),('Prove D14 balance',3.99,T),('Prove D2 (measured)',4.03,T),('+ uncounted levers ×1.125',4.54,A)]
r,_=hbars([(a,v,c,f'{v:.2f}×') for a,v,c in steps],4.8,width=900,h=40,gap=12,label_w=560)
S('conservative','dark',f'''<h2>The conservative line, derived: 3.05× → 4.03×</h2>
<div style="position:relative;width:1664px;height:560px;margin-top:16px">{r}</div>
<p class="note dimnote">Old 3.4× was round 2’s superseded chain. Now: every step at its low end = 3.05×; with the clock-mesh reserve, VRS and wave packing (×1.125) = 3.43×. The D10 and leakage proofs alone reach 3.42×.</p>''','round 17 §3')

# 5 fps bands
W=[(8,'49','58','68'),(15,'77','91','107'),(22,'91','108','127')]
grp=[]; y=0
for w,a,b,cc in W:
    for lab,v,col in (('worst 3.40×',int(a),'#5E6B76'),('median 4.03×',int(b),T),('best 4.72×',int(cc),'#8FD9CF')):
        ww=int(1000*v/130)
        grp.append(f'<p class="bl" style="position:absolute;left:0;top:{y+4}px;width:300px">{str(w)+" W · " if lab.startswith("worst") else ""}{lab}</p>')
        grp.append(f'<div class="bar" style="position:absolute;left:320px;top:{y}px;width:{ww}px;height:40px;background:{col}"></div>')
        grp.append(f'<p class="bv" style="position:absolute;left:{320+ww+16}px;top:{y+2}px;width:200px">{v} fps</p>')
        y+=48
    y+=36
S('bands','light',f'''<h2>Cyberpunk 2077 Ultra, 1080p native, at 8 / 15 / 22 W</h2>
<div style="position:relative;width:1664px;height:560px;margin-top:24px">{''.join(grp)}</div>
<p class="note">B390 today: 47.7 fps at ~39 W. Median band = the 4.03× worst-title chain. 1440p ≈ 1080p × 0.56–0.63.</p>''','Bands from round 5 A.')

# 6 D14
S('d14','dark',f'''<h2>Power delivery: stack the islands, don’t buck them</h2>
<div class="cols2">
<div>
<div class="stack">
<p class="layer">Layer 4 · 5 cores · 262 mV</p><p class="layer">Layer 3 · 5 cores · 262 mV</p><p class="layer">Layer 2 · 5 cores · 262 mV</p><p class="layer">Layer 1 · 5 cores · 262 mV</p>
</div>
<p class="small dim">1.05 V rail, 21 A at 22 W · whole-stack cut and DVFS · gating in sets of 4 (one per layer) · balance held by the wave dispatcher every clock</p>
</div>
<div>
<div style="position:relative;width:760px;height:360px">
<p class="bl" style="position:absolute;left:0;top:30px;width:300px">Plain buck at 262 mV</p>
<div class="bar" style="position:absolute;left:300px;top:20px;width:{int(440*0.71)}px;height:64px;background:{A}"></div>
<p class="bv" style="position:absolute;left:{300+int(440*0.71)+16}px;top:30px;width:120px">~71%</p>
<p class="bl" style="position:absolute;left:0;top:150px;width:300px">D14 Stacked Islands</p>
<div class="bar" style="position:absolute;left:300px;top:140px;width:{int(440*0.923)}px;height:64px;background:{T}"></div>
<p class="bv" style="position:absolute;left:{300+int(440*0.923)+16}px;top:150px;width:120px">92.3%</p>
</div>
<p class="lede2">D10 wide and slow: 20 cores at 1.68 GHz / 262 mV instead of 14 at 2.4 GHz / 357 mV → ×1.855 dynamic energy.</p>
<p class="small dim">Delivery figure: Zou et al., MICRO 2018 (voltage-stacked GPUs).</p>
</div></div>''','Round 3 finding: buck at 262 mV ~71% invalidated round 2 x1.06.')

# 7 low end chart
pts=[(0.5,3.8),(1,7.5),(2,15.1),(3,22.7),(4,30.3),(5,37.8),(6,45.4),(8,60.5)]
d310=[(0.5,3.7),(1,7.5),(2,15.0),(3,22.5),(4,28.8),(5,32.5),(6,36.0),(8,41.3)]
v1=[(1,4.3),(2,8.7),(3,13.7),(5,21.3),(8,27.8)]
CW,CH=1000,560
def P(l): return ' '.join(f'{int(w/8*CW)},{int(CH-f/65*CH)}' for w,f in l)
svg=f'<svg aria-label="fps against watts: D390 V2 a straight line to 60 fps at 8 W; D310 bends at 3.6 W; V1 D390 lower" style="position:absolute;left:0;top:0" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}"><line x1="0" y1="{CH}" x2="{CW}" y2="{CH}" stroke="#6B7785" stroke-width="2"/><line x1="0" y1="0" x2="0" y2="{CH}" stroke="#6B7785" stroke-width="2"/><polyline points="{P(v1)}" fill="none" stroke="#7C8B96" stroke-width="5" stroke-dasharray="12 10"/><polyline points="{P(d310)}" fill="none" stroke="{A}" stroke-width="5"/><polyline points="{P(pts)}" fill="none" stroke="{T}" stroke-width="7"/></svg>'
labs=''.join(f'<p class="ax" style="position:absolute;left:{int(w/8*CW)-30}px;top:{CH+12}px;width:60px">{w:g} W</p>' for w in (1,2,4,6,8))
labs+=''.join(f'<p class="ax" style="position:absolute;left:-90px;top:{int(CH-f/65*CH)-16}px;width:76px;text-align:right">{f}</p>' for f in (20,40,60))
S('lowend','light',f'''<h2>The low end: floor-then-cut is the whole curve below ~9 W</h2>
<div class="cols2" style="align-items:start">
<div style="position:relative;width:{CW}px;height:{CH+60}px;margin-left:100px">{svg}{labs}
<p class="bl" style="position:absolute;left:{CW-260}px;top:40px;width:260px;color:{T}">D390 V2</p>
<p class="bl" style="position:absolute;left:{CW-260}px;top:{int(CH-41.3/65*CH)+60}px;width:260px;color:#B8761C">D310 V2 (knee 3.6 W)</p>
<p class="bl" style="position:absolute;left:{CW-260}px;top:{int(CH-27.8/65*CH)+40}px;width:260px;color:{MUTE}">V1 D390</p>
</div>
<div class="side">
<p class="num ink">7.6 fps/W</p><p class="small">from 0.5 W to ~9 W, vs 4.9 at 22 W</p>
<p class="num ink">22.7 fps</p><p class="small">at 3 W native; ~38 with XeSS Quality</p>
<p class="num ink">1.7–1.8×</p><p class="small">V1 at 1–5 W</p>
</div></div>
<p class="note">Cyberpunk 2077 Ultra 1080p native, median band. All 20 cores at 0.20 V (1.05 GHz) for part of each frame, then a whole-stack cut.</p>''','Knee ~0.44 W per core.')

# 8 casual
r,yy=hbars([('Browser WebGL / 2.5D UI',0.08,T,'0.08 W'),('Light 3D (indie, esports at low)',0.24,T,'0.24 W'),('Mobile-class 3D (medium)',0.64,T,'0.64 W'),('Older AAA at low',1.19,T,'1.19 W'),('Older AAA at low, raced at 2.4 GHz',3.23,A,'3.23 W (2.7× the power)')],3.4,width=900,label_w=560)
S('casual','dark',f'''<h2>Casual 3D at 60 fps never reaches the 3–5 W band</h2>
<div style="position:relative;width:1664px;height:400px;margin-top:40px">{r}</div>
<div class="cols3 mt">
<div class="mini"><p class="num">10.9 h</p><p class="small dim">phone, browser WebGL (19.4 Wh)</p></div>
<div class="mini"><p class="num">6.7 h</p><p class="small dim">phone, older AAA at low</p></div>
<div class="mini"><p class="num">4.7 h</p><p class="small dim">laptop gaming at 8 W GPU (75 Wh)</p></div>
</div>''','Work per frame assumed as a share of a Cyberpunk Ultra frame.')

# memory by family
mr,_=hbars([('ZAM (Core, Core Ultra, Xeon)',0.45,T,'0.45 W'),('LPDDR6X (Atom), 79% of the bus',1.27,A,'1.27 W'),('DDR6 (i500)',2.24,'#7C8B96','2.24 W')],2.6,width=700,h=48,gap=16,label_w=560)
br,_=hbars([('Browser WebGL',10.2,T,'10.2 h'),('Light 3D',9.1,T,'9.1 h'),('Mobile-class 3D',7.1,T,'7.1 h'),('Older AAA at low',5.5,T,'5.5 h')],12,width=700,h=48,gap=16,label_w=560)
S('atom','dark',f'''<h2>Atom: LPDDR6X, no Kache, so memory costs ~3×</h2>
<h3 class="sub">Memory power for Druid’s traffic at 3 W (47 GB/s)</h3>
<div style="position:relative;width:1664px;height:210px">{mr}</div>
<h3 class="sub mt">Atom Ultra phone, casual 3D at 60 fps (V1 18.5 Wh pack, LPDDR6X counted)</h3>
<div style="position:relative;width:1664px;height:270px">{br}</div>
<p class="note dimnote">A3 (D310, 1 W / 2 W package): Cyberpunk Ultra 1080p 4.5 / 11.2 fps native, ~7.5 / ~19 with XeSS Quality; casual 3D fits at base power.</p>''','round 18 §3, §5, §6')

# 9 power states ladder
S('states','light',f'''<h2>Power states: Druid is never kept on</h2>
<div class="ladder">
<div class="rung"><h3>Clock-gated</h3><p>~0.2 W · inside a frame only</p><p class="small">gaps &lt; ~6 µs</p></div>
<x-shape kind="arrow-right" style="background:{T};width:56px;height:28px;align-self:center"></x-shape>
<div class="rung"><h3>Warm-cut</h3><p>3.7 mW · wake 0.3 µs</p><p class="small">PLL locked, L2 retained</p></div>
<x-shape kind="arrow-right" style="background:{T};width:56px;height:28px;align-self:center"></x-shape>
<div class="rung"><h3>Deep-cut</h3><p>1.7 mW · wake 1.8 µs</p><p class="small">0.4 µs with D24 instant-on clock</p></div>
<x-shape kind="arrow-right" style="background:{T};width:56px;height:28px;align-self:center"></x-shape>
<div class="rung accent"><h3>Full cut</h3><p>~0.25 → 0.05 mW · wake 0.4–3.2 µs</p><p class="small">Kache families: 2 MB slice ~25 ms (D27), rest in Kache (D25). Atom: whole L2 kept ~0.5 s (D29)</p></div>
</div>
<table class="spec mt"><tr><th>Go deeper after</th><th>Canvas (1 MB)</th><th>Light game (4 MB)</th><th>AAA (16 MB)</th></tr>
<tr><td>Deep → full cut, 85 °C</td><td>6 ms</td><td>24 ms</td><td>98 ms</td></tr>
<tr><td>with D25 Kache parking</td><td>4 ms</td><td>8 ms</td><td>27 ms</td></tr></table>
<p class="note">Wake energy: 0.50 µJ stack + 39 nJ per warmed core (156 nJ for 4; 1.28 µJ for 20). Cut beats clock-gated idle after 3.3–6.4 µs.</p>''','Break-evens round 15/16.')

# 10 cold wake stacked bars
def seg(parts,scale,y,lab):
    out=[f'<p class="bl" style="position:absolute;left:0;top:{y+10}px;width:420px">{lab}</p>']; x=440
    for name,us,col in parts:
        w=max(6,int(us*scale)); out.append(f'<div class="bar" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:60px;background:{col}"></div>'); x+=w
    tot=sum(p[1] for p in parts)
    out.append(f'<p class="bv" style="position:absolute;left:{x+16}px;top:{y+10}px;width:220px">{tot:.1f} µs</p>')
    return ''.join(out)
sc=10
cw=seg([('clock',1.5,'#7C8B96'),('refill',105.0,A),('tlb',2.0,'#C9D3D9')],sc,0,'AAA, demand refill')
cw+=seg([('refill',41.9,T),('tlb',0.4,'#C9D3D9')],sc,100,'+ D23 hot-set snapshot')
cw+=seg([('clock',0.3,'#7C8B96'),('refill',16.8,'#8FD9CF')],sc,200,'+ D24 clock + D25 Kache')
cw+=seg([('start',0.4,'#7C8B96'),('stall',2.8,A)],sc,300,'D28 alone (after a long cut)')
cw+=seg([('start',0.4,'#7C8B96'),('stall',2.2,T)],sc,400,'D28 + D27 2 MB hot slice')
S('coldwake','dark',f'''<h2>Cold wake: under 3.2 µs with Kache, 0.4 µs on Atom with D29</h2>
<div style="position:relative;width:1664px;height:470px;margin-top:16px">{cw}</div>
<div class="cols3 mt">
<div class="mini"><h3>D29 Whole-L2 retention (Atom)</h3><p class="small dim">No Kache: keep all of L2 ~0.5 s (1 mW at 25 °C) vs a 0.46 mJ LPDDR6X refill. Long idle: 4.5–14 µs.</p></div>
<div class="mini"><h3>D28 Run-on-cold</h3><p class="small dim">Cores start at 0.40 µs; L2 streams back in hot-set order; early misses hidden by 256 in flight.</p></div>
<div class="mini"><h3>D27 Retained hot slice</h3><p class="small dim">2 MB stays in retention for ~25 ms (+0.2 mW), then parks.</p></div>
</div>
<p class="note dimnote">Grey: rail, HWTD, restore, clock. Stall: early misses served from Kache. A 120 Hz frame is 8,330 µs; V1 TD prediction usually hides the wake.</p>''','Inrush: 20 A staged at ~0.2 A/ns, 5 A when predicted.')

# 11 shader core cards
cards=[('D17 Register-file cache','hardware-managed, no encodings','×1.045'),('D18 Uniform detection','runtime, no encodings','×1.07 with D17'),('D2 Lane-group gating','4-lane groups on top of V1 per-EU','×1.01'),('D12 Cross-draw wave packing','fills wave tails across draws','overlaps D2'),('D11 VRS','Tier 2, from Elementalist V1','×1.05–1.08'),('D13 Neural texture decode','capacity mode, off on input paths','LPDDR parts')]
cc=''.join(f'<div class="card"><h3>{a}</h3><p class="small">{b}</p><p class="gain">{g}</p></div>' for a,b,g in cards)
S('shader','light',f'''<h2>Shader core: faster per joule, same Xe4E instruction set</h2>
<div class="grid3">{cc}</div>
<p class="note">Francis: Druid keeps its own Xe4E ISA. Every item is microarchitecture only. Xe4E binaries stay exactly as V1 defines them.</p>''','')

# 12 RT
r1,_=hbars([('Round 9 baseline',50,'#7C8B96','50 nodes/ray'),('With D21 (×1.18, conservative)',36,T,'36'),('With D21 (×1.30, Karras & Aila)',34,'#8FD9CF','34')],60,width=520,h=44,gap=14,label_w=520)
r2,_=hbars([('Native',23,'#7C8B96','~17–29 fps'),('XeSS Quality + D20 + D21',52,T,'~36–69 fps'),('+ Xe-MFG ×2',90,'#8FD9CF','~62–118 fps')],120,width=520,h=44,gap=14,label_w=520)
S('rt','dark',f'''<h2>Ray tracing: sort rays, build better trees</h2>
<div class="cols2" style="gap:48px">
<div><h3 class="sub">Node visits per ray</h3><div style="position:relative;width:1180px;height:200px">{r1}</div>
<p class="small dim">D20 ray sorting before traversal: 1.3–2.0× trace (Meister et al. 2025). D5 BVH8. D6 reservoir sampling.</p></div>
</div>
<h3 class="sub mt">Cyberpunk 2077 RT Overdrive, 1080p, Druid alone at 22 W</h3>
<div style="position:relative;width:1664px;height:200px">{r2}</div>
<p class="note dimnote">Anchored to a desktop RTX 4060 (19.5 fps native). The range is RTU4 at 0.6–1.0 of Ada per unit. Native 60 fps path tracing is not claimed.</p>''','')

# 13 latency
r,_=hbars([('B390 laptop today (sourced floor)',70,'#7C8B96','60–80+ ms'),('Native, XeLL, Quick Scan',13.8,T,'13.8 ms'),('XeSS Quality',10.7,T,'10.7 ms'),('Xe-MFG ×4, generation queued first',14.6,'#7C8B96','14.6 ms'),('Xe-MFG ×4 with D26 just-in-time',10.7,'#8FD9CF','10.7 ms (8.5 band-raced)'),('Camera turn via late-warp',0.7,A,'~0.7 ms, any mode'),('Esports mode',3.2,A,'~2.75–3.6 ms')],80,width=900,h=48,gap=16,label_w=600)
S('latency','light',f'''<h2>Input to photon: Cyberpunk 2077 at 22 W</h2>
<div style="position:relative;width:1664px;height:520px;margin-top:24px">{r}</div>
<p class="note">D26 runs the 3 generated frames (3 × 1.3 ms) inside the next 4 ms CPU frame, so they no longer delay the real one. The camera is late-warped at 0.7 ms anyway. B390 floor: TechPowerUp LDAT v2 measured 82.3 ms at 61 fps GPU-bound, Reflex off.</p>''','')

# D26 timeline
def blk(x0,x1,y,col,txt,sc=80,ox=420):
    return f'<div class="bar" style="position:absolute;left:{ox+int(x0*sc)}px;top:{y}px;width:{int((x1-x0)*sc)-4}px;height:64px;background:{col}"></div><p class="small" style="position:absolute;left:{ox+int(x0*sc)+12}px;top:{y+16}px;width:{int((x1-x0)*sc)}px;color:#0F1620;margin:0">{txt}</p>'
def lab(y,t): return f'<p class="bl" style="position:absolute;left:0;top:{y+16}px;width:400px">{t}</p>'
tl=lab(0,'CPU frame (input sampled at 0)')+blk(0,4,0,'#C9D3D9','game CPU 4 ms')
tl+=lab(110,'Queued: generation first')+blk(4,7.9,110,'#8FD9CF','3 generated')+blk(7.9,14.03,110,T,'real frame 6.1 ms')
tl+=lab(220,'D26 just-in-time')+blk(0,3.9,220,'#8FD9CF','3 generated')+blk(4,10.13,220,T,'real frame 6.1 ms')
tl+=f'<div style="position:absolute;left:{420+int(14.6*80)}px;top:100px;height:90px;border-left:4px solid {A}"></div><p class="bv" style="position:absolute;left:{420+int(14.6*80)-60}px;top:60px;width:200px;color:{A}">14.6 ms</p>'
tl+=f'<div style="position:absolute;left:{420+int(10.7*80)}px;top:210px;height:90px;border-left:4px solid {A}"></div><p class="bv" style="position:absolute;left:{420+int(10.7*80)+12}px;top:236px;width:200px;color:{A}">10.7 ms</p>'
S('d26','light',f'''<h2>D26: frame generation that adds no latency</h2>
<div style="position:relative;width:1664px;height:320px;margin-top:24px">{tl}</div>
<table class="spec mt"><tr><th>CPU frame</th><th>×2</th><th>×3</th><th>×4</th><th>Default</th></tr>
<tr><td>Cyberpunk-class, 4.0 ms</td><td>+0.0 ms</td><td>+0.0</td><td>+0.0</td><td>×4, latency-neutral</td></tr>
<tr><td>Mid, 2.5 ms</td><td>+0.0</td><td>+0.1</td><td>+1.4</td><td>×2</td></tr>
<tr><td>Esports, 1.2 ms</td><td>+0.1</td><td>+1.4</td><td>+2.7</td><td>off (native 2.75–3.6 ms)</td></tr></table>
<p class="note">Rule: N max = 1 + floor(CPU ms ÷ 1.3). Reflex/XeLL already start the CPU frame just in time; D26 puts generation in that slack. Camera turns are late-warped at 0.7 ms in every mode.</p>''','round 17 §1')

# 14 canvas
r,_=hbars([('640×360 animated ad',12.6,T,'12.6 mW'),('720p map / browser game',38.9,T,'38.9 mW'),('1080p full-window WebGL',82.8,T,'82.8 mW'),('Static page, Druid fully cut',0.05,A,'~0.05 mW'),('V1 standby draw',50,'#7C8B96','<50 mW')],90,width=900,h=48,gap=16,label_w=560)
S('canvas','dark',f'''<h2>A WebGL canvas inside a 2D Kanvas desktop</h2>
<div style="position:relative;width:1664px;height:380px;margin-top:24px">{r}</div>
<p class="lede2">V1 already routes DWM to 2D Kanvas and Direct3D to Druid. V2 cuts Druid between canvas frames; wake + warm is under 1% of a frame’s energy. D22 vsync pre-wake saves another 2 mW at zero latency.</p>''','')

# 15 decisions
dec=[('Wide and slow, 20 cores','Dynamic energy falls with V²; Francis favoured it'),('Voltage stacking, not a low-V buck','92.3% vs ~71% delivery'),('Always cut when idle','Francis’s rule; cut beats clock-gated after ~6 µs'),('L2 retained, then parked in Kache','“power cutting stuff like memory is bad”'),('Floor-then-cut below ~9 W','Same energy per op on any core count, shorter frames'),('No V8 burst on Druid','Elementalist owns burst; 06E is built for moderate clocks'),('No ISA changes','Druid keeps its own Xe4E instruction set'),('Frame gen latency-neutral (D26), off for esports','Generation hides in the CPU frame; esports CPU frames are too short'),('Keep a 2 MB L2 slice for ~25 ms (D27)','+0.2 mW buys a 2.6 µs AAA wake (Kache families)'),('Atom keeps all of L2 for ~0.5 s (D29)','No Kache; LPDDR6X refill costs 0.46 mJ'),('Cap Druid on i500 by DDR6 traffic','22 W needs 222 GB/s, more than the 216 GB/s bus'),('No native-60 path-tracing claim','Native is ~17–29 fps')]
tr=''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a,b in dec)
S('decisions','light',f'''<h2>Decisions and why</h2>
<table class="spec dec"><tr><th>Decision (proposed)</th><th>Why</th></tr>{tr}</table>''','')

# 16 morning list
S('morning','accentbg',f'''<h2>For Francis’s morning list</h2>
<ol class="big">
<li>Lineup: D390 / D360 / D330 / D310 at 20 / 16 / 12 / 8 cores</li>
<li>Lead clock: 1.68 GHz sustained, 2.4 GHz kept as boost</li>
<li>Headline: ~4.0× B390 perf per watt; ~3.4× conservative (now derived)</li>
<li>Clock-mesh reserve stays uncounted</li>
<li>Block Max sideband with Display: Druid agrees</li>
<li>Frame gen: on and latency-neutral (D26), off for latency-sensitive play</li>
<li>i500: DDR6 traffic ≤ ~60% of the bus (22 W with Kache, else 15 W)</li>
<li>Atom: D29 whole-L2 retention for ~0.5 s</li>
</ol>
<p class="small">Each has a default in the docs, so none of them blocks work.</p>''','')

# 17 must come true
S('mustcome','dark',f'''<h2>What must come true</h2>
<div class="grid3">
<div class="mini"><h3>06E near threshold</h3><p class="small dim">Alpha-power fit (Vt 0.12 V, α 1.3) holds at 0.20–0.26 V; SRAM assist cell works at 0.2 V.</p></div>
<div class="mini"><h3>Stack balance</h3><p class="small dim">Wave dispatcher keeps the 4 layers balanced every clock, with a per-layer clamp.</p></div>
<div class="mini"><h3>GPU Blink</h3><p class="small dim">NV flops on 06E hold ~2 Mbit of state plus the hot-set table.</p></div>
<div class="mini"><h3>Memory by family</h3><p class="small dim">Kache holds 16 MB per cut; Atom gets ≥47 GB/s LPDDR6X; i500 Kache absorbs ≥50%.</p></div>
<div class="mini"><h3>RTU4 per unit</h3><p class="small dim">0.6–1.0 of Ada’s RT per raster-equivalent unit.</p></div>
<div class="mini"><h3>Fabric port</h3><p class="small dim">≥1 TB/s receive for the HNPU assist (Core, Core Ultra, Xeon; not Atom or i500).</p></div>
</div>
<p class="note dimnote">Sources: Notebookcheck B390 analysis; Zou et al. MICRO 2018; Karras & Aila HPG 2013; Meister et al. 2025; The FPS Review; TechPowerUp LDAT v2. Full figures: docs/v2/intel/eventide/gpu/architecture/druid/.</p>''','')

idx={"v":5,"createdOnFiles":{"v":1,"at":"2026-12-18T04:39:41Z"},"lists":"css","format":{"v":1,"shared":["project2/deck.css"]},"title":"Arc Druid V2 report, revision 2","cover":"cover","order":slides,
"sections":{"s1":{"description":"What Druid is and the lineup","start":"cover"},"s2":{"description":"Perf per watt and how it is built","start":"ppw"},"s3":{"description":"Low power, power states and wake","start":"lowend"},"s4":{"description":"Shader, ray tracing and latency","start":"shader"},"s5":{"description":"Decisions and what Francis decides","start":"decisions"}},
"faces":{"space-grotesk":{"family":"Space Grotesk","href":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap"},"inter":{"family":"Inter","href":"https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap"}},"designSystems":[]}
json.dump(idx,open('project2/deck.json','w'),indent=1)
css=f'''section {{ padding:128px; box-sizing:border-box; font-family:'Inter', Arial, sans-serif; display:flex; flex-direction:column; }}
section h1, section h2, section h3, .num {{ font-family:'Space Grotesk', Arial, sans-serif; margin:0; }}
section h2 {{ font-size:64px; line-height:1.1; font-weight:600; margin-bottom:32px; }}
section h3 {{ font-size:32px; line-height:1.2; font-weight:600; margin:0 0 12px; }}
section p {{ font-size:28px; line-height:1.35; margin:0; }}
.dark {{ background:{D}; color:{L}; }}
.dark h2, .dark h3 {{ color:{L}; }}
.dark p {{ color:{SOFT}; }}
.light {{ background:{L}; color:{INK}; }}
.light h2, .light h3 {{ color:{INK}; }}
.light p {{ color:{MUTE}; }}
.accentbg {{ background:{T}; color:{D}; }}
.accentbg h2, .accentbg p, .accentbg li {{ color:{D}; }}
.eyebrow {{ font-size:28px; letter-spacing:0.08em; text-transform:uppercase; color:{T}; margin-bottom:24px; }}
.dark .eyebrow {{ color:{T}; }}
.hero {{ font-size:140px; line-height:1; font-weight:700; color:{L}; margin-bottom:28px; }}
.lede {{ font-size:36px; max-width:1300px; }}
.lede2 {{ font-size:30px; margin-top:24px; }}
.bigstats {{ display:flex; gap:40px; margin-top:72px; }}
.stat {{ flex:1; border-top:4px solid {T}; padding-top:20px; }}
.num {{ font-size:56px; font-weight:600; color:{T}; }}
.dark .num {{ color:{T}; }}
.num.ink {{ color:{INK}; }}
.cap {{ font-size:24px; margin-top:8px; }}
.foot {{ position:absolute; left:128px; bottom:64px; width:1664px; font-size:24px; color:#8794A0; }}
.cols3 {{ display:flex; gap:32px; }}
.cols3 > div {{ flex:1; }}
.cols2 {{ display:flex; gap:64px; }}
.grid3 {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:28px; }}
.card {{ background:#FFFFFF; border:2px solid #DAD6CC; border-radius:16px; padding:32px; box-sizing:border-box; }}
.card.accent {{ background:{D}; border-color:{D}; }}
.card.accent h3 {{ color:{T}; }}
.card.accent p {{ color:{SOFT}; }}
.card p + p {{ margin-top:12px; }}
.mini {{ background:{D2}; border-radius:16px; padding:28px; box-sizing:border-box; }}
.small {{ font-size:24px; }}
.dim {{ color:#9FB0BA; }}
.gain {{ font-family:'Space Grotesk', Arial, sans-serif; font-size:40px; font-weight:600; color:{T}; margin-top:16px; }}
.light .gain {{ color:#1F7F74; }}
.flowrow {{ display:flex; align-items:center; gap:24px; margin-top:56px; }}
.pill {{ background:{D}; color:{L}; border-radius:40px; padding:20px 32px; font-size:26px; }}
.light .pill {{ color:{L}; }}
.spec {{ border-collapse:collapse; width:100%; }}
.spec th {{ font-family:'Space Grotesk', Arial, sans-serif; font-size:28px; text-align:left; padding:12px 16px; border-bottom:3px solid {T}; color:{INK}; }}
.spec td {{ font-size:26px; padding:10px 16px; border-bottom:1px solid #D8D3C8; color:{INK}; }}
.spec.dec td {{ font-size:26px; padding:12px 16px; }}
.note {{ font-size:24px; margin-top:28px; }}
.dimnote {{ color:#9FB0BA; }}
.mt {{ margin-top:40px; }}
.bar {{ border-radius:6px; }}
.bl {{ font-size:26px; margin:0; }}
.bv {{ font-size:26px; font-weight:600; margin:0; white-space:nowrap; }}
.dark .bv {{ color:{L}; }}
.light .bv {{ color:{INK}; }}
.wv {{ font-family:'Space Grotesk', Arial, sans-serif; font-size:28px; font-weight:600; text-align:center; color:{L}; margin:0; }}
.wl {{ font-size:24px; line-height:1.2; text-align:center; margin:0; }}
.ax {{ font-size:24px; text-align:center; margin:0; color:{MUTE}; }}
.side {{ display:flex; flex-direction:column; gap:8px; }}
.side .small {{ margin-bottom:24px; }}
.stack {{ display:flex; flex-direction:column; gap:10px; width:700px; margin-bottom:24px; }}
.layer {{ background:{T}; color:{D}; font-size:28px; font-weight:600; padding:22px 28px; border-radius:10px; }}
.dark .layer {{ color:{D}; }}
.ladder {{ display:flex; gap:20px; align-items:stretch; }}
.rung {{ flex:1; background:#FFFFFF; border:2px solid #DAD6CC; border-radius:16px; padding:28px; box-sizing:border-box; }}
.rung p {{ font-size:26px; }}
.rung.accent {{ background:{D}; border-color:{D}; }}
.rung.accent h3 {{ color:{T}; }}
.rung.accent p {{ color:{SOFT}; }}
.sub {{ color:{T}; }}
.big li {{ font-size:30px; line-height:1.35; margin-bottom:8px; }}
'''
open('project2/deck.css','w').write(css)
print(slides)
