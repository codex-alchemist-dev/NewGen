# V1 stated and drawn tile areas vs real-silicon ranges (reference only)

This is overnight research, not V2. It joins [AREA-AUDIT](AREA-AUDIT.md), which covers V1's render boxes and stated areas, with [AREA-BENCHMARK](AREA-BENCHMARK.md), which scales real die-shot blocks with the decided NewGen node factors. Nothing here is a decision or a proposed size.

## Method
- Range = the real per-block area scaled to the tile's V1 node × the unit count V1 gives.
- SRAM is added with the decided SRAM factors: 04A 0.088 mm²/MB, 06E 0.117, 14A-E 0.245.
- Real tiles are rarely pure cores. Fabric, PHY, power gating and routing usually add about 1.5–2× to the core-plus-cache area. This is the usual die-shot pattern, not a measured figure. So a V1 box up to about 2× the range is **normal**.
- Where no public die-shot mm² exists, the fp.py anchor scaled to the V1 node is shown as the only available reference.

| Tile (V1 node) | V1 area | Real-silicon range at V1 node | Ratio V1 ÷ range | Reading |
|---|---|---|---|---|
| **E1080**, 220 Xe5 cores (04A) | 224.8 render | 108 (M4 core 0.49) – 198 (fp anchor 0.90) logic; B580 whole-die per Xe2 core (13.6 N5 → 1.36) × 220 = 299 incl. L2/media/IO | 0.75–2.1 | **In range** |
| **Compute Tile**, 86 cores (04A) | 73.9 render | 8 UHP × 0.46–0.63 + 6 DP × ~0.5 + 72 SPE × 0.10–0.15 ≈ 14–19 logic, + ~121 MB L2/L3 × 0.088 ≈ 10.6, so ≈ 25–30 | 2.5–3.0 | **Above**, but within ~1.5× once uncore is allowed for |
| **LP Island**, 32 cores (06E) | 69.8 render | 16 Lion-Cove-class × 0.74 + 16 Skymont-class × ~0.2 ≈ 15 logic (+ L2) | ~4.5 on logic | **Above.** Room for caches, gating and the TD link, but the largest relative headroom among the CPU tiles |
| **Druid D390**, 14 cores (06E) | 30.4 render | 14 × 0.69 (M4 core) – 1.28 (fp anchor) ≈ 10–18 | 1.7–3.1 | **Normal to above** |
| **BionzXR**, 8 cores (06E) | **42 stated** / 54 render | fp parts 106 N3B → 23 logic + 64 MB → 7.5 ≈ 30.5 (no public ISP die mm²) | 1.4 (stated) | **Consistent** |
| **HNPU** (04A) | 54.4 render | No public NPU mm². NPU4 is roughly a 4-Lion-Cove cluster (relative only). fp anchor 22 N3B + 32 MB → 3.4 + 2.8 ≈ 6.2 | ~9 vs fp anchor | **Far above the fp anchor.** V1's HNPU TOPS claim is far bigger than NPU4's, so a larger box is plausible. This is the fp anchor that looks low, not V1 too high |
| **Kache Kore** 4 GB (04A box) | 126.5 render | 4,096 MB × 0.088 = 360 (04A SRAM); 481 at 06E SRAM | **0.26–0.35** | **Far below** for planar SRAM (already flagged in AREA-AUDIT). V2's stacked SRAM + IGZO tiers address this |
| **IPU** 1.25 GB SRAM (14A-E box) | 43.1 render | 1,280 MB × 0.245 ≈ 314 for planar 14A-E SRAM | **0.14** | **Far below** (already flagged). Needs a stacked or dense-memory story |
| **2DKR** (14A-E) | **~4 stated** / 72.4 render | V1 parts → 9.6–10.8 (V2 floorplan) | 0.4 (stated) / 7 (render) | **Below if stated, far above if drawn** |
| **Klangkerne** (14A-E) | **18 stated** / 42.8 render | 2.1B transistors / 18 mm² = 117 MTr/mm². Real N3-class logic is ~2× that, so it's plausible for a mature node | — | **Consistent** (stated) |
| **MFX**, 6 cores (14A-E) | 50.8 render | No public media-engine mm² (B580's two engines aren't measured). fp anchor 20 N3B + 4 MB → ~19.6 | ~2.6 vs fp | **Above the fp anchor**, no real check |
| I/O, PSM, Killer S1, GNA, Display, TD | 22–47 render | No public die-shot mm². Only the PTL TB4 PHY + controller is known, at ~¼ of its I/O tile (relative only) | — | **No real anchor** |

## Findings (reference only)
1. **The E1080 box is the best-anchored tile, and V1 drew it inside the real range.** 224.8 mm² for 220 Xe5 cores matches a real GPU core's area scaled by 85×, once some L2 and media are allowed for.
2. **Only two boxes are far too small:** Kache (0.26–0.35× of planar SRAM need) and the IPU (0.14×). Both are memory-capacity problems, not logic ones. Both were already flagged, and Kache is already answered by V2's stacked tiers.
3. **The CPU-side boxes run 2.5–4.5× above pure core + cache.** That is normal to generous once uncore is allowed for. The LP Island has the most headroom.
4. **The HNPU gap points the other way:** the fp.py anchor (≈6 mm² on 04A) looks small next to both V1's box and V1's TOPS claim. This is worth a look when the floorplan next sizes the HNPU. It is not a decision.
5. Six tiles (I/O, PSM, Killer S1, GNA, Display, TD) have **no public die-shot anchor at all**. Their sizes can only come from parts lists, as fp.py already does.

Caveats: die-shot areas carry ±10–20% error. The 18A (12) and Intel 7 (5.5) factors are assumptions. Unit counts are taken from V1 pages and fp.py.
