# Druid V1 framing (verbatim)

Source: `Intel/Eventide/GPU/Druid/index.html` (page: "Druid — Eventide Deep Dive"), plus the Druid rows of the Eventide index and the Arc D-series lineup. Quoted as written; the V2 page must keep the framing words in spirit, and the taglines and badges are part of the framing.

## Page head
- Kicker: "Arc Druid · Xe4E Technology Showcase"
- Headline: "Efficiency, redefined."
- Lede: "Xe4E is not a cut-down Xe5. It is a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built."
- "Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt."
- "Every shader, every matrix unit, every ray tracing core is individually power-gated and clock-scaled for the workload at hand."

## 01 Xe4E Core
- Kicker: "Shader Architecture · Xe4 Efficiency Variant". Title: "Xe4E Core".
- "Per-shader power gating is the defining microarchitectural innovation of the Xe4E core — a technique borrowed from CPU design and applied to GPU execution units for the first time in a production graphics processor."
- "Each EU (execution unit) within the Xe4E core has independent power-gate transistors that allow it to enter a deep sleep state within a single clock cycle, and wake within two cycles."
- "...in a 14-core D390, the active shader count continuously adjusts to match the instantaneous workload, from a single EU to all 3,584."
- "Each Xe4E core independently selects from a 32-step frequency ladder based on real-time ALU utilization feedback. A core running at 15% occupancy drops to 800 MHz; the same core at 95% occupancy scales to 2.4 GHz — all within the same frame, with no driver intervention."
- "The result is a GPU that sustains a 3W active power floor for lightweight 3D workloads — UI compositing in light games, hardware video decode overlay, Windows animation effects — while scaling to 22W only when the workload genuinely demands it."
- "The +58% performance-per-watt improvement over the prior Panther Lake Arc B390 is not achieved by clock speed or shader count increases, but by eliminating the wasted power that traditional GPU architectures burn on idle execution resources."
- Stat tiles: "+58% PPW vs B390 (Panther Lake)", "3W sustained active floor", "per-shader power gating", "Perf-per-watt +58%", "Active power floor −62%", "Shader utilization +40%".
- Parameter table: "Power gating: Per-shader EU (not per-core)", "Min active: 3W (single EU)", "Max active: 22W (D390, full load)", "GPU-switch: Safe (instant on/off)", "ISA compat: Xe4 full backward compat".

## 02 XMX4E
- Kicker: "AI Matrix Acceleration · Generation 4E".
- "XMX4E ... provides that capability directly inside the LP GPU tile, eliminating the latency and bandwidth overhead of offloading to a discrete compute block."
- "Native support for INT4, INT8, FP8, and BF16 precision formats covers the full spectrum of modern inference models."
- "INT4 quantized models — the dominant format for efficient edge AI in 2027 — run at peak efficiency on XMX4E, delivering ~553 TOPS at the D390's 14-core configuration. This is not a theoretical peak calculated from matrix unit count; it is a sustained throughput figure measured under continuous inference load with thermal steady-state power consumption."
- "On fully configured Eventide APUs, AI workloads are segmented across four purpose-built engines." LPNPU: always-on. HNPU: "XeSS acceleration, and sustained throughput workloads". XMX4E: "GPU-coupled inference that runs on the Druid tile". XMX5: "heavy diffusion, frame generation, and large-model inference".
- Stat tiles: "~553 TOPS at D390 (INT4)", "GPU-coupled burst AI", "3-5W during inference", "+280% AI TOPS (sustained)", "−45% Power during inference".
- Table: "Framework DirectML / oneAPI / ONNX RT", "Workload split: Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)".

## 03 RTU4
- Kicker: "Ray Tracing · Generation 4". Title: "RTU4".
- "RTU4 brings hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup."
- "Previous LP iGPUs relied on shader-based (software) ray tracing, which consumed 5–10× the power of dedicated RT hardware for equivalent visual quality."
- "It is not intended to compete with RTU5's multi-level BVH4 traversal for heavy RT workloads — that is Xe5's domain."
- "Area-light sampling is RTU4's standout feature for visual quality-per-ray." ... "produces equivalent shadow softness with 3–4× fewer rays per light".
- Stat tiles: "RT rays/s at 10W +500%", "Shadow quality/ray +300%", "RT-enabled titles at LP 1st gen".
- Table: "BVH structure: BVH2 (binary traversal)", "Power budget: 10-15W RT active", "vs software RT ~5-10× perf/W improvement".

## 04 Intel 06E
- Kicker: "Process Node · Efficiency Breakthrough".
- "Intel 06E is not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel."
- "The headline metric is −35% power per transistor compared to Intel 04A at equivalent logic density."
- "At standby, the 06E die achieves leakage current below TSMC N5 — a node two full generations older — while delivering higher performance density when active."
- "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic."
- Table: "Vt variants: Multi-Vt (high-Vt dominant)", "ABB: Adaptive Body Bias", "Standby draw: <50mW (full Xe4E die)", "Co-designed with Intel 04A team".

## Cross-reference (D390 vs Snapdragon X2 and Strix)  [V1 verbatim, Druid page]
- "D390 competes in the thin-and-light efficiency tier, but the parts it sits beside solve the AI and RT problems with different silicon. The comparison below labels those category differences explicitly rather than flattening them into one number — and every efficiency percentage stays tagged as its own vendor's within-family claim."
- "These TOPS are not the same silicon category. D390's ~553 TOPS come from XMX4E — a GPU-coupled matrix engine that runs inference on the Druid tile alongside rendering. The Snapdragon and Strix figures come from dedicated NPU dies (Hexagon, XDNA2) that do nothing else. Read the bars as "what runs where," not as a like-for-like throughput race."
- "Reading The Efficiency Claims: +58% (D390) and 2.3× (Snapdragon) are each measured against that vendor's own prior generation — Intel vs B390, Qualcomm vs X1 Elite. They are not a shared axis, and nothing here implies a direct D390-vs-Snapdragon perf/watt race. Strix's efficiency is vendor-specific and not expressed on a comparable basis at all."
- "Not independently cross-benchmarked · shapes illustrative"

Competitor table, as published on the Druid page:

| Metric | D390 (Druid) | Snapdragon X2 Elite Extreme | Strix Point/Halo-class |
|---|---|---|---|
| AI compute | ~553 TOPS XMX4E, GPU-coupled | 80 TOPS Hexagon NPU die | ~50 TOPS XDNA2 NPU, approx. |
| Hardware RT | RTU4 · dedicated HW BVH + area-light sampling | none at this tier | none at this tier |
| Raster target | RTX 5060M-class | Integrated — not a discrete-GPU-class target | RDNA 3.5 iGPU · up to ~40 CUs (top config) |
| Efficiency claim basis | +58% PPW vs prior-gen B390 — within-family | 2.3× PPW vs prior-gen X1 Elite Adreno — within-family | Vendor-specific · not directly comparable |
| Process | Intel 06E | TSMC 3nm | TSMC N4 |

Note: the page's Strix row is the "Strix Point/Halo-class" column as written. Chart labels on the page: "D390 · XMX4E (GPU-coupled)", "Snapdragon X2 · Hexagon NPU", "Strix Point/Halo · XDNA2 NPU".

- "D390 competes in the thin-and-light efficiency tier, but the parts it sits beside solve the AI and RT problems with different silicon."
- "Every efficiency percentage stays tagged as its own vendor's within-family claim."
- "These TOPS are not the same silicon category."
- Table: "Raster target: RTX 5060M-class". "Hardware RT: none at this tier" (both competitors).
- "Not independently cross-benchmarked · shapes illustrative".

## Eventide index (Druid rows)
- "Adaptive clock stepping adjusts voltage-frequency per-core every 100μs."
- "Per-shader power gating — each EU powers off completely when idle, not just clock-gated."
- "3W sustained active floor."
- Lineup: "D390 ... RTX 5060M-class raster at 22W peak. Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles, keeping the system responsive at near-zero power cost." Table: "Power states: Standby · low-activity · full (no shutdown)"; "TDP range 3W – 22W (adaptive)".
- D380 "RTX 5050M tier", "TDP 2W – 15W". D310 "Budget Mobile", "TDP 1W – 8W".
