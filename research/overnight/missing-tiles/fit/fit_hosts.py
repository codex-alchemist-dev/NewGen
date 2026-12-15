"""Can each host tile in locked B6c absorb the area of the candidates folded into it? (geometry only, research)"""
import sys, json, os
sys.path.insert(0, "/tmp/fp"); os.chdir("/tmp/fp")
import fp
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open("tiles_x9.json")); sc = json.load(open("scenarios_x9.json")); fp.SC_ENERGY = sc["memory_energy"]
S, ar, res = fp.build(cfg, {"B6c"}); c = res["B6c"]; R = c["rects"]; W, H = c["W"], c["H"]; G = fp.GAP
cands = json.load(open(os.path.join(HERE, "candidates_sized.json")))
host_map = {"compute (+all cores)": "compute", "kachekore": "kachekore", "psm": "psm", "lpisland": "lpisland", "killers1": "killers1",
            "io": "io", "threaddirector": "threaddirector", "memctrl": "memctrl", "ipu": "ipu", "klangkerne": "klangkerne"}
add = {}
for k, v in cands.items():
    h = host_map.get(v["host"])
    if h and v["mm2"] > 0: add.setdefault(h, []).append((k, v["mm2"]))
def free_ext(r, side):
    """largest uniform extension (mm) of rect r on one side before hitting another die (keeping GAP) or the margin"""
    others = [o for o in R if o is not r]
    if side in ("N", "S"):
        lo, hi = r["x"], r["x"] + r["w"]
        blk = [o for o in others if o["x"] < hi and o["x"] + o["w"] > lo]
        if side == "N": lim = max([o["y"] + o["h"] for o in blk if o["y"] + o["h"] <= r["y"] + 1e-6] + [fp.MARGIN - G]); return max(0, r["y"] - lim - G), r["w"]
        lim = min([o["y"] for o in blk if o["y"] >= r["y"] + r["h"] - 1e-6] + [H - fp.MARGIN + G]); return max(0, lim - (r["y"] + r["h"]) - G), r["w"]
    lo, hi = r["y"], r["y"] + r["h"]
    blk = [o for o in others if o["y"] < hi and o["y"] + o["h"] > lo]
    if side == "W": lim = max([o["x"] + o["w"] for o in blk if o["x"] + o["w"] <= r["x"] + 1e-6] + [fp.MARGIN - G]); return max(0, r["x"] - lim - G), r["h"]
    lim = min([o["x"] for o in blk if o["x"] >= r["x"] + r["w"] - 1e-6] + [W - fp.MARGIN + G]); return max(0, lim - (r["x"] + r["w"]) - G), r["h"]
rows = []
for h, items in sorted(add.items()):
    need = sum(a for _, a in items)
    inst = [r for r in R if r["tid"] == h]
    if h == "compute": need_each = need / len(inst)   # B1 tag logic spread over the 4 compute tiles
    elif h == "killers1": need_each = need / len(inst)
    else: need_each = need
    best = []
    for r in inst:
        opts = {s: free_ext(r, s) for s in "NSEW"}
        cap = {s: e * L for s, (e, L) in opts.items()}
        s = max(cap, key=cap.get); best.append((r["name"], s, round(opts[s][0], 2), round(cap[s], 1), round(r["w"] * r["h"], 1)))
    ok = all(b[3] >= need_each for b in best)
    rows.append((h, ", ".join(f"{k} {a:.2f}" for k, a in items), round(need_each, 2), best, ok))
with open(os.path.join(HERE, "out", "host_fit.md"), "w") as f:
    f.write("| Host tile | Folded candidates (mm²) | Needed per tile mm² | Best free side per instance (side, mm free, mm² free, tile mm² now) | Fits without moving a neighbour? |\n|---|---|---|---|---|\n")
    for h, its, n, best, ok in rows:
        f.write(f"| {h} | {its} | {n} | " + "; ".join(f"{b[0]}: {b[1]} {b[2]} mm → {b[3]} mm² (tile {b[4]})" for b in best) + f" | {'yes' if ok else 'NO'} |\n")
print(open(os.path.join(HERE, "out", "host_fit.md")).read())
