"""Round 4: power and area for H1-H5 and how each scales across the V1 family ladder. G = grounded, A = assumption, V1 = V1 SKU pages."""
o = []; p = o.append
fam = {   # V1 SKU pages: memory, bandwidth (GB/s), Kache GB, ZAM stacks (A: by capacity tier), NPUs
    "Atom 500":        dict(mem="LPDDR6X-9800 2ch", bw=(118, 157), kache=0,   stacks=0, npu="LPNPU+GNA"),
    "Atom Ultra 500":  dict(mem="LPDDR6X-9800 2ch", bw=(118, 157), kache=0,   stacks=0, npu="LPNPU+GNA"),
    "Core 500":        dict(mem="ZAM",              bw=(3575, 4125), kache=(0.5, 3), stacks=(2, 4), npu="HNPU+LPNPU+GNA"),
    "Core i500":       dict(mem="DDR6-9000 2ch",    bw=(144, 144), kache=(1, 4), stacks=0, npu="GNA only"),
    "Core Ultra 500":  dict(mem="ZAM",              bw=(3575, 5088), kache=(2, 4), stacks=(4, 8), npu="HNPU+LPNPU+GNA"),
    "Xeon 500 (X7/X9)":dict(mem="ZAM 1-2 TB + DDR6",bw=(4813, 5500), kache=(3, 4), stacks=(8, 8), npu="HNPU+LPNPU+GNA"),
}
p("Bandwidth notes: ZAM figures are V1 'aggregate' per SKU; LPDDR6X/DDR6 widths are my assumption (96-128 bit -> 118-157 GB/s; DDR6 2x64 bit -> 144 GB/s).")
p("The V2 floorplan inputs (Francis kept) run ZAM at 20 TB/s in the 2 kW scenario and ~42 TB/s peak; both shown for X9.\n")

ZAM_PJ = 1.2      # G (V2 input): pJ/bit
RAND, ACT, GRAIN = 0.5, 0.4, 64 / 1024   # A: random share, activation share of energy, grain fraction
DIE = 13.84 * 12.0                        # G (V2): ZAM die mm2
p("## H1 ZAM row-grain activation (logic base die)")
p(f"Area: grain-select drivers + routing ~1-2 % of each ZAM logic base die (A; AMD write-up: 1.01 % routing) = {DIE*0.01:.1f}-{DIE*0.02:.1f} mm2 per stack, inside the existing base die (no package area).")
def h1(gbps): w = gbps * 8e9 * ZAM_PJ * 1e-12; return w, w * RAND * ACT * (1 - GRAIN)
rows = []
for f, d in fam.items():
    if d["mem"].startswith("ZAM"):
        lo, hi = (h1(b) for b in d["bw"])
        rows.append(f"| {f} | {d['bw'][0]:,}-{d['bw'][1]:,} GB/s | {lo[0]:.0f}-{hi[0]:.0f} W | {lo[1]:.1f}-{hi[1]:.1f} W | {d['stacks'][0]}-{d['stacks'][1]} stacks x {DIE*0.01:.1f}-{DIE*0.02:.1f} mm2 (in base die) |")
    else:
        rows.append(f"| {f} | no ZAM | - | - | not applicable (see H2) |")
for tb in (20, 42):
    w, s = h1(tb * 1000); rows.append(f"| X9 V2 input {tb} TB/s | {tb*1000:,} GB/s | {w:.0f} W | {s:.0f} W | 8 stacks |")
p("| Family | ZAM bandwidth | ZAM I/O power at that rate | H1 saving (est.) | Area |\n|---|---|---|---|---|\n" + "\n".join(rows))

p("\n## H2 per-bank PIM on LPDDR6X / DDR6 (memory-device PIM + controller support)")
EXT, INT = 4.5, 1.2   # A: pJ/bit external LPDDR access incl. PHY vs in-bank PIM access
MC_PIM = 0.2          # A: mm2 PIM command scheduler in the memory controller (14A-E)
p(f"Area on Eventide: PIM command/scheduler block ~{MC_PIM} mm2 in the memory controller (A); the PIM ALUs live in the DRAM (vendor part).")
rows = []
for f, d in fam.items():
    if d["mem"].startswith("ZAM"): rows.append(f"| {f} | has ZAM: use C5 + H1 instead | - | - |"); continue
    for model, gb, tok in (("3B INT4 (1.5 GB)", 1.5, 20), ("8B INT4 (4 GB)", 4.0, 10)):
        bw = gb * tok
        rows.append(f"| {f} | {model} at {tok} tok/s = {bw:.0f} GB/s ({bw/d['bw'][0]:.0%} of bus) | {bw*8e9*EXT*1e-12:.2f} W -> {bw*8e9*INT*1e-12:.2f} W | {(bw*8e9*(EXT-INT)*1e-12):.2f} W saved; internal bw ~8x (Samsung claim, unverified) lifts the tok/s ceiling |")
p("| Family | Decode load | Memory energy external -> PIM | Effect |\n|---|---|---|---|\n" + "\n".join(rows))

p("\n## H3 Kache window as directly-addressed scratchpad")
p("Area: window base/limit registers + a mode bit per Kache bank + bypass of tag lookup: ~0.05 mm2 in the Kache controller (A, 06E). No package area.")
TAGSHARE = 0.15   # A: share of an LLC access energy spent on tag lookup + replacement state
for f, d in fam.items():
    k = d["kache"]
    if not k: p(f"- {f}: no Kache -> not applicable"); continue
    k = k if isinstance(k, tuple) else (k, k)
    p(f"- {f}: Kache {k[0]}-{k[1]} GB -> window up to {k[0]/2:.2g}-{k[1]/2:.2g} GB at 50 % (A) vs HNPU's 32 MB on-die scratchpad (V1): {k[0]/2*1024/32:.0f}-{k[1]/2*1024/32:.0f}x; ~{TAGSHARE:.0%} less energy per access in the window, no evictions" + (" (i500: no NPU, window would serve Druid/CPU)" if "i500" in f else ""))

p("\n## H4 decode lane inside C1 (weight-streaming GEMV next to the KV)")
HNPU_TOPS_MM2 = 256 / 7.1    # G (V1 256 TOPS, B6c HNPU 7.1 mm2 at 04A)
HNPU_TOPS_W = 256 / 20       # A: HNPU 20 W in the unleashed scenario
for f, d in fam.items():
    bw = d["bw"][1]
    tops = bw * 2 / 1000 * 2   # INT8: 2 ops per weight byte, x2 headroom for INT4 dequant (A)
    a04 = tops / HNPU_TOPS_MM2; a06 = a04 * 85 / 60
    if not d["kache"] and not d["mem"].startswith("ZAM"): host = "LP Island/LPNPU side (no Kache)"
    else: host = "Kache (C1)"
    p(f"- {f}: decode must keep pace with {bw:,} GB/s -> {tops:.1f} TOPS -> {a04:.2f} mm2 04A / {a06:.2f} mm2 06E, ~{tops/HNPU_TOPS_W:.2f} W at HNPU efficiency; host {host}")
p("Reading: decode is bandwidth-bound, so the lane is tiny even at X9's 5.5 TB/s (~22 TOPS). Its value is overlap: HNPU/XMX5 keep doing prefill while the lane streams decode next to the KV, not raw TOPS.")

p("\n## H5 DCIM micro-NPU in the A2 sensor hub")
DCIM_W, DCIM_MM2 = 234.4, 511.9   # G: TSMC VLSI 2026 C8.1 (2 nm), verified title
LPNPU_TW = 88 / 1.5               # V1: 88 TOPS < 1.5 W -> >= 59 TOPS/W (implied)
for gops in (10, 100, 1000):      # A: always-on wake models (keyword, gesture, presence)
    p(f"- {gops} GOPS always-on: DCIM {gops/DCIM_W:.2f} mW vs LPNPU-class {gops/LPNPU_TW:.2f} mW (saves {gops/LPNPU_TW-gops/DCIM_W:.2f} mW); area at 2 nm {gops/1000/DCIM_MM2*1e6:.0f} um2-class (x ~0.25-0.5 on 06E, A)")
p("Family ladder: every family carries A2 (Atom dual hub), so H5 scales by hub count: Atom 2, others 1. The saving matters only against Atom's 0.05 W floor (100 GOPS: ~1.3 mW = 2.6 %).")
s = "\n".join(o); print(s); open("h_items_model.out", "w").write(s + "\n")
