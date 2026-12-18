# Kache Kore V2 report, rev 2 (family-audited)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: Dec 18 2026. This replaces `V2-SUMMARY.md`, which Francis rejected on Dec 18 along with every other V2 pitch. Every figure below has been checked against the V1 family page for the family it applies to (`ROUND8-FAMILY-AUDIT.md`). Everything is PROPOSED unless it is marked decided. Headline and tagline wording is Francis's; nothing here is a headline proposal. Every number comes from the `kache_*.py` scripts in this folder. The visual deck is "Kache Kore V2 report, rev 2" (https://claude.ai/artifact/Y7CSMpoxhhSjstC51EZ6y1); its source is in `deck/`.

## 1. Which families have Kache (V1 family pages; Francis: family page wins over SKU pages)

| Family | Kache V2 (decided) | Backing memory (V1) | NPU (V1) | GPU on the Kache fabric |
|---|---|---|---|---|
| Core 500 | 2–12 GB | ZAM only, on-package | low-power HNPU + LPNPU 88 TOPS | Druid; no Elementalist |
| Core i500 | 4–12 GB | **conventional DDR6**, no ZAM | **none** ("HNPU and LPNPU both disabled") | Druid only; F-suffix has no iGPU |
| Core Ultra 500 | 8–12 GB | ZAM + optional DDR6 | HNPU + LPNPU | Elementalist on every part (Francis, Dec 17) + Druid |
| Xeon X7 / X9 | 12 / 16 GB | ZAM + DDR6 | HNPU 256 + LPNPU 88 TOPS | up to 4× E1080 + Druid |
| **Atom 500, Atom Ultra 500** | **none** | LPDDR6X only, no ZAM, no DDR6 | LPNPU only | Druid |

Nothing in this report applies to Atom. No Kache figure in any round assumed ZAM on Atom.

## 2. V1 reference figures (quoted for comparison)

- "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path."
- "cache at a scale that functions as cache-latency DRAM for the entire APU."
- "shared across CPU, GPU, and NPU simultaneously". "HW Thread Director dynamically routes hot data".
- "the request hits Kache Kore at ~8 ns latency" (Elementalist), "9 ns typical" (X9 SKU page).
- bLLC is Intel's own term. V1 expands it as "beyond-Last-Level Cache" (hub) and "bandwidthLLC" (Elementalist).

## 3. Decided (Francis)

| Item | Decision | Date |
|---|---|---|
| Tiers | SRAM hot tier on 04A, IGZO 2T0C gain-cell capacity tiers on 06E | Dec 15–16 |
| Placement | Central, never under the GPUs. X9 floorplan B6c: two stacked tiers in the central slot | Dec 15 |
| X9 size | 16 GB, about 85× AMD's biggest V-Cache (192 MB, Ryzen 9 9950X3D2) | Dec 17 |
| Other families | 4× V1, capped at 12 GB. Atom has none | Dec 17 |
| Refresh | Heat-Aware Refresh Ladder: clean lines re-fetched from the backing memory above a threshold (DDR6 on i500), dirty lines refreshed sooner | Dec 16 |

## 4. Figures (proposed), with the families each one covers

| Metric | Applies to | V2 proposed figure |
|---|---|---|
| Hot-tier hit, CPU | X9 Compute Tile port (other families need their port distance) | 4.0–4.5 ns today; **2.45–2.58 ns** with Alloyed Tags + Near-Port Banks (CACTI-sourced) |
| Hot-tier hit, GPU | X9, E1080 at a Kache corner | **2.04–2.16 ns** with H1–H5. Core 500 and i500 (Druid) are open |
| IGZO-tier hit | every Kache family | 8.6–13.0 ns |
| Energy per bit on a hit | every Kache family | Hot 0.08–0.21, IGZO 0.13–0.36 pJ/bit (planning 0.4) |
| Peak bandwidth | X9 | **48 TB/s**, fabric at 85%. Other families not set |
| Kache idle at 85 °C, step 2 | every Kache family | 0.26–0.38 mW (Core 500 to X9) |
| KV cache, 8B at 128k | X9 (ZAM 42 TB/s) | **2.05×** tok/s, **36–46% lower** memory energy per token |
| KV gain, any family | Core 500, Ultra, X7, X9 | 1 + K/Z, never below 1 (K = Kache port, Z = ZAM) |
| **Kache-resident model** | **Core i500 (new)** | 8B INT4 + 128k FP4 KV = 8.2 GB, fits the I9's 12 GB. **61–244 tok/s** at a 0.5–2 TB/s port, against 28–38 tok/s from DDR6. Memory energy **656 → 9–24 mJ/token** |
| Max context in Kache (FP4 KV) | X9 | 8B: 488k tokens; 70B: 195k tokens |
| 70B at 128k | X9 | 1,200 tok/s (1.30×), 16–21% lower memory energy |

## 5. Technology roster (proposed)

| Code | Name | What it does | Families |
|---|---|---|---|
| T1 | Retention Ladder | Step 0 park rail 0.45 V; step 1 0.30 V rail plus reverse back gate; step 2 keeps 64 MB, empties the rest | all with Kache |
| T2 | Per-Bank Retention Rung | Each bank parks at its own 0.30, 0.35 or 0.45 V floor, found by scrub | all with Kache |
| T3 | Drop Clean, Demote Dirty | At step 2, clean hot lines are dropped (the backing memory holds them) and dirty ones move to IGZO. Nothing dirty is ever lost. **On i500 the default is R1 (demote all to IGZO)**, because a DDR6 refill costs about 28× an IGZO one; R2 only on idles over about 30 s at 85 °C | all with Kache; i500 rule new |
| T4 | Wake Warm | HWTD streams the recorded hot set back before the first miss. From IGZO: 1 GB in about 20 µs (X9). From DDR6 on i500: 3.3–4.3 ms per GB | all with Kache |
| H1 | Alloyed Tags | Tag read with the data in one bank access | all with Kache |
| H2 | Near-Port Banks | CPU-hot lines within 2 mm of each port | all with Kache (per port) |
| H3 | Early Probe | Kache request sent beside the L3 tag on a predicted miss | all with Kache |
| H4 | Fast near-port macro | Short-bitline 04A SRAM, near-port banks only | all with Kache |
| H5 | GPU circuit path | Reserved circuit path for GPU Kache traffic | X9 figure; Ultra and X7 follow with Elementalist; Druid families open |
| H6 | Express Lines | On-chip transmission lines to far banks (TLC, MICRO 2003): any bank at 2.25 ns | X9 figure |
| K1 | KV Balanced Split | HWTD puts the share of KV in Kache that makes both streams finish together. Never loses speed | every Kache family |
| K2 | Glyph tier pin | 2DKR's 16 MB glyph tier in the 64 MB idle-kept set | every Kache family (2DKanvas is on every one) |
| K3 | **Kache-resident model (new)** | On i500, HWTD pins a whole small model and its KV in Kache, since there is no NPU and no ZAM. A game takes the space back | Core i500 |
| F1 | Wider fabric option | 1.25 Pbps for a 64 TB/s Kache. Changes a locked node, so it is Francis's call | X9 |

## 6. Tenants per family

| Tenant | Core 500 | Core i500 | Core Ultra 500 | Xeon |
|---|---|---|---|---|
| 64 MB idle-kept set + 16 MB glyph tier | yes | yes | yes | yes |
| HNPU 3B pin, 1.6 GB | NPU thread sizes it | **no NPU** | yes | yes |
| LPNPU 1B slice, 0.7 GB | yes | **no NPU** | yes | yes |
| GPU working set | Druid | Druid, none on F parts | Elementalist + Druid | E1080 + Druid |
| Idle predictor for step 2 | LPNPU | HWTD director cores | LPNPU | LPNPU |

## 7. V1 conflicts (recorded, not fixed)

1. "~8 ns" (access) against "9 ns typical" (X9 round trip). Both kept, labelled by what they measure.
2. The X9 SKU page labels the LP Island L3 "8 MB (Kache Kore™ shared)".
3. The P9-599HF text mentions Kache, but skus.json has none.
4. V1's "40×" was measured against one 96 MB die. The V2 figure is 85× against 192 MB.
5. SKU-page conflicts (DirectStorage path, i500 Kache mention) are settled by Francis's Dec 18 ruling: the family page wins. See ROUND8 §6.

## 8. Francis's list

1. Add H6 Express Lines (any X9 bank at 2.25 ns, top-metal cost)?
2. Peak bandwidth 48 TB/s on X9, or widen the fabric (F1 or F2)? FOveros is locked.
3. Adopt the retention ladder with per-bank rungs, with R2 on ZAM families and R1 by default on i500?
4. Adopt KV Balanced Split as the HWTD rule, and a KV cap within Kache's partition?
5. **New:** adopt the i500 Kache-resident model (K3)?
6. **New:** DDR6 energy per bit for V2. This report plans with 10 pJ/bit (range 6–15).
7. **New:** Kache port bandwidth per family. Only X9 has one (48 TB/s).
8. Hot-tier share of 1/3.5: keep it as the sizing rule?
9. Measurements to request: σVt on the 3-sheet 2D device, 04A SRAM macro timing, imec IGZO array read time, IGZO retention above 85 °C.
10. Ledger owner: X7 is counted at 16 GB, but it is 12 GB.
