import json
S=json.load(open('/mnt/project-files/killer-s1-v2/sim/summary.json'))
order=["A","B","C","D","G","H","J","I"]
short={"A":"Plain, 2 links","B":"Duplicate, 2 links","C":"Duplicate, 3 links","D":"Duplicate, 4 links","G":"4 links + small A-MPDU ask","H":"Router short backoff, 2 links","J":"Router short backoff, 4 links","I":"Neighbours held to 64 KB"}
who={"A":"Killer","B":"Killer","C":"Killer","D":"Killer","G":"Killer","H":"Router","J":"Router","I":"Reference"}
sc=1000/16.0
rows=[]
for i,k in enumerate(order):
    if k not in S: continue
    h=S[k]['hop'][2]; f=S[k]['fresh'][2]
    rows.append(f'''<div class="rise d{min(4,i%5)}" style="display:flex;align-items:center;height:76px">
<p style="width:420px;font-size:26px;color:var(--paper)">{short[k]}<br><span style="font-size:22px;color:var(--mut)">{who[k]}</span></p>
<div style="width:1080px;position:relative;height:56px">
<div class="grow" style="position:absolute;left:0;top:2px;height:24px;width:{h*sc:.0f}px;background:var(--hot);border-radius:4px"></div>
<p class="lbl m" style="left:{h*sc+12:.0f}px;top:-2px;color:var(--paper)">{h:.1f} ms</p>
<div class="grow" style="position:absolute;left:0;top:32px;height:20px;width:{max(4,f*sc):.0f}px;background:var(--cool);border-radius:4px"></div>
<p class="lbl m" style="left:{max(4,f*sc)+12:.0f}px;top:28px;color:var(--cool)">{f:.2f} ms</p>
</div></div>''')
seeds=min(S[k]['seeds'] for k in S)
html=f'''<section id="results" style="background:var(--ink);padding:110px 128px 160px">
<p class="eyebrow">Round 6 · ns-3 · 8 busy neighbours · real 5.48 ms PPDUs</p>
<h2 style="margin-bottom:24px">Client tricks shorten the wait; only input age reaches sub-millisecond</h2>
<div style="display:flex;gap:40px;margin-bottom:12px;margin-left:420px"><p style="font-size:24px"><span style="color:var(--hot)">■</span> Hop delay p99</p><p style="font-size:24px"><span style="color:var(--cool)">■</span> Input age at the router p99 (Freshest-Slot)</p></div>
{chr(10).join(rows)}
<p class="source">ns-3.44, 802.11be, EHT-MCS 9, 80 MHz links, RTS/CTS on, {seeds}+ seeds × 10 s per row. Bar scale: 16 ms = full width.</p>
<aside>“Router” rows need the access point to advertise a short VO backoff. The bottom row is round 5’s setup, with neighbours capped at 64 KB aggregates, for comparison.</aside>
</section>'''
open('/home/user/deck/project/slides/results.html','w').write(html)
c=lambda k,j: f"{S[k]['hop'][j]:.1f}" if k in S else "–"
cross=f'''<section id="cross" style="background:var(--ink)">
<p class="eyebrow">K3 · K4 · What crosses the wall</p>
<h2 style="width:1600px">Only a router that shortens or interrupts the transmission can fix the hop itself</h2>
<table>
<tr><th>Lever</th><th style="width:220px">Who acts</th><th style="width:560px">Result</th><th style="width:330px">Cost</th></tr>
<tr><td>Quad-link duplication (two-chip parts)</td><td>Killer</td><td class="n hot">hop p99 {c("A",2)} → {c("D",2)} ms (SIM)</td><td>≈14 mW, 1.6% airtime per extra link</td></tr>
<tr><td>Laptop asks for 16 KB downlink aggregates</td><td>Killer</td><td class="n hot">hop p99 {c("G",2)} ms (SIM)</td><td>Laptop’s own download</td></tr>
<tr><td>Router advertises short VO backoff</td><td>Router</td><td class="n hot">hop p99 {c("J",2)} ms on 4 links (SIM)</td><td>Collisions with several gamers</td></tr>
<tr><td>NPCA, Wi-Fi 8: use a spare 20 MHz when a neighbour network holds the main channel</td><td>Router + Killer</td><td class="n cool">mean access 8.72 → 2.95 ms (published model)</td><td>Other networks only</td></tr>
<tr><td>Wi-Fi 8 high-priority access and preemption</td><td>Router + Killer</td><td class="n cool">wait ≤ next preemption point (EST ≤0.25 ms)</td><td>Needs Wi-Fi 8 routers</td></tr>
</table>
<p style="margin-top:28px;font-size:24px;color:var(--mut)">The Killer never lowers its own backoff: stations must use the set their router advertises. With several gamers on one router, a collision-aware CWmin of 2N − 1 replaces 0/1, which gave ~43–53% retries with 3 gamers.</p>
<aside>NPCA figure: Modelling and Performance Analysis of Non-Primary Channel Access in Wi-Fi Networks, arXiv 2504.15774.</aside>
</section>'''
open('/home/user/deck/project/slides/cross.html','w').write(cross)
print("ok",seeds)
