# Kache Kore V2: product doc

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every V2 proposal is rejected; the decided items in the canonical size table stand. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: working product document, Dec 16 2026; V1 baseline restored Dec 18 (§2, §5a, §7). Owner: Kache Kore V2 thread. Scope: technologies, innovations, research, decisions and sources. No page plan (page structure is Francis's). Voice is product voice; "proposed" marks items awaiting Francis.

Kache Kore is Eventide's L4 bLLC, a central cache tile shared by every tile on the package. It is the only level that spans the CPU, GPU and NPU tiles (see `../CACHES.md` §3). On Core i500 there is no NPU, and the F parts have no iGPU (round 8).

## Canonical Kache Kore sizes per family (use these everywhere)

DECIDED: Francis's Dec 17 card, "4×, X9 stays largest": V2 = min(4 × V1, 12 GB), X9 = 16 GB. Presence follows the V1 family pages (Francis, Dec 18: the family page wins over the generated SKU pages). Per-SKU list: `SIZES-PROPOSAL.md`.

| Family | Has Kache? | Tier 3 | Tier 5 | Tier 7 | Tier 9 | Range |
|---|---|---|---|---|---|---|
| Core 500 (C) | yes | 2 GB | 4 GB | 8 GB | 12 GB | 2–12 GB |
| Core i500 (I) | yes | 4 GB | 8 GB | 12 GB | 12 GB | 4–12 GB |
| Core Ultra 500 (U) | yes | 8 GB | 12 GB | 12 GB | 12 GB | 8–12 GB |
| Xeon 500 (X) | yes | — | — | X7: 12 GB | X9: 16 GB | 12–16 GB |
| Atom 500 (A), Atom Ultra 500 (P) | **no** ("no Kache Kore", family pages) | — | — | — | — | none |

- "4 GB" is V1's figure (hub, Elementalist page). It is not a V2 size for any family.
- Every Core and Xeon family has Kache, including Core 500, i500 and Ultra. Only Atom and Atom Ultra have none.
- Hot tier (04A SRAM) is 1/3.5 of each size (assumption); the rest is IGZO (06E).

## 1. V1 framing (verbatim)

Quoted from the V1 pages for reference. The full verbatim audit, with every V1 technology V2 must carry, is `V1-AUDIT.md`.

- Hub and cache page (`Intel/Eventide/index.html`): "Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path."
- Hub: "It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU. The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data."
- Hub: "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously."
- Hub comparison row: "Kache Kore™ · 4 GB bLLC — 40× AMD V-Cache size · CPU, GPU, NPU all benefit · Shared across all APU tiles via photonics · Intel 04A — cost-efficient at 0.4nm · HW Thread Director dynamically routes hot data".
- Hub core-tier note: "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."
- Elementalist page: "The centerpiece is Kache Kore: a 4 GB bLLC (bandwidthLLC) fabricated on Intel 04A alongside the compute tiles."
- Elementalist page: "When a tile's L2 misses, the request hits Kache Kore at ~8 ns latency — comparable to dedicated GDDR7 on discrete GPUs."
- X9-599HKX SKU page: "Kache Kore™ L4 / bLLC … 4 GB · shared cache interposer at the physical center of the package" and "9 ns typical" round trip.
- V1 hub, rendered as a table: "bLLC (Kache Kore) 4 GB L4 — masks ZAM latency".

## 2. Identity (V1, restored Dec 18)

The V2 rounds never carried V1's identity for Kache. It is restored here from the V1 pages, quoted. Item numbers point to `V1-AUDIT.md` §1. Where a Francis decision supersedes a V1 item, the decision is named.

- Name: Kache Kore™. Term: bLLC, Intel's own cache term. V1 expands it as "beyond-Last-Level Cache" (hub) and "bandwidthLLC" (Elementalist); both stay as written.
- What it is (tile catalog, item 52): codename "L4 / bLLC Shared Cache Interposer"; category "Cache · Fabric Hub"; tagline "Every tile's shortest path to everywhere else."; "The physical and logical center of the package — a shared L4/bLLC cache interposer that every other tile connects through over FOveros 2.0."
- Direct attach (item 53): "Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile."
- Node (item 52): "Intel 04A / 06E hybrid interposer". Francis's tier decision (§3: SRAM hot tier on 04A, IGZO 2T0C on 06E) is consistent with it. The hub says "built on Intel 04A" (item 6); see §7.
- Role (items 5, 55, 57): "Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."; "Acts as a latency-hiding cache layer for ZAM/DDR6"; "Shared across CPU, GPU and NPU tiles simultaneously, letting a texture written by a GPU tile or an activation written by HNPU be read by a Compute Tile without leaving the cache hierarchy."
- Memory role (item 12): "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency".
- Hub figures (item 9): "100% APU-unified (CPU + GPU + NPU)"; "−70% DRAM round-trips for hot worksets"; "HW Thread Director dynamically routes hot data" (item 8).
- Size: V1 "4 GB" and the "40×" AMD comparison (items 1, 8, 9) are superseded in size by Francis's Dec 17 card (canonical table above). The comparison wording is Francis's to set; no V2 ratio is proposed.

### 2a. Latency and access model (V1, restored)

- Flat access model (Lunar Eclipse, item 42): "This flat cache access model — where every core in the system, regardless of tile, sees the same bLLC latency through the photonic fabric — is what allows the Thread Director to make clean dispatch decisions without worrying about cache residency."
- Latency: "~8 ns latency — comparable to dedicated GDDR7 on discrete GPUs" (Elementalist and ZAM pages, items 24, 37); "9 ns typical" round trip (X9 SKU page, item 60); "a 9 ns bLLC round-trip" (Sonoral, item 48). The rejected V2 latency figures (about 2.5 ns, Near-Port Banks, GPU-corner path) do not stand.
- Against DRAM (items 41, 44): "FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency."
- Worst case (ZAM page, item 33): "For latency-sensitive CPU workloads with small working sets that miss the bLLC, DDR6 provides better worst-case access times."

### 2b. Coherency (V1, restored)

- Lunar Eclipse (item 42): "A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level, because the bLLC is shared and the coherency protocol operates at the system level through the photonic fabric."
- ZAM page (item 36): "The coherency protocol operates over FOveros 2.0’s photonic interconnect at sub-2 ns signalling latency".
- Elementalist (item 24): "hardware cache coherency across tiles via FOveros 2.0".

### 2c. Placement by temperature (V1, restored)

- ZAM page (item 35): "If the texture is hot, it lives in Kache Kore. If it is warm, it lives in ZAM. If it is cold, it lives in DDR6. The memory scheduler handles tier placement transparently."
- ZAM page (item 34): "The Hardware Thread Director and memory scheduler automatically place data on the optimal tier: hot working sets on Kache Kore™ bLLC, active runtime data on ZAM, large datasets and staging buffers on DDR6."
- ZAM page (items 38–39): "the entire game world can reside in DDR6 (up to 1 TB), with the active play area in ZAM, and the immediate frame requirements in Kache Kore."; "Data flows automatically through tiers via Hardware Thread Director predictive pre-fetch. Zero CPU staging. Zero driver copies."
- Per family, from the family pages: Core 500 has no DDR6, so its path is Kache then ZAM; Core i500 has no ZAM, so its path is Kache then DDR6. The rejected V2 KV Balanced Split (placement by bandwidth share) does not stand.

### 2d. Uses named in V1 (restored)

AI:
- Hub GAMING IMPACT (item 10): "AI model inference Model weights cached in bLLC". The rejected V2 rule (weights in ZAM, only KV in Kache) does not stand.
- Sunset Cove (item 46): "Token generation in LLM inference is memory-bandwidth and IPC limited. P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC create an optimal local inference environment."

Gaming (hub item 10, Elementalist items 16, 23, 28):
- "1% low frametime stability Near-eliminated stutter"
- "Open world streaming Full zone held in bLLC"
- "GPU framebuffer caching bLLC reduces VRAM pressure"
- "absorbs the working set of most 1440p and many 4K game frames entirely on-package"
- "Kache Kore bandwidth absorption 1.25×", inside "Compounded ~4.8–5×"
- "The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data." (hub, item 6)

CPU cores:
- Lunar Eclipse (items 40, 43): "full, first-class access to the 4 GB Kache Kore™ L4 bLLC"; "Full-bandwidth photonic fabric connection to Kache Kore™ bLLC. No memory penalty despite being on a separate tile and process node."
- LP Island path (item 41): "the L2 miss path first reaches the 8 MB LP Island L3 (shared with LPE cores on the same 06E tile), then continues through FOveros 2.0 to the shared Kache Kore™ bLLC."
- Darkmont (item 45): "ensuring that even cache-miss-heavy background tasks don’t need to wake the Compute Tile for DRAM bandwidth."; "Full bLLC access from LP Island — no bandwidth penalty for background tasks that exceed L2 working set."
- Solar Eclipse (item 44): "this matters during V8 HyperBOOST burst windows: the burst sequence depends on all 8 UHP cores having rapid access to their working sets simultaneously — the bLLC makes this possible without each core competing for DRAM bandwidth."
- Venusmont (item 47): "all 288+ SPE cores ultimately share the same 4 GB last-level cache resource."

Audio:
- Sonoral (item 48): "The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from".
- Klangkerne (item 49): "A full scene lands at 14–60 MB … and lives in shared bLLC beside it"; "cluster scaling from Core 500 to Xeon 500".

Footprint (tile-sizes.js, item 58): "4GB of shared bLLC at the physical center of the package. "Somewhat big" — real SRAM area, a clear centerpiece, sized between a Compute Tile and an E1080", 11.5 × 11.0 mm. The V2 size card changes the capacity; Francis has said tile size changes are fine in V2.

## 3. Tiers (V2, decided)

| Tier | Node | Technology | Decision |
|---|---|---|---|
| Hot tier | 04A | SRAM, with the control logic and KPA prune logic | Decided Dec 16 (Francis) |
| Capacity tiers | 06E | IGZO 2T0C gain cell (imec: retention above 10³ s, endurance above 10¹¹, 14 nm gate length, BEOL-stackable) | Decided Dec 16 (Francis) |
| Gain-cell stack (roster item 22) | 04A roster | One SRAM hot tier, IGZO 2T0C tiers above it in the back end; about 3–4× the capacity of an all-SRAM stack. Based on imec IGZO 2T0C and Kioxia OCTRAM | Decided, Francis Dec 15 |
| Placement | Package | Kache stays central; never under the GPUs. Current floorplan (B6c, open to change): two stacked 06E tiers in the central slot | Decided Dec 15 |

Refresh: Heat-Aware Refresh Ladder (decided Dec 16). IGZO refresh follows measured temperature. Clean Kache lines are re-fetched above a threshold; dirty lines get a shorter refresh. The retention figure above 85 °C is unverified and stays an open gate.

Every family gets the V2 tiers, sized by tier (decided Dec 16).

## 4. Size per family (V1 data, checked against the SKU data file)

From `Intel/Eventide/SKU/skus.json` (`cache.bllcGB`). V1 SKU pages do show these sizes; the "?" on the SKU pages is only a term tooltip.

| Family | V1 Kache Kore size range | Notes |
|---|---|---|
| Core 500 | 0.5–3 GB | 12 SKUs |
| Core i500 | 1–4 GB | 20 SKUs |
| Core Ultra 500 | 2–4 GB | 20 SKUs |
| Xeon 500 | 3–4 GB | 6 SKUs |
| Atom 500 / Atom Ultra 500 | none | No Compute Tile, no Kache Kore |

Named V1 points: X9-599HKX 4 GB; I9-597T 4 GB; U3-534H 2 GB; C3-534H 0.5 GB.

Decided (Francis, Dec 17 03:33 PH, card): X9 Kache Kore = 16 GB. It is an SRAM hot tier plus IGZO tiers, with a third thin 06E tier if IGZO density lands below 4×.

Decided (Francis, Dec 17 2026, card): every family is 4× its V1 size, capped so that no non-X9 SKU reaches 16 GB (non-X9 tops out at 12 GB). Per-SKU table in `SIZES-PROPOSAL.md`.

## 5. Technologies

### 5a. V1 technologies Kache Kore carries (restored Dec 18)

Each line is V1, quoted or named from the V1 page. Status follows `V1-AUDIT.md` §3: Carry, or Superseded by a named Francis decision.

GPU and ray tracing (Elementalist):
- Kache Kore Prune Array (KPA): "low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines. Rays that miss their bounding box are discarded in-cache". Carry. V1 also places it "at the tile-level L3"; see §7.
- Persistent Hierarchy Residency (PHR): "pins the static world-geometry BVH in Kache Kore's 4 GB across frames; only dynamic subtrees are refit by SBP each frame." Shared with Feingeometrie cluster caching and the GI-proxy BLAS ("one cache infrastructure, several pipelines"). Carry.
- Feingeometrie Engine: "the full cluster hierarchy resident on-package in Kache Kore's 4 GB bLLC". Carry.
- Symbiotic BVH Pipeline (SBP): "FOveros 2.0 zero-copy · <8 ns Completed nodes stream to Kache Kore 4 GB bLLC · no PCIe round trip". Carry.
- Sampler Feedback Streaming: "loads only the mip levels and texture regions the frame actually samples into Kache Kore". Carry.
- Smart Memory Tiling: "automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore". Carry.
- Bandwidth absorption 1.25× in the GPU multiplier stack. Carry.

Memory and storage:
- Thread Director hot-data routing and predictive pre-fetch across Kache, ZAM and DDR6 (§2c). Carry.
- DirectStorage 2.0, "a staged data path from DDR6 through ZAM to the Kache Kore bLLC for fast asset streaming" (glossary). Carry, per family: Core Ultra and Xeon "NVMe → DDR6 staging → ZAM runtime → Kache Kore™ bLLC hot data"; Core i500 "NVMe → DDR6 → Kache Kore™ bLLC hot data"; Core 500 NVMe → ZAM → Kache (family page: ZAM only, no DDR6).

Fabric (hub FOveros 2.0 card):
- "Direct FOveros 2.0 photonic short-path" to every tile; "tile-to-tile signaling latency drops by ~70%"; "what makes Kache Kore™ an effective bLLC for the entire SoC at once." Carry.
- "Hybrid copper+photonic; copper used for low-latency control paths". Carry.
- "448 Tbps aggregate photonic bandwidth", "0.08 pJ/bit", "PAM-8 silicon photonic ring modulators; 1310nm wavelength". Superseded in part by Francis's FOveros 2.0 V2 decisions (`../../FRANCIS-DECISIONS.md`: 10 fJ/bit; comb-fed coherent receive with 16-QAM primary and PAM-8 fallback).

Node, 04A (hot tier; hub 04A card):
- "Gate-All-Around nanosheet, 4-stack", "0.4nm-class GAA w/ GaNSi gate material"
- "Ruthenium local interconnect, MoSi² contact"
- "PowerVia 2.0 backside PDN + Hybrid Bonding"
- "Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond"
- "0.35V min operating; sub-threshold Vt control ±2mV"
- "GaNSi substrate lateral thermal spreading; peak 850 W/m·K"
- Status: Carry. The 04A node docs (`../../../nodes/04A/`) own any change.

Node, 06E (capacity tiers; hub 06E card):
- FinFlex GAA with efficiency-biased Vt; gate leakage below 0.3 nA/µm
- multi-Vt adaptive body biasing; resonant clock mesh
- PowerVia 1.5; per-cluster DVFS
- clock- and power-gating in under 1 ns; sub-µW idle per cluster
- Status: Carry. The 06E node docs (`../../../nodes/06E/`) own any change.

### 5b. V2 technologies

Decided:
- SRAM hot tier on 04A and IGZO 2T0C gain-cell capacity tiers on 06E (Dec 16).
- Heat-Aware Refresh Ladder (Dec 16).
- Island Sense Mesh temperature sensing feeds the refresh ladder, shared with HWTD telemetry (Dec 16).
- Kache stays central and never sits under the GPUs (Dec 15).
- ECC and scrub on the IGZO memories, with upset counters to HWTD telemetry (Dec 16, 06E soft-error card). Hardened latches only at HWTD and regulator control, not in the cache arrays.
- Per-island on-package regulators with thick backside rails serve the 06E capacity tiers (Dec 16).

Rejected (Francis, Dec 18, 11:03 UTC), kept as history:
- Sector tags of about 4 KB, or Alloy-style tags-in-data.
- Hot tier at V1 speed (V1 ~8 ns access). IGZO tiers at about 10–14 ns, that is V1 plus about 2–5 ns. Coordinator estimate; V1 gives no ns per tier.
- Near-zero idle leakage for the capacity tiers. Standby leakage stays a separate static term (Francis: every chip idles below 1 W).

- Idle retention for the hot tier: retention voltage with back gate, and a 64 MB retained set with the rest moved to IGZO or ZAM. Sizes, break-even times and per-family idle mW in `RETENTION.md`.
- Active-mode figures: hit latency per tier, pJ/bit and fabric bandwidth against demand, in `ACTIVE.md`.
- Later rounds: per-bank rungs, glyph tier and KV energy in `ROUND4.md`; KV speed and energy reconciled in `ROUND5.md`; review answers (idle sums, cold data, ~3 ns hit, max context) in `ROUND6.md`.
- Whole V2 report: `V2-REPORT.md` (rev 2, family-audited, round 8), deck "Kache Kore V2 report, rev 2" (https://claude.ai/artifact/Y7CSMpoxhhSjstC51EZ6y1, source in `deck/`). The earlier `V2-SUMMARY.md` and its deck (https://claude.ai/artifact/Ssyq6HrfZ62PgkjRDzdiCL) are a REJECTED pitch (Francis, Dec 18), kept as history.

Research ideas, rejected with the rest (Dec 18):
- LLM context engine on the Kache gain-cell tiers (overnight missing-tiles research, `/mnt/project-files/research-overnight/missing-tiles/`). KV-cache in Kache would need at least about 24 TB/s, and Kache's bandwidth is not stated in V1.

## 6. Numbers

| Item | Value | Source | Status |
|---|---|---|---|
| Capacity, V1 top | 4 GB bLLC | V1 hub, X9 page | V1 |
| Capacity, V2 | by tier, per family | Dec 16 decision | Sizing open |
| Latency, access | ~8 ns | V1 Elementalist, ZAM page | V1 |
| Latency, round trip (X9) | 9 ns typical | V1 X9 SKU page | V1 |
| Latency vs DDR6 | ~70% lower | V1 Lunar Eclipse, Solar Eclipse | V1 |
| DRAM round-trips, hot worksets | −70% | V1 hub | V1 |
| GPU bandwidth absorption | 1.25× | V1 Elementalist | V1 |
| Footprint, V1 4 GB | 11.5 × 11.0 mm | V1 tile-sizes.js | V1 |
| Kache position | central, never under the GPUs | Francis, Dec 15 | Decided |

Kache bandwidth is not stated in V1.

## 7. For Francis: V1 against his picks, and V1 against itself

Quotes only, no recommendation. Item numbers point to `V1-AUDIT.md` §1.

### 7a. V1 against a Francis decision

1. **Ring and floorplan against "central, never under the GPUs" (Dec 15).**
   - Tile catalog (item 54): "tiles that are most latency-sensitive to Kache Kore (Compute, LP Island, HNPU, ZAM) sit in the innermost ring around it. Tiles with looser latency budgets (wireless, camera, security, display) sit in the outer ring, furthest from the cache fabric."
   - Floorplan script (item 59): "the GPU block anchors the full-height left edge, Kache Kore sits against its right edge vertically centred, the Compute block sits top-right with its corner against Kache"; "The Compute tiles split into a row ABOVE Kache and a row BELOW it".
   - Francis decision: Kache stays central and never sits under the GPUs.
2. **Size and AMD ratio against the Dec 17 size card.**
   - Hub (items 1, 8, 9): "4 GB bLLC — 40× AMD V-Cache size"; "×40 vs AMD 3D V-Cache size".
   - Francis decision: X9 16 GB; other families min(4 × V1, 12 GB); Atom none. The comparison line is his to set.
3. **Hot tier "SRAM" against the IGZO capacity tiers (Dec 16).**
   - Elementalist (items 20–21): KPA ALUs sit "inside Kache Kore's SRAM bitlines". tile-sizes.js (item 58): "real SRAM area".
   - Francis decision: SRAM hot tier on 04A, IGZO 2T0C capacity tiers on 06E. V1 does not say which tier holds the KPA.

### 7b. V1 against V1

1. **KPA location.** "embeds low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines" and, in the same paragraph, "discarded in-cache at the tile-level L3, ahead of an L4 miss" (item 21); "a new 24 MB tile-level L3 … where the KPA pruning logic sits before a miss falls through to Kache Kore" (item 24).
2. **Latency.** "~8 ns" (Elementalist, ZAM page, items 24, 31, 37) and "9 ns typical" round trip (X9 SKU page, item 60), "a 9 ns bLLC round-trip" (Sonoral, item 48). Kept as two V1 records, labelled access and round trip.
3. **Node.** Hub: "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A" (item 6). Tile catalog: "Intel 04A / 06E hybrid interposer" (item 52).
4. **Ring list against floorplan.** The ring list (item 54) names Compute, LP Island, HNPU and ZAM as innermost and does not name the GPU; the floorplan script (item 59) puts Kache against the GPU block.
5. **AMD comparison.** "4 GB bLLC — 40× AMD V-Cache size" against "64 MB or 96 MB stacked SRAM" (items 7, 8), and "Where AMD's x3D tops out at 192 MB" (item 6).
6. **Spelling.** "Foveros 2.0" on the Thread Director SBP line (item 50) and the Elementalist coherency line (item 24); "FOveros 2.0" everywhere else.
7. **LP Island L3 label.** X9 SKU page: "L3 (LP Island, shared) … 8 MB (Kache Kore™ shared)" (item 60). Lunar Eclipse calls it "the 8 MB LP Island L3 (shared with LPE cores on the same 06E tile)" (item 41). Generated SKU page; the family pages do not mention it.
8. **P9-599HF.** The SKU page text mentions Kache; `skus.json` gives `bllcGB` 0 and the Atom Ultra family page says "no Kache Kore". The family page wins (Francis, Dec 18).

### 7c. Notes for the coordinator

1. The SKU pages show "?" as a tooltip mark, not a missing size. `../CACHES.md` C6 matches.
2. The 04A DECISIONS-LOG and the floorplan both say Kache capacity sits on 06E. The floorplan area (553 mm² of 06E over two tiers) is a model number, not a sizing decision.

## 8. Sources

- V1 (full list with quotes in `V1-AUDIT.md`): `Intel/Eventide/index.html`, `Intel/Eventide/GPU/Elementalist/index.html`, `Intel/Eventide/Tile/ZAM/index.html`, the CPU core pages (Lunar Eclipse, Solar Eclipse, Darkmont, Sunset Cove, Venusmont), Sonoral, Klangkerne, Thread Director, `Intel/Eventide/assets/tile-catalog.js`, `tile-sizes.js`, `spec-engine.js`, `Intel/Eventide/SKU/X9-599HKX/index.html`, `Intel/Eventide/SKU/U3-534H/index.html`, `Intel/Eventide/SKU/skus.json`.
- V2 kept decisions: `../../FRANCIS-DECISIONS.md`, `../CACHES.md`, `../../../nodes/06E/DEC16.md`, `../../../nodes/04A/KACHE-FRAMING.md`, `../../../nodes/04A/DECISIONS-LOG.md`, `../../../nodes/04A/TECH-ROSTER.md` (item 22), `../../packaging/floorplan-x9.md`.
- Imec IGZO 2T0C and Kioxia OCTRAM: the sources cited in the 06E and 04A roster docs.
