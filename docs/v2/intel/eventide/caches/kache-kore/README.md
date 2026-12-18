# Kache Kore V2: product doc

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every V2 proposal is rejected; the decided items in the canonical size table stand. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: working product document, Dec 16 2026. Owner: Kache Kore V2 thread. Scope: technologies, innovations, research, decisions and sources. No page plan (page structure is Francis's). Voice is product voice; "proposed" marks items awaiting Francis.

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

## 2. Identity (product)

- Name: Kache Kore™ (V1 word, kept).
- Term: bLLC is Intel's own cache term, used in V1 as is. V1 wording is not renamed. Where V1 expands it ("beyond-Last-Level Cache" on the hub, "bandwidthLLC" on the Elementalist page), both are kept verbatim.
- Role: the central bLLC. Hot working sets stay on-package, so DRAM and ZAM round-trips drop out for them.
- Built on: Intel 04A for the hot tier, and Intel 06E for the capacity tiers (decided, Dec 16; see §3).
- Connected by: FOveros 2.0 photonic fabric (V1 wording).
- Current decision (Francis, Dec 16, card pick, open to change): X9 Kache = 16 GB, about 85× AMD's biggest V-Cache. Basis: 16,384 MB ÷ 192 MB (Ryzen 9 9950X3D2 L3, March 2026). V1's "40× AMD V-Cache size" was against one 96 MB die and stays as V1 wording.
- Size, V1: 4 GB per family ceiling. V2 sizes by tier, for every family (decided, Dec 16).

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

### 5a. V1 features Kache Kore serves (already in V1; not re-proposed)

- Kache Kore Prune Array: low-precision ray–AABB pruning ALUs inside Kache's SRAM bitlines, so missed rays are discarded in-cache (Elementalist, RT).
- Persistent Hierarchy Residency (PHR): pins static world-geometry BVH across frames in the 4 GB (Elementalist). Shared with Feingeometrie cluster caching and the GI-proxy BLAS.
- Feingeometrie cluster hierarchy resident on-package in Kache.
- Smart Memory Tiling: pins mipmap levels and shader constants in Kache (Elementalist).
- Sampler Feedback Streaming: loads only the texture regions sampled into Kache.
- DirectStorage 2.0 staged path: DDR6 → ZAM → Kache bLLC hot data (V1 SKU pages). On Core i500 the V1 path is "NVMe → DDR6 → Kache Kore™ bLLC hot data" (round 8).
- Completed BVH nodes stream to Kache with no PCIe round trip (V1 Elementalist, "<8 ns zero-copy").

### 5b. V2 technologies

Decided:
- SRAM hot tier on 04A and IGZO 2T0C gain-cell capacity tiers on 06E (Dec 16).
- Heat-Aware Refresh Ladder (Dec 16).
- Island Sense Mesh temperature sensing feeds the refresh ladder, shared with HWTD telemetry (Dec 16).
- Kache stays central and never sits under the GPUs (Dec 15).
- ECC and scrub on the IGZO memories, with upset counters to HWTD telemetry (Dec 16, 06E soft-error card). Hardened latches only at HWTD and regulator control, not in the cache arrays.
- Per-island on-package regulators with thick backside rails serve the 06E capacity tiers (Dec 16).

Proposed, awaiting Francis (from the coordinator):
- Sector tags of about 4 KB, or Alloy-style tags-in-data.
- Hot tier at V1 speed (V1 ~8 ns access). IGZO tiers at about 10–14 ns, that is V1 plus about 2–5 ns. Coordinator estimate; V1 gives no ns per tier.
- Near-zero idle leakage for the capacity tiers. Standby leakage stays a separate static term (Francis: every chip idles below 1 W).

- Idle retention for the hot tier: retention voltage with back gate, and a 64 MB retained set with the rest moved to IGZO or ZAM. Sizes, break-even times and per-family idle mW in `RETENTION.md`.
- Active-mode figures: hit latency per tier, pJ/bit and fabric bandwidth against demand, in `ACTIVE.md`.
- Later rounds: per-bank rungs, glyph tier and KV energy in `ROUND4.md`; KV speed and energy reconciled in `ROUND5.md`; review answers (idle sums, cold data, ~3 ns hit, max context) in `ROUND6.md`.
- Whole V2 report: `V2-REPORT.md` (rev 2, family-audited, round 8), deck "Kache Kore V2 report, rev 2" (https://claude.ai/artifact/Y7CSMpoxhhSjstC51EZ6y1, source in `deck/`). The earlier `V2-SUMMARY.md` and its deck (https://claude.ai/artifact/Ssyq6HrfZ62PgkjRDzdiCL) are a REJECTED pitch (Francis, Dec 18), kept as history.

Research ideas, not decided:
- LLM context engine on the Kache gain-cell tiers (overnight missing-tiles research, `/mnt/project-files/research-overnight/missing-tiles/`). KV-cache in Kache would need at least about 24 TB/s, and Kache's bandwidth is not stated in V1.

## 6. Numbers

| Item | Value | Source | Status |
|---|---|---|---|
| Capacity, V1 top | 4 GB bLLC | V1 hub, X9 page | V1 |
| Capacity, V2 | by tier, per family | Dec 16 decision | Sizing open |
| Latency, access | ~8 ns | V1 Elementalist, hub | V1 |
| Latency, round trip (X9) | 9 ns typical | V1 X9 SKU page | V1 |
| Fabric demand, Kache | ~10 TB/s | floorplan-x9 analysis (`floorplan-x9.md` §fabric) | Analysis, not V1 |
| Power, Kache | 30 W at the 2,000 W Unleashed case | floorplan-x9 budget | Analysis, not V1 |
| Kache position | central, GPU → Kache 2.6–2.9 ns hop (floorplan) | floorplan-x9 | Analysis |

Kache bandwidth is not stated in V1.

## 7. Conflicts and checks for the coordinator

1. V1 gives both "~8 ns" (access) and "9 ns typical" (X9 round trip). Both are kept as the V1 record, labelled by what they measure (coordinator confirmed).
2. V1 inconsistency, recorded not fixed: the X9 SKU page lists "L3 (LP Island, shared) 8 MB (Kache Kore™ shared)". The label overlaps the LP Island L3 and Kache.
3. V1 inconsistency, recorded not fixed: the P9-599HF page mentions Kache in its text, but skus.json (the SKU truth) has no Kache for it (`bllcGB` 0).
4. The SKU pages show "?" as a tooltip mark, not a missing size. Confirmed; `../CACHES.md` C6 is updated to match.
5. The 04A DECISIONS-LOG and the floorplan both say Kache capacity sits on 06E. The floorplan area (553 mm² of 06E over two tiers) is a model number, not a sizing decision.

## 8. Sources

- V1: `Intel/Eventide/index.html`, `Intel/Eventide/GPU/Elementalist/index.html`, `Intel/Eventide/SKU/X9-599HKX/index.html`, `Intel/Eventide/SKU/U3-534H/index.html`, `Intel/Eventide/SKU/skus.json`.
- V2 kept decisions: `../../FRANCIS-DECISIONS.md`, `../CACHES.md`, `../../../nodes/06E/DEC16.md`, `../../../nodes/04A/KACHE-FRAMING.md`, `../../../nodes/04A/DECISIONS-LOG.md`, `../../../nodes/04A/TECH-ROSTER.md` (item 22), `../../packaging/floorplan-x9.md`.
- Imec IGZO 2T0C and Kioxia OCTRAM: the sources cited in the 06E and 04A roster docs.
