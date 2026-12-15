# V1 innovation inventory: hub and tile pages

Overnight research (not V2). Every named technology or innovation that the V1 Eventide hub, tile, core, GPU and technology pages already claim, so nobody re-proposes something V1 has. Nothing here is decided or proposed; it is a list of what V1 says.

**How to use it:** before proposing anything for Eventide, search this file for the idea. If V1 has it, the proposal is an *extension* of a V1 item, and should say so.

## Columns

- **Claim:** V1's own words, checked by script against the page text (every fragment matches). Notes in brackets, such as (hero stat), are mine and say where on the page the words sit. Some pages quote the bond as "Foveros 2.0"; that is kept verbatim.
- **Source:** the V1 page (`Intel/Eventide/...`) or `tile-catalog.js`.
- **Precedent:** the nearest real-world thing, from my knowledge plus the earlier web passes (SPECULATION-LOOP-2, COMPETITOR-2028). It is a pointer, not a full citation. "none known (V1 first)" means I know of no shipping or published equivalent.
- **Extended by:** proposals in the other overnight folders that build on this item. TT = `research-overnight/tile-tech/INDEX.md` IDs, MT = `research-overnight/missing-tiles/04-RANKED-SHORTLIST.md` IDs. Blank = no proposal touches it yet.

## Summary

**Web check (Round 18):** the 23 "no precedent" items were checked in [FIRSTS-CHECK](FIRSTS-CHECK.md). 6 hold as firsts, 8 are firsts in form, 4 have real precedent (V1 extends them), and 5 are names or terms. The precedent cells below are updated and marked [web-checked].


- **196 items** across 24 groups.
- **23 items have no known real-world precedent** (V1 firsts): Photonic Ray Mesh (multi-tile RT), Effective 10 GHz in 8–40 ms bursts, Latency-ranked ring placement of tiles, Kache Kore Prune Array (near-memory RT pruning), Sixth GPU-coupled dispatch class for RT/BVH, LPNPU / GNA co-pilot prediction, Predictive core preparation, GPU / network / power channels ("Seeing The Future"), V8 HyperBOOST sequencer, 0.5 W – 2,000 W envelope, Smoothness-first arbitration, Raster compounding, Silhouette Fixed Resolver, Hardware-level API routing (DWM/DComp to 2DKR), HNPU × XeSS 5.0 co-execution, Hardware Thread Director co-pilot, Binaural Divergence Unit, Acoustic BLAS, 0.0% GPU frame cost, Sonoral design debts published, 94% lower power vs software, Intel Need Technologies collaboration, EGP path for Alloy OS.
- **85 items are extended by tile-tech proposals** and **13 by missing-tiles proposals**. I mapped the proposals that their own indexes mark as extending V1. Proposals those indexes mark as "New" do not appear here, because V1 has nothing they extend.
- **Not extended by anything yet:** 104 items. These are fully covered by V1 as written.

## Nodes (5)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Intel 04A half-nanometer node | Half-Nanometer Performance Node: The most advanced transistor node Intel has ever mass-produced | `Intel/Eventide/ (hub)` | Intel 14A/A10 roadmap; imec A2-A5 roadmap |  |
| 2 | GaNSi transistor (04A) | GaNSi advantage: Thermal conductivity 3× Si, near-zero tunnelling at sub-0.5nm | `Intel/Eventide/ (hub)` | GaN-on-Si power/RF devices; no logic GaNSi node yet |  |
| 3 | Intel 06E efficiency-first node | Efficiency-First Node: Ground-up design for Performance Per Watt, not raw clocks | `Intel/Eventide/ (hub)` | Intel 18A-PT/LP variants; TSMC N2P low-power flavours |  |
| 4 | Intel 14A-E extended mature node | Extended Mature Node: Battle-proven 14A for cost-optimal, reliable ancillary tiles | `Intel/Eventide/ (hub)` | Intel 14A-E (real, announced 2025) |  |
| 5 | PowerVia backside power on 04A | Power delivery: PowerVia 2.0 backside PDN + Hybrid Bonding | `Intel/Eventide/ (hub)` | Intel PowerVia (18A, shipping 2025) | TT R4-5 |

## FOveros 2.0 (8)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | FiberOptic-VEROS photonic interconnect | FiberOptic-VEROS Photonic Interconnect: World-first photonic tile interconnect in a consumer package | `Intel/Eventide/ (hub)` | Lightmatter Passage M1000/L200; Ayar Labs TeraPHY | TT F1-F5; MT C3 |
| 2 | 448 Tbps tile-to-tile photonic bandwidth | The result: 448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain | `Intel/Eventide/ (hub)` | Passage M1000 114 Tbps | TT F1 |
| 3 | ~0.08 pJ/bit signal power | 0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth Modulation PAM-8 silicon photonic ring modulators; 1310nm wavelength Electrical fallback Hybrid copper+photonic; copper used for low-latency control paths GPU multi-tile sync Enables 4× E1080 tiles to present as … | `Intel/Eventide/ (hub)` | Lightmatter/Ayar ~1-5 pJ/bit 2025-26; comb MRA-MZM 10 fJ/bit lab | TT F1 |
| 4 | Electrical fallback path | Electrical fallback: Hybrid copper+photonic; copper used for low-latency control paths | `Intel/Eventide/ (hub)` | Copper Foveros/EMIB | TT A3' |
| 5 | Multi-tile GPU unification over photonics | On multi-tile SKUs, up to four Elementalist tiles are stitched into a single logical render device over the FOveros 2.0 photonic interconnect — invisible to the OS and to games. | `tile-catalog.js` | Apple UltraFusion; AMD MI300 Infinity Fabric | TT E1 |
| 6 | Photonic Ray Mesh (multi-tile RT) | Residency and the Photonic Ray Mesh — keeping the intersection hardware at peak. Motion vectors, GI probe evaluation, contact shadows and multi-bounce proxy rays each run on a dedicated fixed-resolver, moving closed-form math out of shader code and into silicon. | `Intel/Eventide/GPU/Elementalist/` | none found (V1 first) [web-checked] |  |
| 7 | Sub-2 ns tile-to-tile latency | on-package silicon photonic waveguides to deliver sub-2-nanosecond tile-to-tile latency at over 3.2 TB/s aggregate bisection bandwidth. The operating system and application see one GPU, one memory space, one command queue. Shader work distribution across tiles, | `Intel/Eventide/GPU/Elementalist/` | UCIe ~2 ns class die-to-die |  |
| 8 | SoRT hybrid-bonded on Klangkerne at 0.4 µm pitch | s base die, bonded at 0.4µm pitch — for scheduling purposes, Foveros 2.0 makes the two dies effectively one. | `tile-catalog.js` | Intel Foveros Direct (~9 µm → 3 µm roadmap); TSMC SoIC |  |

## Compute (18)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Solar Eclipse UHP core | Solar Eclipse (UHP) is the flagship single-thread core, home to V8 HyperBOOST | `tile-catalog.js` | Intel P-core lineage (Lion Cove, Cougar Cove) | TT A1-A3 |
| 2 | V8 HyperBOOST (Mustang firing order 1-4-6-3-8-5-7-2) | Solar Eclipse (UHP) is the flagship single-thread core, home to V8 HyperBOOST — all 8 UHP cores firing in a Ford Mustang V8-inspired offset sequence (1-4-6-3-8-5-7-2) to sustain an effective 10 GHz across 8–40ms burst windows. Unleashed AFFINITY™ only; auto-disabled on battery. | `tile-catalog.js` | Intel Turbo Boost Max 3.0 favoured cores; activity migration research | TT A1, A2, R2-CPU-1 |
| 3 | Effective 10 GHz in 8–40 ms bursts | Solar Eclipse (UHP) is the flagship single-thread core, home to V8 HyperBOOST — all 8 UHP cores firing in a Ford Mustang V8-inspired offset sequence (1-4-6-3-8-5-7-2) to sustain an effective 10 GHz across 8–40ms burst windows. Unleashed AFFINITY™ only; auto-disabled on battery. | `tile-catalog.js` | first in form; lineage: activity migration (MIT 2003), computational sprinting (2012) [web-checked] | TT A1 |
| 4 | Turbo Boost Max 5.0 telemetry | TBM 5.0 Telemetry: Per-core voltage-frequency profiling in real time. V8 burst windows modulated before thermal ceilings are reached. | `Intel/Eventide/CPU/SolarEclipse/` | Intel Turbo Boost Max 3.0 | MT A3 |
| 5 | No SMT by design on UHP | Hyper-Threading is absent from the UHP core. This is not a cost cut — it is an architectural necessity. | `Intel/Eventide/CPU/SolarEclipse/` | Lion Cove drops HT (2024) |  |
| 6 | 8-wide decode front-end | 8-Wide Decode Front-End: V8 HyperBOOST · Exclusive | `Intel/Eventide/CPU/SolarEclipse/` | Apple Firestorm 8-wide; Lion Cove 8-wide |  |
| 7 | 96 KB L0 extra-LLC | The L0 extra-LLC, sitting between L1 and the private 4 MB L2, acts as a second-level instruction buffer that keeps the front-end fed at maximum decode rate across longer code paths. | `Intel/Eventide/CPU/SolarEclipse/` | Lion Cove 48 KB L0 D-cache |  |
| 8 | 4 MB private L2 per UHP core | The L0 extra-LLC, sitting between L1 and the private 4 MB L2, acts as a second-level instruction buffer that keeps the front-end fed at maximum decode rate across longer code paths. | `Intel/Eventide/CPU/SolarEclipse/` | Lion Cove 2.5-3 MB L2 |  |
| 9 | Sunset Cove DP core | The Sunset Cove is also the core that makes one of the most architecturally significant reversals in recent Intel history: | `Intel/Eventide/CPU/SunsetCove/` | Intel P-core with HT (Raptor Cove) | TT B1-B3 |
| 10 | P-SMT, dual disjoint-port SMT | The 20-port execution array is the physical implementation of the P-SMT promise. | `Intel/Eventide/CPU/SunsetCove/` | Intel Hyper-Threading; IBM POWER SMT8 | TT B1 |
| 11 | 720-entry reorder buffer | 720-entry Reorder Buffer — is the other key enabler. | `Intel/Eventide/CPU/SunsetCove/` | Lion Cove 576 entries; Apple M-series ~630+ | TT B3 |
| 12 | AMX + AVX-512 full width on DP | AMX + AVX-512 Full Width — Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units. | `Intel/Eventide/CPU/SunsetCove/` | Intel Sapphire Rapids AMX |  |
| 13 | Venusmont SPE core | The Venusmont SPE — Spammable Performance E-Core — is a paradigm shift in x86 density, bringing server-class thread counts to a mobile chassis by stacking extreme core density on Intel 04A with full AVX-512 and VNNI2 support intact. | `Intel/Eventide/CPU/Venusmont/` | Intel Skymont/Darkmont E-cores | TT C1, C2 |
| 14 | 9-SPE cluster topology | 9-SPE cluster topology: is the organizational unit above the individual core. Nine SPE cores share a | `Intel/Eventide/CPU/Venusmont/` | 4-core E-core clusters (Gracemont+) |  |
| 15 | 288+ simultaneous hardware threads | 288+ simultaneous hardware threads — — a thread count that, in prior generations, required enterprise multi-socket server configurations. | `Intel/Eventide/CPU/Venusmont/` | Xeon 6900E 288 E-cores |  |
| 16 | Full-width AVX-512 + VNNI2 on an E-core | AVX-512 + VNNI2 Full Width: 4-Wide Decode · Area-Optimized | `Intel/Eventide/CPU/Venusmont/` | AVX10.2 on E-cores (announced) |  |
| 17 | Fine power gating per SPE | Fine Power Gating — Per-core <1ns gate transition. | `Intel/Eventide/CPU/Venusmont/` | per-core power gating (Intel C6) |  |
| 18 | 24 MB per-tile shared L3 | All three core types share a per-tile 24MB L3 slice and are scheduled as one fabric by the dedicated Thread Director tile. | `tile-catalog.js` | Intel ring L3 |  |

## LP Island (12)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Lunar Eclipse UHE core | The 6-wide decode front-end of the Lunar Eclipse is a deliberate balance point. | `Intel/Eventide/CPU/LunarEclipse/` | Lunar Lake Skymont LP-E | TT D1, D2 |
| 2 | Resonant clock mesh | resonant clock mesh — is a key enabling technology at the circuit level. | `Intel/Eventide/CPU/LunarEclipse/` | AMD Piledriver resonant clock mesh (2012) |  |
| 3 | Multi-Vt adaptive body biasing | Multi-Vt adaptive body biasing (ABB) — provides per-cluster dynamic leakage control. | `Intel/Eventide/CPU/LunarEclipse/` | FD-SOI body bias; Intel ABB research |  |
| 4 | Per-cluster granular DVFS | per-cluster granular DVFS — (Dynamic Voltage and Frequency Scaling) operates at a finer granularity than previous-generation efficiency cores. | `Intel/Eventide/CPU/LunarEclipse/` | Arm DynamIQ per-cluster DVFS | TT D2 |
| 5 | Sub-nanosecond power gating | Sub-Nanosecond Power Gating — <1ns clock-gate and power-gate transitions. | `Intel/Eventide/CPU/LunarEclipse/` | fine-grain power gating research |  |
| 6 | ≥ PTL P-core ST at E-core power | Last-generation P-core performance. | `Intel/Eventide/CPU/LunarEclipse/` | Apple E-cores; Skymont ≈ Raptor Cove IPC |  |
| 7 | Darkmont LPE core (PTL E-core rebin) | Based on the proven Panther Lake E-core architecture, Darkmont is rebinned onto Intel 06E with a | `Intel/Eventide/CPU/Darkmont/` | Intel Darkmont (Panther Lake) | TT E1 |
| 8 | −80 mV factory undervolt bin | −80mV Factory Undervolt — Certified voltage reduction on every Darkmont core. | `Intel/Eventide/CPU/Darkmont/` | binning/AVS (Intel, Apple) | TT E1 |
| 9 | Sub-µW idle per cluster | Sub-µW Idle Per Cluster: Power-gated clusters draw sub-microwatt leakage. Entire LPE island idles below measurable thresholds during deep sleep. | `Intel/Eventide/CPU/Darkmont/` | deep C-states (C10) |  |
| 10 | Lowest power x86 core in production | LOWEST POWER x86 CORE IN PRODUCTION (page eyebrow) | `Intel/Eventide/CPU/Darkmont/` | Lunar Lake LP-E |  |
| 11 | CET shadow stack on LP cores | CET Shadow Stack — Control-flow Enforcement Technology active on UHE. | `Intel/Eventide/CPU/LunarEclipse/` | Intel CET (Tiger Lake+) |  |
| 12 | LP Island present on every SKU | The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down. | `tile-catalog.js` | Meteor Lake SoC tile LP-E | MT A2 |

## Kache Kore (8)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Kache Kore 4 GB bLLC | beyond-Last-Level Cache: tile built on Intel 04A, directly connected | `Intel/Eventide/ (hub)` | AMD 3D V-Cache 64-192 MB; Nova Lake bLLC (reported) | TT K1-K6; MT C1 |
| 2 | "Cache-latency DRAM" framing | 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets. | `Intel/Eventide/ (hub)` | Intel Crystal Well eDRAM L4 (2013) | TT K5, K6 |
| 3 | Central placement, every tile attaches directly | Kache Kore sits at the physical center of the Eventide package. Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile. | `tile-catalog.js` | AMD MI300 IOD; Intel Adamantine base-die cache patents |  |
| 4 | Latency-ranked ring placement of tiles | lacement on the package is not arbitrary: tiles that are most latency-sensitive to Kache Kore (Compute, LP Island, HNPU, ZAM) sit in the innermost ring around it. Tiles with looser latency budgets (wireless, camera, security, display) sit in the outer ring, furthest from the … | `tile-catalog.js` | none found (first as stated principle) [web-checked] |  |
| 5 | ~8 ns Kache Kore latency | ~8 ns Kache Kore Latency (hero stat) | `Intel/Eventide/Tile/ZAM/` | L3 ~10 ns class |  |
| 6 | Shared CPU/GPU/NPU zero-copy cache | Shared across CPU, GPU and NPU tiles simultaneously, letting a texture written by a GPU tile or an activation written by HNPU be read by a Compute Tile without leaving the cache hierarchy. | `tile-catalog.js` | Apple SLC; AMD Infinity Cache | TT K2 |
| 7 | Kache Kore Prune Array (near-memory RT pruning) | instead — the Symbiotic BVH Pipeline, the Kache Kore Prune Array, Persistent Hierarchy Residency and the Photonic Ray Mesh — keeping the intersection hardware at peak. Motion vectors, GI probe evaluation, contact shadows and multi-bounce proxy rays each run on a | `Intel/Eventide/GPU/Elementalist/` | none found (V1 first); nearest: TTP RT prefetcher 2026 [web-checked] |  |
| 8 | How Intel Beats x3D | How Intel Beats x3D: AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — | `Intel/Eventide/ (hub)` | AMD 3D V-Cache |  |

## Thread Director (15)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Dedicated Thread Director tile | Dedicated Scheduler Silicon · Hardware Thread Director · AFFINITY™ | `Intel/Eventide/Technology/ThreadDirector/` | Intel Thread Director (Alder Lake, in-core) | TT T1-T4 |
| 2 | Sub-100 ns hardware dispatch | Sub-100ns Dispatch Advantage: Pre-staging eliminates OS scheduler latency entirely | `Intel/Eventide/Technology/ThreadDirector/` | OS scheduler tick 1-15 ms | TT T2 |
| 3 | 5-class core arbitration | 5-Class Core Arbitration: Real-time selection between UHP, DP, SPE, UHE, and LPE based on workload profile, thermal | `Intel/Eventide/Technology/ThreadDirector/` | ITD classes 0-3 |  |
| 4 | Sixth GPU-coupled dispatch class for RT/BVH | Hardware-native 5-class core scheduling (UHP/DP/SPE/UHE/LPE) plus a sixth GPU-coupled dispatch class for RT/BVH work. | `tile-catalog.js` | none found (V1 first) [web-checked] |  |
| 5 | BVH top-tree rebuild on CPU cores | Top-Tree Rebuild / Resort: Gates RTU5 dispatch — wants IPC and clock, not core count. Routed to | `Intel/Eventide/Technology/ThreadDirector/` | CPU BVH builders (Embree) |  |
| 6 | Leaf-level bounding-box refit | Leaf-Level Bounding-Box Refit: Thousands of independent per-object updates for skinned / deforming geometry — no single leaf | `Intel/Eventide/Technology/ThreadDirector/` | BVH refit (DXR/Vulkan update) |  |
| 7 | LPNPU / GNA co-pilot prediction | LPNPU / GNA Prediction: The LPNPU co-pilot runs Intel's on-chip workload prediction model; the GNA continuously | `Intel/Eventide/Technology/ThreadDirector/` | first in form; lineage: Lunar Lake ML-based workload classification [web-checked] | TT T1 |
| 8 | Thermal Monitor Mesh | Thermal Monitor Mesh: LPNPU Co-Pilot · GNA Assist | `Intel/Eventide/Technology/ThreadDirector/` | Intel DTS sensors | TT T4 |
| 9 | Thermal Foresight | Thermal Foresight: Avoids violations through prediction, not reaction | `Intel/Eventide/Technology/ThreadDirector/` | model-predictive thermal control research | TT T4 |
| 10 | Predictive core preparation | Predictive Core Preparation: Frequency and voltage targets set before the thread arrives | `Intel/Eventide/Technology/ThreadDirector/` | precedent: Lunar Lake ML frequency control, Apple CLPC (V1 extends) [web-checked] |  |
| 11 | GPU / network / power channels ("Seeing The Future") | independent prediction channels — so cores are awake, scaled, and cache-warm the moment work lands. | `Intel/Eventide/Technology/ThreadDirector/` | first in form; lineage: Apple CLPC deadline control [web-checked] |  |
| 12 | V8 HyperBOOST sequencer | Director targets UHP for burst compute, game physics, and V8 HyperBOOST sequencing. | `Intel/Eventide/Technology/ThreadDirector/` | none found (V1 first) [web-checked] | TT A1 |
| 13 | GPU/NPU escalation ladder | Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, | `Intel/Eventide/Technology/ThreadDirector/` | Windows NPU/GPU offload (DirectML) |  |
| 14 | Tile sleep / wake orchestration | Tile Sleep / Wake Orchestration: Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions. | `Intel/Eventide/Technology/ThreadDirector/` | Intel PUnit; AMD SMU | MT C7 |
| 15 | System quiescence ("The OS Stops Ticking") | The OS Stops Ticking: On NewGen's custom OS, the kernel itself goes fully tickless: between events the system | `Intel/Eventide/Technology/ThreadDirector/` | tickless kernels (NO_HZ) | TT R4-4 |

## AFFINITY (7)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | System AFFINITY™ hardware-enforced power identity | The active power identity is enforced in silicon: wake vetoes, envelope caps, and profile … | `Intel/Eventide/Technology/ThreadDirector/` | Windows power modes; Apple Low Power Mode | TT A1'-A3' |
| 2 | Four profiles Supersaver/Casual/Performance/Unleashed | Battery · Supersaver 0.8W / Battery · Casual / Adapter · Performance / Dock · Unleashed (profile cards) | `Intel/Eventide/Technology/ThreadDirector/` | OEM power profiles |  |
| 3 | 0.5 W – 2,000 W envelope | Up to 2,000W envelope: Specialized cooling + power-delivery dock: V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed — | `Intel/Eventide/ (hub)` | none found (V1 first) [web-checked] | TT R4-5 |
| 4 | True tile power-cut | True Tile Power-Cut: FOveros 2.0 doesn't clock-gate idle tiles — it | `Intel/Eventide/Technology/ThreadDirector/` | Meteor Lake compute-tile power-off | MT C7 |
| 5 | Refresh On Demand (0 Hz between changes) | Refresh On Demand: The display pipeline drops below the industry's 1Hz floor — to | `Intel/Eventide/Technology/ThreadDirector/` | PSR/PSR2, LTPO 1 Hz panels |  |
| 6 | Smoothness-first arbitration | Smoothness-First Arbitration: Under any envelope, UI threads outrank everything. 2D Kanvas composites scrolling while | `Intel/Eventide/Technology/ThreadDirector/` | precedent: Android ADPF, Apple CLPC (V1 extends in hardware) [web-checked] | TT A1' |
| 7 | V8 HyperBOOST needs external PSU + cooler | External PSU + Cooler Required: Inspired by the iconic firing order of a V8 engine — the same offset cylinder ignition sequence | `Intel/Eventide/CPU/SolarEclipse/` | desktop-replacement docks | TT R4-5 |

## Elementalist (20)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Xe5 core | 512-shader Xe5 cores | `Intel/Eventide/GPU/Elementalist/` | Intel Xe2/Xe3 (Battlemage, Celestial) |  |
| 2 | Native FP64 | The same 2048-bit unit that delivers native FP64. | `Intel/Eventide/GPU/Elementalist/` | data-center GPUs (MI300, H100) |  |
| 3 | XeAVX-2048 vector ISA | with out-of-order wave dispatch and the XeAVX-2048 vector ISA. | `Intel/Eventide/GPU/Elementalist/` | SVE2 scalable vectors; GPU SIMD |  |
| 4 | Kachelraster tile-based binning rasterizer | Kachelraster Engine: The Kachelraster Engine bins geometry into 64×64px tiles and culls overdraw | `Intel/Eventide/GPU/Elementalist/` | TBDR (PowerVR, Apple), NVIDIA tiled caching | TT D1' |
| 5 | Feingeometrie engine | Feingeometrie Engine: The Feingeometrie Engine clusters micro-triangles roughly | `Intel/Eventide/GPU/Elementalist/` | mesh shaders; Nanite-style micro-geometry |  |
| 6 | VRS 3.0 | VRS 3.0: VRS 3.0 varies shading rate from 1×1 to 4×4 per Kachelraster tile, selected by the | `Intel/Eventide/GPU/Elementalist/` | DirectX VRS Tier 2 |  |
| 7 | Sampler Feedback Streaming | Sampler Feedback Streaming: Sampler Feedback Streaming loads only the mip levels and texture regions the frame actually | `Intel/Eventide/GPU/Elementalist/` | DirectX 12 Ultimate SFS |  |
| 8 | Per-title GPU tuning | Where APO tunes only CPU thread scheduling, XeAPO extends the same per-title profile | `Intel/Eventide/GPU/Elementalist/` | driver game profiles |  |
| 9 | Raster compounding | Raster Compounding — Where the 5× comes from. Each contributor is a measured multiplier, not a headline. | `Intel/Eventide/GPU/Elementalist/` | n/a (framing term) |  |
| 10 | XMX5 matrix engines with sparse activation | and hardware sparse-activation skipping detects and bypasses zero-valued elements for up to | `Intel/Eventide/GPU/Elementalist/` | Intel XMX; NVIDIA 2:4 sparsity |  |
| 11 | RTU5 ray-tracing units | Each Elementalist tile carries Xe5-cores, XMX5 matrix (AI) engines and RTU5 ray-tracing units. | `tile-catalog.js` | Intel RTU (Alchemist+) | TT X3 |
| 12 | Stereo BVH / VR-native caching | fraction of a brute-force budget, and stereo BVH caching that re-traverses one structure for both eyes in VR. BVH construction, refit, pruning and residency run on dedicated silicon instead — the Symbiotic BVH Pipeline, the Kache Kore Prune Array, Persistent Hierarchy | `Intel/Eventide/GPU/Elementalist/` | single-pass stereo (NVIDIA SPS) | TT E2 |
| 13 | Persistent Hierarchy Residency | discards missing rays in-cache. Persistent Hierarchy Residency pins static geometry across frames. And the Photonic Ray Mesh lets four tiles trade ray and node work as one engine over the photonic fabric. | `Intel/Eventide/GPU/Elementalist/` | BVH caching across frames (research) |  |
| 14 | Free Motion Vectors | Free Motion Vectors: RTU5 traversal already computes high-precision hit distance per ray for BVH4. Retaining that | `Intel/Eventide/GPU/Elementalist/` | motion vectors from RT/rasterizer | TT X2 |
| 15 | SH Probe Resolver | SH Probe Resolver: Fixed-function spherical-harmonic matrix multiply for irradiance-probe evaluation — a | `Intel/Eventide/GPU/Elementalist/` | DDGI probes (NVIDIA RTXGI) |  |
| 16 | Silhouette Fixed Resolver | Silhouette Fixed Resolver: Closed-form geometric term for contact shadows and silhouette softening at flagged edges | `Intel/Eventide/GPU/Elementalist/` | first in form; lineage: US 8,200,041 hardware silhouette detection [web-checked] |  |
| 17 | GI-Proxy Decimated BLAS | GI-Proxy Decimated BLAS: A coarse, decimated proxy tree for multi-bounce indirect rays — which don't need | `Intel/Eventide/GPU/Elementalist/` | proxy geometry for GI (Lumen surface cache) |  |
| 18 | Smart Memory Tiling | Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore, ensuring that bandwidth-critical data stays on-package. | `Intel/Eventide/GPU/Elementalist/` | NUMA page placement | MT C5 |
| 19 | VRV1/VRV2 VR codec blocks on every tile | VR-native output hardware (VRV1/VRV2 codec blocks) ships on every Elementalist tile — the first Arc generation designed around native VR from the silicon up. | `tile-catalog.js` | VR wireless codecs (Quest Link, VirtualLink) | TT B2' |
| 20 | XeSS 5.0 / XeLL | The HNPU seamlessly integrates with the Elementalist GPU's XeSS 5.0 upscaling engine, decoupling AI-driven temporal frame reconstruction from traditional rasterization latency. | `Intel/Eventide/Tile/HNPU/` | Intel XeSS 2 / XeLL (2025) | TT X1-X5, R5-1 |

## Druid (3)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Xe4E efficiency core | Xe4E Core: Per-shader power gating is the defining microarchitectural innovation of the Xe4E | `Intel/Eventide/GPU/Druid/` | Intel Xe-LPG | TT D1'-D4 |
| 2 | RTU4 full hardware BVH traversal | RTU4 brings hardware-accelerated ray tracing to efficiency-class GPUs for the first | `Intel/Eventide/GPU/Druid/` | Intel Xe2 RTU | TT D2 |
| 3 | High-Vt / long-gate efficiency variant | high-threshold-voltage (high-Vt) transistor variants, longer gate lengths where timing closure permits, and Intel’s Adaptive Body Bias (ABB) technique that dynamically adjusts the transistor substrate voltage to minimize leakage during low-activity periods. At standby, the 06E … | `Intel/Eventide/GPU/Druid/` | multi-Vt libraries |  |

## 2DKR (5)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Dedicated 2D silicon, zero shaders | Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt. | `Intel/Eventide/GPU/2DKanvas/` | 2D blitters (Amiga Blitter, ATI 2D) | TT K1'-K6' |
| 2 | Modernised Blitter Engine | at the core of the 2DKR is a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward — re-engineered for 8K HDR composition with hardware alpha blending, gamma-correct sub-pixel anti-aliasing, and a 16-layer overlay compositor. | `Intel/Eventide/GPU/2DKanvas/` | Amiga/legacy blitters |  |
| 3 | 16 hardware overlay layers | Overlay layers: 16 hardware layers (spec row) | `Intel/Eventide/GPU/2DKanvas/` | display planes (Intel 4-7 planes) | TT R5-1 |
| 4 | Hardware-level API routing (DWM/DComp to 2DKR) | hardware-level API routing — that separates 2D and 3D rendering at the command level. | `Intel/Eventide/GPU/2DKanvas/` | first in form; lineage: Windows MPO hardware composition [web-checked] |  |
| 5 | Zero-3D-GPU idle desktop | Enables true zero-3D-GPU idle states: full desktop responsiveness with every Elementalist tile and Arc Druid completely powered off. | `tile-catalog.js` | PSR idle |  |

## HNPU (5)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | INT2 matrix multiplication | INT2 matrix multiplication — is the cornerstone of the HNPU's breakthrough throughput. | `Intel/Eventide/Tile/HNPU/` | BitNet b1.58 ternary; TOM accelerator | TT N4 |
| 2 | Tile-array NPU architecture | Tile-Array NPU Architecture — The HNPU employs a distributed tile-array architecture optimized for sustained AI inference and model execution. | `Intel/Eventide/Tile/HNPU/` | Intel NPU4 tiles; AMD XDNA spatial array |  |
| 3 | 32 MB on-die scratchpad | 32 MB on-die scratchpad SRAM — eliminates external memory round-trips for model weight staging and temporary activations, drastically reducing power consumption during inference. | `Intel/Eventide/Tile/HNPU/` | Lunar Lake NPU 4 on-die SRAM (smaller) |  |
| 4 | HNPU × XeSS 5.0 co-execution | HNPU × XeSS 5.0 Pipeline — The HNPU seamlessly integrates with the Elementalist GPU's XeSS 5.0 upscaling engine, decoupling AI-driven temporal frame reconstruction from traditional rasterization latency. | `Intel/Eventide/Tile/HNPU/` | precedent: Microsoft Auto SR NPU upscaling (2024; Intel Series 3 Sep 2026) (V1 extends) [web-checked] | TT X1 |
| 5 | Three-level AI escalation (LPNPU → HNPU → XMX5) | Level 1: LPNPU — Always-on, low-power background AI. | `Intel/Eventide/Tile/HNPU/` | Windows ML EP fallback | TT N2, N3 |

## LPNPU (4)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Always-on inference NPU | Always-On Inference — Continuous, zero-CPU wake-on-voice keyword detection using Gaussian Mixture Model (GMM) phoneme analysis. | `Intel/Eventide/Tile/LPNPU/` | Qualcomm sensing hub micro-NPU | TT N1, N5; MT A2 |
| 2 | Hardware Thread Director co-pilot | Hardware Thread Director Co-Pilot — Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable. | `Intel/Eventide/Tile/LPNPU/` | first in form; lineage: Lunar Lake ML workload classification [web-checked] | TT T1 |
| 3 | Wake-on-Voice execution stack | Continuous, zero-CPU wake-on-voice keyword detection using Gaussian Mixture Model (GMM) phoneme analysis. | `Intel/Eventide/Tile/LPNPU/` | Intel GNA wake-on-voice |  |
| 4 | Predictive app dispatch | Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable. | `Intel/Eventide/Tile/LPNPU/` | Android Adaptive Battery app prediction |  |

## GNA (4)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | GNA 5.0 dual pipeline | Dual Pipeline · HW Offload · Zero CPU Cost (hero stats) | `Intel/Eventide/Tile/GNA/` | Intel GNA 1.0-3.5 | TT N7, N8 |
| 2 | Neural noise cancellation | Neural Noise Cancellation: Real-time suppression of background noise, wind, and environmental interference— | `Intel/Eventide/Tile/GNA/` | Intel Smart Sound; NVIDIA RTX Voice |  |
| 3 | Speaker ID & separation | Speaker ID & Separation: Identify speakers and separate concurrent voices in multi-party conversations. | `Intel/Eventide/Tile/GNA/` | speaker diarization models | TT N8 |
| 4 | Acoustic context awareness | Acoustic Context Awareness: Classify audio environment (office, car, outdoors, music playback) to tune | `Intel/Eventide/Tile/GNA/` | Apple Sound Recognition |  |

## Klangkerne (12)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Klangkerne audio tile | Klangkerne began as the codec that ended codecs — mixer, DSP grid, Beosonic tuning and analog output on one tile. | `Intel/Eventide/Tile/Klangkerne/` | Intel Smart Sound DSP; Apple audio DSP | TT S1-S5 |
| 2 | Klangkerne Direct Path (bypasses WinAPI layers) | App → WinAPI / DirectSound → compatibility header → Klangkerne (same hardware, additional OS layer) | `Intel/Eventide/Tile/Klangkerne/` | ASIO/WASAPI exclusive |  |
| 3 | Sonica™ hardware-direct API | Sonica™ Hardware-Direct API: Hardware-Direct (Alloy OS) | `Intel/Eventide/Tile/Klangkerne/` | ASIO; Core Audio HAL |  |
| 4 | Sonica adapter driver for Windows | Windows Compatibility: Sonica Adapter Driver — On Windows installations of Alloy OS, Sonica presents itself as a WinAPI-compatible audio driver with full WASAPI, DirectSound, and legacy MME support. | `Intel/Eventide/Tile/Klangkerne/` | virtual audio drivers |  |
| 5 | Tiefton modal correction (resonator bank) | Geometric acoustics fails below roughly 200 Hz in small rooms — wavelengths grow to room scale, and rays stop being an honest model of sound. Tiefton is the named architectural answer. | `Intel/Eventide/Tile/Klangkerne/` | room-mode EQ (Dirac Live, B&O Active Room Compensation) | TT R2-AUD-1 |
| 6 | Hallraum output stage | Hallraum knows what is on your head. | `Intel/Eventide/Tile/Klangkerne/` | transducer EQ (Apple computational audio) | TT S4 |
| 7 | B&O Beosonic 2D sound space | Beosonic 2D Sound Space — B&O's proprietary audio EQ paradigm enabling spatial sound shaping across four acoustic axes: Warm, Energetic, Bright, and Relaxed — plus fully custom parameter control. | `Intel/Eventide/Tile/Klangkerne/` | B&O Beosonic (real app) |  |
| 8 | Dolby Atmos in hardware | Dolby Atmos in Hardware — Atmos is an object-based spatial audio format where sounds are encoded as discrete objects with metadata (position, velocity, volume) rather than channel-locked mixed down stereo or 5.1. | `Intel/Eventide/Tile/Klangkerne/` | Dolby Atmos decoders in AVRs |  |
| 9 | Multi-zone audio routing | Frequency response target curves, fatigue-reduction DSP filters, and multi-zone audio routing developed by B&O's acoustic engineering team in Copenhagen. Signature B&O warmth meets precision. | `Intel/Eventide/Tile/Klangkerne/` | Sonos/AVR multi-zone |  |
| 10 | No external codec | Reference-grade frequency response, zero external codec coloration, and real-time DSP parameter injection. | `Intel/Eventide/Tile/Klangkerne/` | Apple Silicon integrated codec |  |
| 11 | 48 material presets | 48 material presets — concrete, glass, carpet, foliage, the human body — extendable to 64. | `Intel/Eventide/Tile/Klangkerne/` | Steam Audio materials |  |
| 12 | 720-direction HRTF set | 720-direction set — — 2 ears × 256-tap FIR at 24-bit, about 1.1 MB per profile — with bilinear interpolation between the nearest four directions. | `Intel/Eventide/Tile/Klangkerne/` | SOFA HRTF databases | TT S3 |

## SoRT/Sonoral (9)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | SoRT sound ray tracing die | Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost. | `tile-catalog.js` | AMD TrueAudio Next (GPU); Steam Audio; no dedicated silicon | TT S1, S2 |
| 2 | Traversal Engine | SoRT carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler — a fixed-function pipeline computing real acoustic reflection, diffraction and occlusion, not a shader approximation. | `tile-catalog.js` | GPU RT cores |  |
| 3 | Diffraction Unit (UTD edge diffraction) | UTD Edge Diffraction — The Uniform Theory of Diffraction reduces an edge to a closed-form coefficient per band, given geometry the bake already flagged. | `Intel/Eventide/Technology/Sonoral/` | UTD (Kouyoumjian-Pathak 1974) |  |
| 4 | Binaural Divergence Unit | SoRT carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler … (same catalog line as Traversal Engine) | `tile-catalog.js` | first in form; lineage: PS5 Tempest, FPGA binaural renderers [web-checked] |  |
| 5 | IR Assembler | SoRT carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler … (same catalog line as Traversal Engine) | `tile-catalog.js` | convolution reverb |  |
| 6 | 2.67 ms hard real-time deadline | Every acoustic block is computed at a hard 2.67ms real-time deadline (the Sonoral™ runtime | `tile-catalog.js` | game audio buffers 5-10 ms |  |
| 7 | Acoustic BLAS | The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth. The design duplicates nothing — except one 8 KB table, on … | `Intel/Eventide/Technology/Sonoral/` | first in form; lineage: Steam Audio / Meta XR software acoustic BVH [web-checked] | TT S2 |
| 8 | 0.0% GPU frame cost | s render path, its ray tracing costs 0.0% GPU frame time — unlike time-slicing audio rays on the GPU | `tile-catalog.js` | precedent: PS5 Tempest off-GPU 3D audio (V1 extends) [web-checked] |  |
| 9 | Sonoral design debts published | Every architecture carries debts. | `Intel/Eventide/Technology/Sonoral/` | n/a (page practice) | TT S1, S2, S3 |

## AcoustX (2)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | AcoustX open acoustic RT specification | The open, royalty-free API for hardware acoustic ray tracing. | `Intel/Eventide/Technology/AcoustX/` | OpenXR, Vulkan open specs |  |
| 2 | 94% lower power vs software | 94% lower power — — traversal, distance resolution and material filtering have left the CPU. | `Intel/Eventide/Technology/AcoustX/` | n/a (claim) |  |

## Display (8)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | No-MUX unified display fabric | The No-MUX Architecture: Traditional discrete+integrated GPU laptops require a | `Intel/Eventide/Tile/Display/` | Advanced Optimus/MUX-less |  |
| 2 | Six simultaneous displays | Drives up to six native displays across eDP 1.5, Intel×Sony eDP 2.0 (over PCIe 7.0), DisplayPort 2.1 UHBR20 and HDMI 2.1 FRL. | `tile-catalog.js` | Intel 4 pipes |  |
| 3 | Intel Display Protocol 1.0 (iDP) | Intel Display Protocol 1.0 — is an evolution of the eDP standard, purposefully designed for high-bandwidth display delivery over PCIe 6.0. | `Intel/Eventide/Tile/Display/` | DisplayPort 2.1 UHBR20 | TT DS4 |
| 4 | 16K output over iDP | The 16K Math: 16K×9600@1200Hz, 96-bit color (RGB+MCY), uncompressed: | `Intel/Eventide/Tile/Display/` | DP 2.1 8K60 |  |
| 5 | VRV2 visually-lossless compression | VRV2 visually-lossless compression — bridges the gap, reducing bandwidth demand to within protocol limits while maintaining perceptual equivalence to uncompressed video. | `Intel/Eventide/Tile/Display/` | VESA DSC 1.2a | TT DS2, DS3, R2-DISP-1 |
| 6 | MCY color depth for micro-LED / XCD-LED | Why MCY Matters for Micro-LED — Conventional LED arrays (red, green, blue) cannot reproduce pure spectral colors without color mixing—resulting in metamerism and perceived color shift at angles. | `Intel/Eventide/Tile/Display/` | Sharp Quattron RGBY | TT DS1 |
| 7 | Intel×Sony eDP 2.0 over PCIe 7.0 | Drives up to six native displays across eDP 1.5, Intel×Sony eDP 2.0 (over PCIe 7.0), DisplayPort 2.1 UHBR20 and HDMI 2.1 FRL. | `tile-catalog.js` | eDP 1.5 |  |
| 8 | XCD-LED DIAC support | XCD-LED DIAC: Direct In-Array Color micro-LED with VRR support via iDP 1.0. Sony XCDLED compatible. | `Intel/Eventide/Tile/Display/` | NewGen XCD-LED |  |

## ZAM (12)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Z-Angle Memory | Intel Z-Angle Memory is a proprietary vertical-stack memory architecture purpose-built for | `Intel/Eventide/Tile/ZAM/` | SAIMEMORY/Intel ZAM (real, 2026); HBM4 | TT Z1-Z7, ZAM-256 |
| 2 | Vertical-stack TSV, substrate-mounted | using through-silicon vias (TSVs) at optimised angles that minimise signal path length while | `Intel/Eventide/Tile/ZAM/` | HBM TSV stacks |  |
| 3 | 5–6 TB/s effective bandwidth | Base configurations ship with 2× dual-channel ZAM controllers for 5–6 TB/s effective | `Intel/Eventide/ (hub)` | HBM4 2+ TB/s per stack | TT R2-ZAM-1 |
| 4 | Memory controller tile on 14A-E | Memory Controller Tile: The memory controller tile is the silicon brain of the Eventide memory subsystem, fabricated | `Intel/Eventide/Tile/ZAM/` | Meteor Lake SoC-tile IMC | MT A1 |
| 5 | Per-tile priority scheduling | that prioritises requests based on source: tile and workload class: GPU texture fetches get bandwidth priority; CPU cache-line fills get | `Intel/Eventide/Tile/ZAM/` | QoS in memory controllers (Intel RDT MBA) | TT Z4-Z7 |
| 6 | Per-channel sleep | channels to enter deep sleep independently while active channels run at full bandwidth. | `Intel/Eventide/Tile/ZAM/` | LPDDR self-refresh per channel | TT R4-4 |
| 7 | Write coalescing | Write-coalescing buffers aggregate small writes into full-width ZAM bursts, maximising | `Intel/Eventide/Tile/ZAM/` | standard MC write buffers |  |
| 8 | DDR6 / LPDDR6X expansion controller | DDR6 / LPDDR6X: Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a | `Intel/Eventide/Tile/ZAM/` | JEDEC DDR6/LPDDR6 drafts |  |
| 9 | Inline ECC across ZAM and DDR6 | Inline ECC correction runs across both the ZAM and DDR6 paths. | `tile-catalog.js` | Intel in-band ECC |  |
| 10 | Fully unified, coherent memory | All memory is fully unified across every APU tile — CPU, GPU, NPU, no exceptions. | `Intel/Eventide/Tile/ZAM/` | Apple UMA; AMD MI300A |  |
| 11 | DirectStorage 2.0 zero-stutter pipeline | DirectStorage 2.0: Intel DirectStorage 2.0 is the vertically integrated data pipeline that eliminates every | `Intel/Eventide/Tile/ZAM/` | DirectStorage 1.2 GPU decompression | TT IO4; MT B3 |
| 12 | ZAM compute logic with DRAM stacks | compute logic with DRAM stacks on the FOveros 2.0 base tile, delivering bandwidth fundamentally beyond conventional LPDDR or HBM solutions. | `Intel/Eventide/ (hub)` | Samsung HBM-PIM; SK hynix AiM | TT Z3, R3-3; MT C5 |

## I/O (6)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Thunderbolt 6 (160/240 Gbps) | 160 Gbps TB6 bandwidth delivers 80+ Gbps sustained to a Thunderbolt eGPU enclosure, avoiding the PCIe bottleneck of traditional docking. | `Intel/Eventide/Tile/IO/` | Thunderbolt 5 80/120 Gbps | TT IO1 |
| 2 | PCIe 6.0/7.0 root complex | s PCIe 7.0/6.0 root complex, Thunderbolt 5 controller, and USB4 Gen 4×2 fan-out. | `tile-catalog.js` | PCIe 7.0 spec (2025) | TT IO1 |
| 3 | NVMe 3.0 at ~24 GB/s | ~24 GB/s · NVMe 3.0 Sequential Read (hero stat) | `Intel/Eventide/Tile/IO/` | PCIe 5.0 SSD ~14 GB/s | TT IO4 |
| 4 | QoS by design, latency-critical priority stack | is a proprietary QoS (Quality-of-Service) framework built into the I/O Controller tile. | `Intel/Eventide/Tile/IO/` | PCIe TC/VC | TT IO5 |
| 5 | Per-port isolation + TB6 DMA security | Per-Port Isolation: Each TB6 and PCIe port has its own VT-d domain context. If one port is compromised, the others remain isolated. | `Intel/Eventide/Tile/IO/` | Kernel DMA Protection |  |
| 6 | Intel Need Technologies collaboration | Intel Need Technologies: ensuring bandwidth is always allocated to what matters most. | `Intel/Eventide/Tile/IO/` | n/a (name) |  |

## Killer S1 (9)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Killer SignalBoost S1 (Intel × OPPO) | Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E INTEL × OPPO Eight Bands. | `Intel/Eventide/Tile/KillerS1/` | Intel Killer; OPPO SignalBoost (real) | TT W1-W4 |
| 2 | Eight simultaneous bands (dual S1) | Drives Intel® Killer™ Wi-Fi 7 (802.11be) across up to two X1 chips, quad-band each, for eight total simultaneous bands. | `tile-catalog.js` | Wi-Fi 7 MLO tri-band | TT W4 |
| 3 | MLO gaming band / throughput band split | Low-Latency Gaming Band: One band (e.g., 5 GHz or 6 GHz, less congested) dedicated to UDP gaming traffic. | `Intel/Eventide/Tile/KillerS1/` | Wi-Fi 7 MLO | TT W4 |
| 4 | AI LinkBoost | AI LinkBoost — Machine-learning-driven band and channel switching predicts interference and pre-emptively changes frequency allocation 200ms before congestion occurs. | `Intel/Eventide/Tile/KillerS1/` | OPPO LinkBoost (real) |  |
| 5 | Low-Latency LE (LLL) Bluetooth gaming | When a Killer-prioritized game is running, the Killer Intelligence Engine signals the Bluetooth 6.2 stack to enable LLL mode and pre-allocate 1 ms of guaranteed timeslot access every 7.5 ms for controller input. | `Intel/Eventide/Tile/KillerS1/` | Bluetooth LE Audio isochronous |  |
| 6 | Coexistence & interference avoidance | Coexistence & Interference Avoidance Architecture: The 2.4 GHz band (shared by WiFi, Bluetooth, Zigbee, cordless phones, microwaves) is inherently contested. | `Intel/Eventide/Tile/KillerS1/` | Wi-Fi/BT coex (Intel, Qualcomm) |  |
| 7 | 5G Sub-6/mmWave on the same tile | Bluetooth Core 6.2 and 5G Sub-6/mmWave cellular share the same tile and antenna-steering logic. | `tile-catalog.js` | Qualcomm X-series modems | MT B5, C6 |
| 8 | SONAR Wi-Fi Doppler presence radar | Passive Radar via WiFi Doppler Shift: Intel SONAR is a novel use of WiFi signals as a | `Intel/Eventide/Tile/KillerS1/` | 802.11bf WLAN sensing | TT N6 |
| 9 | Killer Intelligence Center | Eventide's 5G modem is fully software-configurable via the Killer Intelligence Center, allowing operators to push firmware updates for new 5G standards (e.g., 5G Advanced) without hardware redesign. | `Intel/Eventide/Tile/KillerS1/` | Killer Control Center (real) |  |

## IPU (5)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | IPU 8.2, 201 MP sensor input | Supports up to 201MP sensor input with native USB-C/Thunderbolt camera ingestion — no external ISP required. | `tile-catalog.js` | Intel IPU6/7 | TT I1-I4, R2-IPU-1 |
| 2 | Native USB-C / TB5 camera tunneling | Native USB-C Tunneling — IPU 8.2 enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode. | `Intel/Eventide/Tile/IPU/` | USB Video Class; Sony tether | TT I1 |
| 3 | Sub-100 ms end-to-end tether | Sub-100ms End-to-End — Raw frame ingestion to processed output: <85 ms for 24 MP at full quality. | `Intel/Eventide/Tile/IPU/` | capture cards 100+ ms |  |
| 4 | LPNPU scene classification + adaptive ISP | LPNPU Scene Classification & Adaptive ISP: AI-assisted imaging: real-time scene understanding optimizes ISP parameters on the fly. | `Intel/Eventide/Tile/IPU/` | Apple/Google scene-aware ISP | TT I4 |
| 5 | Blur risk assessment | Blur Risk Assessment — Optical flow analysis estimates hand-shake and subject motion blur risk. | `Intel/Eventide/Tile/IPU/` | camera shake detection |  |

## BionzXR (5)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | BionzXR media engine (Intel × Sony) | BionzXR Heritage: Sony's imaging processors trace back two decades. What started as | `Intel/Eventide/Tile/BionzXR/` | Sony BIONZ XR (real) | TT B1'-B3' |
| 2 | World-first AV2 hardware encode | AV2 Encode (World-First) — Zero prior hardware implementations. | `Intel/Eventide/Tile/BionzXR/` | none announced (AV2 spec 2025) | TT M2 |
| 3 | 8K120 ProRes encode, first non-Apple | Hardware-native support for AV2 encode, ProRes burst recording, and 8K cinema workflows — bridging professional imaging and consumer silicon. | `Intel/Eventide/Tile/BionzXR/` | Apple ProRes engines |  |
| 4 | H.266/VVC hardware encode | H.266/VVC Hardware: Complex entropy coding pipelines — competitive advantage over software-only stacks. Part of Sony cinema IP flow. | `Intel/Eventide/Tile/BionzXR/` | Lunar Lake VVC decode |  |
| 5 | 8 BionzXR cores | BionzXR Cores: 8× (spec row) | `Intel/Eventide/Tile/BionzXR/` | multi-engine QuickSync |  |

## MFX (2)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | MFX QuickSync LP decode tile on 14A-E | MFX QuickSync on 14A-E — enters the picture. | `Intel/Eventide/Tile/MFX/` | Intel QuickSync | TT M1, M2 |
| 2 | ~35% lower decode power than prior QuickSync | Handles AV2, AV1, H.266/VVC, H.265, H.264 and VP9 decode at roughly 35% lower power than prior-generation QuickSync blocks. | `tile-catalog.js` | Lunar Lake media power gains | TT M1 |

## PSM (12)

| # | Innovation | Claim (V1 verbatim) | Source | Precedent | Extended by |
|---|---|---|---|---|---|
| 1 | Platform Security & Management tile | Security Beneath the Software — Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain. | `Intel/Eventide/Tile/PSM/` | Intel CSME; AMD PSP | TT P1-P5; MT C2 |
| 2 | Parallel dual-root (EGP + Pluton) | parallel dual-root architecture — — EGP for Alloy OS deployments and Microsoft Pluton 2.1 for Windows compatibility. | `Intel/Eventide/Tile/PSM/` | Microsoft Pluton; Caliptra | TT P1, P2 |
| 3 | EGP path for Alloy OS | EGP Path (Alloy OS) — Eventide Guardian Protocol — Intel-developed silicon root of trust exclusive to the PSM tile for Alloy OS security models. | `Intel/Eventide/Tile/PSM/` | n/a (name) | TT P1 |
| 4 | On-tile key vault | On-Tile Key Vault — AES-256 master keys stored in non-volatile memory within the PSM tile. | `Intel/Eventide/Tile/PSM/` | Apple Secure Enclave | TT P4 |
| 5 | Per-app attestation | Per-App Attestation — Applications request hardware-signed proofs of their execution environment — CPU state, loaded kernel modules, memory layout. | `Intel/Eventide/Tile/PSM/` | Android Key Attestation | TT P3 |
| 6 | Measurement cache | Measurement Cache — Attestation measurements are cached in EGP memory, enabling rapid proof generation without re-measuring on every request. | `Intel/Eventide/Tile/PSM/` | TPM PCR logs |  |
| 7 | Hardware TPM 2.1 | Hardware TPM 2.1 for Windows Ecosystems — Microsoft Pluton 2.1 is a dedicated security processor integrated into the CPU die, operating independently of the main cores. | `Intel/Eventide/Tile/PSM/` | TPM 2.0 |  |
| 8 | Hardware DRM root | Hardware DRM Root — CSME enforces DRM policies for protected content — 4K video playback, license validation, codec restrictions. | `Intel/Eventide/Tile/PSM/` | Intel PAVP; Widevine L1 |  |
| 9 | Threat Detection Technology (TDT) AI-assisted | Xeon 500 vPro Certification & AI-Assisted Threat Detection — vPro is Intel's managed platform certification, mandatory for Xeon 500 class deployments. | `Intel/Eventide/Tile/PSM/` | Intel TDT (real) |  |
| 10 | Intel SGX-NG | Intel SGX-NG (Next-Gen) — Secure enclaves for Alloy OS trusted applications. | `Intel/Eventide/Tile/PSM/` | Intel SGX |  |
| 11 | Hardware-attested AI inference | Hardware-Attested AI Inference — AI models can request EGP attestation, proving they executed in a verified environment. | `Intel/Eventide/Tile/PSM/` | NVIDIA H100 confidential computing | TT P3 |
| 12 | NIST SP800-193 firmware resilience | NIST SP800-193 FPR — Platform Firmware Resiliency standard compliance. | `Intel/Eventide/Tile/PSM/` | SP 800-193 (2018) |  |
