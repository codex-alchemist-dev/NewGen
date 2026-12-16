# Arc E- die and harvest plan (PROPOSAL, Dec 16; nothing here is decided)

Francis (Dec 16): "What are the smaller GPUs using, even? What DIE? ... consider manufacturing. Most of NVIDIA's dies are cut down versions of their bigger dies for a reason. ... do something similar. Analyze our whole SKU lineup."
Goal: each physical die covers its top SKU, and its harvested (fused-down) versions cover the SKUs below it, NVIDIA-style (e.g. AD102: RTX 4090 = 128 of 144 SMs, 89%; GA102: RTX 3080 = 68 of 84, 81%). Estimates are mine and unchecked. fp.py not run (floorplan on hold).

## 1. Every Arc E GPU in V1
| GPU | Xe5 cores | Source | V2 clocks: docked base / max turbo / TVB / V8 (GHz) | CPU SKUs using it (V1) |
|---|---|---|---|---|
| E1080 | 220 per tile | overview + SKU pages | 2.5 / 4.0 / 4.2 / 6.2 | U9-595HX (x1), X7-577HX (x2), X7-578HK (x1), X7-579HKX (x2), X9-597HX (x4), X9-598HK (x2), X9-599HKX (x4) |
| 200-core cut ("E980") | 200 (generator error) | SKU pages only | dropped by Francis (Dec 16); U7 now takes E1070 | — |
| E1070, 176-core cut (name set by Francis, Dec 17) | 176 | V2 (replaces E980) | 2.7 / 3.8 / 4.0 / 5.8 (coordinator ruling) | U7-575HX |
| E1060, 150-core cut (name set by Francis, Dec 17) | 150 | V2 | 2.8 / 3.7 / 3.9 / 5.6 (coordinator ruling) | none yet |
| E770 | 48 | overview + U5 SKU page | 3.3 / 3.8 / 4.0 / 6.0 | U5-555HX |
| E750 | 22 | overview | 3.2 / 3.8 / 4.0 / 6.0 | none |
| E580 | 18 | overview + U3 SKU page | 3.1 / 3.8 / 4.0 / 6.0 | U3-535HX |
| E560 | 12 | overview | 3.0 / 3.75 / 3.95 / 6.0 | none |
| E390 | 10 | overview | 2.9 / 3.6 / 3.8 / 5.8 | none |
| E380 | 8 | overview | 2.8 / 3.5 / 3.7 / 5.6 | none |
| E310 | 6 | overview | 2.7 / 3.4 / 3.6 / 5.4 | none |
| GPU_CLASS leftovers (E310 64, E390 88 and 96, E560 128) | — | scripts/eventide-sku-model.js, exported but never used (INCONSISTENCIES DK-4) | — | none |

Laptop and battery reference envelopes: clocks.md.
**Correction (coordinator, Dec 17):** the V1 SKU pages' GPU names are right; their 150/176/200 core counts were generator errors. E580 ships in U3-535HX and E770 in U5-555HX. Later the same day every Core Ultra part got an Elementalist (§4).

## 2. Proposed physical dies
Per-core area basis (est.): E1080 net 04A logic ~375-383 mm² (with 16 XMX5/core) over 220 cores, less ~41 mm² of fixed blocks, gives **~1.52 mm² per Xe5 core**. Small dies have one 04A logic tier on a same-footprint 06E SRAM base with a scaled L3 (Francis card, Dec 16). The big die keeps the two-tier E1080 stack.

| Die | Cores (full) | Stack | 04A logic footprint (est.) | L3 (proposal) | SKUs from it | Enabled share |
|---|---|---|---|---|---|---|
| **GX1 (E1080 die)** | 220 | 2x 04A tiers + 06E base + 06E L3 die | ~188-192 mm² per tier | 512 MB | E1080 (220) · E1070 (176) · E1060 (150) | 100% · 80% · 68% |
| **GX2** | 48 | 1x 04A + 06E base + L3 | ~93 mm² (73 cores + ~20 fixed) | 128 MB | E770 (48) | 100% (a ~40-core harvest bin is available if wanted) |
| **GX3** | 24 | 1x 04A + 06E base + L3 | ~52 mm² | 64 MB | E750 (22) · E580 (18) | 92% · 75% |
| **GX4** | 12 | 1x 04A + 06E base + L3 | ~30 mm² | 32 MB | E560 (12) · E390 (10) | 100% · 83% |
| **GX5** | 8 | 1x 04A + 06E base + L3 | ~22 mm² | 24 MB (V1 L3) | E380 (8) · E310 (6) | 100% · 75% |

Why not the coordinator's starting point (~48 for E770/E750, ~18 for E580/E560, ~10 for E390/E380/E310):
- E750 on a 48-core die is 46% enabled, E560 on 18 is 67%, and E310 on 10 is 60%. Each of those throws away a third to a half of good silicon.
- A 24/12/8 split keeps every cut at 75-100%.
- The one exception is the 150-core part at 68% of GX1, discussed below.

## 3. Why harvest the big die (yield, est.)
- Poisson yield is e^(-D0·A).
- On a ~1.9 cm² tier at an early-node D0 of 0.2-0.3 /cm², one tier is 57-68% defect-free. **Two bonded tiers are ~32-47% fully good.**
- So about half to two-thirds of GX1 stacks have a defect somewhere. Fusing out the cores that contain it yields the 176- and 150-core SKUs.
- That is exactly NVIDIA's reason, and the two-tier stack makes it stronger.
- Small single-tier dies (0.2-0.9 cm²) yield 76-96%. They need harvest bins mostly for binning on clocks and leakage, not for salvage.
- Harvest granularity: cores are fused per 16-core cluster on GX1 (V1: L0i per 16-core cluster).
  - 176 = 11 of 14 clusters (13.75 at full). 150 is not a multiple of 16, so it needs per-core fusing (fine, as NVIDIA fuses per SM) or a 144/160 count. 220 is not a multiple of 16 either.
  - Small dies fuse per core.
  - The flag below covers this.

## 4. SKU hosts (Dec 17: Francis's direction "Elementalist, no Druid, on Core Ultra"; mapping = coordinator ruling under his delegation)
Suffix order V / U / H / HK / HX. U9 row amended by Francis (E580 is U9's lowest GPU). HK and HX keep V1's Druid as well; U, H and V carry the Elementalist only. Power and clock fit: sku-pass.md §6.
| Tier | V | U | H | HK | HX |
|---|---|---|---|---|---|
| U3 | E310 (537V) | E310 (533U) | E380 (534H) | E390 + D310 (536HK) | E580 + D310 (535HX) |
| U5 | E380 (557V) | E390 (553U) | E560 (554H) | E580 + D330 (556HK) | E770 + D330 (555HX) |
| U7 | E390 (577V) | E560 (573U) | E750 (574H) | E770 + D360 (576HK) | E1070 + D360 (575HX) |
| U9 | E580 (597V) | E750 (593U) | E770 (594H) | E1060 + D390 (596HK) | E1080 + D390 (595HX) |

X7/X9 unchanged (E1080 x1/x2/x4). Every GPU now has a host. Per die:
- GX1: E1080 (U9-595HX, X7, X9), E1070 (U7-575HX), E1060 (U9-596HK).
- GX2: E770 (U5-555HX, U7-576HK, U9-594H).
- GX3: E750 (U7-574H, U9-593U) and E580 (U3-535HX, U5-556HK, U9-597V).
- GX4: E560 (U5-554H, U7-573U) and E390 (U3-536HK, U5-553U, U7-577V).
- GX5: E380 (U3-534H, U5-557V) and E310 (U3-537V, U3-533U).

## 5. Flags
1. **150 of 220 = 68%**, just under the 70-90% band (NVIDIA has gone this deep, e.g. GA102 in the RTX 3070 Ti-class laptop parts). E1060 now ships in U9-596HK (§4), so the 68% cut is a real product. Options: keep it, or raise it to ~160 cores (73%).
2. **Cluster counts.** 220, 150 and 176 are not all multiples of 16. Either GX1 fuses per core, or the core counts move to cluster multiples (e.g. 224 / 176 / 144). That would change V1 numbers, so it is Francis's call.
3. **Five dies is a lot of masks on 04A plus 06E bases.** One alternative merges GX4 and GX5 into a single 12-core die (E310 at 6 of 12 = 50%). That is cheaper on masks but wastes half the die.
4. ~~Six GPUs have no host~~ Settled Dec 17 (§4): every die has hosts across the Core Ultra lineup.
