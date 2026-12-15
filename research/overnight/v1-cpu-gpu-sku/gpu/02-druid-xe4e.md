# Dossier: Arc Druid (Xe4E), V1

Source: `Intel/Eventide/GPU/Druid/index.html` (main e240fba), verbatim `../verbatim/GPU_Druid.txt`. Overview Druid card + D-series lineup (see `00-arc-lineup.md`).

## 1. Framing (verbatim)

- Eyebrow "Arc Druid · Xe4E Technology Showcase"; headline "Efficiency, redefined."
- Lede: "Xe4E is not a cut-down Xe5. It is a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built. Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt."
- Sections: 01 "Xe4E Core" · 02 "XMX4E" · 03 "RTU4" · 04 "Intel 06E" · "Same tier. Different silicon categories." · "Where each part spends its watts."
- Overview card: "Intel® Arc · Eventide LP / Druid / Xe4E Architecture · Intel 06E · Efficiency LP iGPU"; D390 "Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles".

## 2. Xe4E core (L13–L68)

- "Per-shader power gating … a technique borrowed from CPU design and applied to GPU execution units for the first time in a production graphics processor."; EU sleeps "within a single clock cycle, and wake within two cycles"; "from a single EU to all 3,584".
- "Adaptive clock stepping … 32-step frequency ladder … A core running at 15% occupancy drops to 800 MHz; the same core at 95% occupancy scales to 2.4 GHz". Overview: "adjusts voltage-frequency per-core every 100μs".
- "sustains a 3W active power floor … scaling to 22W only when the workload genuinely demands it."
- Stats: "+58% PPW vs B390 (Panther Lake)" · "3W sustained active floor" · "per-shader power gating".
- Gen-on-gen vs PTL Arc B390: Perf-per-watt +58% · Active power floor −62% · Shader utilization +40%.
- Key Parameters: Base architecture Xe4 (desktop variant) · Process Intel 06E · Power gating Per-shader EU (not per-core) · Clock stepping 32-step adaptive ladder · Min active 3W (single EU) · Max active 22W (D390, full load) · GPU-switch Safe (instant on/off) · ISA compat Xe4 full backward compat.

## 3. XMX4E (L69–L127)

- INT4, INT8, FP8 (E4M3/E5M2), BF16; "INT4 quantized models — the dominant format for efficient edge AI in 2027"; "~553 TOPS at the D390's 14-core configuration. This is not a theoretical peak calculated from matrix unit count; it is a sustained throughput figure measured under continuous inference load".
- Four AI engines: LPNPU (always-on ambient), HNPU (batch, "256 TOPS and 32 MB scratchpad"), XMX4E (LP GPU tier), XMX5 (Elementalist configs). "All four engines activate independently and can run simultaneously without contention."
- Stats: "~553 TOPS at D390 (INT4)" · "GPU-coupled burst AI" · "3-5W during inference". Gen-on-gen vs PTL LP iGPU AI: AI TOPS (sustained) +280% · Power during inference −45% · GPU AI throughput New.
- Table: Peak ~553 TOPS (D390, INT4) · Sustained power 3-5W · Activation on-demand · "Workload split: Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)" · DirectML / oneAPI / ONNX RT.

## 4. RTU4 (L128–L181)

- "brings hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup. Previous LP iGPUs relied on shader-based (software) ray tracing, which consumed 5–10× the power".
- Targets AO, soft shadows, single-bounce reflections, area lights "at mobile TDPs (10–15W)"; area-light importance sampling "3–4× fewer rays per light".
- Stats: HW BVH · 56 RTU4 units (D390) · Area-light. Vs software RT on prior LP iGPUs: RT rays/s at 10W +500% · RT-enabled titles at LP "1st gen" · Shadow quality/ray +300%.
- Table: BVH2 (binary traversal) · full HW traversal · AO, soft shadows, reflections · area-light importance (hardware) · 10-15W RT active · hybrid pipeline · DXR 1.2 / Vulkan RT 1.4 · ~5-10× perf/W vs software RT.

## 5. Intel 06E (L182–L241)

- "not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel"; "−35% power per transistor compared to Intel 04A at equivalent logic density"; high-Vt, longer gates, ABB; "leakage current below TSMC N5 — a node two full generations older"; "share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic".
- Stats: −35% power vs 04A · Always-on GPU-switch safe · < N5 standby leakage. Vs 04A: Power per transistor −35% · Standby leakage < N5 · Die area efficiency +20%.
- Table: Efficiency-optimized · −35% per transistor · below TSMC N5 at standby · multi-Vt (high-Vt dominant) · ABB · Uses "LP Island, Xe4E, LPNPU, UHE, LPE" · shared upper pitch with 04A · "FOveros 2.0 (no bridge chip)" · Standby draw <50mW (full Xe4E die) · co-designed with Intel 04A team.

## 6. Cross-reference (L242–end, verbatim)

| Metric | D390 | Snapdragon X2 Elite Extreme | Strix Point/Halo-class |
|---|---|---|---|
| AI compute | ~553 TOPS (XMX4E, GPU-coupled) | 80 TOPS (Hexagon NPU die) | ~50 TOPS (XDNA2 NPU, approx.) |
| Hardware RT | RTU4 · dedicated HW BVH + area-light | none at this tier | none at this tier |
| Raster target | RTX 5060M-class | Integrated — not a discrete-GPU-class target | RDNA 3.5 iGPU · up to ~40 CUs |
| Efficiency claim | +58% PPW vs B390 (within-family) | 2.3× PPW vs X1 Elite Adreno (within-family) | vendor-specific |
| Process | Intel 06E | TSMC 3nm | TSMC N4 |
PPW curve: "shape-illustrative and share no measured axis"; "Not independently cross-benchmarked · shapes illustrative".

## 7. Inconsistencies

1. **Druid is Xe4E; Xe5 ISA compat**: Elementalist says "ISA compat Xe4E backwards" ✓ consistent.
2. **3W floor vs lineup**: D380 2–15W and D310 1–8W go below the "3W sustained active floor"/"Min active 3W (single EU)". Also "single EU at 3W" is odd (one EU of 3,584 drawing 3 W).
3. **RTU4 power 10–15W** while D390 max is 22W and D310 max is 8W (RT impossible on D310 by this budget?).
4. **"hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup" / "Previous LP iGPUs relied on shader-based (software) ray tracing"**: real Intel iGPUs (Meteor Lake Xe-LPG, Lunar Lake Xe2, Panther Lake Xe3) already have hardware RTUs. And B390 is the baseline the page compares against. Real-world error; flag.
5. **"Per-shader power gating … for the first time in a production graphics processor"**: unverified superlative; fine as product voice but see real-world.
6. **"no shutdown" power state** (overview D390) vs "GPU-switch Safe (instant on/off)" (page).
7. **D390 PPW bar** 2.56× vs "+58%" (see lineup dossier).
8. **Xe4 "desktop architecture"**: no Xe4 desktop product exists in V1; Xe4E is the only Xe4 mentioned.
9. **Four AI engines** in Druid page vs overview TD dispatch "AI TASK → HNPU/LPNPU" only; GNA 5.0 is a fifth AI block (overview) not mentioned.
10. **SKU Druid clocks (1.69–1.87 GHz)** vs 2.4 GHz D390.

## 8. Real-world notes

- Snapdragon X2 Elite Extreme NPU 80 TOPS ✓; Qualcomm claimed X2 Adreno ~2.3× PPW vs X1 ✓ (vendor claim).
- Strix Point XDNA2 50 TOPS ✓; Strix Halo Radeon 8060S has 40 CUs ✓.
- Intel LP iGPUs had hardware RT since Meteor Lake (Xe-LPG); Lunar Lake Xe2 and PTL Xe3 have RTUs. V1's "first time" claim is wrong in the real world.

## 9. Open questions

- Keep "first hardware RT on efficiency-class Intel GPUs" (contradicts real Meteor/Lunar/Panther Lake), or reframe as first on an *always-on 06E* GPU?
- Floor: 3W for D390 only, or 1–2W floors for lower parts (and fix the "3W sustained floor" wording)?
- Druid models D330/D360 used on SKUs: add to lineup?

## Addendum: sweep notes (Dec 15 night)

- The 553 TOPS is pitched as sustained, not peak: "it is a sustained throughput figure measured under continuous inference load with thermal steady-state power consumption" (L83–L84). Read with the stat "3-5W during inference", that implies ~110–185 INT4 TOPS/W sustained. This is a data point for the coordinator, not a ruling.
- Per-core DVFS ladder: 32 steps, 800 MHz at 15% occupancy → 2.4 GHz at 95% (L28–L30). This backs the SKU-clock reading in `gpu/07`.
- Four AI engines are named on this page: LPNPU (ambient), HNPU (batch, "256 TOPS and 32 MB scratchpad"), XMX4E (LP GPU tier), XMX5 (heavy, with Elementalist) (L85–L93). This is the clearest single statement of AI ownership in V1, and it's useful for M17 (XeSS owner).
