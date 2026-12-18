# HNPU V2 (per-tile) — 1. V1 framing, verbatim

Status: per-tile HNPU V2 thread, Dec 18 2026. This file only quotes V1. Nothing here is new.
Sources: `Intel/Eventide/Tile/HNPU/index.html` (HNPU page), `Intel/Eventide/index.html` (hub), `Intel/Eventide/GPU/Druid/index.html`, `Intel/Eventide/Tile/LPNPU/index.html`, the family pages (`Intel/Eventide/Family/*`). SKU pages are quoted only for wording; their figures are not used (Francis, Dec 18).

## 1.1 HNPU page: identity and hero

- Eyebrow: "AI Compute · HNPU · Intel 04A"
- Hero: **"256 TOPS. On the World's Most Advanced Node."**
- Lede: "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads. Manufactured on Intel 04A—the same cutting-edge node as the HPiGPU—the HNPU delivers unprecedented neural network density and power efficiency for next-generation client compute."
- Badges: "Intel 04A" · "256 TOPS" · "INT2→FP32" · "OpenVINO 5.0" · "XeSS 5.0" · "Sole Intel IP"
- Stat row: "256 TOPS Peak Throughput" · "32 MB Scratchpad SRAM" · "7 Precision Modes" · "344 TOPS w/ LPNPU"

## 1.2 HNPU page: architecture

- Section title: "Tile-Array NPU Architecture"
- "The HNPU employs a distributed tile-array architecture optimized for sustained AI inference and model execution. Each tile operates as an independent compute island, enabling fine-grained parallelism across neural network operations without introducing latency penalties or synchronization bottlenecks."
- "INT2 matrix multiplication is the cornerstone of the HNPU's breakthrough throughput. By reducing datapath width to 2-bit integer operations, the HNPU achieves 4× the effective throughput of INT4 at the same silicon area—critical for quantized LLM inference where model weights occupy the vast majority of memory bandwidth. This precision mode unlocks aggressive model compression without sacrificing inference latency."
- "The 32 MB on-die scratchpad SRAM eliminates external memory round-trips for model weight staging and temporary activations, drastically reducing power consumption during inference. The scratchpad acts as a unified working memory for tile-to-tile data movement, enabling high-bandwidth, low-latency model execution."
- "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution."

## 1.3 HNPU page: spec table

| Row | V1 value, verbatim |
|---|---|
| AI Throughput | "256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16)" |
| Process Node | "Intel 04A (CMOS)" |
| Precision Modes | "INT2, INT4, INT8, FP8, BF16, FP16, FP32" |
| On-Die SRAM | "32 MB Scratchpad (tile-to-tile coherency)" |
| Supported Frameworks | "OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export" |
| Power Envelope | "~6–8 W sustained; ~12–14 W turbo" |
| Copilot+ Compliance | "256 TOPS = 6.4× minimum 40 TOPS requirement" |

Precision table ("Precision Modes & Effective Throughput"): INT2 "256T" "Quantized LLMs, aggressive compression"; INT4 "180T" "Fine-tuned model weights, inference"; INT8 "120T" "Activation quantization, int-only paths"; FP8 "96T" "Lightweight float inference, AI sampling"; BF16 "48T" "Mixed-precision training, bfloat16 models"; FP16 "48T" "Float inference, backward compatibility"; FP32 "~12T" "Research inference, high-precision paths".

## 1.4 HNPU page: XeSS 5.0

- Section: "HNPU × XeSS 5.0 Pipeline"
- "The HNPU seamlessly integrates with the Elementalist GPU's XeSS 5.0 upscaling engine, decoupling AI-driven temporal frame reconstruction from traditional rasterization latency. While the Elementalist handles pixel rasterization, the HNPU executes low-resolution neural networks for temporal motion estimation, feature synthesis, and perceptual enhancement."
- "Model inference runs entirely on the HNPU's tile array, freeing GPU XMX5 matrix units for parallel compute offloading. This co-execution model enables real-time upscaling at 4K+ resolutions without forcing games to choose between AI enhancements and maximum frame rate."
- "XeSS 5.0 is production-ready across AAA titles, with dedicated support in Unreal Engine 5.5 and a growing ecosystem of validated game publishers. The HNPU's INT2 quantization pipeline ensures model size stays under 64 MB, fitting entirely in tile SRAM for zero-copy execution."
- Table: XeSS 5.0 Support "Native neural upscaling pipeline, dedicated HNPU path" · Frame Rate Impact "~0.5–1.2 ms per frame (independent of GPU load)" · Model Footprint "~32–48 MB (INT2 quantized, on-die SRAM resident)" · Target Resolutions "1440p → 4K, 1080p → 4K, 720p → 1440p native" · API Integration "DirectX 12, Vulkan (with XeSS 5.0 extensions)" · Engine Support "Unreal Engine 5.5+, custom pipelines via OpenVINO"

## 1.5 HNPU page: escalation model and use cases

- Section: "Hardware Thread Director: Escalation Model"
  - "Level 1: LPNPU — Always-on, low-power background AI. Transcription, translation, ambient listening, telemetry inference. Power budget: ~0.3–0.5 W continuous."
  - "Level 2: HNPU — Primary inference engine. LLM chat, Copilot+, XeSS upscaling, local AI agents. Activated by app demand or thermal headroom. Power budget: ~6–12 W sustained."
  - "Level 3: GPU XMX5 — Parallel matrix flood for large batch inference, training workloads, or collaborative tasks with CPU. Unrestricted power envelope; driven by OS scheduling."
- "Primary Use Cases":
  - "On-Device LLM Inference — Host Copilot+, private AI assistants, and local language models directly on silicon. 256 TOPS enables real-time token generation for 7B–13B parameter models with full context windows."
  - "XeSS 5.0 Real-Time Upscaling — Neural frame upscaling for gaming. Temporal reconstruction runs on HNPU while Elementalist handles rasterization—zero render latency overhead."
  - "Background Diffusion & Generative AI — Image generation, video frame interpolation, and style transfer. HNPU offloads heavy lifting from CPU/GPU, enabling responsive UI and battery efficiency."
  - "Real-Time Transcription & Translation — Speech-to-text, live caption generation, and multilingual translation. HNPU enables enterprise-grade transcription without cloud round-trips."
- "Generation-on-Generation: vs Lunar Lake NPU 4.0": "256T — Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift"; "3× — Eventide HNPU: ~35 TOPS/W vs Lunar Lake ~12 TOPS/W".

## 1.6 Surrounding V1 pages: what they say about the HNPU

Hub (`Intel/Eventide/index.html`):
- Tile strip: "HNPU · 256 TOPS"; "Tiles built on 04A: Compute, Kache Kore™, iGPU (Arc E1080), HNPU"; LP Island bridge: "HNPU + LPNPU · 344 TOPS TOTAL".
- Tile card: "The flagship neural processor in the Eventide lineup. Built on Intel's most advanced node, the HNPU delivers 256 TOPS with full INT2 through FP32 precision coverage and 32 MB of tightly-coupled on-die scratchpad SRAM for model weight staging. Handles Copilot+ AI features, real-time XeSS 5.0, LLM inference, and heavy background AI workloads — coordinated with the …" (LPNPU).
- Thread Director: "GPU Escalation + NPU Offload — Identifies AI and graphics tasks in CPU instruction stream; offloads to HNPU or Arc E1080 without driver round-trip"; "AI TASK → HNPU/LPNPU (silicon offload)"; "Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility".
- AI rendering: "AI Rendering Technology · Powered by HNPU + Xe5"; "Eventide's Xe5 architecture and 256-TOPS HNPU combine to deliver Intel's most advanced AI rendering suite yet — XeSS 5.0 upscaling, XeFG 3.0 frame generation, Xe-MFG 2.0 multi-frame generation, and the new XeLL Pro+ latency compensation system."
  - XeSS 5.0: "5th-gen AI upscaler powered by HNPU XMX5." "Perf uplift: Up to 3.5× framerate" · "Acceleration: HNPU XMX5 units" · "SDK: OpenXeSS 5.0 API".
  - Xe-MFG 2.0: "Max multiplier 4× (with XeSS 5.0)" · "AI engine: HNPU + Xe5 XMX5" · "Frames generated 2–4 per render".
  - XeLL Pro+: "Anti-latency system with hardware frame warp. Reads mouse and controller input at the hardware level, shifts the completed frame in the direction of motion before it reaches the display, then runs an HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders — eliminating the perceptual lag introduced by frame generation entirely." "Edge regen: HNPU AI border inpainting" · "Effective latency: ≤ native w/ 4× MFG".
- Families: Core Ultra "HNPU 256 TOPS + LPNPU"; Xeon "HNPU 256 T + LPNPU 88T"; low tier "HNPU (low config)"; Atom/Pro: "No HNPU, no Kache Kore"; mode table "Shared HNPU + LPNPU" / "Full 256 TOPS" / "Full 344 TOPS".

Druid page: "The HNPU handles batch-mode and dedicated NPU inference: large model pipelines, XeSS acceleration, and sustained throughput workloads that leverage its 256 TOPS"; routing line "Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)".

SKU pages (e.g. X9-599HKX, U3-533U): "AI — HNPU: HNPU is the primary high-throughput AI inference tile, fabricated on Intel's leading-edge 04A node, separate from both CPU and GPU tiles."; "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines"; per-SKU HNPU TOPS (e.g. X9 "256 TOPS", U3-533U "65 TOPS"); "Intel® XeSS Support: Yes — XeSS 3 (XMX5-accelerated)"; "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores, complementing HNPU and XMX5"; "Sustained Max Turbo across all active tiles — Compute, GPU and HNPU boosted, thermally gated by Thread Director."

## 1.7 What V1 says the HNPU is for

1. Eventide's **primary** AI engine on the most advanced node (04A), separate from CPU and GPU tiles.
2. Four jobs: on-device LLMs, Copilot+, real-time upscaling (XeSS 5.0 plus the XeLL Pro+ edge pass), heavy background AI (diffusion, interpolation, style transfer, transcription and translation).
3. A tile array of independent compute islands with a 32 MB scratchpad.
4. Level 2 of an HWTD escalation ladder, between the LPNPU and GPU XMX.
5. INT2-led quantised throughput: 256 TOPS.

## 1.8 V1-vs-V1 conflicts (carried; still for Francis)

1. INT2 "4× the effective throughput of INT4" (body) vs 256 / 180 (table) = 1.42×.
2. FP16 "64 TOPS" (spec table) vs "48T" (precision table).
3. XeSS model "~32–48 MB ... on-die SRAM resident" / "under 64 MB" vs a 32 MB scratchpad.
4. "7B–13B ... with full context windows" on silicon vs 32 MB SRAM (an 8B model at 4 bits is ~4 GB).
5. Escalation "~6–12 W sustained" vs spec "~6–8 W sustained".
6. "HNPU XMX5 units" (hub) vs XMX5 = Elementalist's GPU matrix unit.
7. Lunar Lake "120 TOPS" is the platform figure; NPU 4 is 48 TOPS (Intel), so 256 is 5.3×.
8. **New this pass:** SKU pages say "XeSS 3 (XMX5-accelerated)", hub and HNPU page say XeSS 5.0 on the HNPU. Settled by Francis's rule (family/hub pages win over generated SKU pages): XeSS 5.0.
9. **New this pass:** Level 3 "driven by OS scheduling" vs hub HWTD "without driver round-trip" / "below OS visibility".

## 1.9 Which V1 families carry an HNPU, and what memory it sits on (V1 family pages and hub, Dec 18)

Francis (Dec 18): the SKU pages were generated and partly wrong; where they conflict, **the family page wins**. Per-SKU HNPU TOPS, Kache sizes and ZAM bandwidth rows from the SKU pages are not used anywhere in this V2.

| Family | HNPU (family page, verbatim) | Memory (family page / hub) |
|---|---|---|
| Core 500 | "HNPU present in a low-power configuration" (hub: "HNPU (low config)") | "Z-Angle Memory (ZAM), on-package, fanless" |
| Core Ultra 500 | "HNPU up to 256 TOPS + LPNPU always-on" | "Z-Angle Memory + optional DDR6 expansion" |
| Core Xeon 500 | "HNPU 256 TOPS + LPNPU 88 TOPS" | ZAM; Kache Kore (hub: "4 GB L4 — masks ZAM latency") |
| Core i500 | "No NPU — HNPU and LPNPU both disabled" | "Conventional DDR6 — no Z-Angle Memory" |
| Atom 500 | "No HNPU — the 04A-node NPU complex has no home on this die" | "LPDDR6X primary memory — no ZAM, no DDR6"; "no Kache Kore" |
| Atom Ultra 500 | "No HNPU on this line" | "LPDDR6X primary memory"; "no Kache Kore" |

Rule for this thread: every HNPU host has on-package ZAM. No HNPU item assumes ZAM on Atom, Atom Ultra or Core i500, because those parts have no HNPU (i500: "HNPU and LPNPU both disabled"). Where Kache Kore is named, it is the hub's 4 GB L4; the family pages do not size it per family, and this V2 does not either. Nothing here changes any family or SKU page.
