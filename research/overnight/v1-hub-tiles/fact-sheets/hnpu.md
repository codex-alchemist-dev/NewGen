# HNPU: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/HNPU/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `hnpu`. Dossier: [01-HNPU](../dossiers/01-HNPU.md).

## Specs on `Tile/HNPU` (verbatim)

**Eyebrow / headline** (Tile/HNPU): "AI Compute · HNPU · Intel 04A" — "256 TOPS. On the World's Most Advanced Node."

| Field | V1 value (verbatim) |
|---|---|
| TOPS Peak Throughput | 256 |
| MB Scratchpad SRAM | 32 |
| Precision Modes | 7 |
| TOPS w/ LPNPU | 344 |
| AI Throughput | 256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16) |
| Process Node | Intel 04A (CMOS) |
| Precision Modes | INT2, INT4, INT8, FP8, BF16, FP16, FP32 |
| On-Die SRAM | 32 MB Scratchpad (tile-to-tile coherency) |
| Supported Frameworks | OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export |
| Power Envelope | ~6–8 W sustained; ~12–14 W turbo |
| Copilot+ Compliance | 256 TOPS = 6.4× minimum 40 TOPS requirement |
| INT2 | 256T |
| INT4 | 180T |
| INT8 | 120T |
| FP8 | 96T |
| BF16 | 48T |
| FP16 | 48T |
| FP32 | ~12T |
| XeSS 5.0 Support | Native neural upscaling pipeline, dedicated HNPU path |
| Frame Rate Impact | ~0.5–1.2 ms per frame (independent of GPU load) |
| Model Footprint | ~32–48 MB (INT2 quantized, on-die SRAM resident) |
| Target Resolutions | 1440p → 4K, 1080p → 4K, 720p → 1440p native |
| API Integration | DirectX 12, Vulkan (with XeSS 5.0 extensions) |
| Engine Support | Unreal Engine 5.5+, custom pipelines via OpenVINO |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| High-Performance NPU · Intel 04A | AI Throughput | 256 TOPS |
| High-Performance NPU · Intel 04A | Precision Modes | INT2/4/8, FP8, BF16, FP16, FP32 |
| High-Performance NPU · Intel 04A | On-die SRAM | 32 MB scratchpad |
| High-Performance NPU · Intel 04A | Frameworks | OpenVINO 5.0, ONNX, TFLite, PyTorch |
| High-Performance NPU · Intel 04A | Process | Intel 04A |
| High-Performance NPU · Intel 04A | TOPS | 256 |
| High-Performance NPU · Intel 04A | MB SRAM | 32 |
| High-Performance NPU · Intel 04A | Precisions | 7 |

## Catalog entry `hnpu` (verbatim)

- **Name:** HNPU · **Codename:** High-Performance Neural Processing Unit · **Category:** AI / NPU
- **Node:** Intel 04A
- **Tagline:** "The world's most advanced node, built for matrix math."
- **Short:** "The high-throughput NPU tile — the primary AI inference engine on every Eventide part."
- "HNPU is a dedicated matrix-multiply fabric fabricated on Intel's leading-edge 04A node, separate from both CPU and GPU tiles."
- "Supports INT2/4/8, FP8, BF16, FP16 and FP32 datatypes with family-tier-scaled throughput — TOPS figures scale with SKU tier and power class."
- "Works in concert with the LPNPU (always-on) and the GPU's XMX5 matrix engines under a single Thread Director-coordinated AI scheduling domain."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"HNPU"**.
- NUMBERS-TABLE row **"HNPU per precision"**.
- NUMBERS-TABLE row **"NPU combined"**.
- NUMBERS-TABLE row **"HNPU power"**.
- RESOLUTION-OPTIONS §3 (TOPS precision)
