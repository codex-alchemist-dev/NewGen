# Arc Elementalist GPU tile (E1080, Xe5): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/GPU/Elementalist/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `gpu`. Dossier: [18-Hub-Remaining-Sections](../dossiers/18-Hub-Remaining-Sections.md).

## Specs on `GPU/Elementalist` (verbatim)

**Eyebrow / headline** (GPU/Elementalist): "Xe5 Raster · The Architecture Behind The Number" — "Tile-Based Binning Rasterizer"

| Field | V1 value (verbatim) |
|---|---|
| vs Xe2 generation | 2.2× IPC |
| vs 256 in Xe2/Xe4E | 512 shaders/core |
| 2048-bit vector ISA · FP8→FP64 | XeAVX-2048 |
| 1/2 FP32 rate · via XeAVX-2048 | native FP64 |
| Execution width | 32-wide wavefronts |
| Wave dispatch | Out-of-order |
| ROB depth | 512 entries |
| Vector ISA | XeAVX-2048 (2048-bit) |
| XeAVX precisions | FP8/INT8/FP16 packed → FP64 |
| FP64 rate | 1/2 FP32 native (via XeAVX) |
| L0 data / L0 instr | 16 KB private / per cluster |
| L1 per core | 192 KB |
| ISA compat | Xe4E backwards |
| Process | Intel 04A |
| vs XMX2 per clock | 2× TOPS/unit |
| native sub-byte precision | INT2 / FP4 |
| L1 AI SRAM per cluster | 512 KB |
| INT2 | native |
| FP4 | native |
| INT4 | native |
| INT8 | native |
| FP8 (E4M3/E5M2) | native |
| BF16 | native |
| TF32 | native |
| FP16 | native |
| FP32 | accumulate |
| Sparse activation | 1.8× effective |
| L1 AI SRAM | 512KB/cluster |
| Framework | DirectML, OneAPI, ONNX |
| raw / effective, single tile vs RTX 5090 | 4.2× / 6.7× |

*42 more label/value rows on the page; see the dossier.*

|  | Single tile | ×4 tiles · Photonic Ray Mesh |
|---|---|---|
| Raw hardware RTU5 silicon only · DXR 1.2 / Vulkan RT 1.4 | 4.2× | 16.8× |
| Effective + SBP / KPA / PHR eliminating build & refit overhead | 6.7× | ~27× |

| Metric | RTX 5090 | RX 9070 XT | Bolt Zeus | Adreno X2-90 |
|---|---|---|---|---|
| Raster · vs E1080 ×4 | baseline → 20× | ~44× derived | not a raster-first part | not comparable tier |
| RT / path tracing · vs RTX 5090 | 1× (RT baseline) | ~0.45× derived | ~10× PT offline · claim | not comparable tier |
| E1080 ×4 RT vs part | 16.8× raw / ~27× eff | ~37× raw / ~59× eff derived | different workload (offline PT) | not comparable tier |
| FP32 compute | ~105 TFLOPS | mid-range tier | rendering/HPC-class · native FP64 | LP tier |
| Process node | TSMC 4N-class | TSMC N4 | TSMC (announced) | TSMC 3nm |
| Memory | 32 GB GDDR7 · ~1.8 TB/s | 16 GB GDDR6 | up to 2.25 TB LPDDR5X claim · below the X9 platform's up-to-4 TB unified ZAM+DDR6 | 228 GB/s LPDDR5X (SoC-shared) |
| Category | Real-time gaming flagship | No flagship-tier part this gen, by choice | Offline rendering / simulation accelerator (vendor claims) | SoC iGPU — TOPS/efficiency cross-reference only |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Elementalist | Shader generation | Xe5 · 5th-gen unified shader · 2.2× IPC over Xe2 |
| Elementalist | AI compute | XMX5 · INT2 / FP4 / INT8 / FP8 / BF16 native |
| Elementalist | Ray tracing | RTU5 · BVH4 · ReSTIR · VR stereo BVH |
| Elementalist | Process | Intel 04A · FOveros 2.0 photonic · up to ×4 tiles |
| Elementalist | Featured GPU | Arc E1080 · see GPU Lineup section ↓ |
| E1080 | Xe5-cores (per tile) | 220 · 112,640 shaders |
| E1080 | XMX5 AI units (per tile) | 1,760 units · ~16,958 TOPS/tile |
| E1080 | XMX5 combined (×4 tiles) | 7,040 units · ~67,830 TOPS |
| E1080 | RTU5 (per tile) | 880 units |
| E1080 | ROPs (per tile) | 320 |
| E1080 | TMUs (per tile) | 880 · 4 per Xe5-core |
| E1080 | Pixel fill rate | 800 GPix/s/tile · 3.2 TPix/s ×4 |
| E1080 | Texture fill rate | 2,200 GT/s/tile · 8.8 TT/s ×4 |
| E1080 | GPU boost clock | 2.5 GHz |
| E1080 | Max tile config (X500) | ×4 · single render device |
| E1080 | Memory | Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted) |
| E1080 | VR support | VRV1 / VRV2 · stereo BVH caching |
| E1080 | API | DirectX 13, Vulkan 1.4, OpenCL 3.1 |
| E770 | Xe5-cores | 48 |
| E770 | Shaders | 24,576 |
| E770 | XMX5 units | 384 · ~3,700 TOPS |
| E770 | RTU5 units | 192 |
| E770 | ROPs | 70 |
| E770 | TMUs | 192 |
| E770 | Pixel fill | 231 GPix/s |
| E770 | Texture fill | 634 GT/s |
| E770 | Boost clock | 3.3 GHz |
| E770 | Process | Intel 04A |
| E750 | Xe5-cores | 22 |
| E750 | Shaders | 11,264 |
| E750 | XMX5 units | 176 · ~1,696 TOPS |
| E750 | RTU5 units | 88 |
| E750 | ROPs | 32 |
| E750 | TMUs | 88 |
| E750 | Pixel fill | 102 GPix/s |
| E750 | Texture fill | 282 GT/s |
| E750 | Boost clock | 3.2 GHz |
| E580 | Xe5-cores | 18 |
| E580 | Shaders | 9,216 |
| E580 | XMX5 units | 144 · ~1,387 TOPS |

*42 more hub rows; see the dossier.*

## Catalog entry `gpu` (verbatim)

- **Name:** Elementalist GPU Tile · **Codename:** Arc® Elementalist (E-series) · **Category:** GPU
- **Node:** Intel 04A
- **Tagline:** "Discrete-class graphics, integrated on package."
- **Short:** "A repeatable high-performance graphics tile. Multiple instances present as one logical GPU via FOveros 2.0."
- "Each Elementalist tile carries Xe5-cores, XMX5 matrix (AI) engines and RTU5 ray-tracing units."
- "On multi-tile SKUs, up to four Elementalist tiles are stitched into a single logical render device over the FOveros 2.0 photonic interconnect — invisible to the OS and to games."
- "VR-native output hardware (VRV1/VRV2 codec blocks) ships on every Elementalist tile — the first Arc generation designed around native VR from the silicon up."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"E1080 GPU L3"**.
- NUMBERS-TABLE row **"E1080 XMX5"**.
- NUMBERS-TABLE row **"Max unified memory"**.
- NUMBERS-TABLE row **"Latency gain"**.
- DERIVED-NUMBERS (GPU tables), FAMILY-MATRIX (E980 data-only), RESOLUTION-OPTIONS §5
