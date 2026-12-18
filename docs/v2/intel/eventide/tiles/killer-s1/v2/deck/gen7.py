import json, math
S=json.load(open('/mnt/project-files/killer-s1-v2/sim7/summary7.json'))
S6=json.load(open('/mnt/project-files/killer-s1-v2/sim/summary.json'))
order=["B","D","O","N","P1","P05","OP","NP","R"]
short={"B":"Killer alone, 2 links","D":"Killer alone, 4 links","O":"Neighbour network, no NPCA","N":"Neighbour network + NPCA",
 "P1":"Preemption point every 1 ms","P05":"Preemption point every 0.5 ms","OP":"Neighbour network + preemption","NP":"NPCA + preemption","R":"Restricted TWT slot"}
who={"B":"Killer","D":"Killer","O":"Killer","N":"Wi-Fi 8 router + Killer","P1":"Wi-Fi 8 router, neighbours + Killer","P05":"Wi-Fi 8 router, neighbours + Killer",
 "OP":"Wi-Fi 8 router, neighbours + Killer","NP":"Wi-Fi 8 router, neighbours + Killer","R":"Wi-Fi 7 router, neighbours + Killer"}
LO,HI,W=0.05,20.0,1000
x=lambda v: W*math.log10(max(v,LO)/LO)/math.log10(HI/LO)
rows=[]
for i,k in enumerate(order):
    if k not in S: continue
    h=S[k]['hop'][1]; l=S[k]['lane'][1]
    rows.append(f'''<div class="rise d{min(4,i%5)}" style="display:flex;align-items:center;height:58px">
<p style="width:500px;font-size:23px;color:var(--paper);line-height:1.15">{short[k]}<br><span style="font-size:18px;color:var(--mut)">{who[k]}</span></p>
<div style="width:1150px;position:relative;height:50px">
<div class="grow" style="position:absolute;left:0;top:2px;height:22px;width:{x(h):.0f}px;background:var(--hot);border-radius:4px"></div>
<p class="lbl m" style="left:{(x(h)+12) if abs(x(h)+12-x(1.0))>40 else x(1.0)+14:.0f}px;top:0;line-height:1;color:var(--paper);background:var(--ink);padding:0 6px;z-index:1">{h:.2f} ms</p>
<div class="grow" style="position:absolute;left:0;top:28px;height:18px;width:{x(l):.0f}px;background:var(--cool);border-radius:4px"></div>
<p class="lbl m" style="left:{x(l)+12:.0f}px;top:28px;line-height:1;color:var(--cool);background:var(--ink);padding:0 6px;z-index:1">{l:.2f} ms</p>
</div></div>''')
ticks="".join(f'<p class="lbl m" style="left:{500+x(t)-20:.0f}px;top:0;font-size:20px;color:var(--mut)">{t:g}</p>' for t in (0.1,1,10))
seeds=min(S[k]['seeds'] for k in S)
html=f'''<section id="system" style="background:var(--ink);padding:90px 128px 150px">
<p class="eyebrow">Round 7 · ns-3 · Killer + router features · real 5.48 ms PPDUs</p>
<h2 style="margin-bottom:24px;font-size:54px">A Wi-Fi 8 or restricted-TWT router takes the hop under 1 ms</h2>
<div style="display:flex;gap:40px;margin-bottom:6px;margin-left:500px"><p style="font-size:24px"><span style="color:var(--hot)">■</span> Hop delay p99</p><p style="font-size:24px"><span style="color:var(--cool)">■</span> Input age at the router p99 (Lane Sense)</p></div>
<div style="position:relative;height:30px">{ticks}<p class="lbl m" style="left:{500+W+70}px;top:0;font-size:20px;color:var(--mut)">ms, log scale</p></div>
<div style="position:relative">
<div style="position:absolute;left:{500+x(1.0):.0f}px;top:0;bottom:0;width:0;border-left:2px dashed var(--soft);opacity:.6"></div>
{chr(10).join(rows)}
</div>
<p class="source">ns-3.44, 802.11be, EHT-MCS 9, 80 MHz links, RTS/CTS on, duplication on every link, 8 neighbours at 400 Mb/s each, {seeds} seeds × 10 s per row. Dashed line: 1 ms. Router features are emulated with stock ns-3 MAC controls (ROUND-7.md).</p>
</section>'''
open('/home/user/deck/project/slides/system.html','w').write(html)
def cost(k,base): return f"neighbours {round(100*(S[k]['mbps']-S[base]['mbps'])/S[base]['mbps']):+d}% throughput"
c=lambda k: f"{S[k]['hop'][1]:.2f}" if k in S else "–"
cross=f'''<section id="cross" style="background:var(--ink)">
<p class="eyebrow">K3 · K4 · What crosses the wall, measured</p>
<h2 style="width:1600px">Interrupting or fencing off long transmissions fixes the hop; NPCA alone does not</h2>
<table>
<tr><th>Lever</th><th style="width:300px">Who acts</th><th style="width:330px">Hop p99 (SIM)</th><th style="width:430px">Cost (SIM)</th></tr>
<tr><td>Quad-link duplication</td><td>Killer</td><td class="n hot">{c("B")} → {c("D")} ms</td><td>≈14 mW, 1.6% airtime per extra link</td></tr>
<tr><td>Router advertises short VO backoff (round 6)</td><td>Router</td><td class="n hot">{S6["J"]["hop"][2]:.2f} ms on 4 links</td><td>Collisions with several gamers</td></tr>
<tr><td>NPCA: jump to the spare 80 MHz while a neighbour network transmits</td><td>Wi-Fi 8 router + Killer</td><td class="n hot">{c("O")} → {c("N")} ms</td><td>Own router’s long downlink still blocks</td></tr>
<tr><td>Wi-Fi 8 preemption point every 1 ms</td><td>Wi-Fi 8 router, neighbours</td><td class="n hot">{c("P1")} ms</td><td>{cost("P1","B")}</td></tr>
<tr><td>Wi-Fi 8 preemption point every 0.5 ms</td><td>Wi-Fi 8 router, neighbours</td><td class="n cool">{c("P05")} ms</td><td>{cost("P05","B")}</td></tr>
<tr><td>NPCA + preemption, neighbour network</td><td>Wi-Fi 8 router, neighbours</td><td class="n cool">{c("NP")} ms</td><td>{cost("NP","O")}</td></tr>
<tr><td>Restricted TWT: 0.3 ms slot at each game tick</td><td>Wi-Fi 7 router, neighbours</td><td class="n cool">{c("R")} ms</td><td>{cost("R","B")}</td></tr>
</table>
<aside>Throughput cost is the neighbours’ delivered uplink against the same setup without the feature. Preemption costs throughput because every long transmission is cut into short ones.</aside>
</section>'''
open('/home/user/deck/project/slides/cross.html','w').write(cross)
print("ok",seeds)
