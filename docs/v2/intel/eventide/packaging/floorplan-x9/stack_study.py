#!/usr/bin/env python3
"""Stacking study on the locked B3 layout (Dec 15 2026, for Francis + the coordinator).
Does NOT re-pack B3: each variant keeps every other tile where it is and only changes the
stacked tiles, so the thermal effect of the stack is isolated. Variants:
  S1 Kache Kore SRAM as a base die under the CPU block (CPU block compacted, Kache slot freed)
  S2 Kache Kore split into 4 SRAM tiers, one under each E1080 (below its 06E SRAM base)
  S3 each CPU compute tile split across 2 logic tiers (half footprint), 60 % of power in the top tier
  S4 each E1080 logic split across 2 logic tiers (half footprint) on its SRAM base, 60 % top tier
Hot tier always nearest the cold plate. Interlayer cooling is modelled as heat removed by coolant
between the tiers of the stacked tiles (fraction f of their power never reaches the cold plate)."""
import json, math, os, sys, copy, argparse
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp

HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(HERE, "tiles_x9.json"))); sc = json.load(open(os.path.join(HERE, "scenarios_x9.json")))
fp.SC_ENERGY = sc["memory_energy"]; fp.FABRIC = sc.get("fabric")
S, area_rows, res = fp.build(cfg, {"B3"}); B3 = res["B3"]
A = lambda tid: area_rows[tid][0]

def R(c, name): return [r for r in c["rects"] if r["name"] == name][0]
def compact_cpu(c):
    """drop Kache from the centre column and pull the south CPU row up against the north row"""
    k = R(c, "kachekore"); dy = k["h"] + fp.GAP
    c["rects"] = [r for r in c["rects"] if r["tid"] != "kachekore"]
    for n in ("compute2", "gna", "compute3"): R(c, n)["y"] -= dy
    return [R(c, n) for n in ("compute0", "threaddirector", "kanvas2d", "compute1", "compute2", "gna", "compute3")]
def shrink(r, f=0.5):
    s = math.sqrt(f); cx, cy = r["x"] + r["w"] / 2, r["y"] + r["h"] / 2
    r["w"] *= s; r["h"] *= s; r["x"] = cx - r["w"] / 2; r["y"] = cy - r["h"] / 2

def variants():
    V = {}
    V["S0"] = dict(copy.deepcopy(B3), title="B3 as locked (no new stacks)", saved=0.0, note="baseline")
    c = copy.deepcopy(B3); blk = compact_cpu(c)
    x0, y0, x1, y1 = fp.bbox(blk); fa = (x1 - x0) * (y1 - y0); lay = math.ceil(A("kachekore") / fa)
    c["base"].append(dict(name="kachekore", tid="kachekore", x=x0, y=y0, w=x1 - x0, h=y1 - y0, layers=lay, stacked=True))
    for r in blk: r["stacked"] = r["tid"] == "compute"
    c["meta"] = dict(c["meta"], kache_in_base_under="cpu", kache_layers=lay)
    V["S1"] = dict(c, title=f"S1 Kache Kore under the CPU block ({lay} SRAM tiers, {fa:.0f} mm² footprint)", saved=A("kachekore"),
                   note=f"Kache {A('kachekore'):.0f} mm² as {lay} tiers under the {fa:.0f} mm² CPU block")
    c = copy.deepcopy(B3); compact_cpu(c)
    for r in c["rects"]:
        if r["tid"] == "gpu": r["stacked"] = True
    for b in c["base"]:
        if b["tid"] == "grfl4": b["stacked"] = True
    c["kache_to_gpu"] = True
    V["S2"] = dict(c, title=f"S2 Kache Kore as 4 SRAM tiers, one under each E1080 ({A('kachekore')/4:.0f} mm² each)", saved=A("kachekore"),
                   note="Kache split 4 ways, each quarter one SRAM tier under an E1080 (under its 06E SRAM base)")
    c = copy.deepcopy(B3)
    for r in c["rects"]:
        if r["tid"] == "compute": shrink(r); r["tier2_frac"] = 0.4; r["stacked"] = True
    V["S3"] = dict(c, title="S3 CPU compute split across 2 logic tiers (60/40, hot tier on top)", saved=4 * A("compute") / 2,
                   note=f"each compute tile {A('compute'):.1f} -> {A('compute')/2:.1f} mm² footprint")
    c = copy.deepcopy(B3)
    for r in c["rects"]:
        if r["tid"] == "gpu":
            shrink(r); r["tier2_frac"] = 0.4; r["stacked"] = True
            for b in c["base"]:
                if b["name"] == f"grfl4_{r['inst']}": b.update(x=r["x"], y=r["y"], w=r["w"], h=r["h"], stacked=True)
    V["S4"] = dict(c, title="S4 E1080 logic split across 2 tiers on its SRAM base (60/40, hot tier on top)", saved=4 * A("gpu") / 2,
                   note=f"each E1080 {A('gpu'):.0f} -> {A('gpu')/2:.1f} mm² footprint (3 tiers: 06E SRAM base, 04A logic, 04A logic)")
    # S1b / S2b: same stacks WITHOUT closing up the CPU block. The freed Kache slot is held by
    # unpowered silicon (stand-in for whatever a re-pack puts there), so only the stack itself changes.
    c = copy.deepcopy(B3); k = R(c, "kachekore"); k["dummy"] = True
    rows = [[R(c, n) for n in ("compute0", "threaddirector", "kanvas2d", "compute1")], [R(c, n) for n in ("compute2", "gna", "compute3")]]
    fa = 0
    for j, rw in enumerate(rows):
        x0, y0, x1, y1 = fp.bbox(rw); fa += (x1 - x0) * (y1 - y0)
        c["base"].append(dict(name=f"kachekore_b{j}", tid="kachekore", x=x0, y=y0, w=x1 - x0, h=y1 - y0, stacked=True))
        for r in rw: r["stacked"] = r["tid"] == "compute"
    lay = math.ceil(A("kachekore") / fa); c["meta"] = dict(c["meta"], kache_in_base_under="cpu", kache_layers=lay)
    c["kache_base_split"] = 2
    V["S1b"] = dict(c, title=f"S1b Kache Kore under the CPU rows in place ({lay} SRAM tiers, {fa:.0f} mm²); old Kache slot = blank Si", saved=A("kachekore"),
                    note=f"Kache as {lay} tiers under the two CPU rows ({fa:.0f} mm²), CPU tiles not moved")
    c = copy.deepcopy(B3); R(c, "kachekore")["dummy"] = True
    for r in c["rects"]:
        if r["tid"] == "gpu": r["stacked"] = True
    for b in c["base"]:
        if b["tid"] == "grfl4": b["stacked"] = True
    c["kache_to_gpu"] = True
    V["S2b"] = dict(c, title="S2b Kache Kore as 4 SRAM tiers under the E1080s; old Kache slot = blank Si", saved=A("kachekore"),
                    note="as S2 but CPU tiles not moved")
    return V

SCEN = {"g175": ("perf175_gaming", None), "c175": ("perf175_cpu", None), "u2k": ("unleashed2000", None), "u2k_ch": ("unleashed2000", "dock_chilled")}
def job(args):
    key, sk, f, extra = args
    c = VAR[key]; base, coolk = SCEN[sk]; s = dict(sc["scenarios"][base])
    if c.get("kache_base_split"): s["kachekore"] = s["kachekore"] / c["kache_base_split"]   # power per base region
    if c.get("kache_to_gpu"): s["grfl4_each"] = s["grfl4_each"] + s["kachekore"] / 4; s["kachekore"] = 0
    if f: s["interlayer_remove_frac"] = f
    c = copy.deepcopy(c); c["meta"] = dict(c["meta"], **extra)
    cool = sc["cooling"][coolk or s["cooling"]]
    tag = f"{key}_{sk}_f{f:g}" + "".join(f"_{k}{v}" for k, v in extra.items())
    Ttop, Tbase, st = fp.hotspot_run(c, cfg, s, cool, "/opt/arch/HotSpot/hotspot", f"/tmp/stk/{tag}", GRID)
    import numpy as np; os.makedirs(f"{OUT}/{key}", exist_ok=True); np.save(f"{OUT}/{key}/heat_{tag}.npy", Ttop)
    if not f and not extra:
        fp.draw(c, cfg, f"{OUT}/{key}/heat_{sk}.png", heat=Ttop, title_extra=f"\n{c['title']}\n{s['label']} · peak {st['peak_C']} °C · stack {st['stack_max_C']} °C")
    print(tag, st["peak_C"], st["stack_max_C"], flush=True)
    return tag, st

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--grid", type=int, default=64); ap.add_argument("--jobs", default="base")
    ap.add_argument("--out", default=os.path.join(HERE, "out", "stacking")); a = ap.parse_args()
    GRID, OUT = a.grid, a.out
    VAR = variants(); os.makedirs(OUT, exist_ok=True)
    for k, c in VAR.items(): fp.draw(c, cfg, f"{OUT}/{k}_diemap.png", title_extra="\n" + c["title"])
    if a.jobs == "base": J = [(k, s, 0, {}) for k in VAR for s in SCEN]
    else: J = [tuple(j) for j in json.loads(a.jobs)]
    rf = f"{OUT}/results.json"; resj = json.load(open(rf)) if os.path.exists(rf) else {}
    with Pool(4) as p:
        for tag, st in p.imap_unordered(job, J):
            resj[tag] = st; json.dump(resj, open(rf, "w"), indent=1)
    meta = {k: dict(title=c["title"], saved_mm2=round(c["saved"], 1), note=c["note"]) for k, c in VAR.items()}
    json.dump(meta, open(f"{OUT}/variants.json", "w"), indent=1)
