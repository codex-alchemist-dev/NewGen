# Merge the per-seed ns-3 outputs (out/<cfg>_<run>.json) and print the ROUND-6 table as Markdown + summary.json.
import json, glob, os, sys
d=sys.argv[1] if len(sys.argv)>1 else "out"
NAMES={"A":"Plain VO, 2 links","B":"Duplication, 2 links","C":"Duplication, 3 links","D":"Duplication, 4 links",
 "G":"Duplication, 4 links + laptop advertises 16 KB A-MPDU","H":"AP: short VO backoff + duplication, 2 links",
 "J":"AP: short VO backoff + duplication, 4 links","I":"Reference: neighbours capped at 64 KB A-MPDU (round 5 setup)"}
WHO={"A":"Killer alone","B":"Killer alone","C":"Killer alone","D":"Killer alone","G":"Killer alone","H":"Needs the AP","J":"Needs the AP","I":"Reference"}
def pct(v,q): return v[min(len(v)-1,int(q*len(v)))]
rows=[]; S={}
for k in "ABCDGHJI":
    fs=sorted(glob.glob(f"{d}/{k}_*.json"))
    if not fs: continue
    R=[json.load(open(f)) for f in fs]
    hop=sorted(x for r in R for x in r["hop_ms"]); fr=sorted(x for r in R for x in r["fresh_ms"])
    ticks=sum(r["ticks"] for r in R); lost=sum(r["lost"] for r in R)
    ppd=max(r["ppdu"]["max"] for r in R)
    s=dict(name=NAMES[k],who=WHO[k],seeds=len(R),ticks=ticks,lost=lost,
      hop=[round(pct(hop,q),2) for q in (.5,.95,.99,.999)]+[round(hop[-1],2)],
      fresh=[round(pct(fr,q),2) for q in (.5,.95,.99,.999)]+[round(fr[-1],2)], ppdu_max=ppd)
    S[k]=s
    rows.append(f"| {k} | {s['name']} | {s['who']} | {s['seeds']} | "+" / ".join(f"{x:.2f}" for x in s['hop'][:4])+f" | **{s['hop'][2]:.2f}** | "+" / ".join(f"{x:.2f}" for x in s['fresh'][:4])+f" | **{s['fresh'][2]:.2f}** | {lost} of {ticks} |")
print("| Row | Configuration | Who acts | Seeds | Hop p50 / p95 / p99 / p99.9 (ms) | Hop p99 | Input age p50 / p95 / p99 / p99.9 (ms) | Input age p99 | Game packets lost |")
print("|---|---|---|---|---|---|---|---|---|")
print("\n".join(rows))
json.dump(S,open("summary.json","w"),indent=1)
