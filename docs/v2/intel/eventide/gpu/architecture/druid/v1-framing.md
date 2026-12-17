# Druid V1 framing (verbatim)

Source of truth for what V1 already says. Nothing below may be re-proposed as new in V2.
Read in full: `Intel/Eventide/GPU/Druid/index.html` (main). Scanned for Druid/Xe4E/D3x0: Eventide hub (`Intel/Eventide/index.html`), all six family pages, every SKU page, `Intel/Eventide/SKU/skus.json`, `scripts/eventide-sku-model.js`.

## 0. Role (Francis, Dec 17)

- Druid is Eventide's power-efficient GPU, with a different purpose from Elementalist. "Elementalist to druid is solar eclipse to lunar eclipse basically." This matches V1's own framing below: "Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt."

## 1. Druid page: identity lines

- Eyebrow: "Arc Druid · Xe4E Technology Showcase"
- Hero: **"Efficiency, redefined."**
- "Xe4E is not a cut-down Xe5. It is a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built."
- "Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt."
- "Every shader, every matrix unit, every ray tracing core is individually power-gated and clock-scaled for the workload at hand."

## 2. Section 01 — Xe4E Core ("Shader Architecture · Xe4 Efficiency Variant")

- "Per-shader power gating is the defining microarchitectural innovation of the Xe4E core — a technique borrowed from CPU design and applied to GPU execution units for the first time in a production graphics processor."
- "Each EU (execution unit) within the Xe4E core has independent power-gate transistors that allow it to enter a deep sleep state within a single clock cycle, and wake within two cycles."
- "The granularity is per-shader, not per-core — meaning that in a 14-core D390, the active shader count continuously adjusts to match the instantaneous workload, from a single EU to all 3,584."
- "Adaptive clock stepping complements per-shader gating with per-core frequency scaling at sub-millisecond granularity." "each Xe4E core independently selects from a 32-step frequency ladder based on real-time ALU utilization feedback. A core running at 15% occupancy drops to 800 MHz; the same core at 95% occupancy scales to 2.4 GHz — all within the same frame, with no driver intervention."
- "The result is a GPU that sustains a 3W active power floor for lightweight 3D workloads — UI compositing in light games, hardware video decode overlay, Windows animation effects — while scaling to 22W only when the workload genuinely demands it."
- "The +58% performance-per-watt improvement over the prior Panther Lake Arc B390 is not achieved by clock speed or shader count increases, but by eliminating the wasted power that traditional GPU architectures burn on idle execution resources."
- Stat badges: "+58% PPW vs B390 (Panther Lake)" · "3W sustained active floor" · "per-shader power gating"
- Gen-on-gen vs B390: Perf-per-watt +58% · Active power floor −62% · Shader utilization +40%
- Key parameters: Base architecture Xe4 (desktop variant) · Process Intel 06E · Power gating Per-shader EU (not per-core) · Clock stepping 32-step adaptive ladder · Min active 3W (single EU) · Max active 22W (D390, full load) · GPU-switch Safe (instant on/off) · ISA compat Xe4 full backward compat

## 3. Section 02 — XMX4E ("AI Matrix Acceleration · Generation 4E")

- "XMX4E is the dedicated AI matrix accelerator embedded within the Xe4E GPU architecture — purpose-built for the high-throughput, burst-mode AI workloads that demand GPU-class compute."
- "XMX4E provides that capability directly inside the LP GPU tile, eliminating the latency and bandwidth overhead of offloading to a discrete compute block."
- "INT4 quantized models — the dominant format for efficient edge AI in 2027 — run at peak efficiency on XMX4E, delivering ~553 TOPS at the D390's 14-core configuration. This is not a theoretical peak calculated from matrix unit count; it is a sustained throughput figure measured under continuous inference load with thermal steady-state power consumption."
- Four-engine split: "The LPNPU handles always-on ambient AI … The HNPU handles batch-mode and dedicated NPU inference … 256 TOPS and 32 MB scratchpad. XMX4E fills the LP GPU tier — GPU-coupled inference that runs on the Druid tile alongside rendering and media decode, with direct access to on-die frame buffers. On configurations that pair Druid with an Elementalist iGPU, XMX5 operates in parallel as the high-throughput matrix engine … All four engines activate independently and can run simultaneously without contention."
- Badges: "~553 TOPS at D390 (INT4)" · "GPU-coupled burst AI" · "3-5W during inference"
- Gen-on-gen vs Panther Lake LP iGPU AI: AI TOPS (sustained) +280% · Power during inference −45% · GPU AI throughput New
- Table: INT4 Native (primary) · INT8 Native · FP8 E4M3 / E5M2 · BF16 Native (fine-tuning support) · Peak ~553 TOPS (D390, INT4) · Sustained power 3-5W · Activation On-demand (with LP GPU tile) · Workload split "Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)" · Framework DirectML / oneAPI / ONNX RT

## 4. Section 03 — RTU4 ("Ray Tracing · Generation 4")

- "RTU4 brings hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup. Previous LP iGPUs relied on shader-based (software) ray tracing, which consumed 5–10× the power of dedicated RT hardware for equivalent visual quality."
- "The RTU4 design prioritizes quality-per-watt over raw throughput. It is not intended to compete with RTU5's multi-level BVH4 traversal for heavy RT workloads — that is Xe5's domain."
- Target effects: "ambient occlusion, soft shadows, single-bounce reflections, and area-light sampling for indoor scenes" … "at mobile TDPs (10–15W)".
- "Area-light sampling is RTU4's standout feature for visual quality-per-ray." "hardware-level area light importance sampling that produces equivalent shadow softness with 3–4× fewer rays per light".
- Badges: "HW BVH traversal (dedicated silicon)" · "56 RTU4 units (D390)" · "Area-light native sampling"
- vs software RT on prior LP iGPUs: RT rays/s at 10W +500% · RT-enabled titles at LP "1st gen" · Shadow quality/ray +300%
- Table: BVH2 (binary traversal) · Full HW BVH traversal · AO, soft shadows, reflections · Area-light importance (hardware) · Power 10-15W RT active · Hybrid pipeline · DXR 1.2 / Vulkan RT 1.4 · ~5-10× perf/W vs software RT

## 5. Section 04 — Intel 06E (now owned by the locked 06E node docs)

- "Intel 06E is not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel."
- "The Xe4E core, the UHE Lunar Eclipse CPU core, the LPNPU, and the LP Island's supporting logic are all fabricated on 06E, forming Eventide's always-on efficiency substrate."
- "−35% power per transistor compared to Intel 04A at equivalent logic density." Standby leakage "below TSMC N5". "Standby draw <50mW (full Xe4E die)".
- "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic."

## 6. Cross-reference block ("Same tier. Different silicon categories.")

- "D390 competes in the thin-and-light efficiency tier, but the parts it sits beside solve the AI and RT problems with different silicon."
- Rows: AI compute "~553 TOPS XMX4E, GPU-coupled" vs "80 TOPS Hexagon NPU die" vs "~50 TOPS XDNA2"; Hardware RT "RTU4 · dedicated HW BVH + area-light sampling" vs "none at this tier" (Snapdragon X2 and Strix); Raster target "RTX 5060M-class"; process Intel 06E vs TSMC 3nm vs TSMC N4.
- Perf-per-watt curve: "D390 holds peak efficiency across a broad mid-power band before declining".

## 7. Hub page (Intel/Eventide)

- Graphics section: "Three GPU architectures. One for everything." "Arc Druid for sustained efficiency".
- Druid card: "A purpose-built efficiency variant of the Xe4 desktop architecture, re-fabbed on Intel 06E. Per-shader power gating — each EU powers off completely when idle, not just clock-gated. Adaptive clock stepping adjusts voltage-frequency per-core every 100μs." "3W sustained active floor." vs Panther Lake iGPU: Perf-per-watt +58% · AI TOPS (always-on) +280% · Active power floor −62%.
- D390 card: "The flagship Druid efficiency GPU. RTX 5060M-class raster at 22W peak. Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles, keeping the system responsive at near-zero power cost." Xe4E-cores 14 · 3,584 shaders · XMX4E 112 units · ~553 TOPS · RTU4 56 · boost 2.4 GHz · TDP 3W – 22W (adaptive) · "Power states Standby · low-activity · full (no shutdown)" · API DirectX 13, Vulkan 1.4, OpenCL 3.1.
- D-series lineup: "D-series carries Druid Xe4E for thermally-constrained LP mobile platforms." D380 "RTX 5050M tier" 10 cores · 2,560 shaders · 80 XMX4E · ~395 TOPS · 40 RTU4 · 2W–15W. D310 "Budget Mobile" 6 cores · 1,536 shaders · 48 XMX4E · ~237 TOPS · 24 RTU4 · 1W–8W.
- 06E tile list: "Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU".
- Thread Director routing: "GRAPHICS → Arc E1080 / Druid". AFFINITY: Efficiency mode "Arc Druid Ultra-low standby".

## 8. SKU pages and generator

- Every SKU page: "Arc® Druid is the low-power iGPU — a dedicated Xe4E tile capable of driving the full desktop and light 3D without ever spinning up a Compute Tile or an Elementalist GPU tile."
- LP Island block: "It bundles efficiency cores, the always-on Arc Druid iGPU, BionzXR media encode, and LPNPU inferencing into a single tile."
- Spec rows: "Function Always-on low-power 3D + desktop composition fallback" · "DirectX Support DirectX 12 Ultimate (FL 12_1)" · "Power Envelope Min 0.3W standby, max ~3W active".
- Generator (`scripts/eventide-sku-model.js`): lineup D310 / D330 / D360 / D390 (X7/X9 label "D390 LP"); cores = round(4 + 1.1 × tier) → 7 / 10 / 12 / 14; 256 shaders per core; boost = 1.6 + 0.03 × tier → 1.69 / 1.75 / 1.81 / 1.87 GHz. Atom Ultra: "a bigger Arc Druid class".
- Families: Core 500 "LPiGPU (Arc Druid) only"; Core i500 "Arc Druid iGPU only — no Elementalist" with "No Low Power Island"; Core Ultra 500 "Arc® Druid LP iGPU always present"; Core Xeon 500 "Arc® Druid LP iGPU always present"; Atom 500 "Arc® Druid LP iGPU + 2DKanvas".

## 9. Surrounding V1 pages read (Dec 17 re-read)
Read in full: `Intel/Eventide/GPU/Druid` (the Druid page links only to the hub), `Intel/Eventide/GPU/Elementalist`, `Intel/Eventide/GPU/2DKanvas`, `Intel/Eventide/index.html` (hub), `Intel/Eventide/Technology/ThreadDirector`. Scanned for Druid, Xe4E, XMX4E, RTU4, LPiGPU and ISA: every `Intel/Eventide/Tile/*` page (BionzXR, Display, GNA, HNPU, IO, IPU, KillerS1, Klangkerne, LPNPU, MFX, PSM, ZAM), every `Intel/Eventide/CPU/*` page, all six family pages and every SKU page, plus `skus.json` and the SKU generator.

Druid-relevant V1 lines from the surrounding pages:
- Elementalist: "512 shaders/core vs 256 in Xe2/Xe4E"; "ISA compat Xe4E backwards"; XMX5 "delivers 2× the per-clock throughput of XMX4E at equal precision, and adds native INT2 and FP4"; Kachelraster tile-based binning rasterizer (64×64 px bins, 2 MB bin buffer).
- Thread Director: "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns · Frame-end detection, display tile redirect"; "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives."; "GPU/NPU Escalation … escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip"; low-power AFFINITY "Gaming workload uses LPiGPU only (E1080s gated)"; Supersaver "Compute tile, E1080s, and Druid all power-cut".
- ZAM: "every byte of ZAM and DDR6 is accessible by every tile — … GPU Xe4E tile … — through a single coherent address space."
- Display: "Both the LPiGPU (Low-Power Integrated GPU) and HPiGPU … connect to a unified display fabric".
- Klangkerne: compares time-slicing "the GPU's RTU4 units" for acoustic rays against SoRT (RTU4 is the worst of four for audio).
- Supersaver note: the Thread Director page says Druid is "power-cut" in Supersaver, while the hub D390 card says "Power states Standby · low-activity · full (no shutdown)". This is a V1-vs-V1 conflict, logged here for the coordinator.
