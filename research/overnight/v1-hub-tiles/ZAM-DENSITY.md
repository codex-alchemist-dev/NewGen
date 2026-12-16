# ZAM density vs real stacked memory (Round 48, reference only)

Research only, not V2. Compares V1 ZAM (and the V2 floorplan ZAM die) with real HBM, LPDDR5X and the real Intel + SAIMEMORY ZAM program. No rulings; Francis decides.

## Inputs

| Item | Capacity | Footprint | Bandwidth | Source |
|---|---|---|---|---|
| V1 ZAM module | 256 GB | 9.21 × 6.5 = 59.9 mm² | V1 "5–6 TB/s" total; X9 = 8 modules (skus.json 2,048 GB) → 0.63–0.75 TB/s per module | V1 render box (AREA-AUDIT), V1 hub |
| V2 ZAM die (floorplan) | 256 GB per stack | 13.84 × 12.0 = 166.1 mm² | ~42 TB/s peak / 8 stacks = 5.25 TB/s per stack | v2-docs floorplan notes (read only) |
| Real ZAM demo stack (Intel + SAIMEMORY) | 8 DRAM layers × 1.125 GB ≈ 9 GB (+1 control layer) | not published; implied ≈ 170 mm² (see below) | "0.25 Tb/s per mm²", ~5.3 TB/s per stack (claimed ~2× HBM4) | TechRadar (May 2026), Wccftech; SPECULATION-LOOP-2 #24 |
| HBM3E 12-Hi | 36 GB | ~10.5 × 12.0 = 126 mm² | ~1.2 TB/s (1,024-bit) | Tom's Hardware (footprint) |
| HBM4 12-Hi / 16-Hi | 36 / 48 GB | same ~10.5 × 12.0 = 126 mm² | 2.0 TB/s JEDEC (2,048-bit × 8 GT/s); SK hynix 10 GT/s → 2.56 TB/s | Tom's Hardware (CES 2026, SK hynix 16-Hi) |
| LPDDR5X package (Micron 48 Gb, 315-ball) | 6 GB | 12.4 × 15 = 186 mm² | x32 × 6,400 MT/s = 25.6 GB/s | DigiKey listing MT62F1536M32D4DS |

Implied real ZAM area: 5.3 TB/s = 42.4 Tb/s ÷ 0.25 Tb/s/mm² ≈ **170 mm²**. That is within 2% of the V2 ZAM die (166.1 mm²). The V2 die size and the real ZAM demo line up almost exactly.

## Density ratios

| Item | GB per mm² | GB/s per mm² | GB per stack |
|---|---|---|---|
| V1 ZAM module | **4.27** | 10.4–12.5 | 256 |
| V2 ZAM die | **1.54** | **31.6** | 256 |
| Real ZAM demo | 0.053 | 31.3 | ~9 |
| HBM4 16-Hi | 0.381 | 15.9–20.3 | 48 |
| HBM4 12-Hi | 0.286 | 15.9–20.3 | 36 |
| HBM3E 12-Hi | 0.286 | ~9.5 | 36 |
| LPDDR5X 48 Gb package | 0.032 | 0.14 | 6 |

## What it shows

1. **Bandwidth: V2 sits exactly on the real ZAM figure.** 5.25 TB/s per 166 mm² stack = 31.6 GB/s per mm², the same as the published 0.25 Tb/s per mm². V2's ~42 TB/s across 8 stacks is the real ZAM demo rate per stack, times 8.
2. **Bandwidth: V1 is conservative.** V1's 5–6 TB/s for the whole X9 is 10–12.5 GB/s per mm² of module, HBM3E-to-HBM4 class and about a third of the real ZAM rate. One real ZAM stack already moves ~5.3 TB/s (also noted in SPECULATION-LOOP-2 #24).
3. **Capacity: V1 is the aggressive one.** 4.27 GB/mm² is 11× HBM4 16-Hi and ~80× the real ZAM demo. V2's larger die brings that to 1.54 GB/mm², 4× HBM4 16-Hi and ~29× the demo.
4. **Per-stack capacity.** 256 GB per stack is 5.3× HBM4 16-Hi (48 GB) and ~28× the 9 GB demo. A 512 GB per stack target has been reported for the program (secondary, SPECULATION-LOOP-2 #24), so 256 GB sits at half of it.
5. **Layer count implied.** At the demo's 1.125 GB per layer, 256 GB would need ~228 DRAM layers. At the demo's 3 µm inter-layer substrate that alone is ~0.7 mm of thinned silicon before bonding layers. So 256 GB per stack mostly needs denser layers (more GB per layer), not only more layers. That route is open; no figure is set yet.
6. **V1 module vs V2 die.** V1 renders ZAM at 59.9 mm² per 256 GB; V2 uses 166.1 mm² per 256 GB (2.8× the area). V2's larger die is what lets the bandwidth match the real ZAM rate per mm².

## Open (not ruled)
- Per-layer capacity needed for 256 GB per stack at the V2 die size (links to OPEN-QUESTIONS on ZAM).
- Whether the V1 module box (59.9 mm²) should be read as V1 canon area or as a render placeholder; V2 already uses 166.1 mm².

## Sources
- [Tom's Hardware: SK hynix 16-Hi HBM4, 48 GB, 10 GT/s; HBM3E/HBM4 ~10.5 × 12.0 mm footprint](https://www.tomshardware.com/tech-industry/sk-hynix-shows-16-hi-hbm4-memory-for-ai-accelerators-48-gb-at-10-gt-s-over-a-2-048-interface)
- [TechRadar: ZAM nine layers, 1.125 GB per DRAM layer, ~9 GB per module, 3 µm substrate](https://www.techradar.com/pro/details-of-intels-hbm-killer-memory-tech-emerge-revealing-nine-layers-up-to-9gb-of-dram-capacity-and-almost-as-much-bandwidth-as-hbm4-that-powers-nvidias-vera-rubin-ai-platform)
- [Wccftech: ZAM 0.25 Tb/s per mm², ~5.3 TB/s per stack](https://wccftech.com/intel-zam-memory-threatens-hbms-ai-throne-with-2x-the-bandwidth-of-hbm4/)
- [Tom's Hardware: ZAM 2–3× HBM capacity, ~half the power (Nikkei)](https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-is-co-developing-new-z-angle-memory-to-compete-with-hbm-used-in-ai-data-centers-vertically-stacked-memory-touts-2-to-3x-more-capacity-greater-bandwidth-and-half-the-power-consumption)
- [DigiKey: Micron LPDDR5X 48 Gbit, 315-TFBGA 12.4 × 15](https://www.digikey.co.uk/en/products/detail/micron-technology-inc/MT62F1536M32D4DS-031-RS-WT-B/22041210)

## Addendum: what per-layer density fits 256 GB in a realistic layer count

Coordinator ask (Round 49): which density per DRAM layer would let 256 GB fit in 32–64 layers on the V2 die (166.1 mm²)?

| Layers | GB per layer | Gb per mm² per layer | vs ZAM demo layer (1.125 GB, ~0.053 Gb/mm²) | vs Micron 1α DDR4 die (0.315 Gb/mm²) |
|---|---|---|---|---|
| 32 | 8.0 | 0.385 | 7.1× | 1.22× |
| 48 | 5.33 | 0.257 | 4.7× | 0.82× |
| 64 | 4.0 | 0.193 | 3.6× | 0.61× |

- Reference: Micron's D1α (1-alpha) DRAM die reaches **0.315 Gb/mm²**, the highest density TechInsights had measured at the time. Earlier D1z dies ranged 0.247–0.299 Gb/mm² ([TechInsights](https://www.techinsights.com/blog/memory/micron-1a-dram-technology)). Newer 1b/1c nodes are denser still. The exact numbers were not captured here, so they are not quoted.
- **64 layers** needs about 0.19 Gb/mm² per layer. That is ~60% of a 2021-era planar DRAM die, which leaves ~40% of each layer for ZAM's vertical interconnect and repair. This is the comfortable route.
- **32 layers** needs about 0.39 Gb/mm². That is above the 1α die before any stacking overhead, so it needs 1c-class or later cells plus very little interconnect overhead. This is the aggressive route.
- **48 layers** sits between the two at ~0.26 Gb/mm², about D1z-die density.
- The real ZAM demo layer reaches only ~0.053 Gb/mm². That figure is 9 Gb over the ~170 mm² implied by 0.25 Tb/s per mm², so it is an estimate. The demo layer is therefore ~6× below planar DRAM. Either the demo uses small test arrays, or ZAM's Z-angle interconnect costs a lot of area. Public sources don't say which.
- Height: at the demo's 3 µm inter-layer silicon, 64 layers is ~0.19 mm of substrate before the DRAM layers' own thickness and bonds. That compares with ~0.95 mm for a whole HBM4 16-Hi stack.
- Not ruled. The layer count is Francis's call. This table only shows the density each choice implies.
