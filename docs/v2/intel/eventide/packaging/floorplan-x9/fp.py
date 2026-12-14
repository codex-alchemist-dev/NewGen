#!/usr/bin/env python3
"""Eventide X9 599HKX package floorplan model (parametric, re-runnable).

Inputs : tiles_x9.json (per-tile parts, node, count, aspect, neighbours)
         scenarios_x9.json (power splits + cooling)
Outputs: out/<candidate>/diemap.png, hotspot inputs, heat maps per scenario,
         out/areas.md, out/links.md, out/thermal.md, out/summary.json

Usage:   python3 fp.py [--hotspot /opt/arch/HotSpot/hotspot] [--grid 128] [--only A,B,C]

Layouts are written as nested HBox/VBox containers, so when a tile's area
changes (V2 edits in tiles_x9.json) every candidate re-packs itself.
"""
import json, math, os, sys, subprocess, argparse, shutil
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
GAP = 0.25      # mm between dies on the photonic base (hybrid-bond keep-out)
MARGIN = 1.0    # mm base-die margin around the outermost dies

# ------------------------------------------------------------------ areas
def tile_area(t, cfg):
    nodes, k22 = cfg["nodes"], cfg["sram_mm2_per_MB_22nm"]
    tgt = nodes.get(t["node"])
    if "fixed_mm2" in t and "parts" not in t:
        return t["fixed_mm2"], [("fixed (stated)", t["fixed_mm2"])]
    if t["node"] == "DRAM":
        return t["w"] * t["h"], [("stack footprint", t["w"] * t["h"])]
    rows, tot = [], 0.0
    for p in t["parts"]:
        a = 0.0
        if "logic_mm2" in p:
            a = p["logic_mm2"] * nodes[p["anchor"]]["logic"] / tgt["logic"]
        elif "sram_MB" in p:
            a = p["sram_MB"] * k22 * p.get("sram_cell", 1.0) / tgt["sram"]
        elif "fixed_mm2" in p:
            a = p["fixed_mm2"]
        rows.append((p["what"], a)); tot += a
    tot *= t.get("overhead", 1.0)
    return max(tot, cfg.get("min_tile_mm2", 0)), rows

def tile_box(t, area):
    if "w" in t: return t["w"], t["h"]
    ar = t.get("aspect", 1.0)             # width / height
    h = math.sqrt(area / ar); return area / h, h

# ------------------------------------------------------------------ layout containers
class Leaf:
    def __init__(s, tid, inst=0, rot=False): s.tid, s.inst, s.rot = tid, inst, rot
    def size(s, S):
        w, h = S[s.tid]; return (h, w) if s.rot else (w, h)
    def place(s, S, x, y, out):
        w, h = s.size(S); out.append(dict(tid=s.tid, inst=s.inst, x=x, y=y, w=w, h=h))

class Box:
    def __init__(s, kids, align="c", gap=GAP): s.kids, s.align, s.gap = kids, align, gap
    def _off(s, free):
        return {"s": 0, "c": free / 2, "e": free}[s.align]

class H(Box):
    def size(s, S):
        ws = [k.size(S) for k in s.kids]
        return sum(w for w, _ in ws) + s.gap * (len(ws) - 1), max(h for _, h in ws)
    def place(s, S, x, y, out):
        W, Hh = s.size(S)
        for k in s.kids:
            w, h = k.size(S); k.place(S, x, y + s._off(Hh - h), out); x += w + s.gap

class V(Box):
    def size(s, S):
        ws = [k.size(S) for k in s.kids]
        return max(w for w, _ in ws), sum(h for _, h in ws) + s.gap * (len(ws) - 1)
    def place(s, S, x, y, out):
        W, Hh = s.size(S)
        for k in s.kids:           # first child on TOP (y measured downward here)
            w, h = k.size(S); k.place(S, x + s._off(W - w), y, out); y += h + s.gap

def L(tid, i=0, rot=False): return Leaf(tid, i, rot)
def zams(ids, vertical=False, rot=False):
    ks = [L("zam", i, rot) for i in ids]; return V(ks) if vertical else H(ks)
def membank(ids, mc=0):
    """ZAM stacks on BOTH long sides of a memory-controller bar (HBM-style abutment)."""
    h = len(ids) // 2
    return V([zams(ids[:h]), L("memctrl", mc), zams(ids[h:])])

PLATFORM_ROW = lambda: H([L("io"), L("display"), L("kanvas2d"), L("killers1"), L("psm"), L("ipu"), L("mfx"), L("gna"), L("klangkerne")], align="e")

def cand_A():
    """Memory Spine: the memory-controller bar runs through the package centre with 4 ZAM
    stacks on each side, so every client is roughly equidistant from the one pool. The CPU
    cluster sits on a Kache Kore base die (cache stacked BELOW logic, 2nd-gen X3D style) on the
    north side; GPUs at the four corners; LP/AI cluster south; platform tiles on the south edge."""
    cpu = V([H([L("compute", 0), L("compute", 1)]), H([L("threaddirector"), L("hnpu")]), H([L("compute", 2), L("compute", 3)])])
    lp = V([H([L("lpisland"), L("lpnpu")]), H([L("druid"), L("bionzxr")])])
    root = V([H([L("gpu", 0), cpu, L("gpu", 1)]), membank(list(range(8))), H([L("gpu", 2), lp, L("gpu", 3)]), PLATFORM_ROW()])
    return root, {"stack_kache_under": ["compute", "threaddirector", "hnpu"]}

def cand_B():
    """Central Hub: V1's concept engineered properly. One planar 4 GB Kache Kore die in the
    centre, the four compute tiles on its north and south faces, GPUs at the corners, the
    memory bank (controller bar + 8 ZAM) along the north edge, platform tiles on the south edge."""
    north = H([L("compute", 0), L("threaddirector"), L("compute", 1)])
    south = H([L("compute", 2), L("hnpu"), L("compute", 3)])
    west = V([L("gpu", 0), H([L("lpisland"), L("lpnpu")]), L("gpu", 2)])
    east = V([L("gpu", 1), H([L("druid"), L("bionzxr")]), L("gpu", 3)])
    mid = H([west, V([north, L("kachekore"), south]), east])
    return V([membank(list(range(8))), mid, PLATFORM_ROW()]), {}

def cand_C():
    """Quad Mosaic: four quadrants (GPU + compute tile + 1 GB Kache Kore slice), with the memory
    controller split into TWO halves (one interleaved pool across both, like dual-channel) in a
    middle band between the north and south quadrant pairs, LP/AI spine between the halves."""
    def quad(q, mirror):
        kc = V([L("kachekore", q), L("compute", q)]) if q < 2 else V([L("compute", q), L("kachekore", q)])
        return H([L("gpu", q), kc] if not mirror else [kc, L("gpu", q)])
    spine = V([H([L("threaddirector"), L("lpnpu")]), L("lpisland"), H([L("hnpu"), L("druid")]), L("bionzxr")])
    band = H([membank([0, 1, 2, 3], 0), spine, membank([4, 5, 6, 7], 1)])
    root = V([H([quad(0, False), quad(1, True)]), band, H([quad(2, False), quad(3, True)]), PLATFORM_ROW()])
    return root, {"split_kache": 4, "split_mc": 2}

CANDIDATES = {"A": ("Memory Spine", cand_A), "B": ("Central Hub", cand_B), "C": ("Quad Mosaic", cand_C)}

# ------------------------------------------------------------------ geometry helpers
def bbox(rs):
    x0 = min(r["x"] for r in rs); y0 = min(r["y"] for r in rs)
    x1 = max(r["x"] + r["w"] for r in rs); y1 = max(r["y"] + r["h"] for r in rs)
    return x0, y0, x1, y1

def centre(r): return r["x"] + r["w"] / 2, r["y"] + r["h"] / 2
def manhattan(a, b):
    (ax, ay), (bx, by) = centre(a), centre(b); return abs(ax - bx) + abs(ay - by)
def edge_gap(a, b):
    dx = max(0, max(a["x"], b["x"]) - min(a["x"] + a["w"], b["x"] + b["w"]))
    dy = max(0, max(a["y"], b["y"]) - min(a["y"] + a["h"], b["y"] + b["h"]))
    return dx + dy

def fill_gaps(rects, W, Hh, prefix):
    """Cover the base outline minus the dies with filler rectangles (vertical strips)."""
    xs = sorted({0.0, W} | {r["x"] for r in rects} | {r["x"] + r["w"] for r in rects})
    out = []
    for xa, xb in zip(xs, xs[1:]):
        if xb - xa < 1e-6: continue
        cov = sorted((r["y"], r["y"] + r["h"]) for r in rects if r["x"] < xb - 1e-9 and r["x"] + r["w"] > xa + 1e-9)
        y = 0.0
        for a, b in cov + [(Hh, Hh)]:
            if a - y > 1e-6: out.append(dict(name=f"{prefix}{len(out)}", x=xa, y=y, w=xb - xa, h=a - y))
            y = max(y, b)
    return out

# ------------------------------------------------------------------ main build
def build(cfg, only):
    T = cfg["tiles"]
    S, area_rows = {}, {}
    for tid, t in T.items():
        a, rows = tile_area(t, cfg); S[tid] = tile_box(t, a); area_rows[tid] = (a, rows)
    results = {}
    for key, (title, fn) in CANDIDATES.items():
        if only and key not in only: continue
        root, meta = fn()
        S2 = dict(S)
        mc = T["memctrl"]; zw = T["zam"]["w"]; nmc = meta.get("split_mc", 1)
        per_side = T["zam"]["count"] // (2 * nmc)
        row = per_side * zw + (per_side - 1) * GAP
        S2["memctrl"] = (row, area_rows["memctrl"][0] / nmc / row)
        if meta.get("split_kache"):
            n = meta["split_kache"]; a = area_rows["kachekore"][0] / n; s = math.sqrt(a); S2["kachekore"] = (s, s)
        rects = []; root.place(S2, MARGIN, MARGIN, rects)
        x0, y0, x1, y1 = bbox(rects); W, Hh = x1 + MARGIN, y1 + MARGIN
        for r in rects: r["name"] = f"{r['tid']}{r['inst']}" if (T[r["tid"]].get("count", 1) > 1 or (meta.get("split_kache") and r["tid"] == "kachekore") or (meta.get("split_mc") and r["tid"] == "memctrl")) else r["tid"]
        base = []
        if meta.get("stack_kache_under"):
            grp = [r for r in rects if r["tid"] in meta["stack_kache_under"]]
            gx0, gy0, gx1, gy1 = bbox(grp)
            fp_area = (gx1 - gx0) * (gy1 - gy0)
            layers = math.ceil(area_rows["kachekore"][0] / fp_area - 1e-9)
            base.append(dict(name="kachekore", tid="kachekore", x=gx0, y=gy0, w=gx1 - gx0, h=gy1 - gy0, layers=layers))
            meta["kache_layers"] = layers; meta["kache_footprint"] = fp_area
        for r in rects:
            if r["tid"] == "gpu": base.append(dict(name=f"grfl4_{r['inst']}", tid="grfl4", x=r["x"], y=r["y"], w=r["w"], h=r["h"]))
        results[key] = dict(title=title, rects=rects, base=base, W=W, H=Hh, meta=meta, sizes=S2)
    return S, area_rows, results

# ------------------------------------------------------------------ drawing
def draw(cand, cfg, path, heat=None, title_extra=""):
    T = cfg["tiles"]; W, Hh = cand["W"], cand["H"]
    fig, ax = plt.subplots(figsize=(10, 10 * Hh / W + 0.6), dpi=150)
    ax.set_facecolor("#0b0d10"); fig.patch.set_facecolor("#0b0d10")
    ax.add_patch(Rectangle((0, 0), W, Hh, fc="#1b2230", ec="#5a6a85", lw=1.2, zorder=0))
    if heat is not None:
        im = ax.imshow(heat, extent=(0, W, Hh, 0), cmap="inferno", origin="upper", interpolation="bilinear", zorder=0.5)
        cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.01); cb.set_label("°C", color="w"); cb.ax.tick_params(colors="w")
    for b in cand["base"]:
        if b["tid"] == "kachekore":
            ax.add_patch(Rectangle((b["x"] - .6, b["y"] - .6), b["w"] + 1.2, b["h"] + 1.2, fc="none", ec="#E0A030", lw=2, ls="--"))
            ax.text(b["x"] + b["w"] / 2, b["y"] - 1.0, f"Kache Kore 4 GB BELOW ({b.get('layers',1)} hybrid-bonded SRAM layer{'s' if b.get('layers',1)>1 else ''})",
                    color="#E0A030", ha="center", va="bottom", fontsize=7, weight="bold")
    for r in cand["rects"]:
        t = T[r["tid"]]
        fc = "none" if heat is not None else t["color"]
        ax.add_patch(Rectangle((r["x"], r["y"]), r["w"], r["h"], fc=fc, ec="white" if heat is not None else "#0b0d10", lw=0.8, alpha=0.9))
        lab = r["name"].replace("memctrl", "MEM CTRL ").replace("threaddirector", "TD").replace("kachekore", "Kache").replace("klangkerne", "Klang+SoRT").replace("kanvas2d", "2DKR").replace("killers1", "Killer").replace("lpisland", "LP Island").replace("bionzxr", "Bionz").replace("compute", "CPU ").replace("gpu", "E1080 #").replace("zam", "ZAM ")
        fs = max(4, min(9, 1.6 * min(r["w"], r["h"])))
        ax.text(r["x"] + r["w"] / 2, r["y"] + r["h"] / 2, f"{lab}\n{r['w']:.1f}×{r['h']:.1f}", ha="center", va="center", fontsize=fs,
                color="white" if heat is not None else "#0b0d10", weight="bold")
    ax.set_xlim(-1, W + 1); ax.set_ylim(Hh + 1, -1.5); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(f"Candidate {path.split('/')[-2]} — {cand['title']}   ·   package base {W:.1f} × {Hh:.1f} mm{title_extra}", color="w", fontsize=10)
    fig.savefig(path, bbox_inches="tight", facecolor=fig.get_facecolor()); plt.close(fig)

# ------------------------------------------------------------------ HotSpot
def write_flp(path, units):
    with open(path, "w") as f:
        for u in units:
            f.write(f"{u['name']}\t{u['w']*1e-3:.6f}\t{u['h']*1e-3:.6f}\t{u['x']*1e-3:.6f}\t{u['y_hs']*1e-3:.6f}\t{u.get('c',1.75e6):.4e}\t{u.get('r',0.01):.5f}\n")

def hotspot_run(cand, cfg, scen, cool, hs, outdir, grid):
    T = cfg["tiles"]; W, Hh = cand["W"], cand["H"]
    flip = lambda r: Hh - r["y"] - r["h"]          # HotSpot y grows upward
    os.makedirs(outdir, exist_ok=True)
    R_SI, R_DRAM, R_MOLD, R_BOND, R_BASE = 1 / 130, 1 / 45, 1 / 1.0, 1 / 60, 1 / 110
    # --- top layer: dies + ZAM + mold filler
    top = []
    for r in cand["rects"]:
        top.append(dict(name="t_" + r["name"], x=r["x"], y_hs=flip(r), w=r["w"], h=r["h"], r=R_DRAM if r["tid"] == "zam" else R_SI))
    for g in fill_gaps(cand["rects"], W, Hh, "t_mold"): g["y_hs"] = Hh - g["y"] - g["h"]; g["r"] = R_MOLD; top.append(g)
    # --- bond layer (hybrid bond under dies, underfill/mold in gaps)
    bond = [dict(u, name=u["name"].replace("t_", "b_", 1), r=(R_MOLD if "mold" in u["name"] else R_BOND)) for u in top]
    # --- base layer: photonic interposer, with Kache Kore / GRF-L4 regions
    bases = [dict(b) for b in cand["base"]]
    base = []
    for b in bases: base.append(dict(name="p_" + b["name"], x=b["x"], y_hs=flip(b), w=b["w"], h=b["h"], r=R_SI))
    for g in fill_gaps(bases, W, Hh, "p_fab"): g["y_hs"] = Hh - g["y"] - g["h"]; g["r"] = R_BASE; base.append(g)
    # --- power
    P = {}
    def add(n, w): P[n] = P.get(n, 0) + w
    me = SC_ENERGY
    nz = T["zam"]["count"]; act = scen.get("zam_active_stacks", nz)
    bits = scen["zam_TBps"] * 8e12
    zam_dyn = bits * me["dram_pJ_per_bit"] * 1e-12
    zam_w = {i: (zam_dyn / act + me["stack_idle_W"]) if i < act else me["stack_selfrefresh_W"] for i in range(nz)}
    mc_w = bits * me["mc_pJ_per_bit"] * 1e-12 + me["mc_idle_W"]
    cand["power_memory"] = dict(zam_stacks_W=round(sum(zam_w.values()), 1), memctrl_W=round(mc_w, 1))
    for r in cand["rects"]:
        tid, i = r["tid"], r["inst"]
        if tid == "compute": add("t_" + r["name"], scen["compute"][i])
        elif tid == "gpu": add("t_" + r["name"], scen["gpu"][i])
        elif tid == "zam": add("t_" + r["name"], zam_w[i])
        elif tid == "memctrl": add("t_" + r["name"], mc_w / cand["meta"].get("split_mc", 1))
        elif tid == "kachekore": add("t_" + r["name"], scen["kachekore"] / cand["meta"].get("split_kache", 1))
        else: add("t_" + r["name"], scen.get(tid, 0))
    for b in cand["base"]:
        if b["tid"] == "kachekore": add("p_" + b["name"], scen["kachekore"])
        if b["tid"] == "grfl4": add("p_" + b["name"], scen["grfl4_each"])
    fab = [u for u in base if u["name"].startswith("p_fab")]; fa = sum(u["w"] * u["h"] for u in fab)
    for u in fab: add(u["name"], scen["fabric_base"] * u["w"] * u["h"] / fa)
    for L_ in (top, bond, base):
        for u in L_: P.setdefault(u["name"], 0.0)
    write_flp(f"{outdir}/top.flp", top); write_flp(f"{outdir}/bond.flp", bond); write_flp(f"{outdir}/base.flp", base)
    names = [u["name"] for u in base + top]   # only power-dissipating layers go in the trace
    with open(f"{outdir}/power.ptrace", "w") as f:
        f.write("\t".join(names) + "\n" + "\t".join(f"{P[n]:.4f}" for n in names) + "\n")
    tim_r = 1 / cool["tim_k"]
    lcf = f"""0\nY\nY\n1.75e6\n{R_BASE}\n100e-6\nbase.flp\n1\nY\nN\n2.0e6\n{R_BOND}\n10e-6\nbond.flp\n2\nY\nY\n1.75e6\n{R_SI}\n750e-6\ntop.flp\n3\nY\nN\n2.5e6\n{tim_r}\n{cool['tim_um']}e-6\ntop.flp\n"""
    open(f"{outdir}/stack.lcf", "w").write(lcf)
    mats = f"silicon\nsolid\n130.0\n1630300\n\ncopper\nsolid\n400.0\n3.55e6\n\nvaporchamber\nsolid\n{cool['spreader_k']}\n3.0e6\n"
    open(f"{outdir}/materials", "w").write(mats)
    side = max(W, Hh) * 1e-3
    spread = max(cool["spreader_side_mm"] * 1e-3, side + 0.004); sink = max(cool["sink_side_mm"] * 1e-3, spread + 0.01)
    conf = {"-t_chip": "0.00075", "-material_chip": "silicon", "-material_sink": "copper", "-material_spreader": cool["spreader"],
            "-c_convec": "140.4", "-r_convec": str(cool["r_convec"]), "-s_sink": f"{sink:.4f}", "-t_sink": str(cool["sink_t_mm"] * 1e-3),
            "-s_spreader": f"{spread:.4f}", "-t_spreader": str(cool["spreader_t_mm"] * 1e-3), "-t_interface": "1e-6", "-k_interface": "30", "-p_interface": "4e6",
            "-model_secondary": "0", "-ambient": f"{cool['ambient_C'] + 273.15}", "-init_temp": f"{cool['ambient_C'] + 273.15}",
            "-model_type": "grid", "-grid_rows": str(grid), "-grid_cols": str(grid), "-leakage_used": "0", "-package_model_used": "0", "-dtm_used": "0"}
    open(f"{outdir}/hs.config", "w").write("\n".join(f"{k}\t{v}" for k, v in conf.items()) + "\n")
    cmd = [hs, "-c", "hs.config", "-p", "power.ptrace", "-grid_layer_file", "stack.lcf", "-materials_file", "materials",
           "-model_type", "grid", "-detailed_3D", "on", "-steady_file", "steady.txt", "-grid_steady_file", "grid.steady"]
    run = subprocess.run(cmd, cwd=outdir, capture_output=True, text=True)
    open(f"{outdir}/hotspot.log", "w").write(run.stdout + run.stderr)
    # parse top silicon layer (layer 2) grid
    layers, cur = {}, None
    for line in open(f"{outdir}/grid.steady"):
        p = line.split()
        if line.startswith("Layer"): cur = int(p[1].rstrip(":")); layers[cur] = []
        elif len(p) == 2 and cur is not None: layers[cur].append(float(p[1]))
    g = lambda k: (np.array(layers[k][:grid * grid]).reshape(grid, grid) - 273.15)
    Ttop, Tbase = g(2), g(0)
    # block temps from the steady file
    blk = {}
    for line in open(f"{outdir}/steady.txt"):
        p = line.split()
        if len(p) == 2:
            try: blk[p[0]] = float(p[1]) - 273.15
            except ValueError: pass
    def mx(prefix_tid):
        # max over grid cells inside the tiles of a type (top layer)
        vals = []
        for r in cand["rects"]:
            if r["tid"] != prefix_tid: continue
            c0, c1 = int(r["x"] / W * grid), max(int(r["x"] / W * grid) + 1, int((r["x"] + r["w"]) / W * grid))
            r0, r1 = int(r["y"] / Hh * grid), max(int(r["y"] / Hh * grid) + 1, int((r["y"] + r["h"]) / Hh * grid))
            vals.append(Ttop[r0:r1, c0:c1].max())
        return max(vals) if vals else None
    stats = dict(total_W=round(sum(P.values()), 1), peak_C=round(float(Ttop.max()), 1), min_C=round(float(Ttop.min()), 1),
                 base_peak_C=round(float(Tbase.max()), 1),
                 gpu_max=mx("gpu"), compute_max=mx("compute"), zam_max=mx("zam"), kache_top_max=mx("kachekore"),
                 lpisland_max=mx("lpisland"), memctrl_max=mx("memctrl"), **cand.get("power_memory", {}))
    for k, v in list(stats.items()):
        if isinstance(v, (float, np.floating)): stats[k] = round(float(v), 1)
    return Ttop, Tbase, stats

# ------------------------------------------------------------------ links
def links(cand, cfg):
    R = cand["rects"]; by = lambda tid: [r for r in R if r["tid"] == tid]
    kache = by("kachekore"); base_k = [b for b in cand["base"] if b["tid"] == "kachekore"]
    out = {}
    def avg(pairs): return round(sum(pairs) / len(pairs), 1) if pairs else None
    # compute <-> Kache
    if base_k:
        out["compute→Kache (centre dist, mm)"] = 0.0
        out["compute→Kache link"] = "vertical hybrid bond (0 mm lateral; ~10 µm)"
    else:
        cd = [min(manhattan(c, k) for k in kache) if len(kache) > 1 and c["inst"] < len(kache) and False else
              (manhattan(c, [k for k in kache if k["inst"] == c["inst"]][0]) if len(kache) > 1 else manhattan(c, kache[0])) for c in by("compute")]
        out["compute→Kache (centre dist, mm)"] = avg(cd)
        out["compute→Kache link"] = "abutting faces" if all(edge_gap(c, (kache[0] if len(kache) == 1 else [k for k in kache if k["inst"] == c["inst"]][0])) <= GAP + 1e-6 for c in by("compute")) else "photonic hop"
        if len(kache) > 1:
            far = [manhattan(c, k) for c in by("compute") for k in kache if k["inst"] != c["inst"]]
            out["compute→remote Kache slice (avg, mm)"] = avg(far)
    # memory: every client reaches the ONE pool through the memory controller
    mcs = by("memctrl")
    def to_mc(r): return min(manhattan(r, m) for m in mcs)
    out["GPU→memory controller (avg, mm)"] = avg([to_mc(g) for g in by("gpu")])
    out["compute→memory controller (avg, mm)"] = avg([to_mc(c) for c in by("compute")])
    out["all clients→memory controller (avg, mm)"] = avg([to_mc(r) for r in R if r["tid"] not in ("zam", "memctrl")])
    out["ZAM stacks abutting a controller PHY"] = f"{sum(1 for z in by('zam') if any(edge_gap(z, m) <= GAP + 1e-6 for m in mcs))}/{len(by('zam'))}"
    out["controller PHY shoreline (mm, both long sides)"] = round(sum(2 * m["w"] for m in mcs), 1)
    out["PHY shoreline needed (mm, 8 stacks x 9-11)"] = "72-88"
    out["max ZAM↔PHY trace (edge gap, mm)"] = round(max(min(edge_gap(z, m) for m in mcs) for z in by("zam")), 2)
    # GPU <-> Kache
    tgt = base_k or kache
    out["GPU→Kache (avg, mm)"] = avg([min(manhattan(g, k) for k in tgt) for g in by("gpu")])
    gp = by("gpu"); out["GPU↔GPU (avg pair, mm)"] = avg([manhattan(a, b) for i, a in enumerate(gp) for b in gp[i + 1:]])
    out["LP Island→Kache (mm)"] = 0.0 if base_k else round(min(manhattan(by("lpisland")[0], k) for k in kache), 1)
    out["HNPU→Kache (mm)"] = 0.0 if base_k else round(min(manhattan(by("hnpu")[0], k) for k in kache), 1)
    # worst photonic hop on the package (corner to corner of base)
    out["longest tile↔tile hop (mm)"] = round(max(manhattan(a, b) for a in R for b in R), 1)
    # package edge shoreline for off-package I/O tiles
    W, Hh = cand["W"], cand["H"]
    edge = 0.0
    for r in R:
        if cfg["tiles"][r["tid"]].get("edge"):
            if r["y"] + r["h"] >= Hh - MARGIN - 0.01: edge += r["w"]
    out["off-package I/O tiles on south edge (mm of edge)"] = round(edge, 1)
    out["ZAM stacks on package perimeter"] = sum(1 for z in by("zam") if z["x"] <= MARGIN + .01 or z["y"] <= MARGIN + .01 or z["x"] + z["w"] >= W - MARGIN - .01 or z["y"] + z["h"] >= Hh - MARGIN - .01)
    # neighbour satisfaction
    want = got = 0
    for r in R:
        for nb in cfg["tiles"][r["tid"]].get("neighbours", []):
            cands = [o for o in R if o["tid"] == nb and o is not r] + ([b for b in cand["base"] if b["tid"] == nb] if nb == "kachekore" else [])
            if not cands: continue
            want += 1
            if any(edge_gap(r, o) <= GAP + 1e-6 or (o in cand["base"] and edge_gap(r, o) == 0) for o in cands): got += 1
    out["neighbour wishes met"] = f"{got}/{want}"
    return out

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--hotspot", default="/opt/arch/HotSpot/hotspot")
    ap.add_argument("--grid", type=int, default=128); ap.add_argument("--only", default="")
    ap.add_argument("--redraw", action="store_true", help="re-render PNGs from saved heat_*.npy, no HotSpot")
    ap.add_argument("--out", default=os.path.join(HERE, "out")); ap.add_argument("--work", default="/tmp/fp_hs")
    a = ap.parse_args()
    cfg = json.load(open(os.path.join(HERE, "tiles_x9.json"))); sc = json.load(open(os.path.join(HERE, "scenarios_x9.json")))
    global SC_ENERGY; SC_ENERGY = sc["memory_energy"]
    only = set(a.only.split(",")) - {""}
    S, area_rows, res = build(cfg, only)
    os.makedirs(a.out, exist_ok=True)
    # area table
    with open(f"{a.out}/areas.md", "w") as f:
        f.write("| Tile | Node | Count | mm² each | Box (mm) | Total mm² | Parts (mm² at node) |\n|---|---|---|---|---|---|---|\n")
        tot = 0
        for tid, t in cfg["tiles"].items():
            ar, rows = area_rows[tid]; w, h = S[tid]; n = t.get("count", 1); tot += ar * n
            parts = "; ".join(f"{w_}: {v:.1f}" for w_, v in rows)
            f.write(f"| {t['name']} | {t['node']} | {n} | {ar:.1f} | {w:.1f}×{h:.1f} | {ar*n:.0f} | {parts} |\n")
        f.write(f"\nTotal die + stack footprint: **{tot:.0f} mm²** (before gaps and the base-die margin).\n")
    summary = {}
    for key, cand in res.items():
        d = f"{a.out}/{key}"; os.makedirs(d, exist_ok=True)
        draw(cand, cfg, f"{d}/diemap.png")
        lk = links(cand, cfg)
        summary[key] = dict(title=cand["title"], base_mm=[round(cand["W"], 1), round(cand["H"], 1)], base_mm2=round(cand["W"] * cand["H"]),
                            meta={k: (round(v, 1) if isinstance(v, float) else v) for k, v in cand["meta"].items() if k != "stack_kache_under"}, links=lk, thermal={})
        json.dump([dict(r) for r in cand["rects"]] + [dict(b, base=True) for b in cand["base"]], open(f"{d}/placement.json", "w"), indent=1)
        for sk, s in sc["scenarios"].items():
            cool = sc["cooling"][s["cooling"]]
            wd = f"{a.work}/{key}_{sk}"
            if a.redraw:
                Ttop = np.load(f"{d}/heat_{sk}.npy"); st = json.load(open(f"{d}/thermal.json"))[sk]
                summary[key]["thermal"][sk] = st
                draw(cand, cfg, f"{d}/heat_{sk}.png", heat=Ttop, title_extra=f"\n{s['label']} · {st['total_W']} W · peak {st['peak_C']} °C\n{cool['label']}")
                continue
            Ttop, Tbase, st = hotspot_run(cand, cfg, s, cool, a.hotspot, wd, a.grid)
            summary[key]["thermal"][sk] = st
            np.save(f"{d}/heat_{sk}.npy", Ttop)
            draw(cand, cfg, f"{d}/heat_{sk}.png", heat=Ttop, title_extra=f"\n{s['label']} · {st['total_W']} W · peak {st['peak_C']} °C\n{cool['label']}")
            for fn in ("top.flp", "bond.flp", "base.flp", "power.ptrace", "stack.lcf", "hs.config", "materials"):
                os.makedirs(f"{d}/hotspot_{sk}", exist_ok=True); shutil.copy(f"{wd}/{fn}", f"{d}/hotspot_{sk}/{fn}")
            print(key, sk, st, flush=True)
            json.dump(summary[key]["thermal"], open(f"{d}/thermal.json", "w"), indent=1)
    json.dump(summary, open(f"{a.out}/summary.json", "w"), indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
