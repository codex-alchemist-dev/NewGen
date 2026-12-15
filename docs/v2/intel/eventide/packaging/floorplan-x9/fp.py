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
    if "footprint_mm2" in t:   # stacked tile: footprint is set by the top logic die (parts list = whole stack)
        rows.append((f"STACK FOOTPRINT (logic die; parts above total {tot:.0f} mm2 across both dies)", t["footprint_mm2"]))
        return t["footprint_mm2"], rows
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

class Gap:
    """Empty keep-out space (mm)."""
    def __init__(s, w, h): s.w, s.h = w, h
    def size(s, S): return s.w, s.h
    def place(s, S, x, y, out): pass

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

class Spread(Box):
    """Row as wide as tile `ref`: first kid flush left, last kid flush right, the rest centred."""
    def __init__(s, kids, ref, align="c"): super().__init__(kids, align); s.ref = ref
    def size(s, S):
        hs = [k.size(S)[1] for k in s.kids]; w = S[s.ref][0] if isinstance(s.ref, str) else (s.ref(S) if callable(s.ref) else s.ref)
        return max(w, sum(k.size(S)[0] for k in s.kids) + GAP * (len(s.kids) - 1)), max(hs)
    def place(s, S, x, y, out):
        W, Hh = s.size(S); ks = s.kids; sz = [k.size(S) for k in ks]
        ks[0].place(S, x, y + s._off(Hh - sz[0][1]), out)
        ks[-1].place(S, x + W - sz[-1][0], y + s._off(Hh - sz[-1][1]), out)
        mid = ks[1:-1]
        if mid:
            mw = sum(sz[i][0] for i in range(1, len(ks) - 1)) + GAP * (len(mid) - 1)
            cx = x + (W - mw) / 2
            for i, k in enumerate(mid, 1):
                k.place(S, cx, y + s._off(Hh - sz[i][1]), out); cx += sz[i][0] + GAP

class MinH(Box):
    """One kid, padded to at least height h (kid placed per align)."""
    def __init__(s, kid, h, align="c"): super().__init__([kid], align); s.h = h
    def size(s, S): w, h = s.kids[0].size(S); return w, max(h, s.h)
    def place(s, S, x, y, out):
        w, h = s.kids[0].size(S); s.kids[0].place(S, x, y + s._off(max(h, s.h) - h), out)

def L(tid, i=0, rot=False): return Leaf(tid, i, rot)
def zams(ids, vertical=False, rot=False):
    ks = [L("zam", i, rot) for i in ids]; return V(ks) if vertical else H(ks)
def membank(ids, mc=0):
    """ZAM stacks on BOTH long sides of a memory-controller bar (HBM-style abutment)."""
    h = len(ids) // 2
    return V([zams(ids[:h]), L("memctrl", mc), zams(ids[h:])])

PLATFORM_ROW = lambda: H([L("io"), L("display"), L("kanvas2d"), L("killers1", 0), L("killers1", 1), L("psm"), L("ipu"), L("mfx"), L("gna"), L("klangkerne")], align="e")

GPU_BLOCK = lambda: V([H([L("gpu", 0), L("gpu", 1)]), H([L("gpu", 2), L("gpu", 3)])])   # Francis: GPUs stay together
def membank_v(ids, mc=0):
    """Memory bank turned 90°: stacks in two columns either side of a vertical controller bar."""
    h = len(ids) // 2
    return H([V([L("zam", i, True) for i in ids[:h]]), L("memctrl", mc, True), V([L("zam", i, True) for i in ids[h:]])])
CPU_CLUSTER = lambda: V([H([L("compute", 0), L("compute", 1)]), H([L("threaddirector"), L("hnpu"), L("lpnpu")]), H([L("compute", 2), L("compute", 3)])])
LP_CLUSTER = lambda vert=False: (V if vert else H)([L("lpisland"), L("druid"), L("bionzxr")])

def cand_A():
    """Memory Spine: a vertical memory bank (controller bar + 8 ZAM) runs down the middle,
    between the GPU block (west) and the CPU cluster + Kache Kore + LP cluster (east). Every
    client is one short hop from the one pool."""
    east = V([CPU_CLUSTER(), L("kachekore"), LP_CLUSTER()])
    return V([H([GPU_BLOCK(), membank_v(list(range(8))), east]), PLATFORM_ROW()]), {}

def cand_B():
    """Central Hub: Kache Kore is the hub; the CPU block (4 compute tiles + TD/HNPU/LPNPU) sits
    on its north face and the LP cluster on its south face; the GPU block sits east of it; the
    memory bank runs along the north package edge."""
    hub = V([CPU_CLUSTER(), L("kachekore"), LP_CLUSTER()])
    return V([membank(list(range(8))), H([hub, GPU_BLOCK()]), PLATFORM_ROW()]), {}

def cand_C():
    """GPU Core with Kache wings (CPU grouped): the GPU block in the middle; the west wing is the
    CPU block between two 1 GB Kache slices, the east wing is the other two Kache slices with the
    LP cluster. Memory bank along the south edge, above the platform row."""
    west = V([L("kachekore", 0), CPU_CLUSTER(), L("kachekore", 2)])
    east = V([L("kachekore", 1), L("kachekore", 3), LP_CLUSTER()])
    return V([H([west, GPU_BLOCK(), east]), membank(list(range(8))), PLATFORM_ROW()]), {"split_kache": 4}

def cand_Cs():
    """C with the CPU tiles SPLIT into the two wings (round-2 layout), kept only to show the
    temperature cost of grouping the CPU block."""
    west = V([L("kachekore", 0), L("compute", 0), L("compute", 2), L("kachekore", 2), H([L("threaddirector"), L("hnpu")])])
    east = V([L("kachekore", 1), L("compute", 1), L("compute", 3), L("kachekore", 3), H([L("lpnpu"), L("lpisland")]), H([L("druid"), L("bionzxr")])])
    return V([H([west, GPU_BLOCK(), east]), membank(list(range(8))), PLATFORM_ROW()]), {"split_kache": 4}

PLATFORM_COL = lambda: V([L("io"), L("display"), L("killers1", 0), L("psm"), L("kanvas2d")])
PLATFORM_COL2 = lambda: V([L("killers1", 1), L("ipu"), L("mfx"), L("klangkerne"), L("gna")])

def logic_core():
    hub = V([CPU_CLUSTER(), L("kachekore")])
    return H([hub, GPU_BLOCK(), LP_CLUSTER(True)])

def cand_D():
    """ZAM Ring: the 8 stacks sit on the north and south package edges (coolest part of the
    spreader), each behind a 2 mm keep-out moat from the logic. They link to the ONE memory
    controller through PHOTONIC I/O in each ZAM base die, so they no longer abut the controller.
    Platform tiles move to the east and west edges."""
    hub = V([CPU_CLUSTER(), L("kachekore")])
    side = V([L("memctrl"), LP_CLUSTER(True)])
    core = H([hub, GPU_BLOCK(), side])
    root = V([zams([0, 1, 2, 3]), Gap(1, 2.0), H([PLATFORM_COL(), core, PLATFORM_COL2()]), Gap(1, 2.0), zams([4, 5, 6, 7])])
    return root, {"memctrl_square": True, "zam_photonic": True}

def cand_E():
    """Self-cooled ZAM (in-stack microfluidics): same floorplan as A (memory bank hugging the
    GPU block), but every ZAM stack carries etched micro-channels between DRAM layers fed by the
    dock / laptop liquid loop, so most of its heat never enters the shared cold plate.
    HotSpot approximation: only 'zam_package_fraction' of ZAM power goes into the package stack."""
    root, _ = cand_A()
    return root, {"zam_microfluidic": True}

def cand_F():
    """Photonic off-package memory: ZAM + the memory controller live on a separate memory module
    ~5 cm away (own photonic interposer and own cooler), joined to the compute package by optical
    fibre (Lightmatter / Ayar Labs / Celestial AI-style disaggregated memory). The compute package
    shrinks to logic only."""
    return V([logic_core(), PLATFORM_ROW()]), {"memory_side": {"kind": "fibre", "link_mm": 50,
             "cool": {"laptop_vc": "module_laptop", "laptop_quiet": "module_laptop", "dock_liquid": "module_dock"}}}

def mem_side_cand():
    return V([zams([0, 1, 2, 3]), L("memctrl"), zams([4, 5, 6, 7])]), {}

# ---- ORIGINAL round-1 layouts (Dec 14), kept for comparison. They break later rules:
# oA puts Kache Kore under the CPU as a base die (Francis later chose a separate tile),
# oC splits the memory controller in two (coordinator: never split). GPUs are at the corners.
def cand_oA():
    cpu = V([H([L("compute", 0), L("compute", 1)]), H([L("threaddirector"), L("hnpu")]), H([L("compute", 2), L("compute", 3)])])
    lp = V([H([L("lpisland"), L("lpnpu")]), H([L("druid"), L("bionzxr")])])
    root = V([H([L("gpu", 0), cpu, L("gpu", 1)]), membank(list(range(8))), H([L("gpu", 2), lp, L("gpu", 3)]), PLATFORM_ROW()])
    return root, {"stack_kache_under": ["compute", "threaddirector", "hnpu"]}

def cand_oB():
    north = H([L("compute", 0), L("threaddirector"), L("compute", 1)])
    south = H([L("compute", 2), L("hnpu"), L("compute", 3)])
    west = V([L("gpu", 0), H([L("lpisland"), L("lpnpu")]), L("gpu", 2)])
    east = V([L("gpu", 1), H([L("druid"), L("bionzxr")]), L("gpu", 3)])
    mid = H([west, V([north, L("kachekore"), south]), east])
    return V([membank(list(range(8))), mid, PLATFORM_ROW()]), {}

def cand_oC():
    def quad(q, mirror):
        kc = V([L("kachekore", q), L("compute", q)]) if q < 2 else V([L("compute", q), L("kachekore", q)])
        return H([L("gpu", q), kc] if not mirror else [kc, L("gpu", q)])
    spine = V([H([L("threaddirector"), L("lpnpu")]), L("lpisland"), H([L("hnpu"), L("druid")]), L("bionzxr")])
    band = H([membank([0, 1, 2, 3], 0), spine, membank([4, 5, 6, 7], 1)])
    root = V([H([quad(0, False), quad(1, True)]), band, H([quad(2, False), quad(3, True)]), PLATFORM_ROW()])
    return root, {"split_kache": 4, "split_mc": 2}

# ---- Round 4 (Dec 15): Francis's favourites, original B and original C, tightened, with 2D Kanvas
# (2DKR) abutting Kache Kore. C2 uses ONE memory controller (coordinator rule).
def cand_B2():
    """Central Hub, tightened (round 4): GPUs keep the corners, no separate platform row. 2DKR sits
    under the Thread Director, touching Kache Kore's north face. Off-package I/O stays on package
    edges: io + Killer 0 under the hub (south edge), display on the west edge, Killer 1 on the east edge."""
    north = H([L("compute", 0), V([L("threaddirector"), L("kanvas2d")]), L("compute", 1)], align="e")
    south = H([L("compute", 2), L("hnpu"), L("compute", 3)], align="s")
    edge = H([L("io"), L("psm"), L("killers1", 0)], align="e")
    centre = V([H([L("druid"), L("klangkerne")]), north, L("kachekore"), south, edge])
    west = V([L("gpu", 0), H([L("display"), L("lpisland"), V([L("lpnpu"), L("gna")])]), L("gpu", 2)])
    east = V([L("gpu", 1), H([V([L("mfx"), L("bionzxr")]), L("ipu", 0, True), L("killers1", 1, True)]), L("gpu", 3)])
    return V([membank(list(range(8))), H([west, centre, east])]), {}

def cand_C2():
    """Quad Mosaic, ONE memory controller (round 4): GPU + Kache slice + compute quadrants keep the
    corners; the middle band is one controller bar with 4 ZAM stacks on each long side. The band's
    ends touch the west and east package edges, so the off-package I/O tiles stand there (rotated)
    and the platform row is gone. 2DKR and the Thread Director sit on Kache slice 0."""
    smalls = {0: [L("kanvas2d"), L("threaddirector"), L("lpnpu")], 1: [L("hnpu"), L("gna")], 2: [L("druid")], 3: [L("bionzxr")]}
    def quad(q, mirror):
        row = H(smalls[q])
        kc = V([L("kachekore", q), row, L("compute", q)]) if q < 2 else V([L("compute", q), row, L("kachekore", q)])
        return H([L("gpu", q), kc] if not mirror else [kc, L("gpu", q)])
    left = V([L("io", 0, True), L("killers1", 0, True), L("display", 0, True), L("psm")])
    right = V([L("killers1", 1, True), L("ipu", 0, True), L("lpisland", 0, True), L("mfx"), L("klangkerne")])
    band = H([left, membank(list(range(8))), right])
    return V([H([quad(0, False), quad(1, True)]), band, H([quad(2, False), quad(3, True)])]), {"split_kache": 4}

def cand_B3():
    """B2 for Francis (Dec 15): the four E1080s are mirror-symmetric (both side strips forced to
    the same height, so GPU rows line up), and the memory bank (one controller bar + 8 ZAM) moves
    to the BOTTOM package edge, Lunar Lake-style. Off-package I/O (io, PSM, Killer 0) moves to the
    top edge above the hub; display on the west edge, Killer 1 on the east edge. 2DKR still
    touches Kache Kore's north face under the Thread Director."""
    strip_h = 6.6
    top = H([L("io"), L("psm"), L("killers1", 0)], align="s")
    north = Spread([L("compute", 0), V([L("threaddirector"), L("kanvas2d")]), L("compute", 1)], "kachekore", align="e")   # CPU 0 flush left, CPU 1 flush right
    south = Spread([L("compute", 2), L("gna"), L("compute", 3)], "kachekore", align="s")
    centre = V([top, H([L("druid"), L("klangkerne"), L("mfx")]), north, L("kachekore"), south], align="s")
    wstrip = H([Gap(0.01, strip_h), L("display", 0, True), L("hnpu"), L("lpnpu"), L("lpisland")])   # NPU pair; LPNPU touches LP Island, which touches Kache   # LP Island touches Kache (Francis)
    estrip = H([L("bionzxr"), L("ipu", 0, True), L("killers1", 1, True), Gap(0.01, strip_h)])   # BionzXR touches Kache
    west = V([L("gpu", 0), wstrip, L("gpu", 2)], align="e")
    east = V([L("gpu", 1), estrip, L("gpu", 3)], align="s")
    return V([H([west, centre, east]), membank(list(range(8)))]), {}

def cand_B4(gpu_tiers=2):
    """Round 11b re-pack of B3 (coordinator rulings + Francis, Dec 15, after the stacking study):
    Kache Kore leaves the top layer and becomes 4 x 06E SRAM tiers, one under each E1080; the E1080
    logic is split across 2 tiers (half footprint) on its 06E SRAM base (Francis). The CPU rows keep
    their B3 spacing (20.3 mm, the old Kache height), and the gap between them is filled with low-power
    tiles. Off-package I/O (Killer x2, display, I/O, PSM) form the top edge row, which also carries the
    FOveros 2.0 photonic E/O zone (coolest edge). ZAM bank stays at the bottom; the centre column takes
    whatever width the ZAM row leaves after the two E1080 columns, so CPU tiles spread wider."""
    cw = lambda S: 4 * S["zam"][0] + 3 * GAP - 2 * S["gpu"][0] - 2 * GAP
    top = H([L("killers1", 0), L("display"), L("io"), L("psm"), L("killers1", 1)])
    north = Spread([L("compute", 0), V([L("threaddirector"), L("kanvas2d")]), L("compute", 1)], cw, align="e")
    south = Spread([L("compute", 2), L("gna"), L("compute", 3)], cw, align="s")
    fill = V([Spread([L("lpisland"), L("lpnpu"), L("hnpu")], cw), Spread([L("druid"), L("klangkerne"), L("mfx")], cw),
              Spread([L("bionzxr"), L("ipu", 0, True)], cw)])
    centre = V([north, MinH(fill, 20.34), south])            # 20.34 mm = B3 Kache height: CPU-row spacing kept
    west = V([L("gpu", 0), L("gpu", 2)], align="e"); east = V([L("gpu", 1), L("gpu", 3)], align="s")
    meta = {"kache_under_gpu": True, "gpu_tiers": gpu_tiers, "photonic_zone_tids": ["killers1", "display", "io", "psm"]}
    return V([top, H([west, centre, east]), membank(list(range(8)))]), meta

def cand_B5():
    """Round 12 (Dec 15): Francis rejected Kache under the E1080s; B3's central Kache Kore stays. B5 = B4 with Kache Kore
    back in its central slot, built in place as 2 stacked 06E SRAM tiers (553 mm2 -> 2 x 276 mm2, 16.6 mm square).
    The CPU-row spacing stays at B3's 20.34 mm; the freed width around Kache holds the small tiles (LP Island, LPNPU,
    HNPU, Druid on the west side; BionzXR, MFX, Klangkerne, IPU on the east), with blank Si in the rest of the gap.
    Everything else as B4: 2-tier E1080, I/O + photonic top edge, ZAM bank at the bottom."""
    cw = lambda S: 4 * S["zam"][0] + 3 * GAP - 2 * S["gpu"][0] - 2 * GAP
    top = H([L("killers1", 0), L("display"), L("io"), L("psm"), L("killers1", 1)])
    north = Spread([L("compute", 0), H([L("threaddirector"), L("kanvas2d")], align="e"), L("compute", 1)], cw, align="e")   # 8-core TD beside 2DKR (both touch the hub row)
    south = Spread([L("compute", 2), L("gna"), L("compute", 3)], cw, align="s")
    hub = Spread([V([L("hnpu"), L("lpnpu"), L("lpisland"), L("druid")], align="e"), L("kachekore"),
                  V([L("bionzxr"), L("mfx"), L("klangkerne"), L("ipu", 0, True)], align="s")], cw)
    centre = V([north, MinH(hub, 20.34), south])
    west = V([L("gpu", 0), L("gpu", 2)], align="e"); east = V([L("gpu", 1), L("gpu", 3)], align="s")
    meta = {"gpu_tiers": 2, "kache_tiers": 2, "si_fill_cpu_gap": True, "photonic_zone_tids": ["killers1", "display", "io", "psm"]}
    return V([top, H([west, centre, east]), membank(list(range(8)))]), meta

def cand_B5w():
    """Package-size option 2 (Dec 15, geometry only): B5's locked logic block unchanged, ZAM moved off the bottom edge to
    the two sides (4 dies per side, stacked vertically) to try to meet V1's 58.5 x 51 mm. Each side column gets its own
    controller bar (one ZAM controller per row of 4, as on V1; the DDR controller is split across the two bars here)."""
    cw = 6.0 + 16.6 + 6.5 + 2 * GAP          # narrowest centre that still holds the B5 hub row
    top = H([L("killers1", 0), L("display"), L("io"), L("psm"), L("killers1", 1)])
    north = Spread([L("compute", 0), H([L("threaddirector"), L("kanvas2d")], align="e"), L("compute", 1)], cw, align="e")
    south = Spread([L("compute", 2), L("gna"), L("compute", 3)], cw, align="s")
    hub = Spread([V([L("hnpu"), L("lpnpu"), L("lpisland"), L("druid")], align="e"), L("kachekore"),
                  V([L("bionzxr"), L("mfx"), L("klangkerne"), L("ipu", 0, True)], align="s")], cw)
    centre = V([north, MinH(hub, 20.34), south])
    logic = V([top, H([V([L("gpu", 0), L("gpu", 2)], align="e"), centre, V([L("gpu", 1), L("gpu", 3)], align="s")])])
    wz = H([zams([0, 1, 2, 3], vertical=True), L("memctrl", 0, True)]); ez = H([L("memctrl", 1, True), zams([4, 5, 6, 7], vertical=True)])
    meta = {"gpu_tiers": 2, "kache_tiers": 2, "split_mc": 2, "mc_bar_len": 4 * 12.0 + 3 * GAP, "si_fill_cpu_gap": True,
            "photonic_zone_tids": ["killers1", "display", "io", "psm"]}
    return H([wz, logic, ez]), meta

def _b6_parts():
    K = L("kachekore")
    north = Spread([L("compute", 0), L("compute", 1)], "kachekore", align="e")      # CPU 0/1 abut Kache's north face
    south = Spread([L("compute", 2), L("compute", 3)], "kachekore", align="s")      # CPU 2/3 abut Kache's south face
    whub = V([H([L("druid"), L("threaddirector")], align="s"), L("hnpu"), H([L("lpnpu"), L("lpisland")], align="e"), L("kanvas2d")], align="e")
    ehub = V([H([L("bionzxr"), L("ipu", 0, True)], align="s"), L("mfx"), H([L("klangkerne"), L("gna")], align="s")], align="s")
    return K, north, south, whub, ehub

def cand_B6():
    """Round 13 (Dec 15, Francis): B3's locked rule restored on B5. Every E1080 touches a Kache Kore corner (diagonally,
    across one GAP) and every CPU tile abuts Kache (north / south faces). The small tiles sit in the side slots between
    the GPU pairs, against Kache's west/east faces: LP Island, HNPU, 2DKR and the Thread Director (also at CPU 0's corner)
    on the west; BionzXR (with IPU), MFX and Klangkerne + GNA on the east. Everything else as B5: Kache = 2 stacked 06E
    tiers, 2-tier E1080, top-edge I/O row with the photonic zone, ZAM bank at the bottom."""
    K, north, south, whub, ehub = _b6_parts()
    kh = lambda S: S["kachekore"][1]
    west = V([L("gpu", 0), MinH(whub, 16.62, align="c"), L("gpu", 2)], align="e")
    east = V([L("gpu", 1), MinH(ehub, 16.62, align="c"), L("gpu", 3)], align="s")
    centre = V([north, K, south])
    top = H([L("killers1", 0), L("display"), L("io"), L("psm"), L("killers1", 1)])
    meta = {"gpu_tiers": 2, "kache_tiers": 2, "si_fill_cpu_gap": True, "photonic_zone_tids": ["killers1", "display", "io", "psm"]}
    return V([top, H([west, centre, east]), membank(list(range(8)))]), meta

def cand_B6c():
    """B6, compact: I/O + PSM drop into the slot above CPU 0/1 (between the GPU tops, still the package top edge); the two
    Killer S1 and the display move to the outer left/right package edges beside the GPU columns. Photonic zone under I/O + PSM."""
    K, north, south, whub, ehub = _b6_parts()
    west = V([L("gpu", 0), MinH(whub, 16.62, align="c"), L("gpu", 2)], align="e")
    east = V([L("gpu", 1), MinH(ehub, 16.62, align="c"), L("gpu", 3)], align="s")
    centre = V([MinH(H([L("io"), L("psm")], align="s"), 12.43 - 5.4 - GAP, align="s"), north, K, south])
    lfill = V([L("killers1", 0), L("display")], align="s"); rfill = V([L("killers1", 1)], align="e")
    meta = {"gpu_tiers": 2, "kache_tiers": 2, "si_fill_cpu_gap": True, "photonic_zone_tids": ["io", "psm"]}
    return V([H([lfill, west, centre, east, rfill], align="s"), membank(list(range(8)))]), meta

LOCKED = "B6c"   # LOCKED X9 layout (Francis decision card, Dec 15): B6 compact, 58.4 x 71.3 mm

CANDIDATES = {"A": ("Memory Spine", cand_A), "B": ("Central Hub", cand_B), "C": ("GPU Core + Kache Wings", cand_C), "Cs": ("C with CPU tiles split (comparison)", cand_Cs),
              "D": ("ZAM Ring (photonic ZAM, edges)", cand_D), "E": ("Self-cooled ZAM (in-stack microfluidics)", cand_E),
              "F": ("Fibre-attached memory module", cand_F),
              "oA": ("ORIGINAL Memory Spine (Kache base die, GPUs at corners)", cand_oA), "oB": ("ORIGINAL Central Hub (GPUs at corners)", cand_oB),
              "oC": ("ORIGINAL Quad Mosaic (split MC, GPUs at corners)", cand_oC),
              "B2": ("Central Hub, tightened (round 4)", cand_B2), "C2": ("Quad Mosaic, one MC, tightened (round 4)", cand_C2),
              "B3": ("Central Hub, symmetric GPUs, memory at the bottom (round 5)", cand_B3),
              "B4": ("B3 re-pack: Kache under the E1080s, 2-tier E1080, I/O + photonics top edge (round 11b)", cand_B4),
              "B4_1t": ("B4 with single-tier E1080 (fallback)", lambda: cand_B4(1)),
              "B6": ("B5 tightened: E1080s on Kache corners, CPUs abut Kache (round 13)", cand_B6),
              "B6c": ("B6 compact: I/O+PSM above the CPUs, Killers + display on the side edges (round 13)", cand_B6c),
              "B5w": ("Package option 2: B5 with ZAM on the sides (geometry only)", cand_B5w),
              "B5": ("B3 central Kache Kore (2 stacked 06E SRAM tiers in place), 2-tier E1080, I/O + photonics top edge (round 12)", cand_B5)}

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
    def make(title, root, meta):
        S2 = dict(S)
        nmc = meta.get("split_mc", 1)
        per_side = T["zam"]["count"] // (2 * nmc); zw = T["zam"]["w"]
        row = per_side * zw + (per_side - 1) * GAP
        if meta.get("mc_bar_len"): row = meta["mc_bar_len"]   # controller bar runs along a vertical ZAM column
        S2["memctrl"] = (row, area_rows["memctrl"][0] / nmc / row)
        if meta.get("memctrl_square"):
            s = math.sqrt(area_rows["memctrl"][0] / 1.6); S2["memctrl"] = (s * 0.8, s * 2.0) if False else (math.sqrt(area_rows["memctrl"][0]), math.sqrt(area_rows["memctrl"][0]))
        if meta.get("kache_tiers"):   # Kache Kore built as stacked SRAM tiers in place (footprint = area / tiers)
            a = area_rows["kachekore"][0] / meta["kache_tiers"]; S2["kachekore"] = (math.sqrt(a), math.sqrt(a))
        if meta.get("split_kache"):
            n = meta["split_kache"]; a = area_rows["kachekore"][0] / n; s = math.sqrt(a); S2["kachekore"] = (s, s)
        if meta.get("gpu_tiers", 1) == 2:   # E1080 logic split over 2 tiers: half the footprint
            gw, gh = S2["gpu"]; S2["gpu"] = (gw / math.sqrt(2), gh / math.sqrt(2))
        rects = []; root.place(S2, MARGIN, MARGIN, rects)
        x0, y0, x1, y1 = bbox(rects); W, Hh = math.ceil((x1 + MARGIN) * 100) / 100, math.ceil((y1 + MARGIN) * 100) / 100
        for r in rects: r["name"] = f"{r['tid']}{r['inst']}" if (T[r["tid"]].get("count", 1) > 1 or (meta.get("split_kache") and r["tid"] == "kachekore") or (meta.get("split_mc") and r["tid"] == "memctrl")) else r["tid"]
        base = []
        if meta.get("kache_under_gpu") or meta.get("si_fill_cpu_gap"):   # gap between the CPU rows (for the blank-Si fill option)
            cn = [r for r in rects if r["tid"] == "compute"]
            if cn:
                ys = sorted({r["y"] for r in cn}); top_rows = [r for r in cn if r["y"] == ys[0]]; bot = [r for r in cn if r["y"] == ys[-1]]
                fx0 = min(r["x"] for r in cn); fx1 = max(r["x"] + r["w"] for r in cn)
                meta["si_fill_box"] = dict(x=fx0, y=top_rows[0]["y"], w=fx1 - fx0, h=bot[0]["y"] + bot[0]["h"] - top_rows[0]["y"])
        if meta.get("photonic_zone_tids"):
            pz0 = [r for r in rects if r["tid"] in meta["photonic_zone_tids"]]; ymin = min(r["y"] for r in pz0)
            pzr = [r for r in pz0 if r["y"] < ymin + 1.0]   # the top-edge I/O row
            zx0, zy0, zx1, zy1 = bbox(pzr); meta["photonic_zone"] = dict(x=zx0, y=zy0, w=zx1 - zx0, h=zy1 - zy0)
        if meta.get("stack_kache_under"):   # original A: Kache Kore as a 2-layer base die under the CPU cluster
            grp = [r for r in rects if r["tid"] in meta["stack_kache_under"]]
            gx0, gy0, gx1, gy1 = bbox(grp); fp_area = (gx1 - gx0) * (gy1 - gy0)
            layers = math.ceil(area_rows["kachekore"][0] / fp_area - 1e-9)
            base.append(dict(name="kachekore", tid="kachekore", x=gx0, y=gy0, w=gx1 - gx0, h=gy1 - gy0, layers=layers))
            meta["kache_layers"] = layers; meta["kache_footprint"] = fp_area
        ng = sum(1 for r in rects if r["tid"] == "gpu")
        for r in rects:
            if r["tid"] == "gpu":
                base.append(dict(name=f"grfl4_{r['inst']}", tid="grfl4", x=r["x"], y=r["y"], w=r["w"], h=r["h"],
                                 kache_share=(1 / ng if meta.get("kache_under_gpu") else 0)))
                if meta.get("gpu_tiers", 1) == 2: r["tier2_frac"] = meta.get("gpu_tier2_frac", 0.4); r["stacked"] = True
        if meta.get("kache_under_gpu"):
            meta["kache_mm2_per_gpu"] = round(area_rows["kachekore"][0] / ng, 1)
            meta["kache_tiers_per_gpu"] = math.ceil(area_rows["kachekore"][0] / ng / (S2["gpu"][0] * S2["gpu"][1]) - 1e-9)
        return dict(title=title, rects=rects, base=base, W=W, H=Hh, meta=meta, sizes=S2)
    for key, (title, fn) in CANDIDATES.items():
        if only and key not in only: continue
        root, meta = fn()
        results[key] = make(title, root, meta)
        if meta.get("memory_side"):
            mroot, mmeta = mem_side_cand()
            results[key]["mem"] = make(title + " — memory side", mroot, mmeta)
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
            f.write(f"{u['name']}\t{u["w"]*1e-3:.9f}\t{u["h"]*1e-3:.9f}\t{u["x"]*1e-3:.9f}\t{u["y_hs"]*1e-3:.9f}\t{u.get('c',1.75e6):.4e}\t{u.get('r',0.01):.5f}\n")

def hotspot_run(cand, cfg, scen, cool, hs, outdir, grid):
    T = cfg["tiles"]; W, Hh = cand["W"], cand["H"]
    flip = lambda r: Hh - r["y"] - r["h"]          # HotSpot y grows upward
    os.makedirs(outdir, exist_ok=True)
    R_SI, R_DRAM, R_MOLD, R_BOND, R_BASE = 1 / 130, 1 / scen.get("zam_k", 45), 1 / 1.0, 1 / 60, 1 / 110
    # --- top layer: dies + ZAM + mold filler
    top = []
    for r in cand["rects"]:
        top.append(dict(name="t_" + r["name"], x=r["x"], y_hs=flip(r), w=r["w"], h=r["h"], r=R_DRAM if r["tid"] == "zam" else R_SI))
    sib = cand["meta"].get("si_fill_box") if scen.get("si_fill") else None   # blank-silicon fill instead of mold
    for g in fill_gaps(cand["rects"], W, Hh, "t_mold"):
        g["y_hs"] = Hh - g["y"] - g["h"]; g["r"] = R_MOLD
        if sib and sib["x"] - 1e-6 <= g["x"] + g["w"] / 2 <= sib["x"] + sib["w"] + 1e-6 and sib["y"] - 1e-6 <= g["y"] + g["h"] / 2 <= sib["y"] + sib["h"] + 1e-6:
            g["r"] = R_SI; g["name"] = g["name"].replace("t_mold", "t_sifill")
        top.append(g)
    # --- bond layer (hybrid bond under dies, underfill/mold in gaps)
    bond = [dict(u, name=u["name"].replace("t_", "b_", 1), r=(R_MOLD if "mold" in u["name"] else R_BOND)) for u in top]   # Si fill is bonded too
    # --- optional logic-on-logic stack (stacking study, Dec 15): a thinned lower logic tier + tier bond
    #     under the top dies. Rects with "tier2_frac" put that share of their power in the lower tier;
    #     every other die simply continues as plain silicon through these two thin layers.
    tierd = {"t_" + r["name"]: r["tier2_frac"] for r in cand["rects"] if r.get("tier2_frac") is not None}
    TIER_UM = cand["meta"].get("tier_um", 30); R_TB = 1 / cand["meta"].get("tier_bond_k", 60)
    mid = [dict(u, name=u["name"].replace("t_", "m_", 1), r=(R_MOLD if "mold" in u["name"] else R_SI)) for u in top] if tierd else []
    tb = [dict(u, name=u["name"].replace("t_", "q_", 1), r=(R_MOLD if "mold" in u["name"] else (R_TB if u["name"] in tierd else R_SI))) for u in top] if tierd else []
    # --- base layer: photonic interposer, with Kache Kore / GRF-L4 regions
    bases = [dict(b) for b in cand["base"]]
    base = []
    tr = scen.get("base_trench_mm")
    if tr:
        mem = [r for r in cand["rects"] if r["tid"] in ("zam", "memctrl")]
        x0, y0, x1, y1 = bbox(mem)
        ring = [dict(x=x0, y=y0, w=x1 - x0, h=tr), dict(x=x0, y=y1 - tr, w=x1 - x0, h=tr),
                dict(x=x0, y=y0 + tr, w=tr, h=y1 - y0 - 2 * tr), dict(x=x1 - tr, y=y0 + tr, w=tr, h=y1 - y0 - 2 * tr)]
        for i, r in enumerate(ring):
            base.append(dict(r, name=f"p_trench{i}", y_hs=Hh - r["y"] - r["h"], r=1 / 1.4))
        bases = bases + ring
    for b in bases:
        if "name" in b: base.append(dict(name="p_" + b["name"], x=b["x"], y_hs=flip(b), w=b["w"], h=b["h"], r=R_SI))
    pz = cand["meta"].get("photonic_zone")
    if pz:
        z = dict(pz, name="photonic"); bases = bases + [z]
        base.append(dict(name="p_photonic", x=z["x"], y_hs=flip(z), w=z["w"], h=z["h"], r=R_BASE))
    for g in fill_gaps(bases, W, Hh, "p_fab"): g["y_hs"] = Hh - g["y"] - g["h"]; g["r"] = R_BASE; base.append(g)
    # --- power
    P = {}
    def add(n, w): P[n] = P.get(n, 0) + w
    me = SC_ENERGY
    nz = T["zam"]["count"]; act = scen.get("zam_active_stacks", nz)
    bits = scen["zam_TBps"] * 8e12
    zam_dyn = bits * me["dram_pJ_per_bit"] * 1e-12
    zam_w = {i: (zam_dyn / act + me["stack_idle_W"]) if i < act else me["stack_selfrefresh_W"] for i in range(nz)}
    if cand["meta"].get("zam_microfluidic"):
        frac = me.get("zam_package_fraction", 0.25)
        cand["power_memory_microfluidic_removed_W"] = round(sum(zam_w.values()) * (1 - frac), 1)
        zam_w = {i: w * frac for i, w in zam_w.items()}
    mc_w = bits * me["mc_pJ_per_bit"] * 1e-12 + me["mc_idle_W"]
    cand["power_memory"] = dict(zam_stacks_W=round(sum(zam_w.values()), 1), memctrl_W=round(mc_w, 1))
    for r in cand["rects"]:
        tid, i = r["tid"], r["inst"]
        if r.get("dummy"): continue      # stacking study: freed slot held by unpowered silicon
        if tid == "compute": add("t_" + r["name"], scen["compute"][i])
        elif tid == "gpu": add("t_" + r["name"], scen["gpu"][i])
        elif tid == "zam": add("t_" + r["name"], zam_w[i])
        elif tid == "memctrl": add("t_" + r["name"], mc_w / cand["meta"].get("split_mc", 1))
        elif tid == "kachekore": add("t_" + r["name"], scen["kachekore"] / cand["meta"].get("split_kache", 1))
        else: add("t_" + r["name"], scen.get(tid, 0))
    for b in cand["base"]:
        if b["tid"] == "kachekore": add("p_" + b["name"], scen["kachekore"])
        if b["tid"] == "grfl4": add("p_" + b["name"], scen["grfl4_each"] + scen["kachekore"] * b.get("kache_share", 0))
    if pz: add("p_photonic", scen["fabric_base"])   # FOveros 2.0 photonic E/O + lasers in the coolest edge zone
    else:
        fab = [u for u in base if u["name"].startswith("p_fab")]; fa = sum(u["w"] * u["h"] for u in fab)
        for u in fab: add(u["name"], scen["fabric_base"] * u["w"] * u["h"] / fa)
    for n, fr in tierd.items():
        P["m_" + n[2:]] = P.get(n, 0) * fr; P[n] = P.get(n, 0) * (1 - fr)
    rem = scen.get("interlayer_remove_frac", 0.0)
    if rem:
        # heat taken out by coolant flowing BETWEEN the tiers of the stacked tiles (never reaches the cold plate)
        sn = {r["name"] for r in cand["rects"] if r.get("stacked")}
        sb = {b["name"] for b in cand["base"] if b.get("stacked")}
        keys = [k for k in P if (k[:2] in ("t_", "m_") and k[2:] in sn) or (k[:2] == "p_" and k[2:] in sb)]
        cand["interlayer_removed_W"] = round(sum(P[k] for k in keys) * rem, 1)
        for k in keys: P[k] *= (1 - rem)
    for L_ in (top, bond, base, mid, tb):
        for u in L_: P.setdefault(u["name"], 0.0)
    write_flp(f"{outdir}/top.flp", top); write_flp(f"{outdir}/bond.flp", bond); write_flp(f"{outdir}/base.flp", base)
    if tierd: write_flp(f"{outdir}/mid.flp", mid); write_flp(f"{outdir}/tb.flp", tb)
    names = [u["name"] for u in base + mid + top]   # only power-dissipating layers go in the trace
    with open(f"{outdir}/power.ptrace", "w") as f:
        f.write("\t".join(names) + "\n" + "\t".join(f"{P[n]:.4f}" for n in names) + "\n")
    tim_r = 1 / cool["tim_k"]
    if tierd:
        TOPL = 4
        lcf = f"""0\nY\nY\n1.75e6\n{R_BASE}\n100e-6\nbase.flp\n1\nY\nN\n2.0e6\n{R_BOND}\n10e-6\nbond.flp\n2\nY\nY\n1.75e6\n{R_SI}\n{TIER_UM}e-6\nmid.flp\n3\nY\nN\n2.0e6\n{R_TB}\n10e-6\ntb.flp\n4\nY\nY\n1.75e6\n{R_SI}\n{750 - TIER_UM - 10}e-6\ntop.flp\n5\nY\nN\n2.5e6\n{tim_r}\n{cool['tim_um']}e-6\ntop.flp\n"""
    else:
        TOPL = 2
        lcf = f"""0\nY\nY\n1.75e6\n{R_BASE}\n100e-6\nbase.flp\n1\nY\nN\n2.0e6\n{R_BOND}\n10e-6\nbond.flp\n2\nY\nY\n1.75e6\n{R_SI}\n750e-6\ntop.flp\n3\nY\nN\n2.5e6\n{tim_r}\n{cool['tim_um']}e-6\ntop.flp\n"""
    cp = cool.get("coldplate_in_stack")
    if cp:
        # cold plate modelled as a die-sized layer so a full-depth slot can separate a memory zone
        units = []
        if scen.get("coldplate_split"):
            mem = [r for r in cand["rects"] if r["tid"] in ("zam", "memctrl")]
            x0, y0, x1, y1 = bbox(mem); m = 0.4; sw = cp["slot_mm"]
            x0, y0, x1, y1 = max(x0 - m - sw, 0), max(y0 - m - sw, 0), min(x1 + m + sw, W), min(y1 + m + sw, Hh)
            ring = [dict(x=x0, y=y0, w=x1 - x0, h=sw), dict(x=x0, y=y1 - sw, w=x1 - x0, h=sw),
                    dict(x=x0, y=y0 + sw, w=sw, h=y1 - y0 - 2 * sw), dict(x=x1 - sw, y=y0 + sw, w=sw, h=y1 - y0 - 2 * sw)]
            ring = [r for r in ring if r["w"] > 1e-6 and r["h"] > 1e-6]
            for i, r in enumerate(ring): units.append(dict(r, name=f"c_slot{i}", r=1 / cp["slot_k"]))
            for g in fill_gaps(ring, W, Hh, "c_cu"): g["r"] = 1 / 400; units.append(g)
        else:
            units.append(dict(name="c_cu0", x=0, y=0, w=W, h=Hh, r=1 / 400))
        for u in units: u["y_hs"] = Hh - u["y"] - u["h"]
        write_flp(f"{outdir}/coldplate.flp", units)
        lcf += f"{TOPL + 2}\nY\nN\n3.55e6\n{1/400}\n{cp['t_mm']}e-3\ncoldplate.flp\n"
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
    Ttop, Tbase = g(TOPL), g(0)
    Tmid = g(2) if tierd else None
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
            if Tmid is not None: vals.append(Tmid[r0:r1, c0:c1].max())
            if prefix_tid == "gpu" or cand["meta"].get("kache_in_base_under"):
                vals.append(Tbase[r0:r1, c0:c1].max())   # SRAM / Kache base tier under the tile
        return max(vals) if vals else None
    def smax():
        vals = []
        for r in cand["rects"]:
            if not r.get("stacked"): continue
            c0, c1 = int(r["x"] / W * grid), max(int(r["x"] / W * grid) + 1, int((r["x"] + r["w"]) / W * grid))
            r0, r1 = int(r["y"] / Hh * grid), max(int(r["y"] / Hh * grid) + 1, int((r["y"] + r["h"]) / Hh * grid))
            for G in (Ttop, Tmid, Tbase):
                if G is not None: vals.append(float(G[r0:r1, c0:c1].max()))
        return round(max(vals), 1) if vals else None
    if pz:
        c0, c1 = int(pz["x"] / W * grid), max(int(pz["x"] / W * grid) + 1, int((pz["x"] + pz["w"]) / W * grid))
        r0, r1 = int(pz["y"] / Hh * grid), max(int(pz["y"] / Hh * grid) + 1, int((pz["y"] + pz["h"]) / Hh * grid))
        cand["photonic_zone_C"] = (round(float(Tbase[r0:r1, c0:c1].max()), 1), round(float(Tbase[r0:r1, c0:c1].mean()), 1))
    pk = float(max(Ttop.max(), Tmid.max() if Tmid is not None else -1e9, Tbase.max()))
    stats = dict(total_W=round(sum(P.values()), 1), peak_C=round(pk, 1), top_peak_C=round(float(Ttop.max()), 1),
                 stack_max_C=smax(), **({"photonic_zone_max_C": cand["photonic_zone_C"][0], "photonic_zone_mean_C": cand["photonic_zone_C"][1]} if pz else {}), **({"lower_tier_peak_C": round(float(Tmid.max()), 1)} if Tmid is not None else {}),
                 **({"interlayer_removed_W": cand["interlayer_removed_W"], "interlayer_remove_frac": rem} if rem else {}), min_C=round(float(Ttop.min()), 1),
                 base_peak_C=round(float(Tbase.max()), 1),
                 gpu_max=mx("gpu"), compute_max=mx("compute"), zam_max=mx("zam"), kache_top_max=mx("kachekore"),
                 lpisland_max=mx("lpisland"), memctrl_max=mx("memctrl"), **cand.get("power_memory", {}), **({"zam_heat_to_microchannels_W": cand["power_memory_microfluidic_removed_W"]} if "power_memory_microfluidic_removed_W" in cand else {}))
    for k, v in list(stats.items()):
        if isinstance(v, (float, np.floating)): stats[k] = round(float(v), 1)
    return Ttop, Tbase, stats

# ------------------------------------------------------------------ links
FABRIC = None
def links(cand, cfg):
    R = cand["rects"]; by = lambda tid: [r for r in R if r["tid"] == tid]
    kache = by("kachekore"); base_k = [b for b in cand["base"] if b["tid"] == "kachekore"]
    if cand["meta"].get("kache_under_gpu"): kache = by("gpu")   # Kache quarters sit under the E1080s: distance to the nearest E1080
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
    mcs = by("memctrl"); PL = cfg["photonic_link"]
    ms = cand["meta"].get("memory_side")
    def to_mc(r): return min(manhattan(r, m) for m in mcs) if mcs else ms["link_mm"] + min(r["y"], cand["H"] - r["y"] - r["h"])
    out["GPU→memory controller (avg, mm)"] = avg([to_mc(g) for g in by("gpu")])
    out["compute→memory controller (avg, mm)"] = avg([to_mc(c) for c in by("compute")])
    out["all clients→memory controller (avg, mm)"] = avg([to_mc(r) for r in R if r["tid"] not in ("zam", "memctrl")])
    if ms:
        out["memory link"] = {"back": "through the glass-core substrate (~1.5 mm vertical)", "fibre": "optical fibre to a module ~50 mm away"}[ms["kind"]]
    elif cand["meta"].get("zam_photonic"):
        out["ZAM↔controller link"] = "photonic (ZAM base die has optical I/O); stacks need not abut the controller"
        out["ZAM→controller (avg, mm)"] = avg([to_mc(z) for z in by("zam")])
    else:
        out["ZAM stacks abutting a controller PHY"] = f"{sum(1 for z in by('zam') if any(edge_gap(z, m) <= GAP + 1e-6 for m in mcs))}/{len(by('zam'))}"
        out["controller PHY shoreline (mm, both long sides)"] = round(sum(2 * max(m["w"], m["h"]) for m in mcs), 1)
    # photonic re-score: flat energy, small per-mm delay
    # FOveros 2.0 V2 hop model (PR 150): optical F + 7 ps/mm·L + router; electrical P + 50 ps/mm·L + router
    RT = PL["router_ns"]
    def hop(mm):
        o = PL["F_ps"] / 1000 + mm * PL["ps_per_mm"] / 1000; e = PL["elec_P_ns"] + mm * PL["elec_ps_per_mm"] / 1000
        return {"mm": mm, "optical_link_ps": round(o * 1000, 1), "optical_circuit_ns": round(o + RT["circuit"], 3),
                "optical_packet_ns": round(o + RT["packet"], 3), "electrical_packet_ns": round(e + RT["packet"], 2)}
    lat = lambda mm: hop(mm)["optical_circuit_ns"]
    out["photonic latency GPU→MC (ns, avg)"] = lat(out["GPU→memory controller (avg, mm)"])
    out["photonic latency all→MC (ns, avg)"] = lat(out["all clients→memory controller (avg, mm)"])
    # GPU <-> Kache
    tgt = base_k or kache
    out["GPU→Kache (avg, mm)"] = avg([min(manhattan(g, k) for k in tgt) for g in by("gpu")])
    out["photonic latency GPU→Kache (ns, avg)"] = lat(out["GPU→Kache (avg, mm)"])
    gp = by("gpu"); out["GPU↔GPU (avg pair, mm)"] = avg([manhattan(a, b) for i, a in enumerate(gp) for b in gp[i + 1:]])
    out["LP Island→Kache (mm)"] = 0.0 if base_k else round(min(manhattan(by("lpisland")[0], k) for k in kache), 1)
    out["HNPU→Kache (mm)"] = 0.0 if base_k else round(min(manhattan(by("hnpu")[0], k) for k in kache), 1)
    # worst photonic hop on the package (corner to corner of base)
    out["longest tile↔tile hop (mm)"] = round(max(manhattan(a, b) for a in R for b in R), 1)
    out["hop table (FOveros 2.0 V2)"] = {k: hop(out[m]) for k, m in (("GPU→MC", "GPU→memory controller (avg, mm)"), ("all→MC", "all clients→memory controller (avg, mm)"),
                                        ("GPU→Kache", "GPU→Kache (avg, mm)"), ("GPU↔GPU", "GPU↔GPU (avg pair, mm)"), ("longest", "longest tile↔tile hop (mm)")) if out.get(m) is not None}
    # package edge shoreline for off-package I/O tiles
    W, Hh = cand["W"], cand["H"]
    edge = 0.0
    for r in R:
        if cfg["tiles"][r["tid"]].get("edge"):
            if r["y"] + r["h"] >= Hh - MARGIN - 0.01: edge += r["w"]
    out["off-package I/O tiles on south edge (mm of edge)"] = round(edge, 1)
    out["ZAM stacks on package perimeter"] = "n/a (off this package)" if ms else sum(1 for z in by("zam") if z["x"] <= MARGIN + .01 or z["y"] <= MARGIN + .01 or z["x"] + z["w"] >= W - MARGIN - .01 or z["y"] + z["h"] >= Hh - MARGIN - .01)
    # neighbour satisfaction
    want = got = 0
    for r in R:
        for nb in cfg["tiles"][r["tid"]].get("neighbours", []):
            cands = [o for o in R if o["tid"] == nb and o is not r] + ([b for b in cand["base"] if b["tid"] == nb] if nb == "kachekore" else [])
            if not cands: continue
            want += 1
            if any(edge_gap(r, o) <= GAP + 1e-6 or (o in cand["base"] and edge_gap(r, o) == 0) for o in cands): got += 1
    out["neighbour wishes met"] = f"{got}/{want}"
    # ---- fabric / bandwidth scoring (coordinator Dec 15: >=42 TB/s to memory, 10.5 TB/s per GPU)
    F = FABRIC
    if F:
        out["link class"] = "all tile-to-tile data photonic (copper = control + power only)"
        if not ms and not cand["meta"].get("zam_photonic"):
            per = F["zam_TBps_per_stack_peak"] / F["phy_mm_per_stack"]
            out["ZAM PHY edge density if ZAM abuts the MC electrically (TB/s per mm)"] = f"{per:.2f} ({per / (F['hbm4_TBps_per_stack'] / F['phy_mm_per_stack']):.1f}x HBM4); not needed if ZAM base dies are photonic like every other tile"
        else:
            out["ZAM PHY edge density needed at 42 TB/s (TB/s per mm)"] = "not edge-limited (optical I/O in the ZAM base die)"
        if mcs:
            m = mcs[0]; mc_area = m["w"] * m["h"]
            out["MC optical client I/O needed (TB/s per mm2 of MC, 42 TB/s out)"] = round(F["mem_TBps"] / mc_area, 2)
        agg = F["mem_TBps"] + F["gpu_bisection_TBps"] + F["kache_TBps"]
        out["fabric demand at full load (Tbps)"] = f"{agg * 8:.0f} = {agg * 8 / F['page_fabric_Tbps'] * 100:.0f}% of the kept ~1 Pbps (V1 448 Tbps would be {agg * 8 / F['v1_fabric_Tbps']:.2f}x over)"
        out["fabric photonic power at full load (W)"] = round(agg * 8e12 * PL["pj_per_bit"] * 1e-12, 1)
        if ms: out["fibre power at 42 TB/s and 0.3 pJ/bit (W)"] = round(F["mem_TBps"] * 8e12 * 0.3e-12, 1)
    return out

# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--hotspot", default="/opt/arch/HotSpot/hotspot")
    ap.add_argument("--grid", type=int, default=128); ap.add_argument("--only", default="")
    ap.add_argument("--scen", default="", help="comma list of scenario keys to run (default all)")
    ap.add_argument("--zamfix", action="store_true", help="run the ZAM heat-fix variants (Unleashed) instead of the scenarios")
    ap.add_argument("--redraw", action="store_true", help="re-render PNGs from saved heat_*.npy, no HotSpot")
    ap.add_argument("--out", default=os.path.join(HERE, "out")); ap.add_argument("--work", default="/tmp/fp_hs")
    a = ap.parse_args()
    cfg = json.load(open(os.path.join(HERE, "tiles_x9.json"))); sc = json.load(open(os.path.join(HERE, "scenarios_x9.json")))
    global SC_ENERGY, FABRIC; SC_ENERGY = sc["memory_energy"]; FABRIC = sc.get("fabric")
    only = set(a.only.split(",")) - {""}
    if not only: only = {LOCKED}          # default = the locked X9 layout; pass --only all for every candidate
    if only == {"all"}: only = set()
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
        if cand.get("mem"): draw(cand["mem"], cfg, f"{d}/diemap_mem.png")
        lk = links(cand, cfg)
        summary[key] = dict(title=cand["title"], base_mm=[round(cand["W"], 1), round(cand["H"], 1)], base_mm2=round(cand["W"] * cand["H"]),
                            meta={k: (round(v, 1) if isinstance(v, float) else v) for k, v in cand["meta"].items() if k != "stack_kache_under"}, links=lk, thermal={})
        json.dump([dict(r) for r in cand["rects"]] + [dict(b, base=True) for b in cand["base"]], open(f"{d}/placement.json", "w"), indent=1)
        items = sc["scenarios"].items() if not a.zamfix else [(k, v) for k, v in sc["zam_fix_variants"].items() if not k.startswith("_")]
        if a.scen: items = [(k, v) for k, v in items if k in a.scen.split(",")]
        if a.zamfix: summary[key]["thermal"] = {}
        for sk, s in items:
            cool = sc["cooling"][s["cooling"]]
            wd = f"{a.work}/{key}_{sk}"
            if a.redraw:
                Ttop = np.load(f"{d}/heat_{sk}.npy"); st = json.load(open(f"{d}/thermal.json"))[sk]
                summary[key]["thermal"][sk] = st
                draw(cand, cfg, f"{d}/heat_{sk}.png", heat=Ttop, title_extra=f"\n{s['label']} · {st['total_W']} W · peak {st['peak_C']} °C\n{cool['label']}")
                continue
            Ttop, Tbase, st = hotspot_run(cand, cfg, s, cool, a.hotspot, wd, a.grid)
            if cand.get("mem"):
                ms = cand["meta"]["memory_side"]; mcool = sc["cooling"][ms["cool"][s["cooling"]]]
                s2 = dict(s, fabric_base=s["zam_TBps"] * 8e12 * cfg["photonic_link"]["pj_per_bit"] * 1e-12)
                mT, _, mst = hotspot_run(cand["mem"], cfg, s2, mcool, a.hotspot, wd + "_mem", a.grid)
                st["mem_side"] = {k: mst[k] for k in ("total_W", "peak_C", "zam_max", "memctrl_max")}
                st["mem_side"]["cooling"] = mcool["label"]
                np.save(f"{d}/heat_mem_{sk}.npy", mT)
                draw(cand["mem"], cfg, f"{d}/heat_mem_{sk}.png", heat=mT, title_extra=f"\n{s['label']} · memory side {mst['total_W']} W · peak {mst['peak_C']} °C\n{mcool['label']}")
            summary[key]["thermal"][sk] = st
            np.save(f"{d}/heat_{sk}.npy", Ttop)
            draw(cand, cfg, f"{d}/heat_{sk}.png", heat=Ttop, title_extra=f"\n{s['label']} · {st['total_W']} W · peak {st['peak_C']} °C\n{cool['label']}")
            for fn in ("top.flp", "bond.flp", "base.flp", "power.ptrace", "stack.lcf", "hs.config", "materials"):
                os.makedirs(f"{d}/hotspot_{sk}", exist_ok=True); shutil.copy(f"{wd}/{fn}", f"{d}/hotspot_{sk}/{fn}")
            print(key, sk, st, flush=True)
            json.dump(summary[key]["thermal"], open(f"{d}/{'zamfix' if a.zamfix else 'thermal'}.json", "w"), indent=1)
    json.dump(summary, open(f"{a.out}/{'zamfix_summary' if a.zamfix else 'summary'}.json", "w"), indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
