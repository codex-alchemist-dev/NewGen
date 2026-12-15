# Round 21: Xeon 9 599HKX (X9) laptop day on battery (Dec 16)

Research only, not V2. Every item is proposed; Francis decides. Model: `x9_day_model.py` → `x9_day_model.out`.

## Inputs
- V1 (SKU/X9-599HKX): 70 Wh representative pack; Supersaver 0.5 W and Efficiency 5.7 W on battery; Balanced 55 W and Performance 176 W on the adapter; Unleashed 2 kW docked; ZAM 2 TB at 5,500 GB/s; Kache 4 GB. Runtimes exclude display and radios.
- v2-docs, read-only (floorplan round 14): per 256 GB ZAM stack, 0.80 W idle and 0.161 W self-refresh.
- The never-gate rule, verbatim (elementalist/targets.md, kept Dec 15): "Stacks are never gated (Francis): DVFS keeps the full capacity." It is about stacks and capacity, so route (a) below fits it as written. Route (b) is not clearly covered, so it stays Francis's call.
- Day on battery: 15 h sleep, 4 h office, 1 h calls, 1 h video, 1 h LLM (40k tokens). The rest is on the adapter or dock (A). Display 4 W (16-18 inch, A).

## Result
| | Wh | % of 70 Wh |
|---|---|---|
| V1 + model, whole battery day | **93.2** | 133 % |
| of which sleep (2 TB ZAM self-refresh, 1.29 W) | 19.4 | 28 % |
| All proposals on | 72.8 | 104 % |

| Proposal | Wh/day | % of pack |
|---|---|---|
| **PH1-Z (a): 06E-M ZAM ≥10× JEDEC retention + temperature-compensated self-refresh; all 2 TB kept, every stack powered** (extends tile-tech C18/C29/C65) | **−17.4** | **−24.8 %** |
| C10 attention dimming (S) | −1.4 | −2.0 % |
| H1 ZAM row-grain activation | −0.7 | −0.9 % |
| CAM1 in-chassis webcam port (A) | −0.6 | −0.8 % |
| C5 GEMV in the kept ZAM base-die logic | −0.3 | −0.4 % |
| C1 KV eviction + Kache placement | −0.1 | −0.2 % |
| Alternative (b): partial-array refresh, 32 GB live (not counted; Francis's ruling) | −19.0 | −27 % |

## What this says
1. **On X9, sleep is a quarter of the battery.** 2 TB of ZAM in standard self-refresh draws ~1.29 W, 2.6× V1's whole 0.5 W Supersaver floor. A full X9 left lid-closed would be flat in ~2.3 days. With route (a) it lasts ~22 days, and nothing in memory is lost. This confirms tile-tech C18 from the battery side: the 06E-M ≥10× retention requirement is what makes the decided 2 TB never-gated ZAM compatible with a laptop.
2. **New flag, active idle.** The floorplan's ZAM idle (0.80 W × 8 = 6.4 W) is larger by itself than V1's whole 5.7 W Efficiency package power. Either ZAM needs a low-power active-idle state on battery (DRAM-style power-down with fast exit, all stacks still powered), or V1's 5.7 W excludes memory. Open question: the model above assumes V1's 5.7 W includes ZAM, as in round 20.
3. As on the 594H, the LLM items (C5, C1, H1) matter only on heavy AI days, and the display is the largest active item.

## Must come true
- 06E-M cells retain ≥10× JEDEC at ≤45 °C (S; the tile-tech C18 requirement).
- The 0.161 W/stack self-refresh and 0.80 W/stack idle (floorplan inputs) are the right scale for NewGen ZAM.
- Display, radio and on-battery hours are assumptions. They change the totals, not the ranking.
