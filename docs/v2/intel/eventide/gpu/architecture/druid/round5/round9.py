"""Druid V2 round 9: ray tracing and path tracing figures (model estimates). Run: python3 round5/round9.py"""
NODES_S = 80 * 1.68e9 / 4          # [C] 80 RTU4, one BVH8 node per 4 clocks each
SORT = (1.3, 2.0)                   # [S] Meister et al. 2025 (arXiv 2506.11273): ray reordering trace speed-up 1.3-2.0x
print(f"RTU4 node rate {NODES_S/1e9:.1f} G nodes/s")
for npr in (30, 50, 80):
    r = NODES_S / npr
    print(f"  {npr} nodes/ray: {r/1e9:.2f} G rays/s unsorted; with D20 sorting {r*SORT[0]/1e9:.2f}-{r*SORT[1]/1e9:.2f} G rays/s")
print("\nPath tracing, 1080p output, XeSS Performance (960x540 render = 0.52 Mpx), 22 W")
PX = 960 * 540
XESS, DENOISE = 0.80, 1.5           # ms [C] round 5 XeSS cost; [A] ray reconstruction/denoise on XMX4E
for name, npr, rpp, share in (("optimistic", 30, 4, 0.50), ("middle", 50, 5, 0.35), ("pessimistic", 80, 6, 0.25)):
    rate = NODES_S / npr * SORT[0]
    trace = PX * rpp / rate * 1e3
    frame = trace / share + XESS + DENOISE
    print(f"  {name}: {npr} nodes/ray, {rpp} rays/px, traversal {int(share*100)}% of PT work -> trace {trace:.1f} ms, frame {frame:.1f} ms = {1000/frame:.0f} fps")
print("\nHybrid RT (V1 targets: AO, soft shadows, reflections), 1080p native, Cyberpunk Ultra base 108 fps at 22 W")
for rpp in (0.5, 1.0, 1.5):
    rate = NODES_S / 40 * SORT[0]
    t = 1920 * 1080 * rpp / rate * 1e3
    base = 1000 / 108.5
    print(f"  {rpp} rays/px: trace {t:.2f} ms (+shading x1.5 assumed) -> {1000/(base + t*1.5):.0f} fps")
print(f"\nRays per joule at V1's 10-15 W RT budget (50 nodes/ray, sorted x1.3): {NODES_S/50*1.3/12/1e6:.0f} M rays/J at 12 W")
