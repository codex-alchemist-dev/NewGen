# Kache Kore V2: summary of rounds 1–6

Status: Dec 18 2026. Everything here is PROPOSED unless it is marked decided, and Francis decides. Detail and sources are in `README.md`, `SIZES-PROPOSAL.md`, `RETENTION.md`, `ACTIVE.md` and `ROUND4.md` to `ROUND6.md`. Every number comes from the `kache_*.py` scripts in this folder. The visual report deck is the "Kache Kore V2 report" artifact (https://claude.ai/artifact/Ssyq6HrfZ62PgkjRDzdiCL).

## 1. What stays from V1 (verbatim anchors)

- "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path."
- "cache at a scale that functions as cache-latency DRAM for the entire APU."
- "shared across CPU, GPU, and NPU simultaneously". "HW Thread Director dynamically routes hot data".
- "the request hits Kache Kore at ~8 ns latency" (Elementalist), and "9 ns typical" (X9 SKU page).
- bLLC is Intel's own term. Both V1 expansions stay: "beyond-Last-Level Cache" (hub) and "bandwidthLLC" (Elementalist).

## 2. Decided (Francis)

| Item | Decision | Date |
|---|---|---|
| Tiers | SRAM hot tier on 04A, IGZO 2T0C gain-cell capacity tiers on 06E | Dec 15–16 |
| Placement | Central, never under the GPUs. Floorplan B6c: two stacked tiers in the central slot | Dec 15 |
| X9 size | 16 GB, about 85× AMD's biggest V-Cache (192 MB, Ryzen 9 9950X3D2) | Dec 17 |
| Other families | 4× V1, capped at 12 GB: Core 500 2–12, i500 4–12, Ultra 8–12, X7 12 GB. Atom has none | Dec 17 |
| Refresh | Heat-Aware Refresh Ladder: clean lines re-fetched above a threshold, dirty lines refreshed sooner | Dec 16 |

## 3. Headline figures (proposed)

| Metric | V1 | V2 proposed |
|---|---|---|
| Hot-tier hit, CPU | ~8 ns, 9 ns typical | 4.1 ns today; **~2.4 ns** with Alloyed Tags + Near-Port Banks (R6) |
| Hot-tier hit, GPU | ~8 ns | 5.5 ns today; **3.1 ns** with H1–H4 (R6) |
| IGZO-tier hit | — | 8.6–13.0 ns |
| Energy per bit | — | Hot 0.08–0.21, IGZO 0.13–0.36 pJ/bit (planning 0.4). ZAM is 1.2 decided |
| Peak bandwidth (X9) | not stated | **48 TB/s**, with the fabric at 85% |
| X9 idle at 85 °C, Kache only | — | Park rail 476 mW → step 1 18.0 mW → step 2 **0.38 mW** |
| KV cache, 8B at 128k (X9) | — | **2.05×** tok/s and **36–46% lower** memory energy per token |
| Max context in X9 Kache (FP4 KV) | — | 8B: 488k tokens. 70B: 195k tokens |
| 70B at 128k | — | 1,200 tok/s (1.30×), 16–21% lower memory energy |

## 4. Technology roster (proposed)

| Code | Name | What it does | Round |
|---|---|---|---|
| T1 | Retention Ladder | Step 0 park rail 0.45 V; step 1 0.30 V rail plus reverse back gate; step 2 keeps 64 MB, empties the rest | R1–R3 |
| T2 | Per-Bank Retention Rung | Each bank parks at its own 0.30, 0.35 or 0.45 V floor, found by scrub at test and during idle self-healing | R3–R4 |
| T3 | Drop Clean, Demote Dirty | At step 2, clean hot lines are dropped (ZAM holds them) and dirty ones move to IGZO. Nothing dirty is ever lost | R6 |
| T4 | Wake Warm | HWTD streams the recorded hot set back before the first miss: 1 GB in about 20 µs | R6 |
| H1 | Alloyed Tags | Tag read with the data in one bank access (−0.9 ns) | R6 |
| H2 | Near-Port Banks | CPU-hot lines within 2 mm of the port, about 105 MB per port (−0.8 ns) | R6 |
| H3 | Early Probe | Kache request sent beside the L3 tag on a predicted miss | R6 |
| H4 | Fast near-port macro | Short-bitline 04A SRAM, near-port banks only | R6 |
| H5 | GPU circuit path | Reserved circuit path for GPU Kache traffic (−0.5 ns per hop) | R6 |
| K1 | KV Balanced Split | HWTD puts the share f of KV pages in Kache that makes the ZAM and Kache streams finish together. It never loses speed | R5 |
| K2 | Glyph tier pin | 2DKR's 16 MB glyph tier in the 64 MB idle-kept set (≥95% steady hits, 2DKR) | R4 |
| F1 | Wider fabric option | 1.25 Pbps for a 64 TB/s Kache. Changes a locked node, so it is Francis's call | R3 |

## 5. Review answers (R6)

1. **"220 mW vs 53 mW"** are two different sums. Kache is 0.38 mW at step 2 in both. 223 mW used the older ledger values for I/O, Killer, SONAR, PSM, ZAM and HWTD. The current ledger has X9 at 58.8 mW at 85 °C.
2. **Cold data** goes by route R2, drop clean and demote dirty. The move costs 0.5–3.9 mJ, plus 0.4–3.9 mJ of write-back. The worst refill is 4.51 GB from ZAM at 43.6 mJ, and step 2 pays that back in under 3 s at 85 °C.
3. **3 ns** is reachable on both paths. The CPU gets 2.4 ns from H1 + H2, and the GPU gets 3.1 ns from H1 to H4.
4. **Max context and 70B at 48 TB/s:** see §3. For the 70B, ZAM's weight stream sets the speed, and the KV is never the limit.

## 6. V1 conflicts (recorded, not fixed)

1. "~8 ns" (access) against "9 ns typical" (X9 round trip). Both are kept and labelled by what they measure.
2. The X9 SKU page labels the LP Island L3 "8 MB (Kache Kore™ shared)".
3. The P9-599HF text mentions Kache, but skus.json has none.
4. V1's "40×" was measured against one 96 MB die. The V2 figure is 85× against 192 MB.

## 7. Francis's list

1. Headline hit: "~3 ns" (H1–H4), or keep V1's ~8 ns wording with V2 beside it?
2. Peak bandwidth 48 TB/s, or widen the fabric (F1, 1.25 Pbps for 64 TB/s; F2, 1.5 Pbps for 100 TB/s)? FOveros is locked.
3. Adopt the retention ladder with per-bank rungs and the R2 step-2 route?
4. Adopt KV Balanced Split as the HWTD rule, and set a KV cap within Kache's partition between GPU, glyph tier and NPU pins?
5. Hot-tier share of 1/3.5: keep it as the sizing rule?
6. Measurements to request: σVt on the 3-sheet 2D device, 04A SRAM macro timing, imec IGZO array read time, and IGZO retention above 85 °C.
7. Ledger owner: X7 is counted at 16 GB, but it is 12 GB.
