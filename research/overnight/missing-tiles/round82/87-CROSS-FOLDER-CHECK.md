# Round 82: cross-folder conflict check (rounds 61-81 vs other overnight folders)

Proposed research, not decided. Francis decides. Other folders were read only; fixes are in this folder only.

## What changed elsewhere since round 51
- tile-tech: INDEX.md, MORNING-BRIEF.md, PROGRESS.md, README.md, dossiers R18-R26, sims/CHECKS.md.
- v1-hub-tiles: MEMORY-POWER.md, OPEN-QUESTIONS.md, KACHE-BANDWIDTH and others.
- v1-cpu-gpu-sku: many files (no item there touches K2/K4/K6, R4-5, R18-3, B1, TH2, DBG1).

## Results
| Check | Other folder | Result |
|---|---|---|
| Round 63 17d (Supersaver gates only empty/clean banks) vs K4 Still Kache | tile-tech/INDEX.md line 88 | **Consistent.** K4 keeps bulk data live in Supersaver; 17d refreshes occupied banks and gates only empty/clean ones |
| R18-3 Snapshot Resume (context only) vs round 63 tREF | tile-tech/dossiers/R18-round18.md line 14 | **Parameter mismatch, conclusion unchanged.** R18-3 assumes 1 refresh/s; round 63 sizes the tail-safe default at ~0.2 s. At 0.2 s R18-3 becomes 0.27-0.8 mW (64 MB) or 1.1-3.2 mW (256 MB), still >900× under the 3 W floor. Druid stays Francis's topic |
| **Refresh energy basis** | same line | **Real gap.** R18-3 uses 0.1-0.3 pJ/bit (periphery included); rounds 63/71/75 used 0.01-0.1 pJ/bit. Overlap only at 0.1. One shared basis is needed. See below |
| R2-IPU-1 (1 GB IPU eSRAM as IGZO, ~5 mW) | tile-tech/INDEX.md line 124, R20 | **Consistent** at 0.1 pJ/bit and 0.2 s (4.3 mW). At 0.3 pJ/bit it is ~13 mW, still µW-class vs the 0.3 W it replaces. It adds 1 GB to every IGZO refresh total in this folder (not counted before) |
| Round 71 U9-594H | tile-tech/dossiers/R25-round25.md line 17 | **Consistent, cross-ref added.** Tile-tech finds ZAM at 53 % of U9's 2.5 W Efficiency (40 % with R11-1/R12-1). IGZO refresh sits on top of that, so U9 is the tightest laptop for both |
| Round 73 LPDDR6X 5 pJ/bit | v1-hub-tiles/MEMORY-POWER.md lines 9, 22 | **Small update.** Hub/tiles derives 5.2-6 pJ/bit. Phone-day cost of the 16 KB tag-cache route: 0.8 % -> **0.83-0.96 %**. Ranking unchanged |
| C7/MF4 vs L1/K4; A2 vs R5-3/R15-1; Q15/Q16/Q18 | tile-tech R18 line 23-25, MORNING-BRIEF | Already reconciled (tile-tech checked rounds 36-49). No new conflict from rounds 61-81 |
| Jank Ledger trigger (round 69), W2, IO3/IO4 merges, R4-5 IVR, K2/K6 | tile-tech INDEX, R20-R26 | No duplicate, no contradiction found |

## Refresh energy basis: both ranges (refresh_basis.py/.out)
Cell-only 0.01 pJ/bit to periphery-inclusive 0.3 pJ/bit, tREF 0.2 s (tail-safe default):
| Case | 0.01-0.3 pJ/bit | Share |
|---|---|---|
| 12 GB V2 room, U9-594H Efficiency 2.5 W | 5-155 mW | 0.2-6.2 % (round 71 said 0.2-2.1 %) |
| 12 GB, I9-594HX Efficiency 1.8 W | 5-155 mW | 0.3-8.6 % (round 75 said 0.3-2.9 %) |
| 4 GB V1 L4, I9-594HX | 1.7-52 mW | 0.1-2.9 % |
| 1 GB live in Supersaver 0.5 W | 0.4-13 mW | 0.1-2.6 % (round 63 said 0.45 % at 0.05) |
| 12 GB fully live in Supersaver | 5-155 mW | 1-31 % |

What it changes: nothing in the ranking or the rules, but it strengthens two of them. **17c per-die tREF** (a 1-4 s bin cuts all of these 5-20×) and **17d gate empty/clean banks** (fully live 12 GB in Supersaver could cost up to ~31 %) both matter more at the periphery-inclusive end. Proposed shared basis for every folder: sweep 0.01-0.3 pJ/bit and state tREF. Which end is right depends on the IGZO tier's sense-amp and wordline energy, which V1 does not state.

## Fixes made in this folder
- Update notes appended to round63/68, round71/76, round75/80 (wider range) and round73/78 (5.2-6 pJ/bit).
- No edits to tile-tech, v1-hub-tiles, v1-cpu-gpu-sku, project memory, docs/v2, v2-docs or main.
