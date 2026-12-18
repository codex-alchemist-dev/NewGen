import os
D='/tmp/mfxdeck/project/slides'
S={}
ARROW='<svg class="arrow" viewBox="0 0 56 28" width="56" height="28" aria-label="leads to"><path d="M2 14h44M36 4l12 10-12 10" stroke="#4CC9F0" stroke-width="4" fill="none"/></svg>'
def bars(rows, mx, unit=''):
    out=['<div class="bars">']
    for i,(lab,v,cls,txt) in enumerate(rows):
        w=max(0.6,100*v/mx)
        out.append(f'<div class="bar fadein d{min(i,4)}"><p class="lab">{lab}</p><div class="track"><div class="fill {cls} grow" style="width:{w:.1f}%"></div></div><p class="val">{txt}</p></div>')
    out.append('</div>'); return ''.join(out)
def legend(items): return '<div class="legend">'+''.join(f'<p><span class="sw" style="background:{c}"></span>{t}</p>' for c,t in items)+'</div>'
def sec(id,body,cls='',notes='',src=''):
    s=f'<section id="{id}" class="{cls}" data-transition="fade">{body}'
    if src: s+=f'<p class="source">{src}</p>'
    if notes: s+=f'<aside>{notes}</aside>'
    S[id]=s+'</section>'

sec('cover','''<p class="eyebrow" style="color:#ff4d4d">REJECTED (Francis, Dec 18): every proposal in this deck is rejected; only the 06E decode lanes stand. Current baseline: V1, per V1-AUDIT.md</p>
<p class="eyebrow">Intel Eventide · MFX QuickSync Low-Power · V2 report</p>
<h1 style="width:1500px">MFX decode lanes<br><span style="color:#4CC9F0">on Intel 06E</span></h1>
<p class="lede" style="margin-top:32px;width:1400px">An array of small, slow decode lanes on the efficiency node, lit per stream by Thread Director.</p>
<div class="row" style="margin-top:24px">
<div class="card fadein d1" style="width:400px"><p class="big v1">125 mW</p><p>4K60 AV1 at V1’s rate</p></div>
<div class="card fadein d2" style="width:400px"><p class="big">10 mW</p><p>4K60 AV1 on 06E, 0.20 V rung</p></div>
<div class="card fadein d3" style="width:400px"><p class="big">0.41 W</p><p>8K120 AV1 peak (V1: 1.0 W)</p></div>
</div>''','',
'One decided item: decode lanes on 06E (Francis, Dec 18). Everything else in this deck is proposed.',
'Dec 18 2026 · proposed except the 06E node call · numbers: docs/v2/intel/eventide/tiles/mfx/v2/mfx_v2_calc.py')

sec('decision','''<p class="eyebrow">Decided · Francis, Dec 18</p>
<h2>The decode lanes move to Intel 06E.</h2>
<div class="flow" style="margin-top:16px">
<div class="node v1b fadein d1" style="flex:none;width:520px"><p class="tag">V1</p><h3>Intel 14A-E</h3><p>0.65–0.75 V · 16× logic vs 22 nm · 4.4× SRAM · lane 2.03 mm²</p></div>
''' + ARROW.replace('class="arrow"','class="arrow fadein d2"') + '''
<div class="node hot fadein d3"><p class="tag dec">V2 · decided</p><h3>Intel 06E · LP Island</h3><p>0.20–0.45 V rails · Vmin Ladder 0.20 / 0.25 / 0.30 V · 60× logic · 9.2× signature-cell SRAM · lane 0.54 mm² · standby ≤1 pA/µm</p></div>
</div>
<div class="row" style="margin-top:40px">
<div class="card" style="flex:1"><h3>What it buys</h3><p>Energy per pixel falls with V²: ×0.082 at 0.20 V against V1’s 0.70 V point.</p></div>
<div class="card" style="flex:1"><h3>What it costs</h3><p>A slow lane. At 0.45 V a 06E lane does 56 Mpx/s against 500 on 14A-E, so throughput comes from count.</p></div>
<div class="card" style="flex:1"><h3>What it fixes</h3><p>V1’s “Intel 14A-E · LP Island” label. On 06E, MFX sits on the LP Island node in fact.</p></div>
</div>''','','Why: 06E is the efficiency node and the IPU already moved there. The trade (more lanes) was raised with the decision.',
'Sources: 06E DECISIONS (voltage ladder), 06E ELECTRICAL §4, tiles_x9.json node factors, 14A-E ELECTRICAL §1.')

rows=[('0.20 V',19.9,'',''),('0.25 V',30.0,'',''),('0.30 V',38.1,'',''),('0.45 V',55.9,'','')]
inv={'0.20 V':29.0,'0.25 V':43.6,'0.30 V':55.4,'0.45 V':81.3}
en={'0.20 V':'×0.082','0.25 V':'×0.128','0.30 V':'×0.184','0.45 V':'×0.413'}
b='<div class="bars">'
for i,(l,v,_,_) in enumerate(rows):
    b+=f'<div class="bar fadein d{i}"><p class="lab">{l} · energy {en[l]}</p><div class="track"><div class="fill ghost grow" style="position:absolute;left:0;top:0;width:{inv[l]/90*100:.1f}%"></div><div class="fill grow" style="position:absolute;left:0;top:0;width:{v/90*100:.1f}%"></div></div><p class="val">{v} ({inv[l]}) Mpx/s</p></div>'
b+='</div>'
sec('lanes',f'''<p class="eyebrow">Lane speed per rung</p>
<h2>Each rung trades speed for energy.</h2>
<p class="lede">Pixels per second for one 06E decode lane, and the energy factor against V1. Light bars add Inversa’s drive gain, which the repo model leaves out.</p>
{b}
{legend([('#4CC9F0','Repo Ion model (sizing basis)'),('#2E6E86','With Inversa 1.33× gate gain (upside)')])}''','alt',
'Lane rate = 0.5 Gpx/s × (Ion/V on 06E) ÷ (855 µA/µm ÷ 0.70 V on 14A-E). Energy = (V/0.70)², equal capacitance, conservative.',
'06E Ion = 220·((V−0.12)/0.88)^1.3 µA/µm (06E ELECTRICAL §4). Reference lane: 14A-E at 0.70 V, 0.5 Gpx/s (MX-4).')

cores=''.join('<div class="core">'+''.join('<div class="ln on"></div>' for _ in range(8))+'</div>' for _ in range(9))
ab=bars([('V1: 8 lanes, 14A-E',16.2,'v1','16.2 mm²'),('V2: 72 lanes, 06E',39.0,'','39.0 mm²'),('V2 with Inversa: 49 lanes',26.5,'ghost','26.5 mm²'),('V1’s area on 06E: 30 lanes',16.2,'ghost','misses 8K60')],42)
sec('cores',f'''<p class="eyebrow">MX-13 · MFX cores</p>
<h2>Nine cores of eight lanes hold V1’s 8K120.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="width:760px"><div class="lanegrid" style="grid-template-columns:repeat(3,1fr)">{cores}</div>
<p style="font-size:24px">Laptop families: 9 cores, 72 lanes, 4.03 Gpx/s at 0.45 V. Atom Ultra 500: 4 cores. Atom 500: 2 cores (V1’s “2 cores, compact”).</p></div>
<div class="col" style="flex:1"><h3>Decode-logic area</h3>{ab}
<p style="font-size:24px;margin-top:12px">Holding V1’s top tier is what costs the area. Default (proposed): 9 cores.</p></div>
</div>''','',
'One block, the lane, eight to a core. Scalability through cores.',
'Lane area: V1 decode 20 mm² at N3B (tiles_x9.json) × 13/16 (14A-E) or × 13/60 (06E), ÷ 8 lanes.')

sec('rung',f'''<p class="eyebrow">MX-14 · Lowest-Rung Decode</p>
<h2>Thread Director picks the lowest rung that keeps up.</h2>
<p class="lede">4K60 AV1, one stream. With 72 lanes there is room to run on 25 lanes at 0.20 V and power-cut the rest.</p>
{bars([('V1 rate (0.25 nJ/px)',125,'v1','125 mW'),('0.45 V · 9 lanes',51.7,'','51.7 mW'),('0.30 V · 14 lanes',23.0,'','23.0 mW'),('0.25 V · 17 lanes',15.9,'','15.9 mW'),('0.20 V · 25 lanes',10.2,'','10.2 mW'),('0.20 V with M2 lanes',4.9,'ghost','4.9 mW')],130)}
<p style="margin-top:28px;font-size:26px;color:#F2EFE6">Even if the island settles on its highest ladder step, 4K60 stays at 23 mW: 5.4× below V1’s rate.</p>''','alt',
'Wide-and-slow is the second of HWTD’s two power levers (06E ELECTRICAL §7g).',
'Pixel rate 0.498 Gpx/s × energy per pixel at each rung (mfx_v2_calc.py §4).')

pk=[('H.264 4K60',0.6,0.049),('VP9 4K60',0.7,0.057),('H.265 8K60',0.8,0.102),('AV1 8K120',1.0,0.413),('AV2 8K120',1.2,0.496)]
pb='<div class="bars">'
for i,(l,a,b2) in enumerate(pk):
    pb+=f'<div class="bar fadein d{min(i,4)}"><p class="lab">{l}</p><div class="track" style="height:64px"><div class="fill v1 grow" style="height:28px;width:{a/1.25*100:.1f}%"></div><div class="fill grow" style="height:28px;margin-top:8px;width:{b2/1.25*100:.1f}%"></div></div><p class="val">{a:.1f} → {b2:.3f} W</p></div>'
pb+='</div>'
sec('peaks',f'''<p class="eyebrow">MX-25 · V1’s codec table, re-priced</p>
<h2>Every V1 row drops on 06E.</h2>
{pb}
{legend([('#F4A259','V1 page, 14A-E'),('#4CC9F0','V2, 06E, lowest rung that fits in 72 lanes')])}''','',
'V1 basis (no M2). Legacy codecs at 4K60 run on 25 lanes at 0.20 V; AV1/AV2 8K120 needs the 0.45 V top rung.',
'mfx_v2_calc.py §5. AV2 at AV1’s energy per pixel at the peak would need 77 lanes (MX-2, not taken by default).')

frames=[34,12,10,46,11,9,13,40,12,10]
fb=''.join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px"><div class="fadein d{min(i//2,4)}" style="width:100%;height:{h*5}px;background:{"#F4A259" if h>30 else "#4CC9F0"};border-radius:6px"></div><p style="font-size:24px">{"I" if h>30 else "P"}</p></div>' for i,h in enumerate(frames))
sec('pacing',f'''<p class="eyebrow">MX-15 · Bits-Ahead Pacing</p>
<h2>Know the work before the first pixel.</h2>
<div class="row" style="margin-top:8px;align-items:flex-end">
<div class="col" style="width:900px"><p style="font-size:24px">Compressed size of the next frames, read from the bitstream buffer</p>
<div style="display:flex;gap:12px;height:260px;align-items:flex-end">{fb}</div>
<p style="font-size:24px">Big frames (amber, “I”) get more lanes; small frames (cyan, “P”) drop a rung.</p></div>
<div class="col" style="flex:1">
<div class="node hot"><h3>1 · Read sizes</h3><p>Lanes report the next frames’ bit counts to Thread Director.</p></div>
<div class="node hot"><h3>2 · Set rung and lanes</h3><p>Entropy work tracks bits, so the setting lands before the frame, never after a stall.</p></div>
<div class="node hot"><h3>3 · Check</h3><p>Stall counters (MX-5) confirm and correct.</p></div>
</div></div>''','alt',
'Telemetry only; zero area beyond counters.',
'Precedent: frame-based DVFS for MPEG decoding from workload prediction (Choi, Pedram et al., ICCAD 2002). Frame sizes shown are illustrative.')

tiles=''.join(f'<div style="height:38px;border-radius:4px;background:{"#4CC9F0" if i<17*3 else "#2C3B5E"}"></div>' for i in range(49))
sec('calls',f'''<p class="eyebrow">MX-16 · Lane-per-Stream Calls</p>
<h2>A 49-person gallery for 6.9 mW.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="width:620px"><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px">{tiles}</div>
<p style="font-size:24px">7 × 7 gallery, 360p30 each: 0.34 Gpx/s on 17 lanes at 0.20 V. Each stream owns its lanes; no context switching.</p></div>
<div class="col" style="flex:1">{bars([('Gallery, V1 rate',85.1,'v1','85.1 mW'),('Gallery, 06E',6.9,'','6.9 mW'),('Gallery, 06E + M2',3.3,'ghost','3.3 mW'),('1080p30, V1 rate',15.6,'v1','15.6 mW'),('1080p30, 06E',1.3,'','1.3 mW')],90)}
<p style="font-size:24px;margin-top:16px">V1: “Multiple concurrent streams remain smooth without hogging computational resources.” Now with a number.</p></div>
</div>''','',
'MX-3 kept: 4 × 1080p60 + 4K60 = 1.0 Gpx/s on 50 lanes at 0.20 V, 20 mW (V1 rate 250 mW).',
'mfx_v2_calc.py §4.')

cells=[1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0]
cg=''.join(f'<div style="height:70px;border-radius:4px;background:{"#4CC9F0" if c else "#2C3B5E"}"></div>' for c in cells)
sec('skipmap',f'''<p class="eyebrow">MX-17 · Skip-Map Damage Hints</p>
<h2>The decoder already knows what didn’t change.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="width:640px"><div style="display:grid;grid-template-columns:repeat(8,1fr);gap:6px">{cg}</div>
<p style="font-size:24px">Skipped blocks (zero residual, zero motion) are pixels that stayed the same. MFX hands Display and 2D Kanvas the map; the panel rewrites only the cyan blocks.</p></div>
<div class="col" style="flex:1"><h3>4K60 panel drive</h3>{bars([('No hints',22.4,'v1','22.4 mW'),('30% skip',15.7,'','15.7 mW'),('60% skip',9.0,'','9.0 mW'),('90% skip',2.2,'','2.2 mW')],24)}
<p style="font-size:24px;margin-top:12px">Cross-tile: needs Display and 2D Kanvas to take the map.</p></div>
</div>''','alt','Skip share is content-dependent; static and talking-head scenes skip most.',
'Drive basis: 373 µJ per full 4K frame (Display/2DKR agreed figure: damaged px × 3 writes × 15 pJ).')

sec('grain','''<p class="eyebrow">MX-18 · Grain at Scanout</p>
<h2>Film grain is added on the way to the panel.</h2>
<div class="flow" style="margin-top:24px">
<div class="node hot fadein d1"><h3>MFX decodes</h3><p>Clean frame plus the stream’s grain parameters.</p></div>''' + ARROW + '''
<div class="node fadein d2"><h3>Frame stored clean</h3><p>Smooth frames compress better and skip more (MX-17).</p></div>''' + ARROW + '''
<div class="node hot fadein d3"><h3>2D Kanvas adds grain</h3><p>Synthesised while composing, the way the codec defines it.</p></div>''' + ARROW + '''
<div class="node fadein d4"><h3>Panel</h3><p>The picture the creator graded.</p></div>
</div>
<div class="card" style="margin-top:48px"><h3>Why it holds</h3><p>In AV1 and AV2, film grain is a decoder-side synthesis applied to output frames only. It never enters a reference frame, so moving it after storage changes nothing the decoder relies on.</p></div>''','',
'Cross-tile with 2D Kanvas, through the coordinator.','AV1 specification, film grain synthesis process (output-only).')

sec('protected','''<p class="eyebrow">MX-19 · Protected Lanes</p>
<h2>Premium 4K stays protected end to end.</h2>
<div class="flow" style="margin-top:24px">
<div class="node fadein d1"><h3>PSM security tile</h3><p>Holds and unwraps content keys.</p></div>''' + ARROW + '''
<div class="node hot fadein d2"><h3>Lane input</h3><p>Each lane decrypts its slice (AES, CENC / CBCS).</p></div>''' + ARROW + '''
<div class="node hot fadein d3"><h3>TME-MK region</h3><p>References and output frames stay encrypted in memory.</p></div>''' + ARROW + '''
<div class="node fadein d4"><h3>Display</h3><p>Nothing in the clear leaves the tile.</p></div>
</div>
<div class="row" style="margin-top:48px">
<div class="card" style="flex:1"><h3>Why</h3><p>Streaming services gate native 4K and HDR on a hardware-protected decode path. This is what lets V1’s “run at native resolution” hold for protected titles.</p></div>
<div class="card" style="flex:1"><h3>Cost</h3><p>One small AES block per lane (not sized). Keys and memory encryption reuse V1 blocks: PSM, and TME-MK on every SKU.</p></div>
</div>''','alt','','V1: TME-MK listed on every SKU page.')

sec('memory',f'''<p class="eyebrow">MX-24 · Where references live</p>
<h2>Kache where it exists. On the tile where it doesn’t.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="width:700px"><table>
<tr><th>Family</th><th>Memory (V1)</th><th>References</th></tr>
<tr><td>Core 500, Ultra, Xeon</td><td>ZAM + Kache</td><td>Kache, compressed (M4)</td></tr>
<tr><td>Core i500</td><td>Conventional DDR6, no ZAM; Kache Kore</td><td>Kache, compressed (M4)</td></tr>
<tr><td>Atom, Atom Ultra</td><td>LPDDR6X; no ZAM, no Kache</td><td>On the tile at 1080p (MX-24)</td></tr>
</table></div>
<div class="col" style="flex:1"><h3>Reference reads, 4K60 / 1080p30</h3>{bars([('ZAM, 4K60',28.8,'v1','28.8 mW'),('Kache + comp., 4K60',5.8,'','5.8 mW'),('LPDDR6X raw, 4K60',72,'v1','72 mW'),('LPDDR6X + comp., 4K60',43.2,'v1','43.2 mW'),('Atom on-tile, 1080p',0.4,'','0 mW')],75)}
<p style="font-size:24px;margin-top:12px">Ref-Resident 1080p: 8 compressed slots, 18.7 MB in 2.2 mm² of 06E signature-cell SRAM.</p></div>
</div>''','',
'LPDDR6X at 3.0 pJ/bit is an assumption: about 4 pJ/bit LPDDR5X class, less 20–30% per SK hynix and Synopsys.',
'Refs read at 2× the frame after the 4 MB on-tile cache; lossless compression −40% (assumption). mfx_v2_calc.py §12.')

sec('m2',f'''<p class="eyebrow">M2 · lane design target</p>
<h2>A 2021 decoder already beat V1’s energy per pixel.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="flex:1">{bars([('V1 MFX, 14A-E',0.25,'v1','0.25 nJ/px'),('Samsung, 5 nm, 2021',0.12,'ghost','0.12 nJ/px'),('M2 lane on 06E, 0.45 V',0.0496,'','0.050 nJ/px'),('M2 lane on 06E, 0.20 V',0.0098,'','0.010 nJ/px')],0.27)}</div>
<div class="col" style="width:560px"><div class="card"><p class="big">4.9 mW</p><p>4K60 AV1 with M2 lanes</p></div><div class="card"><p class="big">0.20 W</p><p>8K120 AV1 peak with M2 lanes</p></div></div>
</div>
<p style="margin-top:28px;font-size:26px;color:#F2EFE6">Default (proposed): design the lanes to the 0.12 nJ/px class. The V1-basis figures stay beside it as the floor.</p>''','alt',
'Only the paper’s title figure was found; voltage, area and clock were not.',
'Samsung Electronics, ISSCC 2021 paper 4.8, “An Area and Energy Efficient 0.12nJ/Pixel 8K 30fps AV1 Video Decoder in 5nm CMOS Process”.')

sec('reach',f'''<p class="eyebrow">MX-22 · Reach tier (option)</p>
<h2>16K60 decode for less than V1 spent on 8K120.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="flex:1"><h3>Power at the top tier</h3>{bars([('V1: AV1 8K120',1.0,'v1','1.00 W'),('16K60 AV1, 06E',0.827,'','0.83 W'),('16K60 AV1, 06E + M2',0.395,'ghost','0.40 W')],1.1)}
<h3 style="margin-top:32px">Lanes and area</h3>{bars([('Default, 8K120',39.0,'','72 · 39.0 mm²'),('16K60, repo model',77.5,'v1','143 · 77.5 mm²'),('16K60, Inversa',53.1,'ghost','98 · 53.1 mm²')],80)}</div>
<div class="col" style="width:520px"><div class="card"><h3>Why 16K60</h3><p>It matches NewGen’s own 16K display line (Display tile, XCD-LED). 8K240 is the same pixel rate but overlaps BionzXR’s V1 AV1 8K240 decode.</p></div>
<div class="card"><h3>Cost</h3><p>Twice the lane array. On Francis’s list; not the default.</p></div></div>
</div>''','','',
'7.96 Gpx/s at the 0.45 V rung. mfx_v2_calc.py §7.')

hb='<div class="bars">'
for i,(l,a,b2) in enumerate([('16" / 70 Wh',109,127),('14" / 70 Wh',126,151),('16" / 99 Wh',154,180),('14" / 99 Wh',178,213)]):
    hb+=f'<div class="bar fadein d{i}"><p class="lab">{l}</p><div class="track" style="height:64px"><div class="fill v1 grow" style="height:28px;width:{a/230*100:.1f}%"></div><div class="fill grow" style="height:28px;margin-top:8px;width:{b2/230*100:.1f}%"></div></div><p class="val">{a} → {b2} h</p></div>'
hb+='</div>'
sec('battery',f'''<p class="eyebrow">Battery · 4K video, Kache families</p>
<h2>Video gains a sixth of its runtime.</h2>
<p class="lede">The families ledger (round 4h) with only the MFX line changed: 93 mW → 10.2 mW.</p>
{hb}
{legend([('#F4A259','Ledger 4h today'),('#4CC9F0','With MFX on 06E (V1 basis)')])}
<p style="margin-top:24px;font-size:26px;color:#F2EFE6">Calls barely move (88 → 89 h): decode was already small there. The call’s levers are encode and the camera.</p>''','statement-no alt',
'The families thread owns the ledger; these hours change only the MFX line. With M2: 129 h and 216 h.',
'families/ACTIVE-LEDGER.md round 4h; draw = loads ÷ 0.9. mfx_v2_calc.py §8.')

lanes72=''.join(f'<div class="ln {"v1" if k==40 else "on"}"></div>' for k in range(72))
sec('tiers',f'''<p class="eyebrow">MX-20 Self-Fencing Lanes · MX-21 Codec-Tiered Lanes</p>
<h2>Lanes that fence themselves and specialise.</h2>
<div class="row" style="margin-top:8px">
<div class="col" style="width:720px"><div style="display:grid;grid-template-columns:repeat(12,1fr);gap:8px">{lanes72}</div>
<p style="font-size:26px">One lane fails its ageing monitor (amber). Thread Director fences it and moves the stream to a neighbour. Below 8K120 there are always idle lanes, so this costs nothing: no spare cores, no derating.</p></div>
<div class="col" style="flex:1"><h3>Lanes each codec class needs at its V1 peak</h3>
{bars([('AV1 / AV2 8K120',72,'','72 lanes'),('AV2 at AV1 energy (MX-2)',77,'ghost','77 lanes'),('H.265 / VVC 8K60',36,'','36 lanes'),('H.264, VP9, VP8 4K60',9,'v1','9 lanes')],80)}
<p style="font-size:26px;margin-top:16px">The reconstruction path is shared by every lane; legacy entropy front-ends sit on a subset. Area saving not sized.</p></div>
</div>''','alt','Peaks at the 0.45 V rung. MX-2 parity at the peak is +5 lanes and is not taken by default; at 4K60 AV2 already runs on a low rung (12.2 mW).',
'Fence on real failure only (30-year rule, FRANCIS-DECISIONS). mfx_v2_calc.py §3, §6.')

sec('conflicts','''<p class="eyebrow">V1 conflicts · defaults taken (proposed)</p>
<h2>Thirteen V1 conflicts, each with a default.</h2>
<table style="margin-top:8px">
<tr><th>Conflict</th><th>Default</th></tr>
<tr><td>“Intel 14A-E · LP Island”</td><td>Resolved by the 06E move</td></tr>
<tr><td>Header “8K @ 60fps” vs table 8K120</td><td>8K120 AV1/AV2, 8K60 H.265/VVC</td></tr>
<tr><td>Generated SKU line “~35% lower than BionzXR” vs page “parity”</td><td>Page basis wins (35% vs PTL); 06E MFX is also −57% vs V1’s BionzXR decode figure</td></tr>
<tr><td>“Typical Power 0.8–1.2W (streaming)”</td><td>Stated as 8K (0.10–0.50 W) and 4K (5–23 mW)</td></tr>
<tr><td>“Integration: Lunar Lake, Panther Lake”</td><td>Read as lineage; “Eventide, every family”</td></tr>
<tr><td>HDR “via BionzXR tone-mapping” wakes BionzXR</td><td>Flag only; V1 kept</td></tr>
<tr><td>Hub and SKU rows list MFX under 14A-E</td><td>Move to the 06E line</td></tr>
</table>''','','Also kept from the earlier rounds: VVC/VP8 added, AV1 encode stays with BionzXR, battery line computed, 35% wording kept apart from Intel’s.',
'Full list of 13: MFX-V2.md section 7.')

sec('francis','''<p class="eyebrow">Open questions · each with a proposed default</p>
<h2>Seven questions, one of them a node call.</h2>
<div class="col" style="margin-top:8px;gap:16px">
<div class="card"><p class="tag dec">Node</p><p><b style="color:#F2EFE6">Fallback encode moves to 06E with the lanes?</b> Default: yes, one tile on one node.</p></div>
<div class="row" style="gap:16px">
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">Array size:</b> 72 lanes, 39 mm², 2.4× V1’s decode area, to keep 8K120. Default: yes.</p></div>
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">M2 lanes</b> (0.12 nJ/px class). Default: yes.</p></div>
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">Reach tier 16K60:</b> 143 lanes, 0.83 W. Default: no.</p></div>
</div>
<div class="row" style="gap:16px">
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">AV2 parity at the peak:</b> +5 lanes. Default: no.</p></div>
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">Atom Ultra 4 cores; Ref-Resident 1080p</b> on both Atom lines. Default: yes.</p></div>
<div class="card" style="flex:1"><p><b style="color:#F2EFE6">Wording</b> of five V1 conflicts. Defaults on the conflicts slide.</p></div>
</div></div>''','alt','','MFX-V2.md section 9.')

S['battery']=S['battery'].replace('class="statement-no alt"','class=""')
for k,v in S.items(): open(f'{D}/{k}.html','w').write(v)
print(len(S))
