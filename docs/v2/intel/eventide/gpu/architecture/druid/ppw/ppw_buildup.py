"""Druid V2 D390 game performance-per-watt build-up (proposed; estimates, not measurements).

Baseline: Arc B390 (Panther Lake), Cyberpunk 2077 1080p Ultra, 47.7 fps with the GPU near 39 W
(Notebookcheck B390 analysis). Target: RTX 5060 Laptop ~77.5 fps (0.498 fps/W x 155.7 W, same source).
V1 claim: D390 = +58% PPW vs B390. V2 multipliers stack on top of V1. Each line states its assumption.
Run: python3 ppw_buildup.py  -> prints the table and writes ppw_buildup.svg
"""
B390_FPS, B390_W = 47.7, 39.0
TARGET_FPS, D390_W = 77.5, 22.0
base = B390_FPS / B390_W

steps = [
  ("V1 D390 (Xe4E on 06E, per-EU gating)", 1.58,
   "V1 page claim: +58% PPW vs B390."),
  ("D1 16 MB L2 (06E signature cell)", 1.08,
   "DRAM+fabric ~25% of GPU power in games; traffic -30% (Intel: 8->16 MB L2 cut fabric traffic 17-36%)."),
  ("D4 Kachelraster binning + tile elimination", 1.15,
   "Elementalist V1 Kachelraster: ~40% less overdraw, ~35% less bandwidth. Shading -15% on a 50% share; bandwidth -35% on the ~17% memory share left after D1."),
  ("D2 lane-group gating (4-lane, per queue)", 1.01,
   "Trace: +4-11 pts gateable lane-cycles over V1; static ~25% of power, lanes ~half of static."),
  ("Micro-voltage steps (approved 06E node feature)", 1.12,
   "Each island sits just above its real Vmin: removes ~5-6% voltage guard band -> ~10-12% dynamic power."),
  ("Per-island on-package regulators (approved)", 1.06,
   ">90% conversion (Intel C2VR) vs ~85% board regulation."),
  ("D10 wide-and-slow: 20 Xe4E cores instead of 14 (new)", 1.25,
   "Same throughput at ~0.7x clock; V tracks f only partly near Vmin, so ~1.25x not the ideal ~2x. Cost: ~+43% shader-array area."),
]
# Items that add nothing to an uncapped raster benchmark but help elsewhere:
other = [
  ("D3 deadline clocking", "Capped, latency-tolerant content only (UI, video, menus). 0 on uncapped game benchmarks."),
  ("D5 BVH8 / D6 reservoir sampling", "Ray-traced titles only (Cyberpunk Ultra preset is raster)."),
  ("D9 Hush Frames, GPU Blink", "Idle and low-activity energy, not full-load fps."),
]

rows, m = [], 1.0
for name, f, why in steps:
    m *= f
    rows.append((name, f, m, m * base, m * base * D390_W, why))

if __name__ == "__main__":
    print(f"B390 baseline {base:.3f} fps/W; target {TARGET_FPS/D390_W:.3f} fps/W = {TARGET_FPS/D390_W/base:.2f}x")
    print(f"{'step':55s} {'x':>5s} {'cum':>5s} {'fps/W':>6s} {'fps@22W':>8s}")
    for n, f, c, ppw, fps, _ in rows:
        print(f"{n:55s} {f:5.2f} {c:5.2f} {ppw:6.3f} {fps:8.1f}")
    for n, why in other: print(f"  not in headline: {n}: {why}")
    # SVG bar chart of cumulative multiplier
    W, H, L, top, bh, gap = 900, 60 + 34 * (len(rows) + 2), 360, 40, 22, 12
    xmax = 3.2; sx = lambda v: L + (W - L - 40) * v / xmax
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="13">',
           f'<text x="10" y="22" font-size="15" font-weight="bold">Druid D390 V2: game perf/W vs Arc B390 (Cyberpunk 2077 1080p Ultra), cumulative</text>']
    y = top
    items = [("Arc B390 (baseline)", 1.0)] + [(r[0], r[2]) for r in rows]
    for n, c in items:
        out.append(f'<text x="{L-8}" y="{y+bh-6}" text-anchor="end">{n}</text>')
        out.append(f'<rect x="{L}" y="{y}" width="{sx(c)-L:.1f}" height="{bh}" fill="#6FE3A6"/>')
        out.append(f'<text x="{sx(c)+6:.1f}" y="{y+bh-6}">{c:.2f}x ({c*base*D390_W:.0f} fps @ 22 W)</text>')
        y += bh + gap
    for v, lab, col in [(1.58, "V1 +58%", "#888"), (TARGET_FPS / D390_W / base, "RTX 5060 Laptop-class @ 22 W", "#d33")]:
        out.append(f'<line x1="{sx(v):.1f}" y1="{top-6}" x2="{sx(v):.1f}" y2="{y}" stroke="{col}" stroke-dasharray="4 3"/>')
        out.append(f'<text x="{sx(v)+4:.1f}" y="{y+14}" fill="{col}">{lab} ({v:.2f}x)</text>')
    out.append('</svg>')
    open("ppw_buildup.svg", "w").write("\n".join(out))
