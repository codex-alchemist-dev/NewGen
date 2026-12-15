# Arc Druid LP iGPU (Xe4E): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/GPU/Druid/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `druid`. Dossier: [18-Hub-Remaining-Sections](../dossiers/18-Hub-Remaining-Sections.md).

## Specs on `GPU/Druid` (verbatim)

**Eyebrow / headline** (GPU/Druid): "Druid D390 · Efficiency-Tier Cross-Reference" — "Perf-Per-Watt Curve"

| Field | V1 value (verbatim) |
|---|---|
| vs B390 (Panther Lake) | +58% PPW |
| sustained active floor | 3W |
| power gating | per-shader |
| Base architecture | Xe4 (desktop variant) |
| Process | Intel 06E |
| Power gating | Per-shader EU (not per-core) |
| Clock stepping | 32-step adaptive ladder |
| Min active | 3W (single EU) |
| Max active | 22W (D390, full load) |
| GPU-switch | Safe (instant on/off) |
| ISA compat | Xe4 full backward compat |
| at D390 (INT4) | ~553 TOPS |
| burst AI | GPU-coupled |
| during inference | 3-5W |
| INT4 | Native (primary inference format) |
| INT8 | Native (quantized models) |
| FP8 | E4M3 / E5M2 |
| BF16 | Native (fine-tuning support) |
| Peak throughput | ~553 TOPS (D390, INT4) |
| Sustained power | 3-5W during inference |
| Activation | On-demand (with LP GPU tile) |
| Workload split | Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs) |
| Framework | DirectML / oneAPI / ONNX RT |
| traversal (dedicated silicon) | HW BVH |
| units (D390) | 56 RTU4 |
| native sampling | Area-light |
| BVH structure | BVH2 (binary traversal) |
| Fixed-function | Full HW BVH traversal |
| Target effects | AO, soft shadows, reflections |
| Light sampling | Area-light importance (hardware) |

*17 more label/value rows on the page; see the dossier.*

| Metric | D390 (Druid) | Snapdragon X2 Elite Extreme | Strix Point/Halo-class |
|---|---|---|---|
| AI compute | ~553 TOPS XMX4E, GPU-coupled | 80 TOPS Hexagon NPU die | ~50 TOPS XDNA2 NPU, approx. |
| Hardware RT | RTU4 · dedicated HW BVH + area-light sampling | none at this tier | none at this tier |
| Raster target | RTX 5060M-class | Integrated — not a discrete-GPU-class target | RDNA 3.5 iGPU · up to ~40 CUs (top config) |
| Efficiency claim basis | +58% PPW vs prior-gen B390 within-family Intel's own generational claim: D390 delivers +58% performance-per-watt over the Panther Lake Arc B390 . A within-family figure — not a cross-vendor PPW measurement. | 2.3× PPW vs prior-gen X1 Elite Adreno within-family Qualcomm's own generational claim: 2.3× the perf-per-watt of the X1 Elite Adreno. Also within-family — not comparable head-to-head with Intel's +58%. | Vendor-specific · not directly comparable |
| Process | Intel 06E | TSMC 3nm | TSMC N4 |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Druid | Shader generation | Xe4E · per-shader power gating · 3W floor |
| Druid | AI compute | XMX4E · GPU-coupled · ~553 TOPS (D390) |
| Druid | Ray tracing | RTU4 · hardware BVH · area-light sampling |
| Druid | Process | Intel 06E · −35% power/transistor vs 04A |
| Druid | Featured GPU | Arc D390 · see GPU Lineup section ↓ |
| D390 | Xe4E-cores | 14 · 3,584 shaders |
| D390 | XMX4E AI units | 112 units · ~553 TOPS |
| D390 | RTU4 ray trace units | 56 units |
| D390 | GPU boost clock | 2.4 GHz |
| D390 | TDP range | 3W – 22W (adaptive) |
| D390 | Target performance | RTX 5060M equivalent |
| D390 | PPW vs B390 | +58% performance-per-watt |
| D390 | Power states | Standby · low-activity · full (no shutdown) |
| D390 | API | DirectX 13, Vulkan 1.4, OpenCL 3.1 |
| D380 | Xe4E-cores | 10 |
| D380 | Shaders | 2,560 |
| D380 | XMX4E units | 80 · ~395 TOPS |
| D380 | RTU4 units | 40 |
| D380 | TDP | 2W – 15W |
| D380 | Process | Intel 06E |
| D310 | Xe4E-cores | 6 |
| D310 | Shaders | 1,536 |
| D310 | XMX4E units | 48 · ~237 TOPS |
| D310 | RTU4 units | 24 |
| D310 | TDP | 1W – 8W |

## Catalog entry `druid` (verbatim)

- **Name:** Arc Druid · **Codename:** LP iGPU · Xe4E · **Category:** GPU · Efficiency
- **Node:** Intel 06E (0.6nm-class FinFlex GAA)
- **Tagline:** "Always-on. Never asked to spin up anything else."
- **Short:** "The always-on low-power iGPU — a dedicated Xe4E tile capable of driving the full desktop and light 3D without ever waking a Compute Tile or Elementalist GPU tile."
- "Arc® Druid is a physically separate tile from LP Island, fabricated alongside it on Intel 06E, in the same low-power cluster."
- "Runs the entire desktop compositing and light-3D workload set at idle-adjacent power, so heavier GPU tiles (Elementalist) can stay fully power-gated."
- "Scales in Xe4E-core count and boost clock by SKU tier, always present regardless of whether an Elementalist GPU tile is also on package."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Druid XMX4E"**.
- NUMBERS-TABLE row **"Druid floor"**.
- NUMBERS-TABLE row **"Druid PPW vs B390"**.
- FAMILY-MATRIX (D330/D360 data-only, D380 lineup-only)
