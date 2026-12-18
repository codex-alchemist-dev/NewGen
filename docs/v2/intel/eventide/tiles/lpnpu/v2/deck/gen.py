import math, json, os
OUT='/tmp/lpdeck/project/slides'
S={}
def sec(id, cls, body, notes, extra=''):
    S[id]=f'<section id="{id}" class="{cls}"{extra}>\n{body}\n<aside>{notes}</aside>\n</section>\n'
BLUE='#3AA0FF'; AMB='#F2A93B'; MUTE='#5B6B85'; DEEP='#1F6FC0'
def bars(rows, vmax, log=False, vmin=1, dark=True, lw=520, vw=300):
    out=[]
    for i,(lab,v,disp,col) in enumerate(rows):
        if log: w=100*(math.log10(v)-math.log10(vmin))/(math.log10(vmax)-math.log10(vmin))
        else: w=100*v/vmax
        w=max(1.5,min(100,w))
        out.append(f'<div class="hrow"><p class="lbl" style="width:{lw}px;">{lab}</p><div class="bartrack"><div class="bar g" style="width:{w:.1f}%;background:{col};"></div></div><p class="val" style="width:{vw}px;">{disp}</p></div>')
    return '<div class="col" style="gap:26px;">'+'\n'.join(out)+'</div>'
def head(eb, h, cls_eb='r1'):
    return f'<p class="eyebrow {cls_eb}">{eb}</p>\n<h2 class="r2">{h}</h2>'
FOOT=lambda t: f'<p class="foot">{t}</p>'

# 1 cover
sec('cover','dark',f'''<p class="eyebrow r1">Eventide V2 · LPNPU · Intel 06E · per-tile report · proposed</p>
<h1 class="r2" style="max-width:1500px;">LPNPU V2: an always-on watch at 1.7 µW, full 88 TOPS in 1 µs.</h1>
<div class="row r3" style="margin-top:72px;gap:72px;">
<div class="col" style="gap:6px;"><p class="mid blue">1.7<span class="unit"> µW</span></p><p class="body-d">always-on watch (3.9 µW hot)</p></div>
<div class="col" style="gap:6px;"><p class="mid">~1<span class="unit"> µs</span></p><p class="body-d">sleep to all 88 TOPS</p></div>
<div class="col" style="gap:6px;"><p class="mid amb">76<span class="unit">%</span></p><p class="body-d">30 fps work called 2 ms ahead</p></div>
</div>
{FOOT("Dec 18 2026 · docs: tiles/lpnpu/v2/REPORT.md")}''',
'Per-tile LPNPU V2. Replaces the rejected combined NPU pitch; that work was used as material only.')

# 2 identity
sec('identity','light',f'''{head("V1 identity · kept word for word","V2 adds depth inside V1’s words. The point of the tile does not change.")}
<div class="row r3" style="margin-top:56px;gap:40px;">
<div class="card" style="flex:1.3;"><p class="tag">Hero</p><p class="q">“88 TOPS. Under One and a Half Watts.”</p><p class="body-l">“Always-On Intelligence · LPNPU · Intel 06E”</p><p class="body-l">“The LPNPU is Eventide’s intelligence layer that never sleeps.”</p></div>
<div class="col" style="flex:1;gap:20px;">
<div class="card"><p class="tag">Role 01</p><h3>Always-On Inference</h3></div>
<div class="card"><p class="tag">Role 02</p><h3>Hardware Thread Director Co-Pilot</h3></div>
<div class="card"><p class="tag">Role 03</p><h3>System Intelligence Layer</h3></div>
</div></div>''','All quotes verbatim from the V1 LPNPU page; full set in V1-FRAMING.md.')

# 3 architecture diagram
cores=''.join('<div class="core on"></div>' for _ in range(11))
def cluster(x,y,n):
    return f'<div class="node" style="left:{x}px;top:{y}px;width:400px;"><p class="tag">Cluster {n} · 22 TOPS</p><div style="display:grid;grid-template-columns:repeat(6,52px);gap:10px;margin-top:10px;">{cores}</div></div>'
sec('architecture','dark',f'''{head("Architecture","One Sentinel keeps watch. 44 Neuron Cores sleep under an IGZO shelf.")}
<div class="r3" style="position:absolute;left:128px;top:340px;width:1664px;height:600px;">
<div class="node" style="left:0;top:0;width:1240px;height:70px;background:rgba(242,169,59,0.18);border-color:{AMB};padding:14px 22px;"><p style="color:{AMB};">IGZO Warm Shelf · 8 MB of weights in BEOL above the cores · refill ~1 µs</p></div>
{cluster(0,110,1)}{cluster(420,110,2)}{cluster(0,330,3)}{cluster(420,330,4)}
<div class="node" style="left:850px;top:110px;width:390px;height:400px;border-color:{BLUE};"><p class="tag">Sentinel · never sleeps</p><p class="body-d">~1 TOPS at 0.2 V · 64 KB live SRAM</p><p class="body-d">Delta networks: computes on change</p><p class="body-d">Nanowatt wake domain</p><p class="body-d">Prediction table → HWTD</p></div>
<div class="node" style="left:1300px;top:0;width:364px;"><p>GNA 5.0 · keyword, voice events</p></div>
<div class="node" style="left:1300px;top:120px;width:364px;"><p>Killer S1 · SONAR channel data</p></div>
<div class="node" style="left:1300px;top:240px;width:364px;border-color:{BLUE};"><p>HWTD · reads forecasts in 1–2 cycles; gates every wake</p></div>
<div class="node" style="left:1300px;top:400px;width:364px;"><p>Kache / ZAM · 0.5 TB/s port (drafting, assistant)</p></div>
</div>''','N1–N4, N8 shown. HWTD gates every wake, refill and model. Areas: 4.0 mm² tile (X9 floorplan model).')

# 4 floor chart
sec('floor','light',f'''{head("Always-on floor · the headline","From V1’s idle figure to under 2 µW of watch.")}
<div class="r3" style="margin-top:64px;">{bars([
("V1 tile idle “<0.3W”",300000,"<300,000 µW","#9AA7BD"),
("Rejected pitch, Sentinel",21.8,"~22 µW","#9AA7BD"),
("+ Nanowatt Wake Domain (N1)",2.6,"~2.6 µW",DEEP),
("+ Sleep Bias (N3)",1.7,"~1.7 µW",BLUE)],300000,True,0.5)}</div>
<p class="body-l r4" style="margin-top:40px;">Log scale. Hot (85 °C): 60 µW → 24 µW → 3.9 µW. The tile idle figure stays “&lt;0.3W” as V1 states it; the watch is the part that never sleeps.</p>''','sim/budget.py. The V1 figure is whole-tile idle; the µW figures are the always-on path only.')

# 5 N1
sec('n1','dark',f'''{head("N1 · Nanowatt Wake Domain","The part that keeps watch has no clock running until an event arrives.")}
<div class="row r3" style="margin-top:56px;gap:56px;">
<div style="flex:1.2;">{bars([("Pitch (assumed)",20,"20 µW","#5B6B85"),("V2 clockless",1,"~1 µW",BLUE)],20,lw=300,vw=140)}
<p class="body-d" style="margin-top:36px;">Clockless latches, a pulse-injection crystal oscillator and a nW timer. Event edges from GNA, SONAR and HWTD wake it. Nothing switches in between.</p></div>
<div class="col" style="flex:1;">
<div class="card"><p class="tag">Based on</p><p class="body-d">510 pW 32 kHz crystal oscillator (U. Michigan, JSSC)</p><p class="body-d">5.8 nW CMOS wake-up timer (JSSC 2015)</p></div>
<div class="card"><p class="tag">Has to come true</p><p class="body-d">HWTD event inputs and level shifters fit in the rest of ~1 µW</p></div></div></div>''','Wake domain was the biggest item in the pitch budget (20 of 22 µW).')

# 6 N2
sec('n2','light',f'''{head("N2 · IGZO Warm Shelf","A copy of every weight lives on a shelf above the cores, so the SRAM can simply switch off.")}
<div class="row r3" style="margin-top:56px;gap:56px;">
<div style="flex:1.3;"><p class="tag">Refill 7.5 MB to wake all 88 TOPS · time</p><div style="margin-top:20px;">{bars([("From Kache (0.5 TB/s)",15.7,"15.7 µs","#9AA7BD"),("From ZAM rated",15.7,"15.7 µs + exit","#9AA7BD"),("From the IGZO shelf",0.98,"~1 µs",BLUE)],16,lw=300,vw=220)}</div>
<p class="tag" style="margin-top:40px;">Energy</p><div style="margin-top:20px;">{bars([("From Kache",25.2,"25 µJ","#9AA7BD"),("From ZAM rated",35.9,"36 µJ","#9AA7BD"),("From the IGZO shelf",3.1,"~3 µJ",BLUE)],36,lw=300,vw=220)}</div></div>
<div class="col" style="flex:1;">
<div class="card"><p class="tag">Why</p><p class="body-l">No retain-or-reload trade-off, no ZAM exit on any wake. HWTD can cut cores for even short gaps.</p></div>
<div class="card"><p class="tag">Based on</p><p class="body-l">imec IGZO 2T0C (&gt;400 s, later &gt;10³ s); the IGZO 06E already carries for Kache</p></div>
<div class="card"><p class="tag">Has to come true</p><p class="body-l">A free BEOL layer (~1.9 mm²), ~8 TB/s local bus, ≥1 s hot retention</p></div></div></div>''','Shelf refresh is ~0.1 nW at room temperature and ~0.07 µW even at 1 s hot retention.')

# 7 N3
sec('n3','dark',f'''{head("N3 · Sleep Bias","Asleep, the decided 06E buried bias layer pushes leakage down. Hot is where it pays.")}
<div class="r3" style="margin-top:64px;">{bars([("Hot floor, rejected pitch",59.6,"~60 µW","#5B6B85"),("Hot, with N1 + N2",24,"~24 µW","#5B6B85"),("Hot, + Sleep Bias",3.9,"~3.9 µW",BLUE)],60)}</div>
<div class="row r4" style="margin-top:56px;gap:40px;">
<div class="card" style="flex:1;"><p class="tag">Booked</p><p class="body-d">Only 10× less leakage, against 06E’s ~180× per 100 mV</p></div>
<div class="card" style="flex:1;"><p class="tag">Has to come true</p><p class="body-d">~100 mV of reverse bias from the buried layer (its range is already open)</p></div></div>''','No new layer: uses the Dec 16 aged-island bias layer. Node untouched.')

# 8 budget table
rows=[("Wake domain","20","20","1.0","1.0"),("Sentinel SRAM retention","0.2","19","0.003","0.24"),("Heartbeat, 10 Hz","0.3","0.3","0.3","0.3"),("SONAR compute, 1 Hz","0.3","0.3","0.3","0.3"),("Gated logic leakage","1","20","0.1","2.0"),("IGZO shelf refresh","—","—","0.0001","0.07")]
tr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a,b,c,d,e in rows)
sec('budget','light',f'''{head("Always-on budget, line by line","Every line got smaller. Two lines carried the change.")}
<div class="r3" style="margin-top:48px;"><table><tr><th>µW</th><th>Pitch 25 °C</th><th>Pitch 85 °C</th><th>V2 25 °C</th><th>V2 85 °C</th></tr>{tr}<tr><td><b>Total</b></td><td><b>~22</b></td><td><b>~60</b></td><td><b class="deep">~1.7</b></td><td><b class="deep">~3.9</b></td></tr></table></div>
<p class="body-l r4" style="margin-top:28px;">On a laptop’s 0.5 W browsing floor, 1.7 µW is about 0.0003%.</p>''','sim/budget.py and budget.out.')

# 9 N5
def gb(lab,a,b):
    return f'''<div class="col" style="gap:10px;"><p class="lbl">{lab}</p>
<div class="hrow"><p class="lbl small" style="width:200px;">HWTD</p><div class="bartrack"><div class="bar g" style="width:{a}%;background:#5B6B85;"></div></div><p class="val">{a}%</p></div>
<div class="hrow"><p class="lbl small" style="width:200px;">+ LPNPU</p><div class="bartrack"><div class="bar g" style="width:{b}%;background:{BLUE};"></div></div><p class="val">{b}%</p></div></div>'''
sec('n5','dark',f'''{head("N5 · Long-Rhythm Forecaster","The LPNPU hears rhythms the director can’t: 30 fps video, 33 ms a frame.")}
<div class="row r3" style="margin-top:48px;gap:56px;">
<div class="col" style="flex:1.4;gap:30px;"><p class="tag">Called right, 2 ms ahead · video-call trace</p>{gb("Video thread, 30 fps",56.8,75.7)}{gb("UI thread, 30 fps",0.8,12.8)}{gb("Whole trace",27.0,31.9)}</div>
<div class="col" style="flex:1;">
<div class="card"><p class="tag">How</p><p class="body-d">Directors search rhythms of 1–25 ms. The LPNPU searches to 50 ms and writes the forecast into HWTD’s prediction table.</p></div>
<div class="card"><p class="tag">Cost</p><p class="body-d">~4.9 GOP/s for 20 threads, 15–78 µW, only while awake: ~100× the director’s predictor, so it lives here</p></div></div></div>''','Pays in V1’s pre-staging of frequency, voltage and cache. Model on HWTD round-6 synthetic traces, same seed (sim/long_rhythm.py, per_thread.py). Gaming and compile unchanged; random office threads cannot be forecast. 1 ms ahead on the video thread: 74.6% to 84.0%. Placement EDP gap 2.6% to 2.5%.')

# 10 N4 + N6 loop diagram
sec('learn','light',f'''{head("N4 Delta Sentinel · N6 Learn-in-Place","Compute only on change. Learn only from what actually happened.")}
<div class="r3" style="position:absolute;left:128px;top:360px;width:1664px;height:520px;">
<div class="node" style="left:0;top:40px;width:360px;"><p class="tag">Sensors + telemetry</p><p>Change-only deltas in</p></div>
<div class="node" style="left:460px;top:40px;width:360px;border-color:{DEEP};"><p class="tag">Forecaster</p><p>Writes the prediction table</p></div>
<div class="node" style="left:920px;top:40px;width:360px;"><p class="tag">HWTD</p><p>Decides in &lt;100 ns</p></div>
<div class="node" style="left:920px;top:300px;width:360px;"><p class="tag">Outcome</p><p>Was the forecast right?</p></div>
<div class="node" style="left:460px;top:300px;width:360px;border-color:{AMB};"><p class="tag">Learn-in-Place</p><p>Retrain last layers, ~6 nJ</p></div>
<x-connector style="position:absolute;left:362px;top:95px;width:96px;height:4px;background:{DEEP};"></x-connector>
<x-connector style="position:absolute;left:822px;top:95px;width:96px;height:4px;background:{DEEP};"></x-connector>
<div style="position:absolute;left:1098px;top:180px;width:4px;height:118px;background:{DEEP};"></div>
<x-connector style="position:absolute;left:822px;top:355px;width:96px;height:4px;background:{AMB};"></x-connector>
<div style="position:absolute;left:638px;top:180px;width:4px;height:118px;background:{AMB};"></div>
<div class="node" style="left:1340px;top:40px;width:324px;"><p class="tag">Delta Sentinel</p><p>5–20× fewer ops on idle telemetry (to measure)</p><p>Based on Intel Loihi 2</p></div>
<div class="node" style="left:1340px;top:300px;width:324px;"><p class="tag">Learn-in-Place</p><p>~60 nW at 10 updates/s</p><p>Based on MIT 256 KB training</p></div>
</div>''','V1: "learns user habits and system patterns"; TD page: "LPNPU for continuous learning and adaptation". No cloud, no OS.')

# 11 N7 thermal twin
pts=[(0,60),(1,61),(2,63),(3,66),(4,70),(5,75),(6,79),(7,82),(8,84),(9,85),(10,85)]
sec('n7','dark',f'''{head("N7 · Thermal Twin","The LPNPU sees heat coming 1–10 ms before it lands.")}
<div class="row r3" style="margin-top:56px;gap:56px;">
<div style="flex:1.3;position:relative;height:460px;">
<svg width="900" height="400" viewBox="0 0 900 400" aria-label="Illustration: island temperature rising toward the 105 °C cap; the twin's forecast leads the measurement by 5 ms, so HWTD acts before the cap.">
<line x1="40" y1="40" x2="880" y2="40" stroke="#F2A93B" stroke-width="3" stroke-dasharray="10 8"/>
<path d="M40 360 C 240 350, 360 300, 460 220 S 700 70, 880 60" fill="none" stroke="#3AA0FF" stroke-width="6"/>
<path d="M40 380 C 340 370, 460 330, 560 250 S 800 100, 880 90" fill="none" stroke="#7F93B0" stroke-width="4" stroke-dasharray="6 8"/>
<line x1="460" y1="60" x2="460" y2="380" stroke="#3AA0FF" stroke-width="2"/>
</svg>
<p class="pin small" style="left:620px;top:0px;color:{AMB};">105 °C cap</p>
<p class="pin small" style="left:200px;top:250px;color:{BLUE};">Twin forecast</p>
<p class="pin small" style="left:560px;top:330px;color:#7F93B0;">Measured, 5 ms later</p>
<p class="pin small" style="left:470px;top:400px;color:#BFD0E6;">HWTD plans here</p></div>
<div class="col" style="flex:1;">
<div class="card"><p class="tag">Reads</p><p class="body-d">HWTD’s Island Sense Mesh, 108 CPU islands</p></div>
<div class="card"><p class="tag">Cost</p><p class="body-d">~2.2 GOP/s, 7–34 µW, only with the Compute Tile awake</p></div>
<div class="card"><p class="tag">Has to come true</p><p class="body-d">≤1 K error 5 ms ahead on a HotSpot run of X9</p></div></div></div>''','Illustration, not a simulation result. V1: "fewer thermal missteps". Feeds V8 HyperBOOST window planning.')

# 12 N8 neuron cores grid
def grid(n,total=44):
    return ''.join(f'<div class="core{" on" if i<n else ""}" style="width:30px;height:30px;border-radius:5px;"></div>' for i in range(total))
fams=[("Atom 500 · Atom Ultra 500","88 TOPS",44),("Core 500","88 TOPS",44),("Core Ultra 500 (default)","88 TOPS",44),("Core Xeon 500","88 TOPS",44),("Core i500 · no LPNPU","—",0)]
fr=''.join(f'<div class="hrow"><p class="lbl" style="width:600px;">{a}</p><div style="display:grid;grid-template-columns:repeat(22,30px);gap:6px;">{grid(n)}</div><p class="val">{(b+" = "+str(n)) if n else "none"}</p></div>' for a,b,n in fams)
sec('n8','light',f'''{head("N8 · Neuron Cores","Scalability through cores: 44 cores of 2 TOPS, woken one at a time.")}
<div class="col r3" style="margin-top:56px;gap:34px;">{fr}</div>
<p class="body-l r4" style="margin-top:40px;">44 cores in 4 clusters of 11. HWTD wakes one core at a time, about 32 mW a step at peak efficiency. Sizes follow the V1 family pages; Core Ultra 500 states no figure, so it takes the full 88 TOPS (proposed).</p>''','Family pages win over SKU pages (Francis, Dec 18); the SKU 20/24/28/32 TOPS are not used.')

# 13 wake timeline
ev=[("Event to Sentinel","<1 µs",0.000001),("Sentinel to all 88 TOPS (shelf)","~1 µs",0.000001),("Keyword end to awake Darkmont","~20 ms",0.02),("V1 SONAR display wake","<100 ms",0.1)]
sec('wake','dark',f'''{head("Wake chain","Every step sits far inside V1’s promises.")}
<div class="r3" style="margin-top:64px;">{bars([(a,b*1e9,c,BLUE if i<2 else ("#7F93B0" if i==3 else AMB)) for i,(a,c,b) in enumerate(ev)],1e8,True,100)}</div>
<p class="body-d r4" style="margin-top:44px;">Wake-on-voice default (proposed): GNA detects → the Sentinel verifies (+0.6 µW) → HWTD → Darkmont (“&lt;1 ns power gating”, V1 LPE). “System responsive before user finishes speaking” holds.</p>''','Log scale in ns. The 20 ms is set by the keyword decision.')

# 14 assistant
sec('n9','light',f'''{head("N9 · Ternary assistant option (role 5)","Twice the model at half the energy, if Francis keeps the assistant.")}
<div class="r3" style="margin-top:56px;">{bars([("1B INT4, Kache (pitch default)",0.86,"0.86 mJ/token","#9AA7BD"),("2B ternary, Kache",0.43,"0.43 mJ/token",BLUE),("1B INT4, LPDDR6X (Atom)",6.45,"~6.5 mJ/token","#9AA7BD"),("2B ternary, LPDDR6X (Atom)",2.81,"~2.8 mJ/token",DEEP)],6.5)}</div>
<div class="row r4" style="margin-top:48px;gap:40px;">
<div class="card" style="flex:1;"><p class="tag">While talking</p><p class="body-l">2.8 mW → 1.4 mW (Kache); 21 → 9 mW on Atom</p></div>
<div class="card" style="flex:1;"><p class="tag">Cost</p><p class="body-l">Adds a ternary/INT2 mode to V1’s “INT4, INT8, FP8, BF16”</p></div>
<div class="card" style="flex:1;"><p class="tag">Based on</p><p class="body-l">Microsoft BitNet b1.58 2B4T (0.4 GB)</p></div></div>''','τ 3.5 assumed. Atom and Atom Ultra have no Kache and no ZAM (V1: LPDDR6X only); ~3 pJ/bit assumed for LPDDR6X.')

# 15 SONAR approach sense
sec('n10','dark',f'''{head("N10 · SONAR Approach Sense","Same Doppler presence. Now it knows which way you’re moving, and who else is there.")}
<div class="row r3" style="margin-top:48px;gap:56px;">
<div style="flex:1.2;position:relative;height:480px;">
<svg width="820" height="460" viewBox="0 0 820 460" aria-label="Top view: laptop at the bottom, Wi-Fi sensing arcs reaching about 3 m, the user in front and an onlooker approaching from behind the user's shoulder.">
<rect x="340" y="400" width="140" height="40" rx="8" fill="#3AA0FF"/>
<path d="M200 400 A 210 210 0 0 1 620 400" fill="none" stroke="#2A3A55" stroke-width="3"/>
<path d="M100 400 A 310 310 0 0 1 720 400" fill="none" stroke="#2A3A55" stroke-width="3"/>
<path d="M10 400 A 400 400 0 0 1 810 400" fill="none" stroke="#2A3A55" stroke-width="3"/>
<circle cx="410" cy="300" r="26" fill="#F4F1EA"/>
<circle cx="600" cy="140" r="26" fill="#F2A93B"/>
<path d="M600 140 L 520 230" stroke="#F2A93B" stroke-width="5" marker-end="url(#a)"/>
<defs><marker id="a" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#F2A93B"/></marker></defs>
</svg>
<p class="pin small" style="left:300px;top:448px;color:{BLUE};">Laptop</p>
<p class="pin small" style="left:300px;top:250px;color:#F4F1EA;">User</p>
<p class="pin small" style="left:650px;top:150px;color:{AMB};">Onlooker</p>
<p class="pin small" style="left:20px;top:20px;color:#7F93B0;">~3 m</p></div>
<div class="col" style="flex:1;">
<div class="card"><p class="tag">Adds</p><p class="body-d">Approach vs leave, bearing, one person vs several</p></div>
<div class="card"><p class="tag">Onlooker alert</p><p class="body-d">Blur or lock when someone comes close behind</p></div>
<div class="card"><p class="tag">Privacy and cost</p><p class="body-d">No image, ever · a few MOP/s, µW class · based on IEEE 802.11bf-2025</p></div></div></div>''','Angle estimation on 4 antennas at 1 kHz is a few MOP/s.')

# 16 sealed sentinel
sec('n11','light',f'''{head("N11 · Sealed Sentinel","Raw sound and raw radio never leave the chip’s watch path. Only events do.")}
<div class="r3" style="position:absolute;left:128px;top:380px;width:1664px;height:440px;">
<div style="position:absolute;left:0;top:0;width:1000px;height:420px;border:3px dashed {DEEP};border-radius:24px;box-sizing:border-box;padding:20px 28px;"><p class="tag">Sealed path</p></div>
<div class="node" style="left:40px;top:90px;width:280px;"><p>Microphones → GNA</p></div>
<div class="node" style="left:40px;top:260px;width:280px;"><p>Wi-Fi channel data → Killer S1</p></div>
<div class="node" style="left:420px;top:170px;width:340px;border-color:{DEEP};"><p class="tag">Sentinel</p><p>Keyword, presence, approach</p></div>
<x-connector style="position:absolute;left:320px;top:135px;width:100px;height:4px;background:{DEEP};"></x-connector>
<x-connector style="position:absolute;left:320px;top:305px;width:100px;height:4px;background:{DEEP};"></x-connector>
<x-connector style="position:absolute;left:760px;top:215px;width:340px;height:4px;background:{AMB};"></x-connector>
<div class="node" style="left:1100px;top:120px;width:564px;border-color:{AMB};"><p class="tag">Out: events only</p><p>“present” · “approaching” · “keyword” · “onlooker”</p><p class="body-l">Zero cost: a dataflow rule. Meets the 06E zero-cost security rule.</p></div>
</div>''','Weights in ZAM stay covered by TME-MK (V1).')

# 17 carried
car=[("C1","Sentinel core","Kept; SRAM now 64 KB (small hot array, 0.2 V assist cell)"),("C2","Event-driven wake","Kept"),("C3","Prediction table","Kept; fed by N5–N7"),("C4","0.2 V mode","Kept as 31 TOPS; TOPS/W waits on the SRAM rail"),("C5","Wake chain ~20 ms","Kept"),("C6","SONAR duty-cycled","Kept; N10 builds on it"),("C7","0.5 TB/s port","Kept; off the wake path"),("C8","Vault Ferro state","Kept"),("C9","HNPU drafting (role 4)","Francis question; not on Atom"),("C10","Always-on assistant (role 5)","Francis question; N9 option")]
tr=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in car)
sec('carried','dark',f'''{head("Carried from the rejected pitch","Material, re-checked. Nothing regressed; one item replaced.")}
<div class="r3" style="margin-top:40px;"><table><tr><th>#</th><th>Technology</th><th>Status now</th></tr>{tr}</table></div>
<p class="body-d r4" style="margin-top:20px;">Replaced: retain-or-reload of 7.5 MB → the IGZO Warm Shelf (N2).</p>''','All proposed.')

# 18 conflicts
cf=[("06E SRAM rails (Francis)","Sentinel 64 KB fine at 0.2 V; quote 0.2 V mode as 31 TOPS, no TOPS/W yet"),("Wake-on-voice on LPNPU and GNA pages","Two-stage: GNA detects, Sentinel verifies; noise suppression to GNA"),("“Never powers down” vs “even when the LPNPU does”","Sentinel never sleeps; Neuron Cores power down"),("Killer S1 “<10 mW continuously”","Compute is µW; the mW are the radio’s"),("Core Ultra 500: no LPNPU figure on the family page","Full 88 TOPS (44 cores)"),("Atom, Atom Ultra: no HNPU, Kache or ZAM (LPDDR6X)","No role 4; assistant reads LPDDR6X")]
tr=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in cf)
sec('conflicts','light',f'''{head("V1 conflicts and the defaults taken","Six V1 conflicts, six proposed defaults.")}
<div class="r3" style="margin-top:40px;"><table><tr><th>Conflict</th><th>Default (proposed)</th></tr>{tr}</table></div>''','HNPU "~0.3–0.5 W continuous" = level-1 escalation load; IPU scene AI stays LPNPU work.')

# 19 come true
ct=[("N1","Wake domain ~1 µW incl. HWTD inputs"),("N2","Free IGZO BEOL layer, ~8 TB/s bus, ≥1 s hot retention"),("N3","~100 mV reverse bias from the buried layer"),("N5","Gains hold on captured traces"),("N7","≤1 K error 5 ms ahead on HotSpot"),("N9","τ ≈ 3.5 on small assistant targets")]
cards=''.join(f'<div class="card"><p class="tag">{a}</p><p class="body-d">{b}</p></div>' for a,b in ct)
sec('come-true','dark',f'''{head("What has to come true","Six conditions. N2 carries the most.")}
<div class="r3" style="margin-top:48px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;">{cards}</div>''','From REPORT.md §8.')

# 20 francis (amber)
qs=["Wake-on-voice: GNA detects → LPNPU verifies → Darkmont? [yes]","Role 4, drafting for the HNPU? [yes, HWTD-optional]","Role 5, always-on assistant? [yes, HWTD-optional]","If role 5: 1B INT4 or 2B ternary? [2B ternary]","SONAR onlooker alert? [yes, off by default]","44 × 2-TOPS Neuron Cores, full 88 TOPS on Core Ultra 500? [yes]","Sentinel never sleeps, Neuron Cores power down? [yes]"]
li=''.join(f'<li>{q}</li>' for q in qs)
sec('francis','amber',f'''<p class="eyebrow r1">For Francis</p>
<h2 class="r2">Seven decisions, with a proposed default for each.</h2>
<ol class="r3" style="margin-top:44px;font-size:36px;line-height:1.6;">{li}</ol>''','Defaults in brackets, all proposed.')

# 21 sources
src=["V1: Intel/Eventide/Tile/LPNPU, Intel/Eventide and the pages in V1-FRAMING.md","Earlier V2: lpnpu/README, ROUND2, ROUND3, SENTINEL, ROUND8-ASSISTANT, REPORT (rejected)","HWTD V2 SUMMARY and sim/predictor_depth.py · 06E DEC16, LOW-VOLTAGE-0.2V, ELECTRICAL","510 pW 32 kHz XO (U. Michigan) · 5.8 nW wake-up timer (JSSC 2015)","Loihi 2 graded spikes (arXiv 2310.03251) · sigma-delta on Loihi 2 (arXiv 2505.06417)","BitNet b1.58 2B4T (arXiv 2504.12285) · On-Device Training Under 256KB (arXiv 2206.15472)","IEEE 802.11bf-2025 · imec IGZO 2T0C DRAM · IGZO eDRAM CIM (ISCAS 2021)"]
li=''.join(f'<li>{s}</li>' for s in src)
sec('sources','light',f'''{head("Sources","Links are in REPORT.md §10.")}
<ul class="r3 body-l" style="margin-top:40px;font-size:26px;line-height:1.6;">{li}</ul>''','Report: docs/v2/intel/eventide/tiles/lpnpu/v2/REPORT.md on v2-docs.')

order=['cover','architecture','floor','n1','n2','n3','budget','n5','learn','n7','n8','wake','n9','n10','n11','conflicts','come-true','francis']
for k in order: open(f'{OUT}/{k}.html','w').write(S[k])
deck={"v":5,"createdOnFiles":{"v":1,"at":"2026-12-18T04:37:50Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"LPNPU V2 report","cover":"cover","order":order,
"sections":{"s1":{"description":"The answer: an always-on layer that costs almost nothing","start":"cover"},"s2":{"description":"The floor: wake domain, IGZO shelf, sleep bias","start":"n1"},"s3":{"description":"The co-pilot: forecasting, learning, heat","start":"n5"},"s4":{"description":"Scale, wake, assistant, SONAR, privacy","start":"n8"},"s5":{"description":"Conflicts, risks, questions","start":"conflicts"}},
"faces":{"space-grotesk":{"family":"Space Grotesk","href":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap"},"inter":{"family":"Inter","href":"https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap"},"jetbrains-mono":{"family":"JetBrains Mono","href":"https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap"}},"designSystems":[]}
json.dump(deck,open('/tmp/lpdeck/project/deck.json','w'))
print(len(order))
