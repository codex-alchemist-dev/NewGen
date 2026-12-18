# Arc Druid: current baseline = V1 (restored Dec 18 2026)

Every V2 proposal is rejected. Wherever V2 changed V1 only by proposal, V1 is restored here. Quotes and refs ([P1]–[P8]) are from V1-AUDIT.md. This file makes no new proposals.

## 1. Restored V1 specification

**Identity.** Xe4E: "a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E". "Xe4E pursues the maximum useful work per milliwatt." [P1]

**Xe4E core** [P1 §01]
- **Per-shader EU power gating**: "independent power-gate transistors … deep sleep state within a single clock cycle, and wake within two cycles". The active shader count runs "from a single EU to all 3,584".
- **Per-core adaptive clock ladder**: "each Xe4E core independently selects from a 32-step frequency ladder based on real-time ALU utilization feedback". It runs from 800 MHz at 15% occupancy to 2.4 GHz at 95%, "all within the same frame, with no driver intervention". The update is "sub-millisecond" [P1] or "every 100μs" [P2].
- **Power range**: "3W sustained active floor", "Min active 3W (single EU)", "Max active 22W (D390, full load)". Gen-on-gen: "Active power floor −62%".
- **Efficiency**: "+58% performance-per-watt improvement over the prior Panther Lake Arc B390"; "Shader utilization +40%".
- **Other parameters**: "GPU-switch Safe (instant on/off)"; "ISA compat Xe4 full backward compat".

**XMX4E** [P1 §02]
- Formats: INT4 native (the primary inference format), INT8 native, FP8 E4M3/E5M2, BF16 native.
- Throughput: "~553 TOPS (D390, INT4)", sustained.
- Power and activation: "3-5W during inference"; "On-demand (with LP GPU tile)".
- Workload split: "Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)". XeSS acceleration is on the HNPU.
- Frameworks: DirectML, oneAPI, ONNX RT.

**RTU4, as V1 has it** [P1 §03]
- "BVH2 (binary traversal)", with "Full HW BVH traversal".
- "Area-light importance (hardware)": 3–4× fewer rays per light.
- Target effects: "AO, soft shadows, reflections"; "Hybrid pipeline".
- "Power budget 10-15W RT active"; API "DXR 1.2 / Vulkan RT 1.4".
- "Not intended to compete with RTU5's multi-level BVH4 … that is Xe5's domain."
- Units: 56 (D390), 40 (D380), 24 (D310).
- RTU4 ray units are time-sliced for Sonoral audio ("RTU-shared") [P4].

**Intel 06E (V1 technology, carried alongside the locked V2 node work)** [P1 §04, P2]
- "−35% power per transistor compared to Intel 04A at equivalent logic density".
- "high-threshold-voltage (high-Vt) transistor variants", "Multi-Vt (high-Vt dominant)"; "longer gate lengths where timing closure permits"; "Adaptive Body Bias (ABB)".
- "leakage current below TSMC N5" at standby; "Standby draw <50mW (full Xe4E die)"; "Die area efficiency +20%".
- "same metallization pitch in their upper interconnect layers" as 04A, giving a "Cross-die bond FOveros 2.0 (no bridge chip)".
- Uses: LP Island, Xe4E, LPNPU, UHE, LPE. "Co-designed with Intel 04A team". Node: "Intel 06E (0.6nm-class FinFlex GAA)" [P5].

**Lineup, V1 hub** [P2]

| | D390 | D380 | D310 |
|---|---|---|---|
| Tier | "RTX 5060M-class raster at 22W peak" | "RTX 5050M tier" | "Budget Mobile" |
| Xe4E cores / shaders | 14 / 3,584 | 10 / 2,560 | 6 / 1,536 |
| XMX4E units / TOPS | 112 / ~553 | 80 / ~395 | 48 / ~237 |
| RTU4 units | 56 | 40 | 24 |
| Boost clock | 2.4 GHz | — | — |
| TDP | 3W – 22W (adaptive) | 2W – 15W | 1W – 8W |
| Process | Intel 06E | Intel 06E | Intel 06E |

- D390 power states: "Standby · low-activity · full (no shutdown)".
- API: "DirectX 13, Vulkan 1.4, OpenCL 3.1".
- The generated SKU pages instead show D310/D330/D360/D390 at 7/10/12/14 cores, 1.69–1.87 GHz, "DirectX 12 Ultimate (FL 12_1)" and "max ~3W active" [P8]. The hub lineup above is the baseline.

**Placement and system**
- "a physically separate tile from LP Island, fabricated alongside it on Intel 06E, in the same low-power cluster" [P5]. The LP cluster tiles "power up and down together" [P5].
- Any GPU can drive any display through the Display Engine, e.g. "Wallpaper Engine on LPiGPU" [P2].
- 2DKR renders all 2D overlays during gaming [P2].
- Thread Director already provides [P3]:
  - "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns"
  - "Full tile power-gate (FOveros 2.0) <1 µs"
  - "proactive wake from LPNPU predictions"
  - "Druid DVFS is pre-scaled before the next command buffer arrives"
  - XeAPO per-title GPU tuning
  - GPU/NPU escalation
- Families: as quoted in V1-AUDIT.md §1.9. Atom and Atom Ultra have no ZAM, no Kache and no HNPU. Atom Ultra has the "Bigger Arc® Druid class".
- Competitive framing [P1]: D390 against the Snapdragon X2 Elite Extreme and Strix-class parts. Efficiency claims stay "within-family".

## 2. V1 clashes with Francis's own picks (for Francis; no recommendation)

| Francis's pick | V1 quote that clashes |
|---|---|
| HWTD cuts Druid whenever there is no 3D; only 2DKR needs to run (Dec 17) | "Power states Standby · low-activity · full (no shutdown)" [P2 D390]; "Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles" [P2]; "Always-on. Never asked to spin up anything else." [P5]; "Arc Druid Ultra-low standby" (AFFINITY Efficiency) [P2]; "Function: Always-on low-power 3D + desktop composition fallback" [P8]; LP cluster tiles "power up and down together" [P5]. (V1 also says "Druid all power-cut" in Supersaver [P3], and that 2DKR allows "Arc Druid completely powered off" [P5].) |
| D10 "Go wide: 20 cores" (card, Dec 17) | D390 "Xe4E-cores 14 · 3,584 shaders", "GPU boost clock 2.4 GHz" [P2]; "in a 14-core D390, the active shader count … from a single EU to all 3,584" [P1] |
| Druid keeps its own Xe4E ISA (Dec 17) | "ISA compat Xe4 full backward compat" [P1]. This may not be a clash: an own ISA can stay Xe4-compatible. Listed so it can be confirmed. |

Francis's other picks do not clash with V1: per-unit HWTD scheduling is V1 behaviour, memory is never power-cut, Lunar:Solar with no added latency, never change a tile's point, and no ZAM/Kache/HNPU on Atom.
