# Merge round 7 per-seed outputs (out/<cfg>_<run>.json) into the ROUND-7 Markdown table + summary.json.
import json, glob, sys
d=sys.argv[1] if len(sys.argv)>1 else "out"
ROWS=[("B","Killer alone, 2 links","Killer"),("D","Killer alone, 4 links","Killer"),
 ("P1","+ Wi-Fi 8 preemption point every 1 ms","Killer + Wi-Fi 8 AP and neighbours"),
 ("P05","+ Wi-Fi 8 preemption point every 0.5 ms","Killer + Wi-Fi 8 AP and neighbours"),
 ("R","+ restricted TWT, 0.3 ms slot per game tick","Killer + Wi-Fi 7 AP and neighbours"),
 ("O","Neighbours on another network, no NPCA","Killer"),
 ("N","Neighbours on another network + NPCA","Killer + Wi-Fi 8 AP"),
 ("OP","Neighbours on another network + preemption 0.5 ms","Killer + Wi-Fi 8 AP and neighbours"),
 ("NP","Neighbours on another network + NPCA + preemption 0.5 ms","Killer + Wi-Fi 8 AP and neighbours")]
def pct(v,q): return v[min(len(v)-1,int(q*len(v)))]
S={}; out=["| Row | Setup | Who acts | Hop p50 / p99 / p99.9 (ms) | Hop p99 | Lane Sense input age p50 / p99 / p99.9 (ms) | Input age p99 | Freshest-Slot p99 | Neighbour Mb/s | Lost |","|---|---|---|---|---|---|---|---|---|---|"]
for k,name,who in ROWS:
    R=[json.load(open(f)) for f in sorted(glob.glob(f"{d}/{k}_*.json"))]
    if not R: continue
    hop=sorted(x for r in R for x in r["hop_ms"]); ln=sorted(x for r in R for x in r["lane_ms"])
    s=dict(name=name,who=who,seeds=len(R),ticks=sum(r["ticks"] for r in R),lost=sum(r["lost"] for r in R),
      hop=[round(pct(hop,q),2) for q in (.5,.99,.999)], lane=[round(pct(ln,q),2) for q in (.5,.99,.999)],
      fresh_p99=round(max(r["fresh"]["p99"] for r in R),2), mbps=round(sum(r["neighbour_Mbps"] for r in R)/len(R)),
      ppdu_p90=max(r["ppdu"]["p90"] for r in R), sp_violations=sum(r["rtwt_sp_violations"] for r in R), npca_jumps=sum(r["npca_jumps"] for r in R))
    S[k]=s
    out.append(f"| {k} | {name} | {who} | {' / '.join(f'{x:.2f}' for x in s['hop'])} | **{s['hop'][1]:.2f}** | {' / '.join(f'{x:.2f}' for x in s['lane'])} | **{s['lane'][1]:.2f}** | {s['fresh_p99']:.2f} | {s['mbps']} | {s['lost']} of {s['ticks']} |")
print("\n".join(out))
json.dump(S,open("summary7.json","w"),indent=1)
