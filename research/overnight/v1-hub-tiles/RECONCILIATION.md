# Reconciliation with the sibling overnight folders

Overnight research (not V2). Two other research folders read some of the same V1 pages:
- `research-overnight/v1-cpu-gpu-sku/`: CPU, GPU, family and SKU analysis. It uses IDs such as H1, M4 and R13.
- `research-overnight/missing-tiles/`

This file lines up their findings with this folder's findings. The aim is that the morning discussion sees one picture with no contradictions. Nothing in it is a decision.

## A. Same finding, found independently (both folders agree)

| Topic | This folder | Sibling ID |
|---|---|---|
| GPU models that exist only in the data (E980, D330/D360) and D380 only on the lineup | FAMILY-MATRIX, DERIVED-NUMBERS | H1, GD-7 |
| X9 max memory 2 / 3 / 4 TB | CROSS-CHECKS §2 | H2 |
| ZAM name: "Zettascale Attached Memory" (hub) vs "Z-Angle Memory" (real Intel name) | GLOSSARY, dossier 10 | H7, R13 |
| LP Island "on every SKU" vs Core i500 having none | CATALOG-AUDIT, dossier 16 | H9 |
| First-assignment class: UHE ("Class 0") vs LPE first | dossier 16 | H3 |
| NPU total 344 vs 352 TOPS (the 352 adds GNA 8) | CROSS-CHECKS §3 | M20, TD-8 |
| Druid 3 W floor vs SKU and lineup power ranges | POWER-BUDGET | M8 |
| Kache Kore 4 GB / ~8 ns on the core pages vs 0.5–4 GB / 9 ns on the SKUs | CROSS-CHECKS §1 | M4, CA-2 |
| bLLC has two expansions; 2DKR has several spellings; SPE has several expansions | GLOSSARY | L2, L3, L4 |
| FOveros 2.0 (canon) vs "Foveros 2.0" spelling variants | GLOSSARY | NM-1 |
| "Four process nodes" vs three nodes + FOveros | dossier 17/18 | L6 |
| Panther Lake is on 18A, not 14A | SUPERLATIVES, dossier 17 | R1 |
| HNPU "+112% vs Lunar Lake 120 TOPS": 120 is the platform total; the NPU alone is 48 | dossier 01, COMPETITOR-CLAIMS | R18 |
| XMX TOPS per unit constant (~9.6) across clocks | DERIVED-NUMBERS | GD-3 |
| E1080 "~5× RTX 5090": holds on FP32 (5.4×), not on pixel fill | DERIVED-NUMBERS | GD-1 |
| AI TOPS precision mix (FP4-sparse / INT8 / INT2) | COMPETITOR-CLAIMS | AI pass (`ai/tops-precision.md`) |
| 16K@1200 needs VRV compression on the stated links | dossier 06/07, CROSS-CHECKS | DI-2, M11 |
| Thunderbolt 5 vs 6 | CROSS-CHECKS §6 | DI-3 |

## B. Found only here (hub and tile scope)

- **The catalog is the main outlier.** The `tile-catalog.js` "every SKU" lines for HNPU, ZAM (69 of 107 SKUs have none) and Druid, and SoRT "marketed under AcoustX™" (CATALOG-AUDIT).
- **Supersaver budget:** the always-on floor is ≈0.84 W before the Thread Director, against "0.8 W reading on the train". Wake-on-voice is 0.5 W on LPE vs 45 mW on GNA (POWER-BUDGET).
- **Stated vs drawn tile areas:** 2DKR ~4 vs 72 mm²; Klangkerne 18 vs 43; BionzXR 42 vs 54; LPNPU has no box (AREA-AUDIT).
- **Silicon the text needs but never draws:** MC tile, FOveros base tile, laser source, PMIC/PUNIT, thermal mesh, TDT NPU (IMPLIED-BLOCKS). This overlaps with `missing-tiles/00-V1-BASELINE.md`, which takes it further into candidate tiles.
- **Tile-to-tile links and the catalog ring rule** (TILE-CONNECTIONS).
- **Electrical baseline:** the hub's ~2.5 pJ/bit vs UCIe's 0.25–0.5 pJ/bit, so the like-for-like gain is 3–6×, not 31× (COMPETITOR-CLAIMS row 21). `missing-tiles` cites UCIe too.
- **Partner and real-world items** (PARTNER-CHECKS, SUPERLATIVES, 00-INDEX), each web-sourced:
  - B&O acoustics are in Struer.
  - OpenVINO is year-versioned.
  - There is no TPM 2.1, and Pluton is unversioned.
  - FIPS 140 covers unclassified use.
  - Wi-Fi 7 320 MHz is 6 GHz only.
  - OPPO closed Zeku in 2023.
  - ProRes RAW first appeared off Apple on the Nikon Z9 (2022).
  - Lightmatter M1000 and ZAM/SAIMEMORY are real anchors.
  - Beosonic is real.
- **Verbatim framing per tile** (V1-FRAMING-QUOTES) and the **24-item strengths ledger** (STRENGTHS).

## C. Same topic, different angle (no conflict, read both)

- **Clock record.** Sibling R7 checks the Solar Eclipse line "no Intel core since the late Alder Lake era has pushed the frequency boundary" against the 14900KS's 6.2 GHz. This folder checks the hub's 6.0 GHz UHP superlative against the same 6.2 GHz. Both use Intel ARK. V2's 6.5 GHz Solar Eclipse turbo clears it either way.
- **AV2 encode.** The sibling notes the SKU page drops the AV2 resolution ("4K480 AV2" vs not stated). This folder confirms the "world-first AV2 encode" claim holds: AV2 1.0 shipped May 2026 and no hardware encoder exists yet. These fit together.
- **V8 HyperBOOST.** The sibling covers the core counts (H4) and the firing order (R14). This folder only records which families carry V8: 4 i500 HK and 4 Ultra HK SKUs (FAMILY-MATRIX).
- **Strengths.** Both folders have a STRENGTHS file. The sibling's covers the cores and GPUs; this one covers the hub and tiles. Read them as one list.

## D. Contradictions between the folders

None found. Every shared topic reaches the same reading. Where one folder corrected itself overnight (this folder: Beosonic and FOveros latency), the corrected version is the one that matches.
