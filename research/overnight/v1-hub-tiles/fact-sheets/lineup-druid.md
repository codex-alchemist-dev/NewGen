# Arc Druid (D-series): V1 lineup fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub GPU lineup cards, `Intel/Eventide/GPU/Druid/`, `skus.json` `gpu` field.

## Hub lineup cards (verbatim)

| Field | D390 | D380 | D310 |
|---|---|---|---|
| Xe4E-cores | 14 · 3,584 shaders | 10 | 6 |
| XMX4E AI units | 112 units · ~553 TOPS | — | — |
| RTU4 ray trace units | 56 units | — | — |
| GPU boost clock | 2.4 GHz | — | — |
| TDP range | 3W – 22W (adaptive) | — | — |
| Target performance | RTX 5060M equivalent | — | — |
| PPW vs B390 | +58% performance-per-watt | — | — |
| Power states | Standby · low-activity · full (no shutdown) | — | — |
| API | DirectX 13, Vulkan 1.4, OpenCL 3.1 | — | — |
| Shaders | — | 2,560 | 1,536 |
| XMX4E units | — | 80 · ~395 TOPS | 48 · ~237 TOPS |
| RTU4 units | — | 40 | 24 |
| TDP | — | 2W – 15W | 1W – 8W |
| Process | — | Intel 06E | Intel 06E |

## Table on `GPU/Druid` (verbatim)

| Metric | D390 (Druid) | Snapdragon X2 Elite Extreme | Strix Point/Halo-class |
|---|---|---|---|
| AI compute | ~553 TOPS XMX4E, GPU-coupled | 80 TOPS Hexagon NPU die | ~50 TOPS XDNA2 NPU, approx. |
| Hardware RT | RTU4 · dedicated HW BVH + area-light sampling | none at this tier | none at this tier |
| Raster target | RTX 5060M-class | Integrated — not a discrete-GPU-class target | RDNA 3.5 iGPU · up to ~40 CUs (top config) |
| Efficiency claim basis | +58% PPW vs prior-gen B390 within-family Intel's own generational claim: D390 delivers +58% performance-per-watt over the Panther Lake Arc B390 . A within-family figure — not a cross-vendor PPW measurement. | 2.3× PPW vs prior-gen X1 Elite Adreno within-family Qualcomm's own generational claim: 2.3× the perf-per-watt of the X1 Elite Adreno. Also within-family — not comparable head-to-head with Intel's +58%. | Vendor-specific · not directly comparable |
| Process | Intel 06E | TSMC 3nm | TSMC N4 |

## Model names in `skus.json` (SKUs carrying each)

| Model | SKUs | On hub lineup? |
|---|---|---|
| D390 | 37 | yes |
| D380 | 0 | yes |
| D360 | 24 | no |
| D330 | 24 | no |
| D310 | 18 | yes |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Druid XMX4E"**.
- NUMBERS-TABLE row **"Druid floor"**.
- NUMBERS-TABLE row **"Druid PPW vs B390"**.
- FAMILY-MATRIX; COMPETITOR-CLAIMS (D390 "+280% AI TOPS vs B390"); RESOLUTION-OPTIONS §5; sibling GD-6, GD-7, M8, M9, M23
