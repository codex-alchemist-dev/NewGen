# Arc Druid: verbatim V1 audit (Dec 18 2026)

**Status:** every V2 proposal in this folder is **REJECTED** (Francis, Dec 18). The only items that stand are the ones Francis picked himself (§4). This file quotes V1 word for word, gives the page for each quote, inventories every V1 technology, and lists each place the V2 work missed or contradicted V1.

**Pages read (on `main`).** Every V1 page that mentions Druid was found with `git grep -i druid`.

| Ref | Page |
|---|---|
| **[P1]** | `Intel/Eventide/GPU/Druid/index.html`: the Druid deep dive, read in full |
| **[P2]** | `Intel/Eventide/index.html`: hub, including Graphics Architecture, GPU Lineup, Display Engine, families and AFFINITY |
| **[P3]** | `Intel/Eventide/Technology/ThreadDirector/index.html` |
| **[P4]** | `Intel/Eventide/Technology/Sonoral/index.html` |
| **[P5]** | `Intel/Eventide/assets/tile-catalog.js` |
| **[P6]** | `Intel/Eventide/assets/tile-sizes.js` |
| **[P7]** | `Intel/Eventide/Family/{Atom500, AtomUltra500, Core500, CoreI500, CoreUltra500, CoreXeon500}/index.html` |
| **[P8]** | All 107 SKU pages, `Intel/Eventide/SKU/*/index.html`. Generated; the family pages win where they conflict (Francis, Dec 18) |

- The Elementalist, 2DKanvas and Display pages do not mention Druid.
- Partner-company lineage: none. V1 gives Druid a pure Intel Arc lineage: "Xe4 desktop architecture", against the predecessor "Panther Lake Arc B390".

---

## 1. V1 facts, verbatim

### 1.1 Identity and framing
| # | Quote | Ref |
|---|---|---|
| F1 | "Arc Druid · Xe4E Technology Showcase" / "Efficiency, redefined." | P1 hero |
| F2 | "Xe4E is not a cut-down Xe5. It is a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built. Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt. Every shader, every matrix unit, every ray tracing core is individually power-gated and clock-scaled for the workload at hand." | P1 hero |
| F3 | "Druid · Xe4E Architecture · Intel 06E · Efficiency LP iGPU" / "A purpose-built efficiency variant of the Xe4 desktop architecture, re-fabbed on Intel 06E." | P2 Graphics Architecture |
| F4 | "Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition." | P2 |
| F5 | "D-series carries Druid Xe4E for thermally-constrained LP mobile platforms." | P2 GPU Lineup |
| F6 | "The flagship Druid efficiency GPU. RTX 5060M-class raster at 22W peak. Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles, keeping the system responsive at near-zero power cost." | P2 D390 card |
| F7 | Tagline: "Always-on. Never asked to spin up anything else." Short: "The always-on low-power iGPU — a dedicated Xe4E tile capable of driving the full desktop and light 3D without ever waking a Compute Tile or Elementalist GPU tile." | P5 `druid` |
| F8 | "Arc® Druid is the low-power iGPU — a dedicated Xe4E tile capable of driving the full desktop and light 3D without ever spinning up a Compute Tile or an Elementalist GPU tile. On Core i500 it is the ONLY graphics on the package (no Elementalist); the F-suffix removes it entirely, requiring a discrete GPU." | P8, all 103 Druid SKUs |
| F9 | Function: "Always-on low-power 3D + desktop composition fallback" | P8 |

### 1.2 Xe4E core (Section 01)
| # | Quote | Ref |
|---|---|---|
| C1 | "Per-shader power gating is the defining microarchitectural innovation of the Xe4E core — a technique borrowed from CPU design and applied to GPU execution units for the first time in a production graphics processor." | P1 §01 |
| C2 | "Each EU (execution unit) within the Xe4E core has independent power-gate transistors that allow it to enter a deep sleep state within a single clock cycle, and wake within two cycles. The granularity is per-shader, not per-core — meaning that in a 14-core D390, the active shader count continuously adjusts to match the instantaneous workload, from a single EU to all 3,584." | P1 §01 |
| C3 | "Adaptive clock stepping complements per-shader gating with per-core frequency scaling at sub-millisecond granularity. … each Xe4E core independently selects from a 32-step frequency ladder based on real-time ALU utilization feedback. A core running at 15% occupancy drops to 800 MHz; the same core at 95% occupancy scales to 2.4 GHz — all within the same frame, with no driver intervention." | P1 §01 |
| C4 | "Adaptive clock stepping adjusts voltage-frequency per-core every 100μs." | P2 (says 100 µs; P1 says "sub-millisecond") |
| C5 | "The result is a GPU that sustains a 3W active power floor for lightweight 3D workloads — UI compositing in light games, hardware video decode overlay, Windows animation effects — while scaling to 22W only when the workload genuinely demands it." | P1 §01 |
| C6 | "The +58% performance-per-watt improvement over the prior Panther Lake Arc B390 is not achieved by clock speed or shader count increases, but by eliminating the wasted power that traditional GPU architectures burn on idle execution resources." | P1 §01 |
| C7 | Stats: "+58% PPW vs B390 (Panther Lake)", "3W sustained active floor", "per-shader power gating". Gen-on-gen: "Perf-per-watt +58%", "Active power floor −62%", "Shader utilization +40%" | P1 §01 |
| C8 | Key parameters: "Base architecture Xe4 (desktop variant)", "Process Intel 06E", "Power gating Per-shader EU (not per-core)", "Clock stepping 32-step adaptive ladder", "Min active 3W (single EU)", "Max active 22W (D390, full load)", "GPU-switch Safe (instant on/off)", "ISA compat Xe4 full backward compat" | P1 §01 |
| C9 | "Shader generation Xe4E · per-shader power gating · 3W floor"; P2 gen-on-gen: "Perf-per-watt +58%", "AI TOPS (always-on) +280%", "Active power floor −62%" | P2 |

### 1.3 XMX4E (Section 02)
| # | Quote | Ref |
|---|---|---|
| X1 | "XMX4E is the dedicated AI matrix accelerator embedded within the Xe4E GPU architecture … Real-time image upscaling, AI-driven video enhancement, diffusion model inference, frame generation, and per-pixel super-resolution … XMX4E provides that capability directly inside the LP GPU tile" | P1 §02 |
| X2 | "Native support for INT4, INT8, FP8, and BF16 … INT4 quantized models … delivering ~553 TOPS at the D390's 14-core configuration. This is not a theoretical peak … it is a sustained throughput figure measured under continuous inference load" | P1 §02 |
| X3 | "The LPNPU handles always-on ambient AI … The HNPU handles batch-mode and dedicated NPU inference: large model pipelines, **XeSS acceleration**, and sustained throughput workloads that leverage its 256 TOPS and 32 MB scratchpad. XMX4E fills the LP GPU tier — GPU-coupled inference that runs on the Druid tile alongside rendering and media decode, with direct access to on-die frame buffers. On configurations that pair Druid with an Elementalist iGPU, XMX5 operates in parallel … All four engines activate independently and can run simultaneously without contention." | P1 §02 |
| X4 | Stats: "~553 TOPS at D390 (INT4)", "GPU-coupled burst AI", "3-5W during inference"; gen-on-gen "AI TOPS (sustained) +280%", "Power during inference −45%", "GPU AI throughput New" | P1 §02 |
| X5 | Table: "INT4 Native (primary inference format)", "INT8 Native", "FP8 E4M3 / E5M2", "BF16 Native (fine-tuning support)", "Sustained power 3-5W during inference", "Activation On-demand (with LP GPU tile)", "Workload split Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)", "Framework DirectML / oneAPI / ONNX RT" | P1 §02 |
| X6 | "AI compute XMX4E · GPU-coupled · ~553 TOPS (D390)"; "XMX4E GPU matrix acceleration for high-throughput Windows AI workloads." | P2 |

### 1.4 RTU4 (Section 03)
| # | Quote | Ref |
|---|---|---|
| R1 | "RTU4 brings hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup. Previous LP iGPUs relied on shader-based (software) ray tracing, which consumed 5–10× the power of dedicated RT hardware" | P1 §03 |
| R2 | "The RTU4 design prioritizes quality-per-watt over raw throughput. It is not intended to compete with RTU5's multi-level BVH4 traversal for heavy RT workloads — that is Xe5's domain. Instead, RTU4 targets … ambient occlusion, soft shadows, single-bounce reflections, and area-light sampling for indoor scenes … at mobile TDPs (10–15W)" | P1 §03 |
| R3 | "RTU4 implements hardware-level area light importance sampling that produces equivalent shadow softness with 3–4× fewer rays per light" | P1 §03 |
| R4 | Stats: "HW BVH traversal (dedicated silicon)", "56 RTU4 units (D390)", "Area-light native sampling"; vs software RT: "RT rays/s at 10W +500%", "RT-enabled titles at LP 1st gen", "Shadow quality/ray +300%" | P1 §03 |
| R5 | Table: "BVH structure BVH2 (binary traversal)", "Fixed-function Full HW BVH traversal", "Target effects AO, soft shadows, reflections", "Light sampling Area-light importance (hardware)", "Power budget 10-15W RT active", "RT + raster fallback Hybrid pipeline", "API support DXR 1.2 / Vulkan RT 1.4", "vs software RT ~5-10× perf/W improvement" | P1 §03 |
| R6 | "RTU-shared time-slices the Druid GPU's RTU4 ray units between frame rendering and audio batches" … "On dual-GPU systems … the idle GPU's RTU4 units could absorb the acoustic workload … It ships nowhere … the iGPU's power-management ramps are tuned for burst rendering, not a hard 2.67 ms heartbeat, and holding it awake at audio cadence erases most of the power win." | P4 |

### 1.5 Intel 06E (Section 04)
| # | Quote | Ref |
|---|---|---|
| N1 | "Intel 06E is not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel … minimum leakage current, lowest operating voltage, and smallest power-per-transistor at moderate frequencies. The Xe4E core, the UHE Lunar Eclipse CPU core, the LPNPU, and the LP Island's supporting logic are all fabricated on 06E" | P1 §04 |
| N2 | "−35% power per transistor compared to Intel 04A at equivalent logic density … high-threshold-voltage (high-Vt) transistor variants, longer gate lengths where timing closure permits, and Intel's Adaptive Body Bias (ABB) … At standby, the 06E die achieves leakage current below TSMC N5" | P1 §04 |
| N3 | "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic." | P1 §04 |
| N4 | Stats: "−35% power vs 04A", "Always-on GPU-switch safe", "< N5 standby leakage"; gen-on-gen "Die area efficiency +20%"; table: "Vt variants Multi-Vt (high-Vt dominant)", "ABB Adaptive Body Bias", "Uses LP Island, Xe4E, LPNPU, UHE, LPE", "Cross-die bond FOveros 2.0 (no bridge chip)", "Standby draw <50mW (full Xe4E die)", "Co-designed with Intel 04A team" | P1 §04 |
| N5 | "Process Intel 06E · −35% power/transistor vs 04A"; hub node card: "Tiles built on 06E Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU" | P2 |
| N6 | Node "Intel 06E (0.6nm-class FinFlex GAA)" | P5, P8 |

### 1.6 Competitive cross-reference (P1, after §04)
| # | Quote |
|---|---|
| K1 | "D390 competes in the thin-and-light efficiency tier … every efficiency percentage stays tagged as its own vendor's within-family claim." |
| K2 | Table: AI "~553 TOPS XMX4E, GPU-coupled" vs "80 TOPS Hexagon NPU die" (Snapdragon X2 Elite Extreme) vs "~50 TOPS XDNA2 NPU, approx." (Strix); Hardware RT "RTU4 · dedicated HW BVH + area-light sampling" vs "none at this tier"; Raster target "RTX 5060M-class"; Efficiency "+58% PPW vs prior-gen B390 within-family" vs "2.3× PPW vs prior-gen X1 Elite Adreno"; Process "Intel 06E" vs "TSMC 3nm" vs "TSMC N4" |
| K3 | "D390 holds peak efficiency across a broad mid-power band before declining … Shapes are illustrative … not a measured overlay." |

### 1.7 Lineup
| # | Quote | Ref |
|---|---|---|
| L1 | D390: "Xe4E-cores 14 · 3,584 shaders", "XMX4E AI units 112 units · ~553 TOPS", "RTU4 ray trace units 56 units", "GPU boost clock 2.4 GHz", "TDP range 3W – 22W (adaptive)", "Target performance RTX 5060M equivalent", "PPW vs B390 +58% performance-per-watt", "Power states Standby · low-activity · full (no shutdown)", "API DirectX 13, Vulkan 1.4, OpenCL 3.1" | P2 |
| L2 | "Arc D-Series · Druid Xe4E · Eventide LP Mobile Lineup": **D380** "Druid · Xe4E · RTX 5050M tier", "Xe4E-cores 10", "Shaders 2,560", "XMX4E units 80 · ~395 TOPS", "RTU4 units 40", "TDP 2W – 15W", "Process Intel 06E"; **D310** "Druid · Xe4E · Budget Mobile", "Xe4E-cores 6", "Shaders 1,536", "XMX4E units 48 · ~237 TOPS", "RTU4 units 24", "TDP 1W – 8W" | P2 |
| L3 | SKU pages (generated): D310 7 cores/1,792/1.69 GHz; D330 10/2,560/1.75 GHz; D360 12/3,072/1.81 GHz; D390 14/3,584/1.87 GHz; Xeon "D390 LP" 12 or 14 cores; Atom Ultra P3 "D330" = 7 cores, P5 "D360" = 10, P7 "D390" = 12, P9 "D390" = 14. Every one: "DirectX 12 Ultimate (FL 12_1)", "Min 0.3W standby, max ~3W active". F SKUs (I3/I5/I7/I9 F): no Druid section. | P8 |
| L4 | Die size (authored estimate): "Arc Druid (LP iGPU, Xe4E). D390 (~14 Xe4E-cores) is the largest configured class — a small always-on tile." `DRUID_ANCHOR_NM = { w: 5000000, h: 4600000 }`; 06E density ×1.15 vs 04A. | P6 |

### 1.8 Placement, power states, scheduling
| # | Quote | Ref |
|---|---|---|
| S1 | "Arc® Druid is a physically separate tile from LP Island, fabricated alongside it on Intel 06E, in the same low-power cluster." / "Runs the entire desktop compositing and light-3D workload set at idle-adjacent power, so heavier GPU tiles (Elementalist) can stay fully power-gated." / "Scales in Xe4E-core count and boost clock by SKU tier, always present regardless of whether an Elementalist GPU tile is also on package." | P5 |
| S2 | LP Island: "Sits in a cluster of independent 06E/14A-E tiles (Arc Druid, BionzXR, LPNPU) that power up and down together but are physically separate dies." | P5 |
| S3 | Conflicting: "It bundles efficiency cores, the always-on Arc Druid iGPU, BionzXR media encode, and LPNPU inferencing into a single tile." | P8 (87 pages) |
| S4 | 2DKanvas: "Enables true zero-3D-GPU idle states: full desktop responsiveness with every Elementalist tile and Arc Druid completely powered off." | P5 |
| S5 | TD latency table: "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns Frame-end detection, display tile redirect"; "Full tile power-gate (FOveros 2.0) <1 µs Hardware rail cut; dark photonic links leak nothing" | P3 |
| S6 | "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives." | P3 GPU Channel |
| S7 | "Tile Sleep / Wake Orchestration · Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions. Dark fiber-optic links leak nothing while tiles sleep." | P3 |
| S8 | "True Tile Power-Cut · FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely … Off means off." | P3 |
| S9 | Supersaver day-in-the-life: "Compute tile, E1080s, and Druid all power-cut." Low-power affinity: "Gaming workload uses LPiGPU only (E1080s gated)". | P3 |
| S10 | "GPU/NPU Escalation · Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip." | P3 |
| S11 | XeAPO: "extends the same per-title profile system to GPU dispatch: Kachelraster bin size, VRS 3.0 aggressiveness, SBP / KPA cache-residency policy, and wavefront occupancy targets … not new hardware." MESH/BVH dispatch class: BVH build/refit routed to CPU cores. | P3 |
| S12 | AFFINITY Efficiency: "Arc Druid Ultra-low standby"; Supersaver: "All other tiles Full power-cut". | P2 |
| S13 | "During gaming, it [2DKR] renders all 2D overlays with zero GPU overhead, freeing the Arc Elementalist and Druid entirely for 3D workloads." | P2 |
| S14 | Display Engine: "unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR … Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU". SKU: "Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output — no MUX switching, no GPU-to-GPU frame copy". | P2, P8 |

### 1.9 Families (family pages win over SKU pages)
| Family | Verbatim | Ref |
|---|---|---|
| Atom 500 | "Arc® Druid LP iGPU + 2DKanvas frame-level routing"; "No Compute Tile, no Elementalist, and no Kache Kore"; "No HNPU"; "LPDDR6X primary memory — no ZAM, no DDR6"; hub card "Compact LPiGPU (Arc Druid) + 2DKR compositor", "LPDDR6X primary memory (8-24 GB)" | P7, P2 |
| Atom Ultra 500 | "Bigger Arc® Druid class than Atom 500 + 2DKanvas"; "No HNPU on this line"; "LPDDR6X primary memory, higher capacity than Atom 500"; hub "Bigger LPiGPU (Arc Druid) class + 2DKR", "(12-28 GB)" | P7, P2 |
| Core 500 | "Arc® Druid low-power iGPU + 2DKanvas compositor"; "No Compute Tile — LP Island only"; "HNPU present in a low-power configuration"; "Z-Angle Memory (ZAM), on-package, fanless" | P7 |
| Core i500 | "Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)"; "No Low Power Island"; "No NPU — HNPU and LPNPU both disabled"; "Conventional DDR6 — no Z-Angle Memory" | P7 |
| Core Ultra 500 | "Arc® Druid LP iGPU always present"; "HNPU up to 256 TOPS + LPNPU always-on"; "Z-Angle Memory + optional DDR6 expansion" | P7 |
| Core Xeon 500 | "Arc® Druid LP iGPU always present"; "HNPU 256 TOPS + LPNPU 88 TOPS" | P7 |
| Phone power (SKU only) | "Performance 3W Charger Sustained Max Turbo across all active tiles — UHE cores, Druid iGPU and the LPNPU boosted"; "Battery-life figures assume a representative 18.5Wh phone pack" | P8 |

---

## 2. V1 technology inventory: what V2 must carry

V2 documents must carry every V1 technology unless V2 explicitly replaces it. Status below is for the (rejected) V2 work. **All of these are now restored to V1 in V1-BASELINE.md** (coordinator, Dec 18), except where V1 clashes with a Francis pick (V1-BASELINE.md §2). "Missing" means the V2 docs did not write it in.

| V1 technology (ref) | Status in the V2 docs | What replaced it, if anything |
|---|---|---|
| Xe4E core, "efficiency variant of the Xe4 desktop architecture" (F2, C8) | Partly: identity line only, no core description | — (must be written in) |
| Per-shader EU power gating, 1-cycle sleep / 2-cycle wake (C1, C2) | **Missing** as a V1 item. D2 lane-group gating was added on top without restating it | D2 was proposed as finer than per-EU; it does not replace it |
| Adaptive clock stepping, per-core, 32-step ladder, 800 MHz–2.4 GHz, sub-ms / 100 µs (C3, C4) | **Contradicted**: D14 allowed whole-stack DVFS only; the ladder became "06E micro steps + D3" | D14 + micro-steps (rejected); V1 per-core independence was lost |
| 3 W sustained active floor, "Min active 3W (single EU)" (C5, C8) | **Contradicted** by D16 floor-then-cut to ~0.5 W and the full cut | D16 (rejected) |
| +58% PPW vs B390 (C6) | Replaced by the ~4.0× / ~3.4× figures (rejected) | — |
| "GPU-switch Safe (instant on/off)" (C8) | Missing | — |
| Xe4 full backward ISA compat (C8) | Kept in spirit ("Druid's ISA stays V1's"); Francis: own Xe4E ISA | — |
| XMX4E: INT4/INT8/FP8/BF16, ~553 TOPS sustained, 3–5 W, on-demand, DirectML/oneAPI/ONNX RT (X1–X6) | Partly: TOPS kept, units 112→160 (per-unit rate cut); formats, 3–5 W and framework list not written in | — |
| Four-engine AI split, XeSS on HNPU (X3, X5) | **Contradicted**: V2 placed XeSS (~0.80 ms) and frame gen on Druid without the V1 split | — |
| RTU4: HW BVH traversal, BVH2, area-light importance sampling (3–4× fewer rays), hybrid pipeline, DXR 1.2 / Vulkan RT 1.4, 10–15 W RT budget, 56 units (R1–R5) | **Contradicted**: D5 changed BVH2 → BVH8 (Elementalist V2's RTU5 width); D6 reservoir sampling moves ReSTIR, a V1 RTU5 feature, onto RTU4. Area-light sampling kept | D5/D6 (rejected) |
| RTU4 audio time-slicing for Sonoral, `.ablx` BLAS (R6) | **Missed**: never considered; D5 BVH8 would break the shared acoustic BLAS path | — |
| Intel 06E: −35% power vs 04A, high-Vt dominant, longer gates, ABB, < N5 standby leakage, shared upper metal pitch with 04A, FOveros 2.0 direct bond, standby <50 mW, +20% die area efficiency (N1–N6) | **Missing**: V2 used only the locked V2 node numbers (0.20 V floor, micro-steps) and never wrote in V1's 06E | — (must be written in alongside the V2 06E) |
| Always-on / "no shutdown" power states (F6, F7, L1, S12) vs power-cut (S4, S7–S9) | V2 followed Francis's ruling (cut when no 3D). V1 itself conflicts | Francis ruling stands |
| TD power-cut <1 µs, proactive LPNPU wake, Druid DVFS pre-scaled, Druid↔2DK swap 100–500 ns (S5–S7) | **Re-proposed / regressed**: D22 vsync pre-wake duplicates V1 proactive wake; D24 instant-on overlaps pre-scaled DVFS; D15 deep-cut wake 1.6–1.8 µs and cold wake 0.4–3.2 µs are slower than V1's "<1 µs" | — |
| XeAPO per-title GPU tuning, MESH/BVH dispatch class (S11) | Missing; D3 frame-deadline clocking overlaps it | — |
| Lineup D390 / D380 / D310 (14 / 10 / 6 cores) (L1, L2) | **Contradicted**: V2 default used the generator names D390/D360/D330/D310 and core counts 20/16/12/8; D380 dropped | — |
| D390 boost 2.4 GHz (L1) | Demoted to "boost on up to 8 cores"; 1.68 GHz lead | D10 (Francis favoured, still proposed) |
| RTX 5060M-class target, RTX 5050M tier (D380) (F6, L2) | Missing | — |
| DirectX 13, Vulkan 1.4, OpenCL 3.1 (L1) | Kept | — |
| Display: any GPU drives any display, Wallpaper Engine on LPiGPU (S14) | Missing as a V1 item | — |
| Placement: own tile in LP cluster, "power up and down together" (S1, S2) | Own tile kept; independent cut contradicts "together" | — |
| Competitive framing vs Snapdragon X2 / Strix, within-family claims (K1–K3) | Missing; V2 compared against B390 only | — |

---

## 3. Where the V2 work missed or contradicted V1

1. **Per-core DVFS lost.** V1: "each Xe4E core independently selects from a 32-step frequency ladder" (C3). D14 Stacked Islands allowed "whole-stack cut/DVFS only", which removes V1's defining per-core clocking.
2. **3 W floor overridden.** V1: "3W sustained active floor", "Min active 3W (single EU)" (C5, C8), plus the −62% stat. V2's 0.5 W floor-then-cut and full cut replaced it without naming it as a V1 item.
3. **Per-EU gating not written in.** V1's "defining microarchitectural innovation" (C1) never appears in the V2 docs as V1 tech; D2 was layered on top.
4. **V1 power-state machinery re-proposed.** D22 (vsync pre-wake) duplicates, and D24 (instant-on clock) overlaps, V1's "proactive wake from LPNPU predictions" and "Druid DVFS is pre-scaled before the next command buffer arrives" (S6, S7). The memory note already said never to re-propose this.
5. **Wake slower than V1.** V1: "Full tile power-gate (FOveros 2.0) <1 µs" (S5). V2 quoted deep-cut wake at 1.6–1.8 µs and cold wake at up to 3.2 µs.
6. **Lineup.** V1 hub lineup is D390/D380/D310 at 14/10/6 cores (L1, L2). V2 adopted the generator's D360/D330 and dropped D380. Round 19's "Atom 500 tops out at D360" also names a die that is not on the V1 lineup.
7. **RTU4 identity.** V1: "BVH2 (binary traversal)" and "not intended to compete with RTU5's multi-level BVH4 … that is Xe5's domain" (R2, R5). D5 (BVH8) and D6 (reservoir sampling, ReSTIR being a V1 RTU5 feature) push RTU4 into Xe5's role, which changes the tile's point.
8. **V1 wording called false.** v1-conflicts.md and the report said RTU4's "first time" claims "are false" and proposed reframing (R1, K2). That labels V1 product wording as broken.
9. **AI split ignored.** V1 puts "XeSS acceleration" on the HNPU and defines a four-engine split (X3, X5). V2 ran XeSS (~0.80 ms) and Xe-MFG on Druid without addressing the split.
10. **XMX4E per-unit rate.** V1: 112 units → ~553 TOPS. V2: 160 units → the same ~553 TOPS, a quiet ~30% per-unit cut. V1's formats, "3-5W during inference" and frameworks were not carried.
11. **06E V1 content absent.** None of V1's 06E technology (high-Vt, ABB, longer gates, < N5 leakage, shared metal pitch, <50 mW standby) is written into the V2 docs.
12. **Sonoral RTU4 path missed.** V1's RTU-shared audio time-slicing on Druid RTU4 (R6) was never considered.
13. **XeAPO overlap.** D3 frame-deadline clocking and the per-title tuning overlap V1's XeAPO (S11), which was never cited.
14. **Display, and competitive framing not carried.** S14 (any GPU, any display) and the Snapdragon/Strix cross-reference (K1–K3) are absent.
15. **"Power up and down together".** V1's LP cluster rule (S2) conflicts with V2's independent cut. Francis's ruling (cut when no 3D) covers the cut itself, but the conflict was never named.
16. **Positioning.** V1 targets "RTX 5060M-class" (F6). The V2 108 fps / 2.55× claims moved the positioning without saying so.
17. **Atom Ultra SKU core counts.** The SKU pages shift Atom Ultra's names: P3 "D330" has 7 cores, the same as A3's D310. Round 19 read the SKU names, not the core counts.
18. **V1 internal conflicts that must be resolved on V1 terms, not by V2 inventions:**
    - "Always-on … (no shutdown)" vs "all power-cut" (L1/F6 vs S9).
    - "Separate tile" vs "single tile" (S1 vs S3).
    - "Sub-millisecond" vs "every 100μs" (C3 vs C4).
    - "AI TOPS (sustained)" vs "(always-on)" +280% (X4 vs C9).
    - DX13 vs "DX12 Ultimate (FL 12_1)" (L1 vs L3).
    - 2.4 GHz vs 1.69–1.87 GHz (L1 vs L3).
    - "max ~3W active" vs "3W – 22W" (L3 vs L1).

## 4. What still stands (Francis's own picks)
- Druid keeps its own Xe4E ISA (Dec 17).
- Independent per-unit HWTD scheduling is V1 behaviour; it is never proposed.
- HWTD may cut Druid when there is no 3D; only 2DKR needs to run.
- Memory is not power-cut (L2 kept in retention).
- Druid : Elementalist = Lunar : Solar. Nothing may add latency. Never change the point of a tile.
- D10 "Go wide: 20 cores" was favoured by Francis on a card, but it is still a proposal and is now rejected with the rest unless he says otherwise.
- Atom/Atom Ultra: no ZAM, no Kache, no HNPU (V1 family pages).
- Nodes 04A/06E/14A-E/FOveros 2.0 and Elementalist V2 were locked. Per Francis (Dec 18), V1's node and core-architecture technology must now be written back into the docs (§2).
