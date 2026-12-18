# Kache Kore: verbatim V1 audit (Dec 18 2026)

Status: AUDIT. Francis rejected every V2 proposal on Dec 18 (11:03 UTC). He said it "does not inspire confidence that ANY of your threads ever even analyzed their V1s". This file quotes every V1 statement about Kache Kore word for word, with its page. It then lists each place the V2 work missed or contradicted V1, and every V1 technology the V2 docs must carry unless V2 explicitly supersedes it.

Sources: every file on `main` that mentions Kache Kore or bLLC (`git grep -i "kache|bllc"`). That is the hub, Elementalist, the ZAM tile, five CPU core pages, Sonoral, Thread Director, Klangkerne, three family pages, the tile catalog and the floorplan scripts, plus 107 generated SKU pages and `skus.json`. Under Francis's Dec 18 ruling, the family pages win over the generated SKU pages wherever the two disagree. A quote marked … continues across a page element.

## 1. V1 facts, quoted

### 1.1 Hub, `Intel/Eventide/index.html`

1. Die diagram: "KACHE KORE™ L4 4GB bLLC".
2. 04A node card: "Tiles built on 04A Compute, Kache Kore™, iGPU (Arc E1080), HNPU". The same card says "Intel 04A Half-Nanometer Performance Node", "0.4nm-class GAA w/ GaNSi gate material", "Gate-All-Around nanosheet, 4-stack", "Ruthenium local interconnect, MoSi² contact", "PowerVia 2.0 backside PDN + Hybrid Bonding", "Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond", "0.35V min operating; sub-threshold Vt control ±2mV", "GaNSi substrate lateral thermal spreading; peak 850 W/m·K".
3. FOveros 2.0 card: "tile-to-tile signaling latency drops by ~70%. This is what makes the 4× E1080 GPU multi-tile configuration possible — and what makes Kache Kore™ an effective bLLC for the entire SoC at once." It also gives "448 Tbps aggregate photonic bandwidth", "0.08 pJ/bit (vs ~2.5 pJ/bit electrical)", "PAM-8 silicon photonic ring modulators; 1310nm wavelength" and "Hybrid copper+photonic; copper used for low-latency control paths".
4. Lunar Eclipse core card: "L2 cache 3 MB/core Shared with Kache Kore™ L4".
5. Core-tier note: "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."
6. Cache section "Cache Architecture · Intel 04A Kache Kore™ How Intel Beats x3D": "AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU. The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data. Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously."
7. Comparison, AMD column: "3D V-Cache · 64 MB or 96 MB stacked SRAM · CPU-only benefit · Does not help GPU workloads · High cost: stacked silicon process · Fixed allocation, no dynamic sharing".
8. Comparison, Intel column: "Kache Kore™ · 4 GB bLLC — 40× AMD V-Cache size · CPU, GPU, NPU all benefit · Shared across all APU tiles via photonics · Intel 04A — cost-efficient at 0.4nm · HW Thread Director dynamically routes hot data".
9. Stats: "4 GB bLLC on Intel 04A", "×40 vs AMD 3D V-Cache size", "100% APU-unified (CPU + GPU + NPU)", "−70% DRAM round-trips for hot worksets".
10. "GAMING IMPACT": "1% low frametime stability Near-eliminated stutter"; "Open world streaming Full zone held in bLLC"; "GPU framebuffer caching bLLC reduces VRAM pressure"; "AI model inference Model weights cached in bLLC".
11. E1080 spec: "Memory Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)".
12. Memory section: "All tiles — CPU, GPU, NPU, audio, display — share this unified memory space via the photonic fabric, with the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency." Table rows: "bLLC (Kache Kore) 4 GB L4 — masks ZAM latency"; "4 GB bLLC Cache".
13. Atom: "No Compute Tile, no Elementalist GPU, no Kache Kore —"; Atom 500 card "No HNPU, no Kache Kore, no BionzXR"; Atom Ultra card "No HNPU, no Kache Kore".

### 1.2 Elementalist, `Intel/Eventide/GPU/Elementalist/index.html`

14. "Feingeometrie Engine … with the full cluster hierarchy resident on-package in Kache Kore's 4 GB bLLC. It shares PHR's residency mechanism with RT's BVH caching — one cache infrastructure, two consumers."
15. "Sampler Feedback Streaming loads only the mip levels and texture regions the frame actually samples into Kache Kore, cutting effective VRAM pressure and the ZAM bandwidth spent on speculative residency."
16. Multiplier table: "Kache Kore bandwidth absorption 1.25×", inside "Compounded ~4.8–5×".
17. "BVH construction, refit, pruning and residency run on dedicated silicon instead — the Symbiotic BVH Pipeline, the Kache Kore Prune Array, Persistent Hierarchy Residency and the Photonic Ray Mesh".
18. RTU5 table: "Ray culling KPA (near-memory)"; "Static BVH residency PHR (Kache Kore 4 GB)".
19. SBP diagram: "FOveros 2.0 zero-copy · <8 ns Completed nodes stream to Kache Kore 4 GB bLLC · no PCIe round trip".
20. "Before dispatch, the KPA pruning ALUs test each ray against bounding boxes inside Kache Kore's SRAM bitlines. Misses are discarded in-cache".
21. "The Kache Kore Prune Array embeds low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines. Rays that miss their bounding box are discarded in-cache at the tile-level L3, ahead of an L4 miss, before reaching an RTU5 execution unit."
22. "Persistent Hierarchy Residency pins the static world-geometry BVH in Kache Kore's 4 GB across frames; only dynamic subtrees are refit by SBP each frame. The same residency mechanism backs Feingeometrie's cluster caching and the GI-proxy BLAS — one cache infrastructure, several pipelines."
23. "Six tiers — L0 through the Kache Kore L4 and out to terabyte-class ZAM — form one coherent hierarchy with no PCIe wall. The centerpiece is Kache Kore: a 4 GB bLLC (bandwidthLLC) fabricated on Intel 04A alongside the compute tiles. For the GPU, Kache Kore acts as an enormous L4 cache that absorbs the working set of most 1440p and many 4K game frames entirely on-package, eliminating the latency penalty of DRAM round-trips."
24. "a new 24 MB tile-level L3 shared across the Xe5-core clusters, RTU5 and XMX5 — where the KPA pruning logic sits before a miss falls through to Kache Kore — with hardware cache coherency across tiles via FOveros 2.0. When a tile's L2 misses, the request hits Kache Kore at ~8 ns latency — comparable to dedicated GDDR7 on discrete GPUs".
25. "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore, ensuring that bandwidth-critical data stays on-package."
26. "Cache-miss latency disadvantage is largely masked by Kache Kore's 4 GB bLLC for hot working sets." Table: "Kache Kore bLLC (L4) 4 GB"; "Kache Kore latency ~8 ns".
27. "The prior hierarchy was L0-instruction only, 128 KB L1, 8 MB L2 and the Kache Kore L4 — with no L0-data and no tile-level L3." Tier card: "L4 Kache Kore bLLC 4 GB on-package · unchanged this generation".
28. "L4 · Kache Kore, 4 GB bLLC (unchanged). The on-package bandwidth LLC at ~8 ns. It absorbs whole 1440p and many 4K frame working sets, holds PHR's pinned static BVH and Feingeometrie's cluster hierarchy, and is the destination SBP streams completed nodes into."
29. "The E1080's 4 GB is cache (Kache Kore bLLC), not its memory ceiling. Its VRAM is the top X9 platform's unified pool: up to 2 TB on-package ZAM (5–6 TB/s) plus up to 2 TB DDR6 — up to 4 TB, addressed by the 4× E1080. More capacity than Zeus's 2.25 TB, on a faster memory class (ZAM vs LPDDR5X), with the 4 GB bLLC on top."

### 1.3 ZAM tile, `Intel/Eventide/Tile/ZAM/index.html`

30. "the base configuration uses no DDR memory at all. … Kache Kore’s 4 GB bLLC masks the latency trade-off."
31. Stat: "~8 ns Kache Kore Latency bLLC hot cache access".
32. "raw access latency is approximately 40% higher than GDDR7. … The Kache Kore™ 4 GB bLLC at ~8 ns access time masks the latency for hot data, making the disadvantage invisible for the vast majority of access patterns."
33. "For latency-sensitive CPU workloads with small working sets that miss the bLLC, DDR6 provides better worst-case access times."
34. "The Hardware Thread Director and memory scheduler automatically place data on the optimal tier: hot working sets on Kache Kore™ bLLC, active runtime data on ZAM, large datasets and staging buffers on DDR6."
35. "If the texture is hot, it lives in Kache Kore. If it is warm, it lives in ZAM. If it is cold, it lives in DDR6. The memory scheduler handles tier placement transparently."
36. "The coherency protocol operates over FOveros 2.0’s photonic interconnect at sub-2 ns signalling latency".
37. "The hottest working set — textures currently being rendered, shader constants in active use, physics simulation state — is pinned in the Kache Kore™ 4 GB bLLC at approximately 8 ns latency, comparable to dedicated GDDR7 on discrete GPUs."
38. "the entire game world can reside in DDR6 (up to 1 TB), with the active play area in ZAM, and the immediate frame requirements in Kache Kore. As the player moves through the world, data migrates automatically through the tiers. The Hardware Thread Director coordinates the pre-fetch engine".
39. Data-flow diagram: "KACHE KORE bLLC 4 GB · Hot working set Near-zero latency for active data ~8 ns"; "Data flows automatically through tiers via Hardware Thread Director predictive pre-fetch. Zero CPU staging. Zero driver copies."

### 1.4 CPU core pages

40. Lunar Eclipse (`CPU/LunarEclipse`): "Kache Kore™ access Full — FOveros 2.0 photonic"; "L2 3MB → bLLC 4GB"; "the Lunar Eclipse UHE cores carry a 48 KB L0 extra-LLC and 128 KB private L1 feeding a 3 MB private L2, with full, first-class access to the 4 GB Kache Kore™ L4 bLLC."
41. Lunar Eclipse: "the L2 miss path first reaches the 8 MB LP Island L3 (shared with LPE cores on the same 06E tile), then continues through FOveros 2.0 to the shared Kache Kore™ bLLC. At 4 GB, the bLLC covers working sets that would otherwise require DRAM access, and FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency."
42. Lunar Eclipse: **"This flat cache access model — where every core in the system, regardless of tile, sees the same bLLC latency through the photonic fabric — is what allows the Thread Director to make clean dispatch decisions without worrying about cache residency. A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level, because the bLLC is shared and the coherency protocol operates at the system level through the photonic fabric."**
43. Lunar Eclipse: "Full-bandwidth photonic fabric connection to Kache Kore™ bLLC. No memory penalty despite being on a separate tile and process node."
44. Solar Eclipse (`CPU/SolarEclipse`): "reduces the frequency of FOveros 2.0 photonic fabric accesses to Kache Kore™ — which, while fast, are not zero latency"; "the Kache Kore™ 4 GB bLLC acts as a shared, APU-wide fourth tier. Accessed via FOveros 2.0 photonic fabric at roughly 70% lower latency than DDR6 DRAM, the bLLC eliminates most DRAM round-trips for hot working sets. For the Solar Eclipse specifically, this matters during V8 HyperBOOST burst windows: the burst sequence depends on all 8 UHP cores having rapid access to their working sets simultaneously — the bLLC makes this possible without each core competing for DRAM bandwidth."
45. Darkmont (`CPU/Darkmont`): "L2 misses are first absorbed by the 8 MB LP Island shared L3 … before reaching the 4 GB Kache Kore™ bLLC via FOveros 2.0 photonic fabric, ensuring that even cache-miss-heavy background tasks don’t need to wake the Compute Tile for DRAM bandwidth."; "Full bLLC access from LP Island — no bandwidth penalty for background tasks that exceed L2 working set."
46. Sunset Cove (`CPU/SunsetCove`): "Token generation in LLM inference is memory-bandwidth and IPC limited. P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC create an optimal local inference environment."
47. Venusmont (`CPU/Venusmont`): "L2 misses first reach the 12 MB Compute Tile shared L3 (48 MB total across 4 tiles) before exiting through the FOveros 2.0 photonic fabric to the Kache Kore™ 4 GB bLLC — which, at APU-shared scale, means all 288+ SPE cores ultimately share the same 4 GB last-level cache resource."

### 1.5 Other pages

48. Sonoral (`Technology/Sonoral`): "The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from"; "a 9 ns bLLC round-trip would cost ~22 potential ray-steps per fetch at TE rates."
49. Klangkerne (`Tile/Klangkerne`): "A full scene lands at 14–60 MB, against 400 MB–1.2 GB for its graphics counterpart, and lives in shared bLLC beside it."; "the bLLC/ZAM memory story, cluster scaling from Core 500 to Xeon 500".
50. Thread Director (`Technology/ThreadDirector`): "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns, no PCIe-equivalent round trip — where RTU5 reads them for intersection."
51. Family pages: Atom 500 "no Kache Kore" (twice); Atom Ultra 500 "No Compute Tile, no Elementalist GPU, no Kache Kore"; Xeon 500 "Built From … Kache Kore". The Core 500, Core i500 and Core Ultra 500 family pages do not mention Kache Kore.

### 1.6 Tile catalog and floorplan scripts (render every SKU's tile view)

52. `Intel/Eventide/assets/tile-catalog.js`: name "Kache Kore™"; codename **"L4 / bLLC Shared Cache Interposer"**; category **"Cache · Fabric Hub"**; node **"Intel 04A / 06E hybrid interposer"**; tagline "Every tile's shortest path to everywhere else."; short "The physical and logical center of the package — a shared L4/bLLC cache interposer that every other tile connects through over FOveros 2.0."
53. Same entry: "Kache Kore sits at the physical center of the Eventide package. Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile."
54. Same entry: "tiles that are most latency-sensitive to Kache Kore (Compute, LP Island, HNPU, ZAM) sit in the innermost ring around it. Tiles with looser latency budgets (wireless, camera, security, display) sit in the outer ring, furthest from the cache fabric."
55. Same entry: "Acts as a latency-hiding cache layer for ZAM/DDR6 — hot working sets stay resident here instead of round-tripping to package memory."; "Shared across CPU, GPU and NPU tiles simultaneously, letting a texture written by a GPU tile or an activation written by HNPU be read by a Compute Tile without leaving the cache hierarchy."
56. ZAM entry: "Works alongside the Kache Kore™ L4 / bLLC cache pool as a latency-hiding layer for large working sets."
57. Glossary: "Kache Kore": "A large shared L4 / bLLC cache pool acting as latency-hiding DRAM for hot working sets, shared across CPU, GPU and NPU tiles."; "DirectStorage": "Intel DirectStorage 2.0 — a staged data path from DDR6 through ZAM to the Kache Kore bLLC for fast asset streaming."
58. `Intel/Eventide/assets/tile-sizes.js`: "Kache Kore — 4GB of shared bLLC at the physical center of the package. "Somewhat big" — real SRAM area, a clear centerpiece, sized between a Compute Tile and an E1080." `KACHE_KORE_NM = { w: 11500000, h: 11000000 }` (11.5 × 11.0 mm, about 126.5 mm²).
59. `Intel/Eventide/assets/spec-engine.js`: "the GPU block anchors the full-height left edge, Kache Kore sits against its right edge vertically centred, the Compute block sits top-right with its corner against Kache"; "The Compute tiles split into a row ABOVE Kache and a row BELOW it".

### 1.7 Generated SKU pages (lower authority: the family page wins)

60. X9-599HKX: "FOveros 2.0 photonic · direct link to Kache Kore™ and Thread Director"; "4 GB · shared cache interposer at the physical center of the package"; "Total SRAM Cache (approx.) ~56 MB SRAM + 4 GB L4 bLLC"; "Kache Kore™ Round-Trip Latency … 9 ns typical"; "~+40% vs GDDR7 · masked for hot data by Kache Kore™ (~8ns)"; "L3 (LP Island, shared) … 8 MB (Kache Kore™ shared)".
61. Kache sizes per SKU (`skus.json` `bllcGB`): Core 500 0.5–3 GB, Core i500 1–4 GB, Core Ultra 500 2–4 GB, Xeon 500 3–4 GB, Atom none. These were the input to Francis's Dec 17 "4×" card.
62. DirectStorage value line: "NVMe → DDR6 staging → ZAM runtime → Kache Kore™ bLLC hot data" (C, U, X pages); "NVMe → DDR6 → Kache Kore™ bLLC hot data" (I pages).

## 2. Where the V2 work missed or contradicted V1

| # | V1 (item above) | What V2 did | Kind |
|---|---|---|---|
| 1 | Kache is the **"Shared Cache Interposer"**, a **"Fabric Hub"** that "every other tile connects through" (52–53, 60) | V2 modelled Kache as a stacked tile in a central slot (floorplan B6c), reached over point-to-point paths of 10 mm (CPU) and 37 mm (GPU). It never treated Kache as the interposer or fabric hub that tiles attach to. The fabric-hub role and its routing cost are absent from ACTIVE, ROUND6 and ROUND7 | **Missed identity, and contradicted in the latency model** |
| 2 | Node **"Intel 04A / 06E hybrid interposer"** (52) | The V2 docs quote only "built on Intel 04A" and present the 06E IGZO tier as a V2 decision. V1's tile catalog already gives 04A/06E hybrid | Missed V1 fact. Francis's tier decision is consistent with it |
| 3 | **Flat access model:** "every core in the system, regardless of tile, sees the same bLLC latency" (42) | Near-Port Banks (H2), the GPU-corner path (H5), and different CPU and GPU hit figures (2.45–2.58 ns against 2.04–2.16 ns) make latency depend on tile and bank. That breaks the property V1 says Thread Director relies on | **Contradicted V1** |
| 4 | Coherency: "no cache coherency penalty at the bLLC level … coherency protocol operates at the system level" (42); "sub-2 ns signalling" (36); "hardware cache coherency across tiles" (24) | No V2 round covers coherency, the directory or snoop filtering | Missed |
| 5 | Ring placement: innermost ring is "Compute, LP Island, HNPU, ZAM" (54) | V2 put every E1080 at a Kache corner (H5, B6c) and never used V1's ring order. The V1 floorplan script (59) puts Kache against the GPU block, which V1's ring list does not name. That is a V1 internal conflict V2 never flagged | Missed, plus an unflagged V1 conflict |
| 6 | "~70% lower latency than DDR6 DRAM" (41, 44) | Never cited. The V2 latency rounds compared only against V1's ~8 ns | Missed |
| 7 | Hub stats: "−70% DRAM round-trips for hot worksets", "100% APU-unified" (9) | Never carried | Missed |
| 8 | GAMING IMPACT rows (10): stutter, full zone held, framebuffer caching, model weights in bLLC | V2 covered none of the gaming rows. Its LLM work put **weights in ZAM and only KV in Kache** on X9, against V1's "Model weights cached in bLLC" | **Missed (gaming); contradicted (weights)** |
| 9 | "Kache Kore bandwidth absorption 1.25×" in the GPU multiplier stack (16) | Never cited. The V2 bandwidth round (ACTIVE §3) never tied 48 TB/s to this multiplier | Missed |
| 10 | Absorbs "most 1440p and many 4K game frames" (23, 28) | V2's game working sets of 6 and 10 GB (ROUND7) are assumptions and were never checked against this V1 claim | Missed |
| 11 | KPA ALUs are "in Kache Kore's SRAM bitlines" (20–21), but the same page also places KPA "at the tile-level L3, ahead of an L4 miss" (21, 24) | The V2 README lists KPA "inside Kache's SRAM bitlines" only. It never flagged the V1 conflict, and never asked whether KPA fits in the IGZO tiers, which are not SRAM | Missed V1 conflict and a V2 consequence |
| 12 | Placement by temperature: "hot … Kache, warm … ZAM, cold … DDR6", run by Thread Director pre-fetch (34–35, 38–39) | V2's KV Balanced Split places data by **bandwidth share**, not by temperature. That is a different rule from V1's, and it was never reconciled | **Contradicted the V1 placement model** |
| 13 | "For latency-sensitive CPU workloads with small working sets that miss the bLLC, DDR6 provides better worst-case access times" (33) | Not used in the i500 or DDR6 work (ROUND8) | Missed |
| 14 | Darkmont: background tasks "don’t need to wake the Compute Tile" (45) | The step-2 retention route empties the hot tier on idle, and its effect on LP Island background work (first touch at IGZO 8.6–13 ns) was never checked against this | Missed |
| 15 | V8 HyperBOOST depends on the bLLC (44) | Never covered | Missed |
| 16 | CPU LLM inference: "P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC" (46) | V2's KV work covered the HNPU and GPU only. The CPU path appears only in the late i500 K3 | Missed |
| 17 | "all 288+ SPE cores … share the same 4 GB" (47) | Never covered | Missed |
| 18 | Sonoral "9 ns bLLC round-trip … ~22 potential ray-steps" (48) | V2 proposed ~2.5 ns without checking what that does to SoRT's local-LUT rationale | Missed cross-page effect |
| 19 | Klangkerne scales "from Core 500 to Xeon 500" with its scene in bLLC (49) | V2 did not catch that another V2 thread dropped Kache on Core 500, i500 and Ultra | Missed (now covered by the canonical table) |
| 20 | Footprint: 4 GB at 11.5 × 11.0 mm, "real SRAM area … sized between a Compute Tile and an E1080" (58) | V2 used 553 mm² over two tiers for 16 GB and never compared it with V1's 126.5 mm² for 4 GB | Missed |
| 21 | "~8 ns … comparable to dedicated GDDR7 on discrete GPUs" (24, 37) | V2 re-framed latency as "~2.5 ns" and as a headline. Headline wording is Francis's | Overstepped |
| 22 | V1 says "Foveros 2.0" on the Thread Director and Elementalist coherency lines (24, 50), and "FOveros 2.0" elsewhere | Not flagged | Missed V1 spelling conflict |
| 23 | The V2 README §1 says the V1 words "stay as the product identity" | That claims V1 wording carries over, which Francis has ruled out | Broke a rule |
| 24 | Hub AMD column: "64 MB or 96 MB stacked SRAM" (7) and "×40" (9) | V2 changed the comparison to 85× against 192 MB (9950X3D2) | Proposal (now rejected). V1's 40× stands |

## 3. V1 technologies the V2 docs must carry (unless V2 supersedes them)

Status key:
- **Carry:** write it into the V2 doc as it stands in V1.
- **Superseded by:** a Francis decision replaces it, and the decision is named.
- **Check:** a Francis node decision may change it. The node docs own it.

| V1 technology (item) | Status in V2 |
|---|---|
| Kache Kore as the L4 / bLLC Shared Cache Interposer and Fabric Hub at the package centre (52–53) | **Carry.** Missing from the V2 docs |
| 04A / 06E hybrid interposer node (52) | **Carry.** Consistent with Francis's Dec 15–16 tier decision (SRAM hot tier on 04A, IGZO 2T0C on 06E) |
| Direct FOveros 2.0 photonic short-path to every tile (6, 53) | **Carry.** FOveros 2.0 V2 is Francis-approved (Dec 15) and locked (Dec 16) |
| Ring placement: Compute, LP Island, HNPU and ZAM innermost (54) | **Carry.** Missing |
| Flat access model, same bLLC latency for every core (42) | **Carry.** The rejected Near-Port Banks and GPU-corner levers contradicted it |
| System-level coherency, no bLLC coherency penalty on migration (42, 36) | **Carry.** Missing |
| Thread Director hot-data routing and predictive pre-fetch across Kache/ZAM/DDR6 (8, 34, 38–39) | **Carry** |
| Placement by temperature: hot in Kache, warm in ZAM, cold in DDR6 (35) | **Carry** |
| Kache Kore Prune Array, near-memory ray–AABB pruning in SRAM bitlines (17–21) | **Carry**, with the V1 L3-vs-bitline conflict flagged |
| Persistent Hierarchy Residency: static BVH, Feingeometrie clusters, GI-proxy BLAS (14, 18, 22) | **Carry** |
| Sampler Feedback Streaming into Kache (15) | **Carry** |
| Smart Memory Tiling: mip levels and shader constants (25) | **Carry** |
| SBP zero-copy node streaming into Kache, "<8 ns" (19, 50) | **Carry** |
| Bandwidth absorption ×1.25 in the GPU multiplier stack (16) | **Carry** |
| DirectStorage 2.0 staged path (57, 62) | **Carry**, per family: i500 NVMe → DDR6 → Kache; Core 500 NVMe → ZAM → Kache (family page: no DDR6) |
| Acoustic BLAS and Klangkerne scene residency in bLLC (48–49) | **Carry** |
| LP Island first-class access through the 8 MB LP Island L3 (40–41, 45) | **Carry** |
| V8 HyperBOOST burst support (44) | **Carry** |
| CPU LLM inference with P-SMT, AMX and bLLC (46) | **Carry** |
| Size, V1 4 GB, and the "40×" AMD comparison (1, 8) | Size **superseded** by Francis's Dec 17 card: X9 16 GB, others min(4 × V1, 12 GB), Atom none. The comparison wording is Francis's to set |
| Latency, "~8 ns" and "9 ns typical" (24, 48, 60) | **Carry.** The V2 latency proposals are rejected |
| 04A node technologies Kache's SRAM sits on (2): GaNSi GAA 4-stack nanosheet, Ruthenium local interconnect, MoSi² contact, PowerVia 2.0, ASSI 2.0 0.4 µm hybrid bond, 0.35 V floor, ±2 mV Vt control, GaNSi 850 W/m·K spreading | **Carry**, written into the Kache doc. **Check** each against Francis's 04A decisions (`nodes/04A/`, FRANCIS-DECISIONS.md) |
| 06E node technologies on the IGZO side (hub 06E card): FinFlex GAA with efficiency-biased Vt, <0.3 nA/µm gate leakage, multi-Vt adaptive body biasing, resonant clock mesh, PowerVia 1.5, per-cluster DVFS, clock- and power-gate in <1 ns, sub-µW idle per cluster | **Carry**, written into the Kache doc. **Check** against `nodes/06E/` |
| FOveros 2.0 V1 figures: 448 Tbps, 0.08 pJ/bit, PAM-8 at 1310 nm, hybrid copper control paths (3) | **Superseded in part** by Francis-approved FOveros V2 decisions (FRANCIS-DECISIONS.md: 10 fJ/bit, comb-fed coherent Rx with 16-QAM and PAM-8 fallback). The hybrid copper control path still needs carrying |
| SECDED and scrub on the memories (V2, Dec 16) | V2 addition (Francis), not V1 |

## 4. What stands after the rejection

**Francis decided (these stand):**
- Tiers: SRAM hot tier on 04A, IGZO 2T0C on 06E.
- Placement: central, never under the GPUs.
- Sizes: X9 16 GB; others min(4 × V1, 12 GB); Atom none. The canonical table is in the README.
- Heat-Aware Refresh Ladder.
- Family memory facts from the family pages (Dec 18 ruling).

**Rejected (Francis, Dec 18, 11:03 UTC):** every other item in ACTIVE, RETENTION, ROUND4–ROUND8, V2-SUMMARY, V2-REPORT and both decks. That includes:
- the latency levers H1–H6;
- 48 TB/s and fabric options F1 and F2;
- the retention ladder steps, rungs and routes R1 and R2, and Wake Warm;
- KV Balanced Split, the glyph pin and K3;
- every figure built on these.
