# Real-silicon area benchmark for V1 Eventide tiles (reference only)

Research, not V2, not a page. Requested by the coordinator (22:21Z). It gives the X9 floorplan work real anchors. **Nothing here is a decision.** The numbers in it are not proposals for tile sizes.

## Method
- Real block mm² on its own node × (source-node logic factor ÷ V1-node logic factor). The decided factors come from v2-docs `tiles_x9.json` (read-only): N4P/N5 8.5, N3B/N3E 13, 14A-E 14, 06E 60, 04A 85.
- Two factors are **my assumptions** and are flagged: 18A = 12 (also the coordinator's earlier assumption) and Intel 7 = 5.5.
- SRAM uses the SRAM factors: 22 nm 1.08 mm²/MB, N3B 4.6, 06E 9.2, 04A 12.3.
- Mixed logic+SRAM blocks are scaled as all-logic. That overstates the shrink, so those rows are a **lower bound** on area.
- V1 node per tile follows the current fp.py node column.

## 1. CPU and GPU blocks scaled to 04A

| V1 block | V1 node | Real block | mm² on own node | Scale | mm² at V1 node | Source | Solidity |
|---|---|---|---|---|---|---|---|
| Solar Eclipse UHP core (compute) | 04A | Lion Cove P-core, logic only (Lunar/Arrow Lake) | 3.4 N3B | ×13/85 | **0.52** | fp.py anchor; Tom's HW: 4 Skymont ≈ slightly > 1 Lion Cove | medium (anchor, not a measured public mm²) |
| Solar Eclipse UHP core (compute) | 04A | Cougar Cove P-core (Panther Lake) | 4.49 18A | ×12/85 | **0.63** | Wccftech PTL compute-tile die shot | medium (die-shot estimate; 18A factor assumed 12) |
| Solar Eclipse UHP core (compute) | 04A | Apple M4 P-core | 3 N3E | ×13/85 | **0.46** | Wccftech X Elite vs M4 die shot | medium (per-core vs group unclear) |
| Solar Eclipse UHP core (compute) | 04A | Qualcomm Oryon core | 2.55 N4P | ×8.5/85 | **0.25** | Tom's HW X Elite die shot | good |
| Golden-class reference | 04A | Golden Cove P-core excl. L2 (Alder Lake) | 5.37 Intel 7 | ×5.5/85 | **0.35** | forum-cited die measurement | low (Intel 7 factor 5.5 is my assumption) |
| SPE / E-core class | 04A | Darkmont E-core (Panther Lake) | 1.09 18A | ×12/85 | **0.15** | Wccftech PTL (page also prints 0.95; conflict) | low-medium |
| SPE / E-core class | 04A | Gracemont E-core excl. L2 | 1.59 Intel 7 | ×5.5/85 | **0.10** | forum-cited die measurement | low |
| CPU cluster | 04A | Snapdragon X Elite 12-core CPU domain incl. ~15 mm² cache | 48.2 N4P | ×8.5/85 | **4.82** | Tom's HW | good (mixed logic+SRAM, scaled as logic = lower bound on scaled area) |
| E1080 GPU core | 04A | Apple M4 GPU, per core (≈32 mm² / 10) | 3.2 N3E | ×13/85 | **0.49** | implied from Wccftech M4 shot | low-medium |
| E1080 GPU (whole) | 04A | Adreno X1 GPU | 24.3 N4P | ×8.5/85 | **2.43** | Tom's HW | good |
| E1080 GPU (whole) | 04A | Arc B580 BMG-G21 whole die (20 Xe2 cores, 2 media, display, PCIe, 18 MB L2) | 272 N5 | ×8.5/85 | **27.20** | Guru3D | good (die total; scaled as all-logic = lower bound on scaled area) |
| E1080 GPU core | 04A | fp.py E1080 core anchor | 9 N4P | ×8.5/85 | **0.90** | fp.py (Round 4) | model value |

**Reading.**
- One modern big core (Oryon, M4, Lion Cove, Cougar Cove) lands at **0.25–0.63 mm² on 04A** once the 85× factor is applied. fp.py's UHP anchor (1.3× Lion Cove, about 4.4 mm² N3B) gives about 0.67 mm² per core. That puts it at the top of the real-world spread, which fits a wider core.
- E-class cores land at **0.10–0.15 mm²**.
- The fp.py E1080 core anchor (9 mm² N4P, so 0.90 mm² on 04A) is **about 1.8× an M4 GPU core** at the same node. That is consistent with Round 4's widened Xe5 core.
- The whole B580 die would be about 27 mm² on 04A even scaled as all-logic. E1080 is 309 mm² per GPU on two tiers. So V1's GPU is more than 10× a B580's silicon at equal node, which is consistent with its far larger claimed throughput.

## 2. Caches and SRAM scaled to V1 nodes

| V1 block | Capacity | Real reference | mm²/MB | Scaled area |
|---|---|---|---|---|
| Kache Kore 4 GB on 06E SRAM tiers | 4,096 MB | decided 06E SRAM factor 9.2 | 0.117 | **≈481 mm² total** (≈240 per tier on two tiers) as pure SRAM. The IGZO gain-cell tiers Francis picked (3–4× SRAM density, S) would cut this. |
| Same capacity if it were 04A SRAM | 4,096 MB | 12.3 | 0.088 | ≈360 mm² |
| L3 24 MB on 04A | 24 MB | 12.3 | 0.088 | ≈2.1 mm² |
| Real N3B SRAM for comparison | — | 4.6 (22 nm 1.08 ÷ 4.6) | 0.235 | matches the range of published N3 macro density (no single public macro number fetched tonight) |

## 3. Blocks with no usable public mm²

- **NPU.** Lunar Lake NPU4 is roughly the size of the 4-Lion-Cove cluster (Tom's Hardware, relative only). Panther Lake NPU5 is 36.9% smaller than NPU4 (Notebookcheck). There is no absolute mm². fp.py HNPU anchor is 22 mm² N3B + 32 MB.
- **Media / MFX.** B580 has 2 media engines, but they aren't measured in any source I found.
- **I/O / Thunderbolt.** On Panther Lake, the TB4 PHY + controller take about ¼ of the I/O tile (HotHardware). The tile's own mm² is not public.
- **Display, PSM, GNA, IPU, Killer S1, memory PHY.** No public die-shot mm² was found. These stay on fp.py's hand-set N3B anchors.
- **Apple M5 and M4 ANE.** TechInsights has no public mm².
- **Lunar Lake tile sizes.** The high-resolution die-shot article gives no absolute areas.

## 4. Caveats
- Die-shot areas are annotation estimates. They often differ by ±10–20% between analysts. The Wccftech PTL page even conflicts with itself (Darkmont 1.09 vs 0.95).
- The 04A 85× and 06E 60× factors are decided NewGen node factors (04A/06E V2, approved). Every scaled number inherits them.
- Scaling a whole core as logic ignores pads, fill and analog that don't shrink. Real shrinks of a core across a node are usually below the logic-density ratio.

## Sources
- [Tom's Hardware — Snapdragon X die shot](https://www.tomshardware.com/pc-components/cpus/qualcomm-snapdragon-x-die-shot-reveals-massive-cpu-cores-with-huge-caches)
- [Wccftech — X Elite vs M4 die shot](https://wccftech.com/snapdragon-x-elite-die-shot-compared-with-apple-m4)
- [Wccftech — Panther Lake compute tile die shot](https://wccftech.com/intel-panther-lake-compute-tile-die-shot-18a-next-gen-cougar-cove-p-darkmont-e-cores/)
- [Guru3D — B580 BMG-G21](https://www.guru3d.com/review/intel-announcement-preview-intel-arc-b570-b580-bmgg21-soc/)
- [Tom's Hardware — Lunar Lake annotation](https://www.tomshardware.com/pc-components/cpus/intel-lunar-lake-cpu-gets-die-annotation-four-skymont-e-cores-slightly-bigger-than-one-lion-cove-p-core)
- [Tom's Hardware — Lunar Lake high-res die shots](https://www.tomshardware.com/pc-components/cpus/intels-lunar-lake-intricacies-revealed-in-new-high-resolution-die-shots)
- [Notebookcheck — Panther Lake teardown](https://www.notebookcheck.net/Panther-Lake-teardown-reveals-Intel-18A-in-detail-TSMC-still-leads-in-density.1410032.0.html)
- [HotHardware — PTL-H die shots](https://hothardware.com/news/intel-ptl-h-die-shots)
