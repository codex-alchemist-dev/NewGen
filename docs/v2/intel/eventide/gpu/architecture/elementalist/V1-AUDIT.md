# Elementalist V1 verbatim audit (Dec 18)

Francis reopened Elementalist on Dec 18: "all docs need to have their V1 technologies (unless superceded) written in". He also rejected every open V2 proposal for now. His own decisions still stand.

**Method.** I read the V1 pages on `main` in full:
- `Intel/Eventide/GPU/Elementalist/index.html`
- the Eventide hub `Intel/Eventide/index.html`
- every page and script that names Elementalist, E1080, Xe5, XMX5, RTU5 or XeAVX:
  - GPU pages: Druid, 2DKanvas
  - Tile pages: HNPU, ZAM
  - Technology pages: ThreadDirector, Sonoral
  - Family pages: Core500, CoreI500, CoreUltra500, CoreXeon500, Atom500, AtomUltra500
  - SKU pages: the 10 that carry an Elementalist, U3-535HX through X9-599HKX
  - Assets: `tile-catalog.js`, `tile-sizes.js`, the glossary

Every quote below is word for word from the page in the **Page** column.

**Status key:**
- **CARRIED**: the V2 docs already keep it (the file is named).
- **SUPERSEDED**: V2 replaces it, and the replacement is named with the decision behind it.
- **GAP**: V1 has it and the V2 docs did not. Every GAP is now written into §3 below, carried forward as V1 states it.
- **CONFLICT**: the V1 pages disagree with each other. Listed in §4.

Page abbreviations:
- EL = GPU/Elementalist
- HUB = Eventide index
- TD = Technology/ThreadDirector
- DR = GPU/Druid
- 2D = GPU/2DKanvas
- HN = Tile/HNPU
- ZM = Tile/ZAM
- SON = Technology/Sonoral
- FAM-x = Family pages
- SKU-x = SKU pages
- TC = assets/tile-catalog.js
- TS = assets/tile-sizes.js

## 1. Identity, process, framing
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 1.1 | "Arc Elementalist is Intel's Xe5 flagship GPU architecture. It scales as a single coherent render device — from one tile in a thin-and-light to four E1080 tiles in a 2,000 W workstation — joined over FOveros 2.0 photonic fabric and built on Intel 04A." | EL | CARRIED (v1-reconcile framing; hero line headlines.md) |
| 1.2 | "The fifth-generation Xe architecture — the widest shader core, deepest wave dispatch, and first native-FP64 execution unit Intel has ever shipped." | HUB | GAP → §3 |
| 1.3 | "the first iGPU to decisively surpass dedicated desktop flagships" / "The first Arc tier to decisively surpass dedicated desktop flagships." | HUB | GAP → §3 |
| 1.4 | "Xe5 shader architecture, XMX5 matrix acceleration, and RTU5 ray tracing on Intel 04A — the world's most advanced mobile node." | HUB | GAP → §3 (node name CARRIED, locked 04A) |
| 1.5 | "Intel® Arc · 1000 Series" tiers "300 Entry Level", "500", "700 High End", "1000 Elementalist · Xe5 · Enthusiast" | HUB | GAP → §3 |
| 1.6 | "E-series carries Elementalist Xe5 from the flagship ×4-tile E1080 down to the budget E310. D-series carries Druid Xe4E for thermally-constrained LP mobile platforms." | HUB | CARRIED (sku-pass, die-plan) |
| 1.7 | "Discrete-class graphics, integrated on package." (tile tagline); "A repeatable high-performance graphics tile. Multiple instances present as one logical GPU via FOveros 2.0." | TC | GAP → §3 |
| 1.8 | "Three GPU architectures. One for everything." "Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition." | HUB | GAP → §3 |
| 1.9 | "Lithography (Primary — Compute) Intel 04A (0.4nm-class GaNSi GAA) · Compute Tiles, HNPU, Elementalist GPU" | SKU-X9-599HKX | SUPERSEDED: transistor = RibbonFET 3 / 2D CFET (Francis, nodes locked); 04A node CARRIED |
| 1.10 | "Tiles built on 04A — Compute, Kache Kore™, iGPU (Arc E1080), HNPU" | HUB | CARRIED (node) |

## 2. Xe5 core
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 2.1 | "Each Xe5-core contains 512 unified shaders — double the 256-shader Xe4E — organised into 32-wide wavefronts with out-of-order wave dispatch." | EL | 512 shaders CARRIED (xve: 16 XVE × SIMD32). 32-wide SUPERSEDED by variable width 8/16/32 + runtime ganging (shader-performance, Francis kept). OoO dispatch CARRIED (shader-compile) |
| 2.2 | "The front-end decodes up to 4 instructions per clock per wavefront, feeding a 512-entry reorder buffer" | EL | 512 ROB CARRIED (v1-reconcile). "4 instructions per clock per wavefront" → GAP → §3 (ipc.md's 4-issue per XVE is a different, added feature) |
| 2.3 | "a new 16 KB private L0-data cache per core, straight into the 32-wide wavefront ports, backed by a 192 KB L1 (up from 128 KB) and the per-16-core-cluster L0 instruction cache." | EL | L0d, L0i CARRIED (tile-area). L1 192 KB SUPERSEDED by 1 MB L1/SLM per core (audit batch 4, Francis) |
| 2.4 | "XeAVX-2048 — a 2048-bit-wide vector ISA extension, distinct from the matrix-only XMX5" ; "packs FP8 / INT8 / FP16 at 2×/4× rate per lane" ; "native FP64 at 1/2 FP32 rate , not emulated through FP32 pairs" | EL | CARRIED (ai-pf-target, api-feature-audit long vectors). V2 adds packed FP4 |
| 2.5 | "the same silicon that shades a game frame runs HPC-class FP64 vector math, no discrete compute card required" | EL | GAP → §3 |
| 2.6 | "Against the Xe2 generation in Battlemage, the Xe5 core retires 2.2× the instructions per clock." / "2.2× IPC vs Xe2 generation" | EL, HUB | CARRIED (headlines: ≥2.2× held, 2.6–3.1× with V2) |
| 2.7 | "512 shaders/core vs 256 in Xe2/Xe4E" | EL | CONFLICT (Xe2 = 128/core; v1-reconcile) |
| 2.8 | "GEN-ON-GEN vs XE2 (BATTLEMAGE) Shader IPC +120% Shaders per core +100% FP32 throughput/W +85%" | EL | CARRIED (v1-reconcile) |
| 2.9 | Spec table: "Execution width 32-wide wavefronts · Wave dispatch Out-of-order · ROB depth 512 entries · Vector ISA XeAVX-2048 (2048-bit) · XeAVX precisions FP8/INT8/FP16 packed → FP64 · FP64 rate 1/2 FP32 native (via XeAVX) · L0 data / L0 instr 16 KB private / per cluster · L1 per core 192 KB · ISA compat Xe4E backwards · Process Intel 04A" | EL | As 2.1–2.4; ISA compat CARRIED (shader-compile item 4) |
| 2.10 | SKU rows "Render Slices (total)" (e.g. "28" for one E1080, "110" for four) and "Xe Vector Engines (total)" ("3,520" per E1080 = 16 per core) | SKU-U9-595HX, SKU-X9-599HKX | XVE 16/core CARRIED (xve). Render slices → GAP → §3 |
| 2.11 | "Shading Units (total) 112,640" (one E1080) / "220 · 112,640 shaders" | SKU, HUB | CARRIED |

## 3. Raster
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 3.1 | "Xe5 raster delivers ~5× per tile — 20× across four through five compounding engines" | EL | SUPERSEDED: ~12× per tile, ~30× typical / ~45× peak ×4 (headlines, Francis: page claims V2 numbers) |
| 3.2 | "The Kachelraster Engine bins geometry into 64×64px tiles and culls overdraw before shading , against a 2 MB on-die bin buffer per raster cluster (shared with L2). Occluded fragments never reach the shader array — ~40% less overdraw and ~35% less bandwidth than immediate-mode rendering." | EL | Engine + 2 MB bin buffer CARRIED (bin buffer is its own SRAM now, not shared with L2: v1-reconcile #2). 64×64 bin size, ~40% / ~35% → GAP → §3 |
| 3.3 | "The Feingeometrie Engine clusters micro-triangles roughly 128 to a group for Nanite-class geometry virtualization, with the full cluster hierarchy resident on-package in Kache Kore's 4 GB bLLC. It shares PHR's residency mechanism with RT's BVH caching — one cache infrastructure, two consumers." | EL | Engine CARRIED (rtu5 cluster-geometry RT ties to it). ~128 tris per cluster, hierarchy in Kache Kore, PHR sharing → GAP → §3 |
| 3.4 | "VRS 3.0 varies shading rate from 1×1 to 4×4 per Kachelraster tile, selected by the LPNPU co-pilot's predictive model" "Saliency- and motion-aware, on existing hardware." | EL | CARRIED (v1-reconcile #7) |
| 3.5 | "Sampler Feedback Streaming loads only the mip levels and texture regions the frame actually samples into Kache Kore" | EL | CARRIED (v1-reconcile #7, game-compression) |
| 3.6 | "XeAVX-2048 — the Xe5 Core vector ISA — runs packed INT8 / FP8 / FP16 at 2×/4× rate per lane for low-precision raster work: shadows, particles, post-process." | EL | CARRIED |
| 3.7 | "XeAPO … extends the same per-title profile system to GPU dispatch — Kachelraster bin size, VRS 3.0 aggressiveness, SBP/KPA cache residency policy, wavefront occupancy targets — run through the same LPNPU predictive co-pilot, not a separate system." | EL, TD | CARRIED (v1-reconcile #7, shader-compile) |
| 3.8 | Compounding: "Raw shader / ROP / clock scale … 2.1× · Kachelraster Engine … 1.35× · Kache Kore bandwidth absorption 1.25× · VRS 3.0 + Sampler Feedback Streaming 1.3× · 2DKR offload 1.04× · Compounded ~4.8–5×" | EL | Architecture terms CARRIED as the 2.28× factor in headlines (1.35×1.25×1.3×1.04). The term list itself → GAP → §3 |
| 3.9 | "The 2D Kanvas Renderer pulls UI, HUD and overlay compositing out of the 3D pipeline entirely. That is worth a real but small +3–5% effective 3D throughput" | EL | CARRIED (v1-reconcile #7) |
| 3.10 | "ROPs (per tile) 320 · TMUs (per tile) 880 · 4 per Xe5-core · Pixel fill rate 800 GPix/s/tile · 3.2 TPix/s ×4 · Texture fill rate 2,200 GT/s/tile · 8.8 TT/s ×4" | HUB | SUPERSEDED: 8 px/clk/core and 16 TMUs/core at 2× rate (feed-gap batch, Francis kept); ~4.4 TPix/s and ~17.6 TT/s per tile (headlines) |
| 3.11 | "During gaming, the Arc Elementalist Xe5 dedicates 100% of its shader array, memory bandwidth, and thermal budget to the 3D workload" | 2D | GAP → §3 |
| 3.12 | API routing: "Vulkan → Arc Xe5 / Xe4E (3D rendering)", "DirectCompute / OpenCL → Arc Xe5 / Xe4E (GPU compute)" | 2D | GAP → §3 |

## 4. XMX5
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 4.1 | "XMX5 makes a discrete AI accelerator unnecessary. Each unit delivers 2× the per-clock throughput of XMX4E at equal precision, and adds native INT2 and FP4" | EL | INT2/FP4 CARRIED (xmx5). "2× XMX4E per clock" and "makes a discrete AI accelerator unnecessary" → GAP → §3 |
| 4.2 | "For XeSS 5.0 it generates whole intermediate frames from a temporal neural network at native resolution." | EL | CARRIED in substance (frame gen on XMX5, latency batch). XeSS 5.0 name → GAP → §3 |
| 4.3 | "A dedicated 512 KB L1 AI SRAM per cluster keeps model weights local" | EL | CARRIED (v1-reconcile #4, xmx5) |
| 4.4 | "hardware sparse-activation skipping detects and bypasses zero-valued elements for up to 1.8× on the 40–60% sparsity real models carry" | EL | CARRIED (headlines: "V1 1.8x activation skipping stays on top as effective") |
| 4.5 | "2× TOPS/unit vs XMX2 per clock" ; "GEN-ON-GEN vs XMX2 (BATTLEMAGE) AI TOPS per unit +340% New precision fmts +3 AI SRAM 512KB" ; hub "AI TOPS/unit +340%" | EL, HUB | GAP → §3. Also CONFLICT: "2× … vs XMX2" vs body "2× … of XMX4E" (§4) |
| 4.6 | Precision table: "INT2 native · FP4 native · INT4 native · INT8 native · FP8 (E4M3/E5M2) native · BF16 native · TF32 native · FP16 native · FP32 accumulate · Sparse activation 1.8× effective · L1 AI SRAM 512KB/cluster · Framework DirectML, OneAPI, ONNX" | EL | CARRIED (xmx5, v1-reconcile). V2 adds FP6, MXFP and FP64 via Ozaki |
| 4.7 | "XMX5 AI units (per tile) 1,760 units · ~16,958 TOPS/tile" ; "7,040 units · ~67,830 TOPS" | HUB | SUPERSEDED: 16 XMX5/core = 3,520/tile, ~76 PF FP4 dense per tile, ~305 PF ×4 (Francis card Dec 16 23:14 PH) |
| 4.8 | "On configurations that pair Druid with an Elementalist iGPU, XMX5 operates in parallel as the high-throughput matrix engine — handling heavy diffusion, frame generation, and large-model inference at full GPU-class bandwidth." ; "Heavy GPU AI → XMX5 (Elementalist configs)" | DR | GAP → §3 |
| 4.9 | "Model inference runs entirely on the HNPU's tile array, freeing GPU XMX5 matrix units for parallel compute offloading." ; "Level 3: GPU XMX5 Parallel matrix flood for large batch inference, training workloads, or collaborative tasks with CPU." | HN | GAP → §3 |
| 4.10 | "Coordination: Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines" | SKU-X9-599HKX | GAP → §3 |

## 5. RTU5
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 5.1 | "RTU5 performs only ray–AABB and ray–triangle intersection — it never builds trees." | EL, TD | CARRIED (v1-reconcile #6) |
| 5.2 | "It runs fourth-order bounding volume hierarchy (BVH4) traversal, four children per node instead of the industry-standard two" | EL | SUPERSEDED: BVH8 + oriented boxes (RTU5 batch, Francis kept). CONFLICT on "industry-standard two" (Xe2 is 6-wide) |
| 5.3 | "hardware ReSTIR resampling hundreds of candidate light paths into converged global illumination" | EL | CARRIED (rtu5 line 11) |
| 5.4 | "stereo BVH caching that re-traverses one structure for both eyes in VR" | EL, HUB | CARRIED (rtu5) |
| 5.5 | "Motion vectors, GI probe evaluation, contact shadows and multi-bounce proxy rays each run on a dedicated fixed-resolver" (Free Motion Vectors, SH Probe Resolver, Silhouette Fixed Resolver, GI-Proxy Decimated BLAS) | EL | CARRIED (rtu5, v1-reconcile #7). Verbatim definitions → §3 |
| 5.6 | "4.2× / 6.7× raw / effective, single tile vs RTX 5090" ; "×4 TILES · PHOTONIC RAY MESH Raw 16.8× Effective ~27×" | EL | SUPERSEDED: ~10× per tile, ~40× ×4 (headlines) |
| 5.7 | "Raw is RTU5 silicon only — driver/API-measurable intersection throughput. Effective adds SBP / KPA / PHR eliminating BVH build and refit overhead from the frame. Both figures are labeled permanently; neither collapses into a single headline number." | EL | **GAP**: V2 headlines and the hero line give one RT figure (~40×). V1's rule needs both raw and effective → §3 |
| 5.8 | "RTU5 (per tile) 880 units" ; SKU "RTU5 Ray Tracing Units (total) 3,520" | HUB, SKU | CARRIED (4 RTU5 per core) |
| 5.9 | Spec table: "BVH structure 4-wide (BVH4) · RTU5 role ray–AABB / ray–triangle only · Tree build / refit offloaded to SBP · Ray culling KPA (near-memory) · Static BVH residency PHR (Kache Kore 4 GB) · Multi-tile RT Photonic Ray Mesh · ReSTIR hardware · Fixed resolvers motion / SH-GI / silhouette / proxy · VR ray dispatch stereo BVH · API DXR 1.2, Vulkan RT 1.4" | EL | As above; API SUPERSEDED upward by the API audit (DXR 2.0, Vulkan 1.4 / Roadmap 2026) |
| 5.10 | Symbiotic BVH Pipeline: "Stage 1 · Critical path Top-tree rebuild / resort DP · Sunset Cove Performance / Unleashed AFFINITY … Fallback when DP/UHP gated UHE · Lunar Eclipse Balanced / Efficiency AFFINITY · Stage 2 · Bulk parallel Leaf-level bbox refit SPE · Venusmont … Fallback on tiers w/o SPE LPE · Darkmont" ; "FOveros 2.0 zero-copy · <8 ns Completed nodes stream to Kache Kore 4 GB bLLC · no PCIe round trip" | EL, TD | Named only (rtu5). Routing detail → GAP → §3. **Error found:** v1-reconcile calls SBP "Shader Binary Prefetch"; V1's name is Symbiotic BVH Pipeline (fixed in this PR) |
| 5.11 | "SBP Stage 2 is therefore not SPE-exclusive : on tiers without SPE it falls back to idle LPE (Darkmont) cores. Every tier runs the same SBP behavior" | EL | CARRIED (v1-reconcile) |
| 5.12 | "The Kache Kore Prune Array embeds low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines. Rays that miss their bounding box are discarded in-cache at the tile-level L3, ahead of an L4 miss" | EL | CARRIED (v1-reconcile #5: KPA in the L3 die) |
| 5.13 | "Persistent Hierarchy Residency pins the static world-geometry BVH in Kache Kore's 4 GB across frames; only dynamic subtrees are refit by SBP each frame. The same residency mechanism backs Feingeometrie's cluster caching and the GI-proxy BLAS" | EL | CARRIED (rtu5). Shared-mechanism text → §3 |
| 5.14 | "Photonic Ray Mesh extends Foveros 2.0's tile arbitration … to ray and BVH-node dispatch, so all four tiles trade work as one coherent RT engine . On the existing fabric: 448 Tbps, −70% latency vs copper, 0.08 pJ/bit." ; "Idle tiles absorb neighbours' overflow." | EL | Mesh CARRIED (multi-tile, rtu5). Fabric numbers SUPERSEDED by the locked FOveros 2.0 (~1 Pbps cap, ~10 fJ/bit) |
| 5.15 | "It is not intended to compete with RTU5's multi-level BVH4 traversal for heavy RT workloads — that is Xe5's domain." | DR | CARRIED role; BVH4 SUPERSEDED (BVH8) |

## 6. Memory
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 6.1 | "Elementalist addresses the platform's unified memory as VRAM. Six tiers — L0 through the Kache Kore L4 and out to terabyte-class ZAM — form one coherent hierarchy with no PCIe wall." | EL | GAP → §3 |
| 6.2 | "Kache Kore: a 4 GB bLLC (bandwidthLLC) fabricated on Intel 04A … acts as an enormous L4 cache that absorbs the working set of most 1440p and many 4K game frames entirely on-package" | EL | Kache is not Elementalist's tile (Kache thread). The GPU-side role → GAP → §3 |
| 6.3 | "Each Xe5 tile maintains its own L2 cache (12 MB/tile, 48 MB total across ×4 E1080) plus a new 24 MB tile-level L3 shared across the Xe5-core clusters, RTU5 and XMX5" | EL | L2 CARRIED (v1-reconcile #1). L3 SUPERSEDED by 512 MB stacked L3 per tile (Francis kept) |
| 6.4 | "When a tile's L2 misses, the request hits Kache Kore at ~8 ns latency — comparable to dedicated GDDR7 on discrete GPUs" | EL | GAP → §3 |
| 6.5 | "delivering 2–3 TB/s per controller and an effective 5–6 TB/s across both dual-channel ZAM controllers" | EL | SUPERSEDED: 8 ZAM stacks ~42 TB/s peak, 2 TB (Francis) |
| 6.6 | "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore" | EL | GAP → §3 |
| 6.7 | "ZAM vs DEDICATED GDDR7 Peak bandwidth vs GDDR7 +~3× Cache-miss latency (raw ZAM) +~40% Memory power draw −75%" ; "Cache-miss latency disadvantage is largely masked by Kache Kore's 4 GB bLLC for hot working sets." | EL | −75% power CARRIED (ZAM 1.2 pJ/bit). Bandwidth multiple SUPERSEDED (42 TB/s). +~40% latency and masking line → GAP → §3 |
| 6.8 | "Coherency HW via FOveros · Address space unified CPU+GPU" | EL | GAP → §3 |
| 6.9 | "every CPU core, every Xe5 shader, every NPU engine sees the same flat memory map" ; "every byte of ZAM and DDR6 is accessible by every tile — … GPU Xe5 tiles …" | ZM | CARRIED in substance (ZAM one pool). Wording → §3 |
| 6.10 | "Memory up to 4 TB (2 TB on-package ZAM plus up to 2 TB DDR6)" | EL | SUPERSEDED: 2 TB ZAM on-package; external DRAM is optional OEM RAM, up to 2 TB on every SKU (Francis Dec 16) |

## 7. Multi-tile and FOveros
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 7.1 | "binds up to four GPU tiles into a single coherent device: one memory space, one command queue" ; "sub-2-nanosecond tile-to-tile latency at over 3.2 TB/s aggregate bisection bandwidth" | EL | Up to 4 tiles CARRIED. Bisection SUPERSEDED (~16 TB/s). <2 ns → GAP → §3 (V2 floorplan hop model 0.41/0.91 ns is not in the Elementalist docs) |
| 7.2 | "Shader work distribution across tiles, cross-tile L2 cache coherency, and synchronized display output are all handled in hardware by the FOveros tile controller — with zero driver overhead. This is not SLI. This is not CrossFire." | EL | Not-SLI line CARRIED. Display output SUPERSEDED (display tile, Francis). HW work distribution, L2 coherency, zero driver overhead → GAP → §3 |
| 7.3 | Spec table: "Interconnect silicon photonic · Tiles per device up to 4 · … · Cache coherency hardware · Work distribution hardware · PCIe presentation single device · Driver overhead zero · Compatible tiles Xe5 GPU only" | EL | Partly. "PCIe presentation single device" and "Compatible tiles Xe5 GPU only" → GAP → §3 |
| 7.4 | "GEN-ON-GEN vs EMIB (PRIOR GEN) Tile-to-tile latency −65% Bisection bandwidth +4× Max tile count +2×" | EL | CARRIED (v1-reconcile, multi-tile) |
| 7.5 | "FOveros 2.0 photonic arbitration + HW Thread Director allow four discrete Arc E1080 tiles to present as a single render device to drivers and games — unified command queues, unified framebuffer." | HUB | GAP (Thread Director's part) → §3 |
| 7.6 | "Device ID 0xE10904" (four E1080), "0xE10902", "0xE10901", "0xE10701", "0xE10702", "0xE10501", "0xE10301" | SKU | GAP → §3 (V1 IDs follow the SKU tier; they need new IDs after the Dec 17 host grid) |

## 8. Lineup, clocks, SKUs
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 8.1 | E1080: "Purpose-built for multi-tile iGPU. A single E1080 tile delivers ~5× the raster performance of the RTX 5090 desktop." ; "GPU boost clock 2.5 GHz" ; "Max tile config (X500) ×4 · single render device" ; "Memory Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)" ; "VR support VRV1 / VRV2 · stereo BVH caching" ; "API DirectX 13, Vulkan 1.4, OpenCL 3.1" | HUB | Clock CARRIED as the docked base (clocks). Performance SUPERSEDED (headlines). VRV1/VRV2, DirectX 13 and OpenCL 3.1 → GAP → §3 |
| 8.2 | Small dies: "E770 Elementalist · Xe5 · rivals RTX 5090 · Xe5-cores 48 · Shaders 24,576 · XMX5 units 384 · ~3,700 TOPS · RTU5 units 192 · ROPs 70 · TMUs 192 · Pixel fill 231 GPix/s · Texture fill 634 GT/s · Boost clock 3.3 GHz · Process Intel 04A". Same block for E750 (22, "RTX 5080 tier", ROPs 32, 3.2 GHz), E580 (18, "RTX 5070Ti tier", ROPs 26, 3.1), E560 (12, "RTX 5070 tier", ROPs 18, 3.0), E390 (10, "RTX 5060Ti tier", ROPs 14, 2.9), E380 (8, "RTX 5060 tier", ROPs 12, 2.8), E310 (6, "RTX 5050 tier", ROPs 8, 2.7) | HUB | Cores and clocks CARRIED (clocks, sku-pass). XMX5, ROP, TMU and fill SUPERSEDED by V2 per-core rates. Tier tags and per-SKU fill/TMU/ROP values → GAP → §3 |
| 8.3 | SKU GPU boost clocks: "U3-535HX 2.04 GHz", "U5-555HX 2.13", "U7-575HX 2.22", "U9-595HX 2.3", "X7-577HX 2.22", "X7-578HK 2.36", "X7-579HKX 2.36", "X9-597HX 2.3", "X9-598HK 2.45", "X9-599HKX 2.45" | SKU | CONFLICT with the hub lineup clocks (§4). V2 uses the lineup clock as the docked base (clocks.md, Francis i9 rule) |
| 8.4 | SKU core counts "150" (U3, E580), "176" (U5, E770), "200" (U7, E980) | SKU | SUPERSEDED: generator errors (coordinator correction Dec 17). Host grid per Francis's direction (sku-pass §6) |
| 8.5 | "Up to ×1 Arc® Elementalist E1080 (X-suffix only)" ; "Arc® Druid LP iGPU always present" | FAM-CoreUltra500 | SUPERSEDED: Francis Dec 17, "Elementalist, no Druid, on Core Ultra" (HK/HX keep Druid) |
| 8.6 | "Up to 4× Arc® Elementalist E1080" ; "Arc® Druid LP iGPU always present" | FAM-CoreXeon500 | CARRIED |
| 8.7 | "Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)" ; "No high-performance iGPU (no Elementalist)" ; "No Compute Tile, no Elementalist GPU, no Kache Kore" | FAM-CoreI500, Core500, Atom500, AtomUltra500 | GAP → §3 (which families have no Elementalist) |
| 8.8 | SKU graphics block: "DirectX 12 Ultimate (FL 12_2) · OpenGL 4.6 / Vulkan 1.4 · OpenCL 3.0 · oneAPI Support Yes — Intel oneAPI / Level Zero · OpenVINO Support Yes · Intel® XeSS Support Yes — XeSS 3 (XMX5-accelerated) · Media Profiles Same codec set as BionzXR … hardware VR codec transport (VRV1/VRV2) · VESA Adaptive Sync Yes — Full VRR · Max Displays Supported 6" | SKU | API SUPERSEDED upward (API audit). Level Zero, OpenVINO, OpenGL 4.6, Full VRR and max displays 6 → GAP → §3. XeSS 3 vs XeSS 5.0 CONFLICT (§4) |
| 8.9 | "XMX5 AI Units (total) 7,040 · 67,584 AI TOPS combined" | SKU-X9 | SUPERSEDED (§4.7). CONFLICT with the hub's 67,830 |
| 8.10 | Tile size: "E1080 (220 Xe5-cores, GPU_CLASS 8) is the reference" ; "var E1080_NM = { w: 15500000, h: 14500000 }" (15.5 × 14.5 mm) | TS | SUPERSEDED by tile-area.md (B6c stack, ~190 mm² per 04A tier) |

## 9. Platform, scheduling, power
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 9.1 | "GPU Escalation + NPU Offload Identifies AI and graphics tasks in CPU instruction stream; offloads to HNPU or Arc E1080 without driver round-trip" ; "GRAPHICS → Arc E1080 / Druid" | HUB, TD | GAP → §3 |
| 9.2 | "Tile Sleep / Wake Orchestration Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility" ; TD "Full tile power-gate (FOveros 2.0) <1 µs Hardware rail cut; dark photonic links leak nothing" | HUB, TD | CARRIED as V1 (Francis: not new; memory). Written into §3 |
| 9.3 | AFFINITY: "EFFICIENCY … Arc E1080 Full shutdown" ; "BALANCED … Arc E1080 1 tile; others sleep" ; "PERFORMANCE … Arc E1080 1–2 tiles; scalable" ; "UNLEASHED … Arc E1080 All 4 tiles; 20× RTX 5090" ; "Docked Up to 2,000W envelope … V8 HyperBOOST, all 4× E1080 tiles" | HUB | GAP → §3 (tile counts). The 20× figure is SUPERSEDED |
| 9.4 | SKU "Tile Power State by AFFINITY™ Profile — Elementalist GPU ×4: Parked · Parked · Idle · Active · Max" | SKU-X9-599HKX | GAP → §3 |
| 9.5 | TD: "15 – 45W LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path." ; "Gaming workload uses LPiGPU only (E1080s gated)" | TD | CONFLICT with the hub's Balanced "1 tile" (§4) |
| 9.6 | "Reading on the train LPE cores only. … Compute tile, E1080s, and Druid all power-cut." ; "Overnight path-traced render All 372 cores. All four E1080 tiles. V8 HyperBOOST sequencing at 10 GHz." | TD | GAP → §3 |
| 9.7 | "The Eventide Display Engine unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile." ; "Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output" | HUB, SKU | CARRIED (Francis: no display engine in the GPU) |
| 9.8 | "VR-native output hardware (VRV1/VRV2 codec blocks) ships on every Elementalist tile — the first Arc generation designed around native VR from the silicon up." | TC | GAP → §3. Possible clash with the "no scan-out in a GPU" rule; flagged §4 |
| 9.9 | XeSS suite: "XeSS 5.0 … 5th-gen AI upscaler powered by HNPU XMX5" ; "Xe-MFG 2.0 … AI engine HNPU + Xe5 XMX5" ; "XeFG 3.0 … Up to 2× per frame" ; "XeLL Pro+ … hardware frame warp … HNPU edge-regeneration pass" | HUB | XeLL warp CARRIED (display-tile latency items). XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 names and the HNPU/XMX5 split → GAP → §3 |
| 9.10 | "The HNPU seamlessly integrates with the Elementalist GPU's XeSS 5.0 upscaling engine … While the Elementalist handles pixel rasterization, the HNPU executes low-resolution neural networks for temporal motion estimation" | HN | GAP → §3 |
| 9.11 | "On dual-GPU systems — an Elementalist dGPU rendering while the Druid iGPU idles" | SON | CONFLICT: V1 calls Elementalist an iGPU everywhere else (§4) |

## 10. Cross-reference (competitors)
| # | V1 verbatim | Page | V2 status |
|---|---|---|---|
| 10.1 | "There is no flagship-tier RX part to benchmark this generation — AMD has not fielded one, by choice — so the RX 9070 XT figure is transitively derived from its ~2.2× standing below the RTX 5090." | EL | GAP → §3 (perf-compare uses 9070 XT = 5070 Ti parity instead) |
| 10.2 | "Adreno X2-90 (an SoC iGPU) is a different category and is cross-referenced on efficiency/TOPS only, never on this discrete-tier scale." | EL | **GAP / CONFLICT**: perf-compare.md puts the X2-90 on the raster scale, against V1's rule. Flagged |
| 10.3 | Bolt Zeus: "Bolt's Zeus is an offline rendering and simulation accelerator" ; "Bolt's ~10× is an offline path-tracing / rendering claim" ; "2.25 TB LPDDR5X" ; "Every Zeus figure below is Bolt's own published claim." | EL | GAP → §3 (only mentioned in v1-reconcile) |
| 10.4 | Table: "RTX 5090 … FP32 compute ~105 TFLOPS · Process node TSMC 4N-class · Memory 32 GB GDDR7 · ~1.8 TB/s" ; "RX 9070 XT … ~44× derived … ~0.45× derived … 16 GB GDDR6 … TSMC N4" ; "Adreno X2-90 … TSMC 3nm … 228 GB/s LPDDR5X (SoC-shared)" | EL | CARRIED in part (perf-compare) |
| 10.5 | "any transitively-derived number carries its derivation on the number itself — never a footnote" ; "competitor specs shown as fact, not callout" | EL | GAP → §3 (presentation rule) |

## 3 (section). V1 technologies and facts carried into V2 as written (gap fill)
These close every GAP above. They stand as V1 states them unless a Francis decision later replaces one.

**Framing**
- Xe5 is the fifth-generation Xe: "the widest shader core, deepest wave dispatch, and first native-FP64 execution unit Intel has ever shipped".
- "the first iGPU to decisively surpass dedicated desktop flagships".
- 04A is "the world's most advanced mobile node".
- Arc tiers 300 / 500 / 700 / 1000. The 1000 Series is "Elementalist · Xe5 · Enthusiast".
- Tile tagline: "Discrete-class graphics, integrated on package."
- Three GPU architectures: Elementalist for extreme performance, Druid for sustained efficiency, 2DKR for desktop composition.

**Xe5 core**
- The front end decodes up to 4 instructions per clock per wavefront into the 512-entry ROB. V2's 4-issue per XVE sits on top of this.
- HPC-class FP64 runs on the shader ALUs, "no discrete compute card required".
- Render slices: V1 SKU pages count 1 slice per 8 Xe5 cores, rounded up (220 → 28; 880 → 110).

**Raster**
- Kachelraster: 64×64 px bins, "~40% less overdraw and ~35% less bandwidth than immediate-mode rendering".
- Feingeometrie: ~128 triangles per micro-cluster, with the cluster hierarchy resident in Kache Kore. It shares PHR's residency mechanism with the RT BVH cache ("one cache infrastructure, two consumers").
- Compounding terms: raw 2.1×, Kachelraster 1.35×, Kache Kore absorption 1.25×, VRS 3.0 + SFS 1.3×, 2DKR 1.04×. The last four are the 2.28× factor that headlines.md applies.
- With 2DKR, the Elementalist dedicates 100% of its shader array, bandwidth and thermal budget to 3D.
- 2DKR API routing: Vulkan and DirectCompute / OpenCL go to Arc Xe5.

**XMX5**
- Each unit has 2× the per-clock throughput of XMX4E at equal precision. XMX5 "makes a discrete AI accelerator unnecessary".
- Gen-on-gen vs XMX2 (Battlemage): AI TOPS per unit +340%, 3 new precision formats, 512 KB AI SRAM.
- XMX5 powers XeSS 5.0 whole-frame generation.
- Paired with Druid, XMX5 takes "Heavy GPU AI" (diffusion, frame generation, large-model inference).
- The HNPU runs XeSS 5.0 temporal reconstruction while Elementalist rasterizes, which frees XMX5. XMX5 is HNPU's "Level 3" parallel matrix flood.
- Thread Director schedules XMX5 alongside the LPNPU.

**RTU5**
- Raw and effective RT are always labelled separately and never collapsed into one figure. Raw is RTU5 silicon only. Effective adds SBP / KPA / PHR.
- Symbiotic BVH Pipeline routing:
  - Stage 1 (top-tree rebuild and resort) runs on DP (Sunset Cove) under Performance / Unleashed, and falls back to UHE (Lunar Eclipse) under Balanced / Efficiency.
  - Stage 2 (leaf bbox refit) runs on SPE (Venusmont), and falls back to LPE (Darkmont).
  - Completed nodes stream to Kache Kore over FOveros zero-copy in under 8 ns, with no PCIe round trip.
- PHR also backs the GI-proxy BLAS.
- Fixed resolvers:
  - Free Motion Vectors come from the hit-distance derivative, so no G-buffer motion pass is needed.
  - The SH Probe Resolver does the spherical-harmonic matrix multiply.
  - The Silhouette Fixed Resolver handles bake-flagged edges and replaces PCF / SSAO.
  - The GI-Proxy Decimated BLAS serves multi-bounce rays.

**Memory**
- Unified memory as VRAM: six tiers from L0 to ZAM, one coherent hierarchy, "no PCIe wall".
- The address space is unified CPU + GPU, with hardware coherency via FOveros.
- Kache Kore is the GPU's L4. It absorbs most 1440p and many 4K frame working sets, and an L2 miss reaches it in ~8 ns, comparable to GDDR7.
- Smart Memory Tiling pins hot mip levels and shader constants in Kache Kore.
- Raw ZAM miss latency is about +40% vs GDDR7, masked by Kache Kore.

**Multi-tile**
- Tile-to-tile latency is under 2 ns.
- Work distribution, cross-tile L2 coherency and zero driver overhead are all in hardware.
- The tiles present as a single PCIe device. Compatible tiles: Xe5 GPU only.
- Thread Director arbitrates the unified command queue and framebuffer together with FOveros.
- Each SKU has its own device ID (V1 format 0xE10[tier][tiles]). New IDs are needed for the Dec 17 host grid.

**API and display (V1 lines; the API audit raises them)**
- The hub lists "DirectX 13, Vulkan 1.4, OpenCL 3.1". The SKU pages list "DirectX 12 Ultimate (FL 12_2)", "OpenGL 4.6", "OpenCL 3.0", "oneAPI / Level Zero" and "OpenVINO".
- "VESA Adaptive Sync Full VRR". "Max Displays Supported 6", through the display tile.
- VRV1/VRV2 VR codec hardware on every Elementalist tile, and VR support "VRV1 / VRV2 · stereo BVH caching".

**XeSS suite (hub)**
- XeSS 5.0 (up to 3.5×), XeFG 3.0 (up to 2× per frame, +60% motion vs XeFG 2.0), Xe-MFG 2.0 (2–4 frames per render, HNPU + Xe5 XMX5) and XeLL Pro+.

**Lineup**
- Tier tags: E770 "rivals RTX 5090", E750 "RTX 5080 tier", E580 "RTX 5070Ti tier", E560 "RTX 5070 tier", E390 "RTX 5060Ti tier", E380 "RTX 5060 tier", E310 "RTX 5050 tier".
- Per-SKU V1 ROPs, TMUs and fill rates as listed in 8.2. V2 per-core rates supersede them, but V2 per-SKU values are not written yet. That is an open item.
- Families with no Elementalist: Core 500, Core i500 (Druid only; F has no GPU), Atom 500 and Atom Ultra 500.

**Scheduling and power**
- GPU escalation: Thread Director offloads graphics to the E1080 / Druid without a driver round trip.
- Tile power-gate in under 1 µs (V1 Thread Director; not new in V2).
- AFFINITY GPU states: Efficiency = E1080 full shutdown; Balanced = 1 tile, others sleep; Performance = 1–2 tiles; Unleashed = all 4 tiles (docked, up to 2,000 W). On the X9 SKU page: Parked / Parked / Idle / Active / Max.
- Thread Director scenarios: "Reading on the train" (E1080s power-cut) and "Overnight path-traced render" (all four tiles).

**Cross-reference rules**
- The RX 9070 XT is derived from its ~2.2× standing below the RTX 5090. AMD has no flagship part "by choice".
- The Adreno X2-90 is compared on efficiency / TOPS only.
- Bolt Zeus is an offline accelerator. Its ~10× PT and 2.25 TB figures are shown as Bolt's claims.
- Derivations go on the number itself, never in a footnote.

## 4 (section). V1 conflicts found
All 12 are on Francis's list (open-questions.md), with no recommendation (coordinator, Dec 18).

1. **XMX5 baseline.** The body says "2× the per-clock throughput of XMX4E", but the stat says "2× TOPS/unit vs XMX2 per clock" and the gen-on-gen box says "+340%" vs XMX2.
2. **XeSS version.** The SKU pages say "XeSS 3 (XMX5-accelerated)". The hub and the Elementalist page say XeSS 5.0.
3. **XeSS engine.** The hub says XeSS 5.0 is "powered by HNPU XMX5", and the HNPU page runs it on the HNPU. The Elementalist page says XMX5 "generates whole intermediate frames" for XeSS 5.0.
4. **API.** The hub says "DirectX 13 … OpenCL 3.1". The SKU pages say "DirectX 12 Ultimate (FL 12_2) … OpenCL 3.0".
5. **Clocks.** The hub's E1080 boost is "2.5 GHz". The SKU pages give 2.04–2.45 GHz.
6. **AI TOPS.** The hub has ~67,830 (×4), ~16,958 per tile. The SKU pages have 67,584 and 16,896.
7. **Balanced profile.** The hub says "Arc E1080 1 tile; others sleep". The TD page's 15–45 W row says "E1080 tiles dark", and its low-power gaming row says "LPiGPU only (E1080s gated)".
8. **iGPU vs dGPU.** The Sonoral page says "an Elementalist dGPU"; every other page says iGPU.
9. **VR output hardware.** The tile catalog says VRV1/VRV2 "output hardware" is on every Elementalist tile. Francis's V2 rule says no scan-out hardware in a GPU.
10. **Xe2 shaders.** "256 in Xe2/Xe4E" is wrong: Xe2 has 128 per core (already in v1-reconcile).
11. **BVH width.** "industry-standard two" is wrong: Xe2 is 6-wide (already in v1-reconcile).
12. **FOveros bandwidth.** "3.2 TB/s" bisection vs the hub's "448 Tbps" (already in v1-reconcile).

## 5 (section). Errors found in the V2 docs
- **v1-reconcile.md** called SBP "Shader Binary Prefetch". V1's name is "Symbiotic BVH Pipeline". Fixed in this PR.
- **perf-compare.md** places the Adreno X2-90 on a raster scale. V1 says it is compared "on efficiency/TOPS only". Fixed in this PR (coordinator, Dec 18: follow V1): X2-90 cells now show PPW only.
- **headlines.md and the hero line** give one RT figure (~40×). V1 requires raw and effective to be labelled separately. Fixed in this PR (coordinator, Dec 18: follow V1): headlines.md and the hero support line now give raw ~25× / effective ~40×.
