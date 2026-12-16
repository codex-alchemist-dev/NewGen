# Round 40: Kache Kore when every residency ask lands at once (proposed, research only; not V2)

V1 read first: Kache Kore is "4 GB bLLC on Intel 04A" on X9, and SKU pages give 0.5 GB (C3-533U/534H/535V), 1 GB (C5-55x, I3-53x), 2, 3 or 4 GB elsewhere. V1 pins the BVH ("Persistent Hierarchy Residency") and the acoustic BLAS (14-60 MB) in Kache. Decided V2: SRAM hot tier + IGZO gain-cell tiers (~3-4x capacity). Not re-proposed.

## Result (C98, sims/round40_kache.*); BVH sizes are assumptions
| Case | Pinned | Share of V1 Kache | Share with V2 tiers (~3.5x) |
|---|---|---|---|
| X9 4 GB, docked game + stream + 16K scan-out | 2.21 GB | 55% | 16% |
| X9 4 GB, laptop game + stream (8K panel) | 1.32 GB | 33% | 9% |
| C5/I3 1 GB, laptop game + stream 4K | 0.46 GB | 46% | 13% |
| C3 0.5 GB, 1440p office + call | 0.04 GB | 8% | 2% |
| C3 0.5 GB, 1440p light game | 0.25 GB | 51% | 14% |
- **Bandwidth is not the limit:** all residency traffic at the docked peak is ~552 GB/s, ~5.5% of the ~10 TB/s Kache figure in the floorplan model.
- **Capacity is the limit on V1-sized Kaches:** gaming pins ~33-55% on X9 and ~46-51% on 0.5-1 GB SKUs, which squeezes the cache's main job (hiding ZAM/DDR latency for CPU/GPU working sets). With the decided V2 tiers every case drops under ~16%.

## Item (proposed; what must come true)
**R40-1 · Residency governor with partial BVH pinning.** The HWTD holds a per-SKU cap on pinned Kache (e.g. ~25-30%) and fills it by priority: display scan-out > acoustic BLAS > XeSS overflow > 2D layers > encoder references > BVH. On small Kaches only the BVH's upper levels are pinned (they take most traversal visits); lower levels stream in with RTU5's kept treelet prefetching. Must come true: residency requests carry a priority class the HWTD sees; the upper BVH levels hold most hits for real scenes (true for typical wide-BVH traversal, size it per title). No new hardware.

## Question for Francis (added as INDEX Q10)
Do the decided Kache SRAM + IGZO tiers apply to every SKU's Kache (0.5-4 GB V1 sizes), or to X9 only? On a 0.5-1 GB SKU, the tiers are what keep a game's pinned set under ~15%.
