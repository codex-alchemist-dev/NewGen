# V1 Eventide CPU / GPU / SKU analysis: index

Overnight research, Dec 15–16 2026. **V1 only, research only**: nothing here changes a page, and nothing here is a V2 decision. Source: `main` at e240fba. Locations: branch `claude/project-thread-pd4zom` → `research/overnight/v1-cpu-gpu-sku/`, mirrored at `/mnt/project-files/research-overnight/v1-cpu-gpu-sku/`.

## Start here

1. `INCONSISTENCIES.md`: every V1-vs-V1 conflict found, ranked, with where each side says it.
2. `OPEN-QUESTIONS.md`: questions only Francis can settle, grouped by product (69). **`TOP-10-QUESTIONS.md`** ranks the 10 that change the product most.
3. `REAL-WORLD-CHECKS.md`: places where V1 states a real-world fact that web sources contradict (never auto-corrected).
4. `MASTER-SKU-TABLE.md`: family summary + all 107 SKUs in one table.
5. `decisions/README.md`: evidence briefs for all 10 TOP-10 questions, V1 evidence on every side, no rulings.

## Dossiers

| Area | File | What's in it |
|---|---|---|
| **Start here** | `MORNING-BRIEF.md` | one-page summary: what V1 is, top 12 conflicts, real-world errors |
| Strengths | `STRENGTHS.md` | what V1 gets right: model invariants, arithmetic, real-world facts, honest labels |
| CPU ladder | `cpu/00-cpu-ladder.md` | All 5 cores side by side, Thread Director facts |
| UHP | `cpu/01-solar-eclipse-uhp.md` | Spec table, cache, V8 HyperBOOST, gen-on-gen |
| DP | `cpu/02-sunset-cove-dp.md` | P-SMT port split, 720 ROB |
| SPE | `cpu/03-venusmont-spe.md` | 9× density, 288+ cores |
| UHE | `cpu/04-lunar-eclipse-uhe.md` | PPW chart, Class 0 |
| LPE | `cpu/05-darkmont-lpe.md` | workload map, comparison table |
| Core charts | `cpu/06-overview-core-charts.md` | overview PPW / frequency / IPC charts read back to numbers; CH-1…CH-7 |
| CPU derived | `cpu/07-derived-numbers.md` | ST from IPC × clock, width/ROB/ports vs claims, clocks across SKUs; DN-1…DN-6 |
| Cache ladders | `cpu/08-cache-ladders.md` | per-core caches, L2-vs-L3 per tier, Kache per tier; CA-1…CA-4 |
| CPU core story | `cpu/09-core-story.md` | each core's pitch verbatim + backing numbers, Backed / Extend marks |
| Arc lineup | `gpu/00-arc-lineup.md` | E-series and D-series tables + arithmetic checks |
| Elementalist | `gpu/01-elementalist-xe5.md` | Xe5, raster compounding, XMX5, RTU5, memory, fabric, cross-ref |
| Druid | `gpu/02-druid-xe4e.md` | Xe4E, XMX4E, RTU4, 06E node, cross-ref |
| 2D Kanvas | `gpu/03-2d-kanvas-renderer.md` | blitter pipeline, API routing |
| XeSS | `gpu/04-xess-suite.md` | XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 / XeLL Pro+ |
| GPU derived | `gpu/05-derived-numbers.md` | lineup unit rules, FP32/fill vs RTX 50, SKU vs lineup clocks, bytes/FLOP, Druid; GD-1…GD-7 |
| Display + I/O | `gpu/06-display-io.md` | display ladder per SKU, iDP link arithmetic, TB/USB; DI-1…DI-5 |
| SKU clock readings | `gpu/07-sku-clock-readings.md` | readings that reconcile SKU GPU clocks with the lineup (sustained / binned / battery) |
| GPU + family story | `gpu/08-gpu-and-family-story.md` | Elementalist / Druid / 2DKR / XeSS / 6 families: pitches verbatim + backing, Backed / Extend |
| Media + IPU | `media/media-ipu.md` | IPU MP / BionzXR / MFX ladders vs overview; MD-1…MD-4 |
| Families | `families/families.md` | all 6 families: page vs overview vs SKU reality |
| SKUs | `skus/skus.md` | naming, tier + suffix constants, all formulas, page sections, 35 SKU-vs-arch conflicts |
| Model intent | `skus/model-intent-notes.md` | the generator's own comments on intent; explains TD-6, H4, TD-12 |
| SKU matrix | `skus/sku-matrix.md`, `.csv` | 47 columns × 107 SKUs |
| RAM ladder | `skus/ram-ladder.md` | ZAM / DDR6 / LPDDR6X capacity and bandwidth per tier × suffix; RM-1…RM-5 |
| Naming story | `skus/naming-story.md` | SKU naming scheme pitch + backing; Extend openings (bare X, Ultra HKX, foldable, V8 on locked) |
| Thread Director + AFFINITY | `technology/thread-director-affinity.md` | TD data sheet, latency ladder, MESH/BVH vs tiers, AFFINITY bands across 3 sources, TD-1…TD-12 |
| TD story | `technology/td-story.md` | TD / AFFINITY pitches verbatim + backing, Backed / Extend |
| Die-map | `die-map/die-map.md`, `die-map/die-map-areas-table.md`, `.csv` | tile list rule, rendered mm² per tile for all 107 SKUs, package fit, DM-1…DM-10 |
| Power per tier | `power/power-per-tier.md` | TDP formulas, family ranges, W per GPU tile, locked-GPU vs Unleashed split; PW-1…PW-6 |
| Prices | `prices/prices.md` | MSRP formulas, family ranges, real 2026 market prices; PR-1…PR-7 |
| Framing | `FRAMING.md` | every page's eyebrow, tagline, badges and stats, verbatim, in one file |
| AI TOPS | `ai/tops-precision.md` | precision of every TOPS figure, where mixed precisions are summed |
| Efficiency routes | `efficiency/backing-routes.md` | G/S routes for Druid 553 TOPS @3–5 W, E1080 15 W/tile, LPNPU 88 TOPS @<1.4 W, UHE parity @4.8 W |
| CPU claim routes | `efficiency/cpu-backing-routes.md` | G/S routes for DP 720 ROB, V8 8.6–10 GHz, SPE 288 in a laptop, LPE 0.18 W, HWTD <100 ns |
| GPU/RT claim routes | `efficiency/gpu-backing-routes.md` | G/S routes for Photonic Ray Mesh, 26.8× RT, 4-tile one GPU, 67,830 TOPS, 16 TMUs at 2× (not V1) |
| Flagship hero numbers | `skus/hero-numbers.md` | The 6 family flagships side by side, one hero line each vs today's parts, caveats to know before quoting |
| Second verbatim sweep | `gpu/09-second-sweep.md` | number-coverage check over all lane pages (2 uncovered tokens); SW-1 Xe5 L1 vs real Xe2, SW-2 XMX5 per-unit chain rebuilt from B580 |
| Extend ledger | `EXTEND-LEDGER.md` | all 25 Extend openings ranked A–D, with V2 status (settled / open / partly / none) |
| SPE AVX-512 FLOPS | `cpu/10-spe-avx512-flops.md` | per-tile and X9 FP32 peak under 1 or 2 FMA ports; Server Farm backed on any reading |
| TD impact bases | `technology/td-impact-bases.md` | one-line basis for +48% PPW (~half the work moved), 97% retention (~9% power trim), −34% throttling (name the metric) |
| Druid PPW | `gpu/10-druid-ppw.md` | D390 vs real B390 (R25): 2.24× FP32; +58% (full load) and 2.56× (efficiency peak) both Backed as two operating points |
| SKU story check | `skus/sku-story-check.md` | headline vs own table on all 107 SKUs: 5 checks clean; mismatches SS-1 (Total Cache = L3 only, all 107), SS-2 (26), SS-3 (34), SS-4 (20) |
| Tile count check | `skus/tile-count-check.md` | Total Tiles on Package rebuilt for all 107 (all match); 12–18 tile types, up to 24 tiles; TC-1 "12 Discrete Tile Domains", TC-2 SoRT, TC-3 Atom LPDDR counted |
| Reading map | `READING-MAP.md` | per product: which files to read first + top 3 items each |
| AFFINITY ladder | `power/affinity-ladder.md` | all six V1 rungs (incl. Performance+, Supersaver) vs 107 SKUs; order holds on all; Performance+ unprinted (AF-1), HK 300 W = Perf+ ceiling (AF-2) |
| Cache vs real cores | `cpu/11-cache-vs-real.md` | per-core L0/L1/L2 vs Lion Cove / real Darkmont (R26): UHP/DP above real; SPE 0.22×, LPE 0.25× L2 per core (Extend) |
| Storage/I/O per SKU | `skus/storage-io-per-sku.md` | per-family storage path, lanes, TB6, USB (after hub-tiles IO-LINK); SIO-1 NVMe Gen6 24 GB/s and UFS 5.0 7 GB/s on the real 2028 timeline (R40); SIO-2, SIO-3 |
| Wireless vs real | `skus/connectivity-vs-real.md` | Wi-Fi/BT/cellular per family vs real timeline (R39); CN-1 Wi-Fi 7 in a 2028 launch vs Wi-Fi 8 cert Jan 2028; CN-2 BT 6.2 superseded; CN-3 5G right for 2028 (6G freeze 2029) |
| Media/display vs real | `media/media-display-vs-real.md` | per-family camera/encode/display vs Snapdragon Gen 6, M5 Max/Ultra, RTX 5090 (R38); MV-1 encode line ignores BionzXR core count; MV-2 phone 8K120 vs first real 8K60 phone; MV-3 IPU 160–201 MP < real 320 MP |
| GPU per SKU vs RTX 50 Laptop | `gpu/14-sku-gpu-vs-rtx50-laptop.md` | FP32/AI for all 107 vs NVIDIA 5050–5090 Laptop (R37); Elementalist SKUs 6.9–48.7× 5090L; Druid-only = 5050L class; GX-1 corrects R29 |
| Reconciliation (this side) | `RECONCILIATION.md` | Dec 16 passes mapped to hub-tiles files (POWER-ROLLUPS, COMPETITOR-2028, ATOM-POWER, MEMORY-POWER, NPU-EFFICIENCY, IO-LINK); no contradictions |
| Name consistency | `skus/name-consistency-check.md` | all 107: pattern, processor numbers, vertical-per-suffix all hold; slot digit = suffix slot, not rank; NC-1 shared numbers across brands (28 SKUs), NC-2 suffix slots differ by line, NC-3 X has 3 meanings, NC-4 flat prices across suffixes |
| CPU ST/MT vs real | `cpu/12-st-mt-vs-real.md` | V1 IPC×clock → CB24 equivalents for all 107, anchored on real 388H (R36); best ST ~0.9× M5 in CB24 (SM-1); X9 MT ~28k CB24-eq ≈ 3× 9995WX, ~13×/W vs 275HX (SM-2, SM-3) |
| Launch landscape 2028 | `skus/launch-landscape-2028.md` | what V1 meets in its 2028 launch year (14A HVM, Titan Lake, Zen 7, M7 Ultra, Feynman CPO + stacking; R35); 7 Backed; LS-1, LS-2 |
| TDP vs chassis | `power/tdp-vs-chassis.md` | package base/turbo for all 107 vs web-checked phone, fanless, thin, 16" HX, 18" flagship budgets (R34); undocked ladder fits; X9 176 W = 0.68× a real 18" system; TS-1…TS-4 |
| Battery hours | `power/battery-hours.md` | printed hours = Wh ÷ package W (370 h phone, 140 h laptop Supersaver); platform-adjusted ~34 / ~28 h (S); BH-1 package-only label |
| Xe5 core vs real | `gpu/11-xe5-core-vs-real.md` | per-core/per-lane vs Xe2 (R28) and Blackwell: 4× lanes/RT, 0.5× TMU, 0.36× ROP, 0.75× L1; XC-1..3 settled in V2 |
| I/O per SKU | `gpu/12-io-lanes.md` | PCIe ladder holds; IO-1 iDP 48 lanes on 16/28-lane parts (101), IO-2 Xeon 2 Wi-Fi chips vs 1 Killer tile, IO-3 Core 500 DDR6 staging w/o DDR6, IO-4 phones 4 TB ports |
| Druid core vs real | `gpu/13-druid-core-vs-real.md` | D390 per core vs B390 Xe3: 2× lanes, 4× RT, XMX4E ~2× per clock; "RTX 5060M" holds: 1.04–1.78× FP32 (R29 corrected by R37), 0.97× AI; GD-9 still open (+300% vs +340%) |
| Price per capability | `prices/price-per-capability.md` | 0 dominated / 0 duplicate SKUs across 21 capability columns; $/core, $/TFLOP, $/TOPS per family |
| Firsts check | `FIRSTS-CHECK.md` | all 12 first/fastest/ever claims vs real 2026 parts: 7 Backed, 2 with a reading, 2 Reword (FP64 vs real Xe-HPC new, FC-1) |
| Memory vs LLMs | `skus/memory-vs-llm.md` | largest model per family at FP4/FP8/FP16; X9 holds Kimi K3 2.8T in ZAM (R33); U9 holds DeepSeek-V3 |
| Numbers addendum | `NUMBERS-TABLE-ADDENDUM.md` | CPU/GPU/SKU rows missing from the hub thread's NUMBERS-TABLE.md (+3 amend rows) |
| H1 evidence brief | `decisions/H1-gpu-lineup-evidence.md` | overview Arc ladder vs SKU-model tiles: side-by-side E and D tables, case for each, weak points, 4 ways to settle |
| #2 evidence brief | `decisions/Q2-undocked-vs-docked-evidence.md` | V1's own battery/adapter/dock contexts and per-profile E1080 tile counts; 12 dock-capable SKUs; 4-tile X9-597HX has no dock mode |
| #3 evidence brief | `decisions/Q3-xeon-form-factor-evidence.md` | Xeon: "Mobile supercomputer, OEM/SI workstation channel" vs FCLGA 1S–8S, UPI, datacenter cooling; 4 options |
| #4 evidence brief | `decisions/Q4-core-i500-no-lp-island-evidence.md` | i500 "No LP Island / No NPU" vs 9 SKU rows that need LP cores, LPNPU or BionzXR; 3 options |
| #5 evidence brief | `decisions/Q5-unleashed-plus-gpu-evidence.md` | below Xeon no SKU has both Unleashed and Elementalist; legend already defines HKX; gpuLow/gpuHigh mechanics |
| #6 evidence brief | `decisions/Q6-st-lead-core-evidence.md` | UHP 1.39× vs DP 1.41× PTL at turbo; what 6.5 GHz or +IPC would give; 4 options |
| #7 evidence brief | `decisions/Q7-atom-core-counts-evidence.md` | family pages (UHE ≤2, P7 7-core foldable) vs model (A9 3+5, P9 4+6, P9-599HF 3+6 foldable); Druid by name not cores |
| #8 evidence brief | `decisions/Q8-v8-scope-evidence.md` | V8 row on 46 SKUs: 25 with <8 UHP, 34 locked; per-tile vs per-package; 4 options with SKU counts |
| #9 evidence brief | `decisions/Q9-wifi8-evidence.md` | Killer S1 Wi-Fi 7/BT 6.2 vs real 2028 (Wi-Fi 8 UHR, BT 6.3); S1's own features already match Wi-Fi 8 goals |
| #10 evidence brief | `decisions/Q10-kache-per-tier-evidence.md` | architecture "4 GB, ~8 ns" vs SKU 0.5–4 GB ladder, 9/12 ns; X7 < U9/I9 |
| SKU tooltips | `skus/tooltip-check.md` | 16 shared tooltips × rows: generic tips on "Not present" rows, 8 row/tip mismatches, Wi-Fi tip says 5G everywhere, SoRT ladder (Core 500 ×1 < phones ×2) |
| Capability cards | `skus/capability-cards-check.md` | 51 cards: 38 fixed-text on all 107 (8 name hardware the family lacks), 12 Xeon-only; vPro/AMT/SIPP/VMD on phones (Q69); AMX/TSX placement |
| Row coverage | `skus/row-coverage.md` | 192 SKU row names vs dossiers; remaining rows checked; DID-1 GPU Device IDs keyed by tier+tiles (U7 E980 = X7 E1080 ID) |
| Per-family index | `families/family-question-index.md` | every open question, brief and ID tonight's passes raised, grouped by family |
| Physics sweep | `power/physics-sweep.md` | per-core f·V² model at 1×/10×/15×: undocked GPU boost 2–5× MTP (High); base clocks > PBP on 9 SKUs at 10× (1 at 15×); Druid vs phone MTP; dock cases fit |
| Verbatim | `verbatim/*.txt` | line-numbered text of every page read (L### refs in dossiers) |

## Method

- Page text extracted with BeautifulSoup (scripts/styles/SVG removed, SVG `<text>` labels appended); struck-through ISA pills recovered from HTML classes.
- SKU pages: regenerated from `scripts/generate-eventide-skus.js` in a scratch copy; output is byte-identical to main, so the model is the SKU truth. Matrix built by running `buildModel()` on all 107 codes.
- Real-world facts checked by web search on Dec 15 2026; sources linked in each dossier.
- Physics judgements are left to the coordinator: where a V1 number looks physically hard, the dossier gives the numbers only.
