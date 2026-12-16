# Reading map: when work starts on a V1 product, read these first

Research only, not V2. This is not a page plan; it lists which overnight files hold the analysis for each **product** in this lane. Under each product: the files in reading order, then the 3 items most likely to matter.

## CPU cores

| Product | Read | Top 3 items |
|---|---|---|
| Solar Eclipse (UHP) | cpu/01, cpu/09 §UHP, efficiency/cpu-backing-routes §V8 | V8 bins 8.6–10 GHz vs the 9,206 MHz record (R23); "+67% clock" re-anchor (Extend #3); V8 printed on 34 locked SKUs (DN-4, SS-3) |
| Sunset Cove (DP) | cpu/02, cpu/07, cpu/09 §DP | DP out-singles UHP 1.41× vs 1.39× (DN-1); P-SMT port split (DN-2, OQ 6); SMT return matches real Coral Rapids (R22) |
| Venusmont (SPE) | cpu/03, cpu/10, efficiency/cpu-backing-routes §SPE | 288 SPE = real 6990E+ count (R23); AVX-512 16.6–66.4 TFLOPS on X9 (OQ 53); 9-core clusters hold on all SKUs |
| Lunar Eclipse (UHE) | cpu/04, efficiency/backing-routes §UHE | P-core parity at ~4.8 W vs "+52% ST" table (H6, OQ 2); Atom Ultra clocks 5.1 > page 4.8 (DN-3); Class 0 vs Darkmont first (H3) |
| Darkmont (LPE) | cpu/05, cpu/08 | +22% IPC cause (OQ 7); PTL LP-E column wrong (R20); LPE 0.18 W route |
| Cache ladders (all) | cpu/08, skus/sku-story-check SS-1 | L3 12 MB vs L2 sum (CA-1); Kache X7 3 GB < U9 4 GB (CA-2); "Total Cache" counts L3 only (SS-1) |

## Graphics

| Product | Read | Top 3 items |
|---|---|---|
| Elementalist (Xe5) | gpu/01, gpu/05, gpu/07, gpu/09, efficiency/gpu-backing-routes | Canon lineup vs SKU models (H1, OQ 12); XMX5 basis FP4+sparse (GD-8/9, OQ 13, open in V2); 4-tile routes (Ray Mesh, 26.8×, one GPU) |
| Druid (Xe4E) | gpu/02, gpu/10, efficiency/backing-routes §Druid | 553 TOPS CIM route; +58% vs 2.56× = two operating points (R25); D380 lineup-only, D330/D360 SKU-only (GD-7) |
| 2DKanvas | gpu/03 | scan-out owner (H8, settled in V2: display is its own tile); ~4 mm² stated vs 72 drawn (DM-3); 8K60 vs 16K platform |
| XeSS 5.0 | gpu/04, gpu/08 §XeSS | real XeSS 3 already ships 4× MFG (Extend #14); 7× = 3.5 × 2; engine owner (M17) |
| Display / IO | gpu/06 | 16K@1200 on 2 of 107 SKUs (DI-1); bandwidth needs VRV compression (DI-2); TB5 vs TB6 (DI-3) |

## Platform and SKUs

| Product | Read | Top 3 items |
|---|---|---|
| Thread Director / AFFINITY | technology/thread-director-affinity, td-story, td-impact-bases | 372 vs 376 cores (TD-1); impact-number bases incl. Time Below Base; real Coyote firing order (R14) |
| SKU stack (107) | MASTER-SKU-TABLE, skus/skus, sku-story-check, tile-count-check, hero-numbers | model = SKU truth; 4 headline definition mismatches (SS-1..4); 12–24 tiles (TC-1..3) |
| Families (6) | families/families, gpu/08 §families | Atom core counts and P7 foldable (H5, OQ 25); Core Ultra LPNPU 20–32 vs 88 (H10); Xeon mobile vs socketed (OQ 31) |
| Naming | skus/naming-story | bare X, Ultra HKX, HF vs P7, V8 on locked parts |
| Power | power/power-per-tier | GPU SKUs locked and Unleashed SKUs GPU-less in Ultra (PW-1); 15 W/tile Performance (PW-2); U3 HK 23→300 W (PW-5) |
| Memory | skus/ram-ladder | bandwidth by suffix, not capacity (RM-1, OQ 48); ZAM 2 TB (settled in V2) |
| AI / NPU | ai/tops-precision | HNPU 256 = INT2; Druid 553 = INT4; Ultra LPNPU 20–32 (AI-6) |
| Media / IPU | media/media-ipu | IPU, BionzXR and MFX ladders (MD-1..4) |
| Prices | prices/prices | X9 24% under the 6980P list; Atom Ultra $994 > Core Ultra $800 (PR-2) |

Cross-cutting: `INCONSISTENCIES.md` (all IDs), `OPEN-QUESTIONS.md` (69; top 10 in `TOP-10-QUESTIONS.md`), `EXTEND-LEDGER.md` (48 ranked), `STRENGTHS.md`, `REAL-WORLD-CHECKS.md` (R1–R40).

## Dec 16 early-morning passes

- Decision briefs: `decisions/README.md` → `decisions/DEPENDENCIES.md`, `decisions/IMPACT.md`, one brief per TOP-10 question + `decisions/R1-npu-headline-evidence.md`.
- SKU-page copy audits: `skus/tooltip-check.md` (TT), `skus/capability-cards-check.md` (CC), `skus/row-coverage.md` (DID); launch waves LD-1 in `skus/launch-landscape-2028.md`.

## Dec 16 passes (against real parts)

- Power vs chassis: `power/tdp-vs-chassis.md` (TS). CPU ST/MT: `cpu/12-st-mt-vs-real.md` (SM). GPU per SKU vs RTX 50 Laptop: `gpu/14-sku-gpu-vs-rtx50-laptop.md` (GX). 2028 landscape: `skus/launch-landscape-2028.md` (LS).
- Names: `skus/name-consistency-check.md` (NC). Media/display: `media/media-display-vs-real.md` (MV). Wireless: `skus/connectivity-vs-real.md` (CN). Storage/I/O: `skus/storage-io-per-sku.md` (SIO).
- Cross-folder: `RECONCILIATION.md`. Questions: `TOP-10-QUESTIONS.md`.
