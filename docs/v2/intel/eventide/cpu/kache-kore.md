# Kache Kore V2: V1 framing, claims ledger, surpass list, open questions

Status: DRAFT for coordinator review. Internal doc. G/S/TRL labels live here only.
Status (Dec 15): tier technology is decided by Francis (SRAM hot tier plus IGZO 2T0C gain-cell capacity tiers, Dec 15 card). Placement is decided by Francis (Dec 15): Kache Kore stays central, in the locked B6c layout as 2 stacked tiers in the central slot. Open: which node each tier is built on (section 7). Its x3D section is reframed as native stacking (PR 162).

## 1. V1 framing (quoted verbatim from the V1 pages)

Sources: `Intel/Eventide/index.html` (hub: Silicon Foundation, Packaging, Kache Kore section, ZAM memory section, product tiers), `GPU/Elementalist/index.html`, `Tile/ZAM/index.html`, `Technology/Sonoral/index.html`.

Tile spec line: "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."

Section kicker and title: "Cache Architecture · Intel 04A" / "Kache Kore™" / sub-head "How Intel Beats x3D".

Lead paragraph: "AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU."

Second paragraph: "The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data. Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously."

Comparison card, left "AMD 3D V-CACHE": "3D V-Cache · 64 MB or 96 MB stacked SRAM", "CPU-only benefit", "Does not help GPU workloads", "High cost: stacked silicon process", "Fixed allocation, no dynamic sharing".

Comparison card, right "INTEL KACHE KORE™ bLLC": "4 GB bLLC — 40× AMD V-Cache size", "CPU, GPU, NPU all benefit", "Shared across all APU tiles via photonics", "Intel 04A — cost-efficient at 0.4nm", "HW Thread Director dynamically routes hot data".

Badges: "4 GB bLLC on Intel 04A", "×40 vs AMD 3D V-Cache size", "100% APU-unified (CPU + GPU + NPU)", "−70% DRAM round-trips for hot worksets".

Gaming impact rows: "1% low frametime stability — Near-eliminated stutter", "Open world streaming — Full zone held in bLLC", "GPU framebuffer caching — bLLC reduces VRAM pressure", "AI model inference — Model weights cached in bLLC".

Memory section: "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency"; "bLLC (Kache Kore) 4 GB L4 — masks ZAM latency".

Product tiering: Kache is absent from Atom ("no Kache Kore"), present on Core 500 / Xeon 500.

### 1b. V1 Kache content from the other V1 pages (verbatim, added Dec 15)

- **Kache Kore Prune Array (KPA):** "The Kache Kore Prune Array embeds low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines. Rays that miss their bounding box are discarded in-cache" (Elementalist).
- **Persistent Hierarchy Residency (PHR):** "Persistent Hierarchy Residency pins the static world-geometry BVH in Kache Kore's 4 GB across frames" (Elementalist). Feingeometrie: "full cluster hierarchy resident on-package in Kache Kore's 4 GB bLLC".
- **Smart Memory Tiling:** "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore" (Elementalist, ZAM).
- **Tier placement** (ZAM): "If the texture is hot, it lives in Kache Kore. If it is warm, it lives in ZAM. If it is cold, it lives in DDR6. The memory scheduler handles tier placement transparently."
- **Sonoral:** "bLLC (Kache Kore)Shared with CPU/GPU; up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns"; "The acoustic BLAS lives in shared bLLC (Kache Kore)".
- **Latency** (Elementalist): "When a tile's L2 misses, the request hits Kache Kore at ~8 ns latency — comparable to dedicated GDDR7".

## 2. V1 claims ledger

| # | Claim (V1 words) | Mechanism given | Precedent | Gap / status |
|---|---|---|---|---|
| K1 | "4 GB beyond-Last-Level Cache tile built on Intel 04A" | Tile on 04A (hub); "fabricated on Intel 04A alongside the compute tiles" (Elementalist) | AMD 3D V-Cache (SRAM stacked on CPU die, 64/96 MB); Intel Ponte Vecchio large on-package L2 | **Placement decided (central, B6c). Node per tier open** (section 7). |
| K2 | "directly connected to every tile ... via FOveros 2.0 photonic short-path" | Photonic fabric | Photonic links at 2–3 ns hop (floorplan doc model) | Model-only. Floorplan model: GPU→Kache 2.6–2.9 ns. Hub Thread Director section: "sub-8ns" (zero-copy). Neither is measured. |
| K3 | "Where AMD's x3D tops out at 192 MB" | Comparison | 192 MB is the 9950X3D2 (single package, two V-Cache CCDs), per the V2 audit | **Keep.** V1 is correct (section 7). |
| K4 | "over 4,000 MB", "×40 vs AMD V-Cache" | Capacity | 96 MB X3D → 4,096 MB is ×42.7 | Arithmetic OK. 4 GB is 4,096 MiB; "over 4,000 MB" is loose. |
| K5 | "−70% DRAM round-trips for hot worksets" | Hit-rate model | none cited | **Needs a stated workload and hit-rate baseline** before it goes in the docs as a figure. V1 canon; kept. |
| K6 | "Near-eliminated stutter", "1% low frametime stability" | Streaming hides DRAM | none cited | V1 canon. Keep with a hit-rate model in the docs, and a test condition before a figure is quoted. |
| K7 | "cache-latency DRAM for the entire APU" | 4 GB working set | Large SRAM caches exist (MI300X 256 MB Infinity Cache, PVC) | "Cache-latency DRAM" is a phrase; the ~8 ns figure (section 1b) supports it. |
| K8 | "cost-efficient at 0.4nm" | 04A SRAM | none | Floorplan model puts 04A SRAM at 12.3× shrink vs 22 nm (speculative node). Not cost data. |
| K9 | "shared across CPU, GPU, and NPU simultaneously" | Photonic | Shared L3/MALL caches exist (AMD MALL, Apple SLC) | Real precedent. "Simultaneous" needs an arbitration model. |
| K10 | Kache is a "bLLC" that "masks ZAM latency" | L4 in front of ZAM | eDRAM L4 (Intel Crystal Well, 128 MB, Haswell) is real precedent | Grounded idea. The 4 GB size is the speculative part. |
| K11 | KPA: "embeds low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines" | Near-memory compute in Kache | — | Needs SRAM bitlines, which constrains the tier choice (section 7). |
| K12 | PHR: "pins the static world-geometry BVH in Kache Kore's 4 GB across frames" | Pinned residency | — | Capacity claim. Shares mechanism with RT BVH caching. |
| K13 | Smart Memory Tiling: "pins frequently-accessed texture mipmap levels and shader constants in Kache Kore" | Pinned residency | — | V1 canon. Needs a hit-rate model. |
| K14 | "If the texture is hot, it lives in Kache Kore … warm … ZAM … cold … DDR6" | Hot/warm/cold tiering | — | V1 canon. Placement is handled by the memory scheduler. |
| K15 | Sonoral: "up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns" | Capacity by SKU | — | Implies Kache capacity scales by SKU. The V2 docs must say so. |
| K16 | KPA location: "pruning ALUs directly in Kache Kore's SRAM bitlines" vs "discarded in-cache at the tile-level L3, ahead of an L4 miss" and "L3 … is where the KPA pruning logic sits" (Elementalist) | — | — | **V1 internal conflict, awaiting Francis** (section 7). |

## 3. Surpass list (concrete technologies, numbers, labels)

Footprint and tier numbers are arithmetic on the floorplan model. Final geometry follows whichever placement Francis picks.

**S1. Stacked 06E capacity: SRAM hot tier plus IGZO capacity tiers (tier technology decided by Francis; placement open).**
- Mechanism: a 4 GB Kache built as 2 stacked tiers in the central slot of B6c (decided by Francis): a SRAM hot tier (KPA bitlines, PHR pins) plus an IGZO 2T0C capacity tier. Node per tier is open (section 7).
- Area: CACTI 7 at 22 nm gives ~1.08 mm²/MB for large SRAM (floorplan doc). 06E SRAM shrink 9.2× vs 22 nm (speculative node) gives ~0.117 mm²/MB, so 4 GB of pure SRAM is ~480 mm² raw before overhead. IGZO gain-cell density is assumed ~3–4× SRAM (S, to be confirmed with Francis's data), which cuts the capacity share to roughly 120–160 mm² raw for 4 GB. Both are arithmetic on assumptions, not measurements.
- Grounding: G for stacking (AMD 3D V-Cache on CPU; Foveros Direct hybrid bonding on Intel products). S for 06E density, IGZO density and the tier split.
- What must be true: (a) the 06E SRAM and IGZO densities; (b) the chosen stack stays inside its thermal limit beside the GPU and CPU blocks, since SRAM and IGZO leakage rise with temperature. Needs a HotSpot run on the chosen placement. The floorplan thread owns that run.
- Gain it buys: GPU and CPU share one 4 GB pool with a short hop, instead of a photonic round trip. Needs the latency number (section 4, Q2).

**S2. Kache as a shared bLLC with per-client partitions.**
- Mechanism: slices with a way-partitioned policy that the HW Thread Director sets per profile (AFFINITY). Partition classes: CPU hot set, GPU framebuffer and texture, NPU weights.
- Grounding: G for AMD MALL and Apple SLC shared caches, and Intel LLC way partitioning (CAT). S for the dynamic per-profile policy.

**S3. Predictive prefetch from the LPNPU into Kache.**
- Mechanism: LPNPU predicts the next working set from workload class and stages it into Kache before the thread is runnable.
- Grounding: G for hardware prefetch and learned prefetchers in research. S for the scale and the LPNPU link. Needs a hit-rate model.

**S4. Kache as a model-weight cache for NPU inference.**
- Mechanism: pin the top layers of a quantised model in Kache. A 7B model at 4-bit is about 3.5 GB of weights, leaving some headroom for KV cache.
- Grounding: the weight arithmetic is simple. S for resident weights across requests on a laptop. Needs a bandwidth model, since weights are read each token.

**S5. Measure, don't assert: a Kache latency and hit-rate budget.**
- Run CACTI 7 at 22 nm for 1 GB and 4 GB arrays to get a latency ratio, then scale by the node factors (speculative). Output to `docs/v2/_toolbox/` once run.

## 4. Open questions for the coordinator

1. **Node per tier (section 7).** Placement is decided (central, B6c). The node for each tier is open.
2. **Latency figure.** Keep the hub's "sub-8 ns" as measured load-to-use (coordinator ruling). The docs carry the model figures: 2.6–2.9 ns per photonic hop, and CACTI for ratios.
3. **192 MB line.** Kept (K3).
4. **KPA location (K16).** Awaiting Francis.
5. **Tier technology.** Decided by Francis (SRAM hot tier plus IGZO 2T0C capacity tiers).

## 5. Back-up

Branch `claude/project-thread-7ij8m4-audit-fixes`, PR into `v2-docs`. Merge only on the coordinator's OK.

## 6. Coordinator rulings (Dec 15)

1. Kept: the hub claim stays "sub-8 ns", defined as measured load-to-use.
2. Process nodes on the page: "four process nodes" (04A, 06E, 14A-E, Foveros 2.0). Where V1 says "three in-house nodes", the fix is "four".
3. Placement is decided by Francis: central, as in B6c (section 7). Earlier "under the GPUs" versions are revoked.
4. No page specs yet. Pages come after the nodes are finished.

## 7. Audit fixes (Dec 15, from the read-only V2 audit; these supersede earlier sections)

1. **Tier technology: decided by Francis** (SRAM hot tier plus IGZO 2T0C gain-cell capacity tiers, Dec 15 card). Section 3 S1 area math is updated. IGZO density is an S assumption.
2. **Placement: decided by Francis (Dec 15).** Version A: Kache Kore stays central, as in the locked layout, and is never under the GPUs. In B6c it is 2 stacked tiers in the central slot. The earlier versions B (under the GPUs, B4) and C (hybrid, 04A hot tier plus GPU-side capacity) are revoked. Open: only which node each tier is built on.
3. **192 MB is kept.** The 9950X3D2 (single package, two V-Cache CCDs) is 192 MB total. V1 is correct, and the "drop 192" ruling is withdrawn. The 9950X3D's 128 MB total (96 MB stacked) remains a docs-only reference.
4. **V1 content added:** KPA (K11), PHR (K12), Smart Memory Tiling (K13), hot/warm/cold tiering (K14), and Sonoral's "up to 4 GB on top-spec Core x9" with the 9 ns SoRT round-trip (K15).
5. **KPA location is an open V1 inconsistency** (K16), awaiting Francis. The options: (i) KPA in Kache's SRAM bitlines, as the named mechanism says; (ii) KPA as a front filter in the tile-level L3, as the other V1 lines say; (iii) both, with the L3 filter ahead of the Kache bitline stage.
6. **Latency:** V1's "~8 ns" (Elementalist, ZAM) and "9 ns" round-trip (Sonoral, which includes a SoRT hop) are compatible if 8 ns is GPU-tile load-to-use. V1's "comparable to dedicated GDDR7" undersells it: GDDR7 load-to-use is tens of ns or more.
