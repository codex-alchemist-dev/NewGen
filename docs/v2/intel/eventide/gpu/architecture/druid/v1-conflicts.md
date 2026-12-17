# Druid V1 conflicts and real-world checks (for the coordinator)

Every item was checked against the V1 source on main (paths in v1-framing.md) or a web source listed here. None of these is decided. They go to the coordinator, who brings any Francis question to him.

## A. V1 against V1

| # | Topic | Druid page / hub | Elsewhere in V1 | Note |
|---|---|---|---|---|
| A1 | Lineup | D390 / D380 / D310 = 14 / 10 / 6 cores (hub) | Generator and every SKU page: D310 / D330 / D360 / D390 = 7 / 10 / 12 / 14 cores | Elementalist V2 already uses the generator's four names for HK/HX hosts (sku-pass.md §6, coordinator ruling). D380 has no SKU host. |
| A2 | Boost clock | 2.4 GHz (D390, hub); ladder "800 MHz … 2.4 GHz" | Generator 1.69 / 1.75 / 1.81 / 1.87 GHz | Generator formula 1.6 + 0.03 × tier. |
| A3 | Power | D390 3–22 W; D380 2–15 W; D310 1–8 W; "3W sustained active floor" | Every SKU page: "Min 0.3W standby, max ~3W active" | SKU rows contradict both the 22 W peak and the 3 W floor. |
| A4 | API | DirectX 13, Vulkan 1.4, OpenCL 3.1 (hub D390) | Every SKU page: "DirectX 12 Ultimate (FL 12_1)" | DX12U is feature level 12_2, so "FL 12_1" is also wrong on its own. |
| A5 | Where Druid lives | "Druid tile", "LP GPU tile" (Druid page); X9 floorplan has a separate `druid` tile | SKU pages: LP Island "bundles … the always-on Arc Druid iGPU … into a single tile" | Core i500 has "No Low Power Island" but carries Druid, so the bundled reading fails on i500. |
| A6 | Core Ultra hosts | Family page: "Arc® Druid LP iGPU always present" | V2 (sku-pass.md §6, Francis direction Dec 17): U / H / V carry Elementalist only; HK / HX keep Druid | V2 direction supersedes; Druid page and family page text need the matching edit later. |
| A7 | Clock control cadence | "sub-millisecond", "32-step frequency ladder" (Druid page); "every 100μs" (hub) | Approved 06E/04A micro steps (FRANCIS-DECISIONS, Dec 17): ~1 MHz clock, ~1–2 mV, ~10 mA per island | Not a contradiction in V1 itself, but V1's 32-step ladder is now far coarser than the approved node feature. |
| A8 | Druid page names RTU5 traversal | "RTU5's multi-level BVH4 traversal" | Elementalist V2 (locked): BVH8 + oriented boxes | Already listed in elementalist/v1-reconcile.md. |
| A9 | ISA | "ISA compat Xe4 full backward compat"; "Xe4E is not a cut-down Xe5" | Elementalist V2 (shader-compile.md item 4, kept): "Xe5 is Xe4E backward compatible, so one binary serves both GPUs" | Backward compatibility runs one way: Xe5 runs Xe4E code. One binary for both only works if Druid also runs Xe5 code. Resolved by Francis (Dec 17): Druid keeps its own Xe4E instruction set. |

## B. V1 against the real world (web-checked Dec 17 2026)

| # | V1 claim | Real world | Source |
|---|---|---|---|
| B1 | "RTU4 brings hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup. Previous LP iGPUs relied on shader-based (software) ray tracing" | Lunar Lake Arc 140V (Xe2, 8 cores) and Panther Lake Arc B390 (Xe3, 12 cores) both have one RT unit per Xe core. | Tom's Hardware, Xe3 architecture article (one RTU per Xe core, same as Xe2); cpu-monkey Arc B390 page |
| B2 | Cross-reference: Snapdragon X2 and Strix "Hardware RT: none at this tier" | Adreno X2: "four raytracing units" per render slice, 4 slices. RDNA 3.5 has ray accelerators per CU. | Notebookcheck, Adreno X2 first-party benchmarks |
| B3 | "RT-enabled titles at LP: 1st gen" | Same as B1. | — |
| B4 | Per-shader gating "applied to GPU execution units for the first time in a production graphics processor" | No shipping GPU is documented with per-EU gating at 1-cycle sleep; research exists (Warped Gates, MICRO 2013). Claim can stand as a product first. | microarch.org MICRO-46 paper 2a4 |
| B5 | +58% PPW vs B390 | B390: 1,536 shaders (128 per Xe3 core), 2.5 GHz → ~7.7 FP32 TFLOPS, ~120 XMX TOPS. D390 V1: 3,584 shaders × 2.4 GHz → ~17.2 TFLOPS at 22 W peak. If both figures hold, PPW gain is about 2× or more, so V1's +58% is understated, not overstated. Needs the coordinator's physics check. | cpu-monkey Arc B390; Tom's Hardware Xe3 |
| B6 | "RTX 5060M" | NVIDIA's name is "GeForce RTX 5060 Laptop GPU". Product-voice wording question only. | — |

## C. Arithmetic checks (mine, for the coordinator to verify)

- XMX4E: 553 TOPS / (112 units × 2.4 GHz) ≈ 2,057 INT4 ops per clock per unit. Xe2 XMX ≈ 512 INT8 ops per clock per engine (Lunar Lake 67 TOPS / 64 engines / 2.05 GHz), so 1,024 INT4. XMX4E is about 2× an Xe2 engine per clock at INT4.
- D390 shaders per core: 3,584 / 14 = 256 (generator comment agrees: "Xe4E is 256 shaders/core").
- D310 core count: generator round(4 + 1.1 × 3) = 7; hub says 6.

Sources:
- https://www.tomshardware.com/pc-components/gpus/intels-xe3-graphics-architecture-breaks-cover-panther-lakes-12-xe-core-igpu-promises-50-percent-better-performance-than-lunar-lake
- https://www.cpu-monkey.com/en/igpu-intel_arc_b390
- https://www.notebookcheck.net/Adreno-X2-Snapdragon-X2-Elite-GPU-shines-in-first-party-benchmarks.1166512.0.html
- https://www.microarch.org/micro46/files/paper2a4.html

| A10 | Druid power states | Hub D390: "Standby · low-activity · full (no shutdown)" | ThreadDirector: Supersaver "Compute tile, E1080s, and Druid all power-cut" | **Resolved (Francis, Dec 17):** HWTD may power-cut Druid whenever no 3D work is queued; "no shutdown" means never forced off while it has work. |
