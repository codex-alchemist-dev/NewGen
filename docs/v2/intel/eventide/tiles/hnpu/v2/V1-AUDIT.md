# HNPU V1 audit (verbatim)

Status (Dec 18 2026): Francis has rejected every HNPU V2 proposal for now. This audit re-reads V1 word for word and lists every place the V2 work missed or contradicted it. No new proposals are in this file.

Page references are repo paths. "§" names the section heading on that page. SKU pages were generated and are partly wrong; where they conflict, the family page wins (Francis, Dec 18). The HNPU has no partner-company lineage: its own page badges it "Sole Intel IP".

## 1. V1 facts, word for word

### 1.1 HNPU page (`Intel/Eventide/Tile/HNPU/index.html`)

| § | Quote |
|---|---|
| Eyebrow | "AI Compute · HNPU · Intel 04A" |
| Hero | "256 TOPS. On the World's Most Advanced Node." |
| Lede | "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads. Manufactured on Intel 04A—the same cutting-edge node as the HPiGPU—the HNPU delivers unprecedented neural network density and power efficiency for next-generation client compute." |
| Badges | "Intel 04A" · "256 TOPS" · "INT2→FP32" · "OpenVINO 5.0" · "XeSS 5.0" · "Sole Intel IP" |
| Stats | "256 TOPS Peak Throughput" · "32 MB Scratchpad SRAM" · "7 Precision Modes" · "344 TOPS w/ LPNPU" |
| Tile-Array NPU Architecture | "The HNPU employs a distributed tile-array architecture optimized for sustained AI inference and model execution. Each tile operates as an independent compute island, enabling fine-grained parallelism across neural network operations without introducing latency penalties or synchronization bottlenecks." |
| same | "INT2 matrix multiplication is the cornerstone of the HNPU's breakthrough throughput. By reducing datapath width to 2-bit integer operations, the HNPU achieves 4× the effective throughput of INT4 at the same silicon area—critical for quantized LLM inference where model weights occupy the vast majority of memory bandwidth. This precision mode unlocks aggressive model compression without sacrificing inference latency." |
| same | "The 32 MB on-die scratchpad SRAM eliminates external memory round-trips for model weight staging and temporary activations, drastically reducing power consumption during inference. The scratchpad acts as a unified working memory for tile-to-tile data movement, enabling high-bandwidth, low-latency model execution." |
| same | "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution." |
| Spec table | AI Throughput "256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16)" · Process Node "Intel 04A (CMOS)" · Precision Modes "INT2, INT4, INT8, FP8, BF16, FP16, FP32" · On-Die SRAM "32 MB Scratchpad (tile-to-tile coherency)" · Supported Frameworks "OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export" · Power Envelope "~6–8 W sustained; ~12–14 W turbo" · Copilot+ Compliance "256 TOPS = 6.4× minimum 40 TOPS requirement" |
| Precision Modes & Effective Throughput | INT2 "256T" "Quantized LLMs, aggressive compression" · INT4 "180T" "Fine-tuned model weights, inference" · INT8 "120T" "Activation quantization, int-only paths" · FP8 "96T" "Lightweight float inference, AI sampling" · BF16 "48T" "Mixed-precision training, bfloat16 models" · FP16 "48T" "Float inference, backward compatibility" · FP32 "~12T" "Research inference, high-precision paths" |
| HNPU × XeSS 5.0 Pipeline | "The HNPU seamlessly integrates with the Elementalist GPU's XeSS 5.0 upscaling engine, decoupling AI-driven temporal frame reconstruction from traditional rasterization latency. While the Elementalist handles pixel rasterization, the HNPU executes low-resolution neural networks for temporal motion estimation, feature synthesis, and perceptual enhancement." |
| same | "Model inference runs entirely on the HNPU's tile array, freeing GPU XMX5 matrix units for parallel compute offloading. This co-execution model enables real-time upscaling at 4K+ resolutions without forcing games to choose between AI enhancements and maximum frame rate." |
| same | "XeSS 5.0 is production-ready across AAA titles, with dedicated support in Unreal Engine 5.5 and a growing ecosystem of validated game publishers. The HNPU's INT2 quantization pipeline ensures model size stays under 64 MB, fitting entirely in tile SRAM for zero-copy execution." |
| XeSS table | Support "Native neural upscaling pipeline, dedicated HNPU path" · Frame Rate Impact "~0.5–1.2 ms per frame (independent of GPU load)" · Model Footprint "~32–48 MB (INT2 quantized, on-die SRAM resident)" · Target Resolutions "1440p → 4K, 1080p → 4K, 720p → 1440p native" · API Integration "DirectX 12, Vulkan (with XeSS 5.0 extensions)" · Engine Support "Unreal Engine 5.5+, custom pipelines via OpenVINO" |
| HWTD Escalation Model | "Level 1: LPNPU — Always-on, low-power background AI. Transcription, translation, ambient listening, telemetry inference. Power budget: ~0.3–0.5 W continuous." · "Level 2: HNPU — Primary inference engine. LLM chat, Copilot+, XeSS upscaling, local AI agents. Activated by app demand or thermal headroom. Power budget: ~6–12 W sustained." · "Level 3: GPU XMX5 — Parallel matrix flood for large batch inference, training workloads, or collaborative tasks with CPU. Unrestricted power envelope; driven by OS scheduling." |
| Primary Use Cases | "On-Device LLM Inference — Host Copilot+, private AI assistants, and local language models directly on silicon. 256 TOPS enables real-time token generation for 7B–13B parameter models with full context windows." · "XeSS 5.0 Real-Time Upscaling — Neural frame upscaling for gaming. Temporal reconstruction runs on HNPU while Elementalist handles rasterization—zero render latency overhead." · "Background Diffusion & Generative AI — Image generation, video frame interpolation, and style transfer. HNPU offloads heavy lifting from CPU/GPU, enabling responsive UI and battery efficiency." · "Real-Time Transcription & Translation — Speech-to-text, live caption generation, and multilingual translation. HNPU enables enterprise-grade transcription without cloud round-trips." |
| Generation-on-Generation: vs Lunar Lake NPU 4.0 | "256T — Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift" · "3× — Eventide HNPU: ~35 TOPS/W vs Lunar Lake ~12 TOPS/W" |

### 1.2 Hub (`Intel/Eventide/index.html`)

| § | Quote |
|---|---|
| Hero badges | "256 TOPS NPU" |
| Package diagram | "HNPU 256 TOPS" · "LPNPU 88 TOPS" · "HNPU + LPNPU 344 TOPS TOTAL" |
| Intel 04A node card | "Tiles built on 04A: Compute, Kache Kore™, iGPU (Arc E1080), HNPU" · "Voltage scaling: 0.35V min operating; sub-threshold Vt control ±2mV" · "3D stacking: Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond" · "Heat distribution: GaNSi substrate lateral thermal spreading" |
| Thread Director | "Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency." · "Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility" · "GPU Escalation + NPU Offload — Identifies AI and graphics tasks in CPU instruction stream; offloads to HNPU or Arc E1080 without driver round-trip" · "AI TASK → HNPU/LPNPU (silicon offload)" |
| Kache Kore | "Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously." · "APU-unified (CPU + GPU + NPU)" |
| AI Rendering (XeSS 5.0) | "AI Rendering Technology · Powered by HNPU + Xe5" · "Eventide's Xe5 architecture and 256-TOPS HNPU combine to deliver Intel's most advanced AI rendering suite yet — XeSS 5.0 upscaling, XeFG 3.0 frame generation, Xe-MFG 2.0 multi-frame generation, and the new XeLL Pro+ latency compensation system." · "HNPU-Accelerated" |
| XeSS 5.0 card | "5th-gen AI upscaler powered by HNPU XMX5. Near-native image quality at Performance preset." · "Perf uplift: Up to 3.5× framerate" · "Acceleration: HNPU XMX5 units" · "SDK: OpenXeSS 5.0 API" |
| XeFG 3.0 card | "Multiplier: Up to 2× per frame" · "w/ XeSS combined: Up to 7× effective fps" · "API: DX12 / Vulkan" (no AI engine named) |
| Xe-MFG 2.0 card | "Max multiplier: 4× (with XeSS 5.0)" · "AI engine: HNPU + Xe5 XMX5" · "Frames generated: 2–4 per render" |
| XeLL Pro+ card | "...then runs an HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders — eliminating the perceptual lag introduced by frame generation entirely." · "Edge regen: HNPU AI border inpainting" · "Effective latency: ≤ native w/ 4× MFG" |
| AI Compute Tiles | "High-Performance NPU · Intel 04A" · "Neural Processing Unit · Intel 04A · Compute Tile" · "The flagship neural processor in the Eventide lineup. Built on Intel's most advanced node, the HNPU delivers 256 TOPS with full INT2 through FP32 precision coverage and 32 MB of tightly-coupled on-die scratchpad SRAM for model weight staging. Handles Copilot+ AI features, real-time XeSS 5.0, LLM inference, and heavy background AI workloads — coordinated with the LPNPU by the Hardware Thread Director." · "Frameworks: OpenVINO 5.0, ONNX, TFLite, PyTorch" |
| Family cards | Core 500 "No Compute Tile" … "HNPU (low config)" · Core i500 "No NPU (AI disabled)" · Core Ultra 500 "HNPU 256 TOPS + LPNPU" · Core Xeon 500 "HNPU 256 T + LPNPU 88T" · Atom 500 "No HNPU, no Kache Kore, no BionzXR" · Atom Ultra 500 "No HNPU, no Kache Kore" |
| AFFINITY mode table | Balanced: "HNPU: Shared HNPU + LPNPU" · Performance: "HNPU: Full 256 TOPS" · Unleashed: "HNPU + LPNPU: Full 344 TOPS" |

### 1.3 Family pages (`Intel/Eventide/Family/*/index.html`, these win over SKU pages)

| Page | Quote |
|---|---|
| Core500 | "No Compute Tile — LP Island only" · "LPNPU AI, 88 TOPS always-on" · "HNPU present in a low-power configuration" · "Z-Angle Memory (ZAM), on-package, fanless" |
| CoreUltra500 | "256T HNPU AI" · "HNPU up to 256 TOPS + LPNPU always-on" · "Full AFFINITY™ power system, Supersaver → Unleashed" · "Z-Angle Memory + optional DDR6 expansion" |
| CoreXeon500 | "HNPU 256 TOPS + LPNPU 88 TOPS" · "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked" |
| CoreI500 | "no LP Island, no NPU, no ZAM" · "No NPU — HNPU and LPNPU both disabled" · "Conventional DDR6 — no Z-Angle Memory" |
| Atom500 | "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU" · "No HNPU — the 04A-node NPU complex has no home on this die" · "LPDDR6X primary memory — no ZAM, no DDR6" |
| AtomUltra500 | "No HNPU on this line" |

### 1.4 Other V1 pages that name the HNPU

| Page | Quote |
|---|---|
| `Technology/ThreadDirector` § Why a scheduler needs an NPU | "Eventide has a hardware accelerator for everything — 3D on Druid and Elementalist, 2D on Kanvas, media on MFX, imaging on IPU and BionzXR, audio on Klangkerne, AI on HNPU. That's the whole point of the tile architecture." |
| same, features | "GPU/NPU Escalation — Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip." · "Tile Sleep / Wake Orchestration — Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions." · Data sheet "AFFINITY™ Contexts: Battery / Adapter / Dock" · "Decision Latency: <100 nanoseconds" |
| `Tile/ZAM` § 04 Unified Memory | "every byte of ZAM and DDR6 is accessible by every tile — CPU compute tile, GPU Xe5 tiles, GPU Xe4E tile, NPU (HNPU), 2DKR, and all ancillary tiles — through a single coherent address space." · "If the texture is hot, it lives in Kache Kore. If it is warm, it lives in ZAM. If it is cold, it lives in DDR6." · "For AI workloads, unified memory means the HNPU can access the same model weights the CPU prepared without any data movement." · "NPU access: Direct, coherent" · "Coherency latency: <2 ns signalling" |
| `GPU/Druid` § AI | "The HNPU handles batch-mode and dedicated NPU inference: large model pipelines, XeSS acceleration, and sustained throughput workloads that leverage its 256 TOPS and 32 MB scratchpad." · "Workload split: Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)" |
| `Tile/LPNPU` | "88 TOPS" · "344 TOPS Combined" |
| `Tile/PSM` | TDT uses "a dedicated NPU (Neural Processing Unit) on the PSM tile" (not the HNPU). |

### 1.5 SKU pages (generated; family pages win)

Common to all 58 HNPU SKUs: "HNPU is the primary high-throughput AI inference tile, fabricated on Intel's leading-edge 04A node, separate from both CPU and GPU tiles." · "Function: Primary system AI inference — generative models, vision, background tasks" · "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines" · "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores, complementing HNPU and XMX5." · "Sustained Max Turbo across all active tiles — Compute, GPU and HNPU boosted, thermally gated by Thread Director." · "Supersaver / Efficiency / Balanced / Performance / Unleashed profiles". Per-SKU "NPU AI TOPS" figures (for example C3-534H 110, U5-554H 150, X9-599HKX 352) are generated and not used.

## 2. V1 technology inventory and where V2 stands

Rule (Francis, Dec 18): V2 docs carry every V1 technology unless V2 supersedes it, and name the replacement.

| # | V1 technology | In V2 docs? | Status |
|---|---|---|---|
| V1-1 | Intel 04A (CMOS) | Yes | Carried. V1 hub "0.35V min operating" is superseded by the Francis-decided 04A V2 Vmin ladder (0.25 V headline, Dec 16) |
| V1-2 | Tile-Array NPU Architecture, "independent compute island" | Renamed | V2 renamed the tiles "matrix cores" (contradiction C8) |
| V1-3 | INT2 matrix multiplication ("4× INT4") | Yes | V2 overrode the 4× wording (C3) |
| V1-4 | 32 MB scratchpad, "tile-to-tile coherency", "unified working memory" | Partly | Size carried; "tile-to-tile coherency" missing |
| V1-5 | 7 precision modes with per-mode TOPS | Yes | V2 added 2 (C10) and overrode FP16 64 (C4) |
| V1-6 | Frameworks: OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export | **No** | Missing (M1) |
| V1-7 | Power ~6–8 W sustained / ~12–14 W turbo; ~35 TOPS/W | Yes | Carried |
| V1-8 | Copilot+ 6.4× of 40 TOPS | Yes | Carried |
| V1-9 | HNPU × XeSS 5.0 pipeline: dedicated HNPU path, INT2 quantization pipeline, SRAM-resident zero-copy model | Partly | Path carried; "zero-copy" and model footprint changed (C9) |
| V1-10 | XeSS 5.0 APIs and engines: DirectX 12, Vulkan XeSS 5.0 extensions, OpenXeSS 5.0 API, Unreal Engine 5.5+, OpenVINO custom pipelines; 1440p/1080p→4K, 720p→1440p | **No** | Missing (M2) |
| V1-11 | Xe-MFG 2.0 on "HNPU + Xe5 XMX5" | Changed | V2 moved frame generation to XMX5 only (C5) |
| V1-12 | XeFG 3.0 (with XeSS up to 7× fps) | **No** | Missing (M3) |
| V1-13 | XeLL Pro+ HNPU edge-regeneration pass | Yes | Carried |
| V1-14 | HWTD escalation model, Levels 1–3 | Yes | Level 3 wording overridden (C6) |
| V1-15 | HWTD NPU offload from the CPU instruction stream, no driver round-trip; sub-100 ns | **No** | Missing (M4) |
| V1-16 | Tile sleep/wake: power-cut in microseconds, wake on LPNPU prediction, below OS visibility | Partly | Core power-cut only; tile-level orchestration not written (M5) |
| V1-17 | Unified coherent memory: Kache hot / ZAM warm / DDR6 cold; "same model weights the CPU prepared without any data movement"; <2 ns coherency over FOveros 2.0 | Partly | ZAM and Kache used; DDR6 tier, coherency and zero data movement missing (M6) |
| V1-18 | AFFINITY modes: Balanced "Shared HNPU + LPNPU", Performance "Full 256 TOPS", Unleashed "Full 344 TOPS"; Supersaver → Unleashed | **No** | Missing (M7); V2 wrote "no fixed power tiers" |
| V1-19 | Druid workload split ("Batch AI → HNPU") | Yes | Carried |
| V1-20 | Use cases: LLM 7B–13B with full context, XeSS, background diffusion/interpolation/style transfer, transcription/translation | Yes | LLM wording overridden (C7) |
| V1-21 | Lunar Lake comparison (+112%, 3× perf/W) | Changed | Overridden (C1) |
| V1-22 | "Sole Intel IP" | **No** | Missing (M8) |
| V1-23 | Core 500 "HNPU present in a low-power configuration" | Sized | V2 invented a size (C11) |
| V1-24 | Core Ultra "HNPU up to 256 TOPS" | **No** | Missing (M9) |
| V1-25 | TME-MK, AMX complement (SKU pages only) | TME-MK yes, AMX no | AMX missing (M10, SKU-only) |

## 3. Where V2 contradicted V1

| # | V1 says | V2 wrote | Where |
|---|---|---|---|
| C1 | "vs Lunar Lake 120 TOPS: +112% uplift" | "NPU 4 is 48 TOPS: 5.3×" | V2-REPORT §2, §5; deck |
| C2 | Hub: "powered by HNPU XMX5", "Acceleration: HNPU XMX5 units" | "XMX5 stays Elementalist's; the HNPU has HNPU matrix cores" | V2-REPORT §5 |
| C3 | "4× the effective throughput of INT4" | "Table wins: 1.42×" | V2-REPORT §5 |
| C4 | Spec table "64 TOPS (FP16)" | FP16 = 48 | V2-REPORT §7 |
| C5 | Xe-MFG 2.0 "AI engine: HNPU + Xe5 XMX5" | Upscaler on the HNPU, frame generation on XMX5 only | V2-REPORT §5, §7 Q3 |
| C6 | Level 3 "driven by OS scheduling" | "HWTD routes all three levels" | V2-REPORT §5 |
| C7 | "7B–13B ... with full context windows", "directly on silicon" | "run from on-package ZAM, with hot layers and KV in tile SRAM" | V2-REPORT §5, 03 B2 |
| C8 | "distributed tile-array", "Each tile operates as an independent compute island", "tile-to-tile" | "32 identical 04A matrix cores" | V2-REPORT §2, 03 A1 |
| C9 | XeSS model "~32–48 MB", "under 64 MB, fitting entirely in tile SRAM for zero-copy execution" | "Up to 32 MB INT2 and resident; anything larger streams from Kache" | V2-REPORT §5, 03 D3 |
| C10 | "7 Precision Modes" (stat row) | 9 modes (MXFP4/6 added) plus ternary | 03 A5, A6 |
| C11 | Core 500 "HNPU present in a low-power configuration" (no size) | 6 cores, 8 MB, 48 TOPS, ~1.9 mm² | 03 A11, V2-REPORT §3 |
| C12 | AFFINITY table gives fixed HNPU states per mode | "No fixed power tiers" | 03 F |
| C13 | XeSS "~0.5–1.2 ms per frame" | ~0.2 ms (replaced the V1 figure instead of adding to it) | V2-REPORT §2 |
| C14 | Core i500 "HNPU and LPNPU both disabled" (present, fused off) | "those parts have no HNPU" | 01 §1.9 rule line |

**Resolution (coordinator, Dec 18):** V1 is restored on all 14 (`V2-REPORT.md` §5). Clashes between V1 and Francis's own picks are listed for him in `V2-REPORT.md` §5a.

C1–C6 were V1-vs-V1 or V1-vs-real-world conflicts that V2 settled on its own. They should have gone to Francis as questions with V1 kept until he answered.

## 4. What V2 missed (V1 technologies absent from the V2 docs)

| # | Missing | V1 source |
|---|---|---|
| M1 | Frameworks OpenVINO 5.0, ONNX Runtime, TensorFlow Lite, PyTorch Export | HNPU spec table; hub |
| M2 | XeSS 5.0 API and engine support (DX12, Vulkan extensions, OpenXeSS 5.0 API, UE 5.5+, OpenVINO pipelines), target resolutions, "Up to 3.5× framerate", "Near-native IQ" | HNPU XeSS table; hub XeSS card |
| M3 | XeFG 3.0 and its HNPU role | Hub AI Rendering |
| M4 | NPU offload from the CPU instruction stream, no driver round-trip, sub-100 ns | Hub, Thread Director |
| M5 | Tile-level sleep/wake orchestration (microsecond power-cut, LPNPU-predicted wake, below OS visibility) | Hub, Thread Director |
| M6 | Coherent unified memory: DDR6 cold tier, zero data movement for CPU-prepared weights, <2 ns coherency, "tile-to-tile coherency" | ZAM §04; HNPU spec table |
| M7 | HNPU state per AFFINITY mode (Balanced shared, Performance full 256, Unleashed full 344) and Battery / Adapter / Dock contexts | Hub mode table; Thread Director data sheet |
| M8 | "Sole Intel IP" | HNPU badge |
| M9 | Core Ultra "up to 256 TOPS" (lower configs inside Core Ultra) | CoreUltra500 family page |
| M10 | AMX-INT8 / AMX-BF16 complementing the HNPU (SKU pages only) | SKU pages |
| M11 | Hub calls the HNPU a "Compute Tile" while Core 500 has "No Compute Tile" but has an HNPU; SKU pages say "separate from both CPU and GPU tiles". V2 never logged this V1 conflict | Hub AI Compute Tiles; Core500 |
| M12 | 01-V1-FRAMING missed: the 04A node card lines (0.35 V, ASSI 2.0, GaNSi), Level 2 "Activated by app demand or thermal headroom", ZAM §04 quotes, Thread Director "AI on HNPU", Atom "04A-node NPU complex", i500 "both disabled" | see §1 |
