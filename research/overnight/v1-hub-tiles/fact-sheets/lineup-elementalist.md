# Arc Elementalist (E-series): V1 lineup fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub GPU lineup cards, `Intel/Eventide/GPU/Elementalist/`, `skus.json` `gpu` field.

## Hub lineup cards (verbatim)

| Field | E1080 | E770 | E750 | E580 | E560 | E390 | E380 | E310 |
|---|---|---|---|---|---|---|---|---|
| Xe5-cores (per tile) | 220 · 112,640 shaders | — | — | — | — | — | — | — |
| XMX5 AI units (per tile) | 1,760 units · ~16,958 TOPS/tile | — | — | — | — | — | — | — |
| XMX5 combined (×4 tiles) | 7,040 units · ~67,830 TOPS | — | — | — | — | — | — | — |
| RTU5 (per tile) | 880 units | — | — | — | — | — | — | — |
| ROPs (per tile) | 320 | — | — | — | — | — | — | — |
| TMUs (per tile) | 880 · 4 per Xe5-core | — | — | — | — | — | — | — |
| Pixel fill rate | 800 GPix/s/tile · 3.2 TPix/s ×4 | — | — | — | — | — | — | — |
| Texture fill rate | 2,200 GT/s/tile · 8.8 TT/s ×4 | — | — | — | — | — | — | — |
| GPU boost clock | 2.5 GHz | — | — | — | — | — | — | — |
| Max tile config (X500) | ×4 · single render device | — | — | — | — | — | — | — |
| Memory | Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted) | — | — | — | — | — | — | — |
| VR support | VRV1 / VRV2 · stereo BVH caching | — | — | — | — | — | — | — |
| API | DirectX 13, Vulkan 1.4, OpenCL 3.1 | — | — | — | — | — | — | — |
| Xe5-cores | — | 48 | 22 | 18 | 12 | 10 | 8 | 6 |
| Shaders | — | 24,576 | 11,264 | 9,216 | 6,144 | 5,120 | 4,096 | 3,072 |
| XMX5 units | — | 384 · ~3,700 TOPS | 176 · ~1,696 TOPS | 144 · ~1,387 TOPS | 96 · ~925 TOPS | 80 · ~771 TOPS | 64 · ~617 TOPS | 48 · ~462 TOPS |
| RTU5 units | — | 192 | 88 | 72 | 48 | 40 | 32 | 24 |
| ROPs | — | 70 | 32 | 26 | 18 | 14 | 12 | 8 |
| TMUs | — | 192 | 88 | 72 | 48 | 40 | 32 | 24 |
| Pixel fill | — | 231 GPix/s | 102 GPix/s | 81 GPix/s | 54 GPix/s | 41 GPix/s | 34 GPix/s | 22 GPix/s |
| Texture fill | — | 634 GT/s | 282 GT/s | 223 GT/s | 144 GT/s | 116 GT/s | 90 GT/s | 65 GT/s |
| Boost clock | — | 3.3 GHz | 3.2 GHz | 3.1 GHz | 3.0 GHz | 2.9 GHz | 2.8 GHz | 2.7 GHz |
| Process | — | Intel 04A | Intel 04A | Intel 04A | Intel 04A | Intel 04A | Intel 04A | Intel 04A |

## Table on `GPU/Elementalist` (verbatim)

|  | Single tile | ×4 tiles · Photonic Ray Mesh |
|---|---|---|
| Raw hardware RTU5 silicon only · DXR 1.2 / Vulkan RT 1.4 | 4.2× | 16.8× |
| Effective + SBP / KPA / PHR eliminating build & refit overhead | 6.7× | ~27× |

## Table on `GPU/Elementalist` (verbatim)

| Metric | RTX 5090 | RX 9070 XT | Bolt Zeus | Adreno X2-90 |
|---|---|---|---|---|
| Raster · vs E1080 ×4 | baseline → 20× | ~44× derived | not a raster-first part | not comparable tier |
| RT / path tracing · vs RTX 5090 | 1× (RT baseline) | ~0.45× derived | ~10× PT offline · claim | not comparable tier |
| E1080 ×4 RT vs part | 16.8× raw / ~27× eff | ~37× raw / ~59× eff derived | different workload (offline PT) | not comparable tier |
| FP32 compute | ~105 TFLOPS | mid-range tier | rendering/HPC-class · native FP64 | LP tier |
| Process node | TSMC 4N-class | TSMC N4 | TSMC (announced) | TSMC 3nm |
| Memory | 32 GB GDDR7 · ~1.8 TB/s | 16 GB GDDR6 | up to 2.25 TB LPDDR5X claim · below the X9 platform's up-to-4 TB unified ZAM+DDR6 | 228 GB/s LPDDR5X (SoC-shared) |
| Category | Real-time gaming flagship | No flagship-tier part this gen, by choice | Offline rendering / simulation accelerator (vendor claims) | SoC iGPU — TOPS/efficiency cross-reference only |

## Model names in `skus.json` (SKUs carrying each)

| Model | SKUs | On hub lineup? |
|---|---|---|
| E1080 | 7 | yes |
| E980 | 1 | no |
| E770 | 1 | yes |
| E750 | 0 | yes |
| E580 | 1 | yes |
| E560 | 0 | yes |
| E390 | 0 | yes |
| E380 | 0 | yes |
| E310 | 0 | yes |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"E1080 XMX5"**.
- NUMBERS-TABLE row **"E1080 GPU L3"**.
- NUMBERS-TABLE row **"Max unified memory"**.
- DERIVED-NUMBERS (tables rebuild exactly from unit counts; XMX TOPS constant per unit); RESOLUTION-OPTIONS §5; sibling H1, GD-1, GD-2, GD-4
