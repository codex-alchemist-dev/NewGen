# Kache Kore V2: V1 framing, claims ledger, surpass list, open questions

Status: DRAFT for coordinator review. Internal doc. G/S/TRL labels live here only, never on the page.
Thread: Design Kache, Thread Director and AFFINITY V2.
Kept by coordinator (do not re-ask): Kache in V2 is **native stacking**: SRAM tiers on 06E, built in place in the **central** position of the locked B3 layout (Kache Kore stays central; it is not under the GPUs). Its x3D section is reframed as native stacking (PR 162).

## 1. V1 framing (quoted verbatim from the V1 pages)

Sources: `Intel/Eventide/index.html` (hub: Silicon Foundation, Packaging, Kache Kore section, ZAM memory section, product tiers).

Tile spec line: "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."

Section kicker and title: "Cache Architecture · Intel 04A" / "Kache Kore™" / sub-head "How Intel Beats x3D".

Lead paragraph: "AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU."

Second paragraph: "The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data. Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously."

Comparison card, left "AMD 3D V-CACHE": "3D V-Cache · 64 MB or 96 MB stacked SRAM", "CPU-only benefit", "Does not help GPU workloads", "High cost: stacked silicon process", "Fixed allocation, no dynamic sharing".

Comparison card, right "INTEL KACHE KORE™ bLLC": "4 GB bLLC — 40× AMD V-Cache size", "CPU, GPU, NPU all benefit", "Shared across all APU tiles via photonics", "Intel 04A — cost-efficient at 0.4nm", "HW Thread Director dynamically routes hot data".

Badges: "4 GB bLLC on Intel 04A", "×40 vs AMD 3D V-Cache size", "100% APU-unified (CPU + GPU + NPU)", "−70% DRAM round-trips for hot worksets".

Gaming impact rows: "1% low frametime stability — Near-eliminated stutter", "Open world streaming — Full zone held in bLLC", "GPU framebuffer caching — bLLC reduces VRAM pressure", "AI model inference — Model weights cached in bLLC".

Memory section: "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency"; "bLLC (Kache Kore) 4 GB L4 — masks ZAM latency".

Product tiering: Kache is absent from Atom ("no Kache Kore"), present on Core 500 / Xeon 500 ("Shared with Kache Kore™ L4" on the LPE L2 entry).

## 2. V1 claims ledger

| # | Claim (V1 words) | Mechanism given in V1 | Precedent | Gap / status |
|---|---|---|---|---|
| K1 | "4 GB beyond-Last-Level Cache tile built on Intel 04A" | Own tile on 04A, photonic links | AMD 3D V-Cache (SRAM stacked on CPU die, 64/96 MB); Intel Ponte Vecchio large on-package L2 | **Changed in V2** (native stacking on 06E, kept). Tile-on-04A claim must be replaced on the page. |
| K2 | "directly connected to every tile ... via FOveros 2.0 photonic short-path" | Photonic fabric | Photonic links at 2–3 ns hop (floorplan doc model) | Model-only. Floorplan model puts GPU→Kache at 2.6–2.9 ns. Hub says "sub-8ns" in Thread Director section (zero-copy). Two different latencies, neither measured. |
| K3 | "Where AMD's x3D tops out at 192 MB" | Comparison | AMD 3D V-Cache: 64 MB and 96 MB stacked per CCD | **Check.** 192 MB is two stacked CCDs at 96 MB each, not a single-package ceiling. Rephrase as a fact with a source, or drop. |
| K4 | "over 4,000 MB", "×40 vs AMD V-Cache" | Capacity | 96 MB X3D → 4,096 MB is ×42.7 | Arithmetic OK. Note 4 GB is 4,096 MiB, and "over 4,000 MB" is loose. |
| K5 | "−70% DRAM round-trips for hot worksets" | Hit-rate model | none cited | **Unsourced.** Needs a stated workload and hit-rate baseline before the page can keep it. |
| K6 | "Near-eliminated stutter", "1% low frametime stability" | Streaming hides DRAM | none cited | Marketing claim, no test condition. Keep off the page unless a test rig backs it. |
| K7 | "cache-latency DRAM for the entire APU" | 4 GB working set | Large SRAM caches exist (MI300X 256 MB Infinity Cache, PVC) | "Cache-latency DRAM" is a phrase, not a figure. Needs a latency number. |
| K8 | "cost-efficient at 0.4nm" | 04A SRAM | none | Floorplan model puts 04A SRAM at 12.3× shrink vs 22 nm (speculative node). Not cost data. |
| K9 | "shared across CPU, GPU, and NPU simultaneously" | Photonic | Shared L3/MALL caches exist (AMD MALL, Apple SLC) | Real precedent exists. Claim is plausible, but the "simultaneous" part needs an arbitration model. |
| K10 | Kache is a "bLLC" that "masks ZAM latency" | L4 in front of ZAM | eDRAM L4 (Intel Crystal Well, 128 MB, Haswell) is real precedent for L4 | Grounded idea. The 4 GB size is the speculative part. |

## 3. Surpass list (concrete technologies, numbers, labels)

Footprint and tier numbers below are arithmetic on the floorplan model. Final geometry follows the B3 layout owned by the floorplan thread.

Labels: G = grounded (existing precedent), S = speculative, TRL in internal notes only.

**S1. Native SRAM stacking on 06E, central in B3 (kept V2 base).**
- Mechanism: 4 GB of SRAM built as stacked tiers in place at the centre of B3, shared by all four GPU tiles and the CPU block through the photonic base die.
- Area: CACTI 7 at 22 nm gives ~1.08 mm²/MB for large SRAM (floorplan doc). 06E SRAM shrink 9.2× vs 22 nm (speculative node). So 1.08 / 9.2 ≈ 0.117 mm²/MB, and 4,096 MB ≈ 480 mm² raw, before overhead. Spread over 4 tiers that is ~120 mm² of SRAM per tier before overhead.
- Check against B3: the central block must hold ~480 mm² of raw SRAM plus overhead. The floorplan thread confirms the exact central footprint; this doc does not fix it.
- Grounding: G for the stacking idea (AMD 3D V-Cache on CPU, Foveros Direct hybrid bonding on Intel products). S for 06E density and for the tier count.
- What must be true: (a) 06E SRAM density near the assumed 9.2×; (b) the central stack stays inside its thermal limit next to the CPU block and GPU blocks. SRAM leakage rises with temperature. Needs a HotSpot run on B3 with the stacked tiers in place. The floorplan thread owns that run.
- Gain it buys: GPU and CPU share one 4 GB pool at a distance of one hybrid-bond hop, instead of a photonic round trip. Needs the latency number (see open questions).

**S2. Kache as a shared bLLC with per-client partitions.**
- Mechanism: 4 slices, each with a way-partitioned policy that the HW Thread Director sets per profile (AFFINITY). Partition classes: CPU hot set, GPU framebuffer/texture, NPU weights.
- Grounding: G (AMD MALL / Apple SLC shared caches, Intel LLC way partitioning via CAT). S for the dynamic per-profile policy.
- Gain: "shared across CPU, GPU, NPU" becomes a managed policy, not just a shared pool.

**S3. Predictive prefetch from the LPNPU into Kache.**
- Mechanism: LPNPU predicts next working set from workload class (Thread Director co-pilot) and stages it into Kache before the thread is runnable.
- Grounding: G for hardware prefetch and ML-based prediction (e.g., learned prefetchers in research and some shipped DVFS). S for the scale and the LPNPU link.
- Gain: converts the "hot data" claim into a mechanism. Needs a hit-rate model.

**S4. Kache as a model-weight cache for NPU inference.**
- Mechanism: pin the top layers of a quantised model in Kache (4 GB holds a 7B model at 4-bit ≈ 3.5 GB, plus KV cache headroom).
- Grounding: arithmetic is simple: a 7B model at 4-bit is about 3.5 GB of weights. S for the claim that it stays resident across requests on a laptop.
- Gain: avoids re-reading weights from ZAM each token. Needs a bandwidth model (weights are read each token).

**S5. Measure, don't assert: a Kache latency and hit-rate budget.**
- Run CACTI 7 at 22 nm for 1 GB and 4 GB arrays to get a latency ratio, then scale by the node factors (speculative). Output to `docs/v2/_toolbox/` once run.
- This is the step that turns K7 and K2 from phrases into numbers.

## 4. Open questions for the coordinator

1. **Floorplan conflict (resolved by coordinator).** Kache stays central in B3, built as stacked SRAM tiers. The floorplan thread owns `tiles_x9.json` and `floorplan-x9.md`; this doc does not edit them.
2. **Latency figure.** Hub says "sub-8ns" (Thread Director section) and the floorplan model says 2.6–2.9 ns per photonic hop. For the stacked version the link is a hybrid bond, not photonics. Options: (a) quote a hybrid-bond hop (~1 ns, S); (b) keep the photonic number for the far tiles only; (c) run CACTI and report a measured-array latency. My pick: (c) plus (a) as the labelled target.
3. **"192 MB" line.** Keep it with a source, rephrase as two stacked CCDs, or drop. My pick: drop from the page, keep it in the docs.
4. **04A vs 06E on the page.** V1 says "built on Intel 04A". Confirm the page should say "built on Intel 06E" with 4 stacked SRAM tiers.
5. **Photonic claim.** V1 says FOveros 2.0 gives Kache "direct connection to every tile". With stacking, only the 4 GPU tiles sit directly on it. Confirm what reaches the other tiles (photonic over the base die, or nothing).
6. **"−70% DRAM round-trips"** has no baseline. Keep with a stated workload, or cut.

## 5. Back-up

Branch `claude/project-thread-7ij8m4`, PR into `v2-docs` (draft). No merge until the coordinator approves.

## 6. Coordinator rulings (Dec 15) — these supersede the sections above

1. Kache stays CENTRAL, as in the locked B3 layout, built as stacked SRAM tiers in place. It is NOT under the GPUs. The "own tile on 04A" line in sections 1–2 is superseded. Do not edit `tiles_x9.json`; the floorplan thread owns it.
2. Hub claim stays "sub-8 ns", defined as measured load-to-use. The CACTI and photonic-hop numbers are kept here as the model side: hop 2.6–2.9 ns (floorplan model), CACTI 22 nm used for ratios only.
3. Process nodes on the page: "four process nodes" (04A, 06E, 14A-E, Foveros 2.0). Where V1 says "three in-house nodes", the fix is "four".
4. Comparison baseline is the 9950X3D: 128 MB total L3, of which 96 MB is stacked on one CCD. The "192 MB" line is dropped.
5. Tier technology (SRAM, SRAM + IGZO gain-cell hybrid, or eDRAM) is with Francis. Held. Sections 3 S1 and 4 are written for SRAM and stay provisional on that choice.
6. No page specs yet. Pages come after the nodes are finished.
