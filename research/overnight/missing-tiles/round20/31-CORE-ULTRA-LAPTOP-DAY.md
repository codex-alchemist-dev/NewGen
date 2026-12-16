# Round 20: Core Ultra 9 594H laptop "day in the life" (Dec 16)

Research only, not V2. Every item is proposed; Francis decides. Model: `laptop_day_model.py` → `laptop_day_model.out`. Labels: V1, R (earlier round), A (assumption), G (sourced), S (speculative).

## V1 inputs (SKU/U9-594H, premium laptop, Druid-only)
- 70 Wh "representative laptop pack". Like the phone, V1's runtimes (Supersaver 0.5 W ≈ 140 h, Efficiency 2.5 W ≈ 28 h) **"do not model display or radio power"**.
- On battery V1 lists Supersaver and Efficiency only; Balanced 14 W and Performance 25 W are adapter contexts. Builds and gaming on battery below are assumed at 10 W (A).
- ZAM 512 GB, 4,125 GB/s; Kache 4 GB; webcam ingest "native USB-C / Thunderbolt".
- V1 states no sleep power. I assume V1 package power includes ZAM while active, and model sleep as full-capacity ZAM self-refresh scaled per GB from the floorplan's 0.161 W per 256 GB stack (A).

## Two days
| | Work day | Heavy day |
|---|---|---|
| Hours | sleep 15, office 5, calls 1.5, video 1.5, LLM 1 (40k tokens) | sleep 13, office 5, calls 2, video 1, LLM 1.5 (150k tokens), build 1, game 0.5 |
| V1 energy | **62.7 Wh (90 % of 70 Wh)** | **87.6 Wh (125 %)** |
| Biggest activity | office 46 % (display ~3 W is half of it) | office 33 %, calls 19 %, build 15 % |
| All proposals on | 54.8 Wh (**−11.3 %**, ~82 min more office use) | 78.3 Wh (**−13.3 %**, ~96 min) |

## Which proposals move battery life most (the laptop ranking differs from the phone)
| Rank | Proposal | Work day | Heavy day | Confidence |
|---|---|---|---|---|
| 1 | **PH1-Z (a): the decided 06E-M ZAM cells retain ≥10× JEDEC + temperature-compensated self-refresh**, all contents kept (extends tile-tech C18/C29/C65) | **−4.3 Wh (−6.2 %)** | −3.8 Wh (−5.4 %) | S (the 10× retention is a requirement, not a measurement); keeps the never-gate rule |
| alt | PH1-Z (b): partial-array self-refresh, ~32 GB kept live | −4.5 Wh (−6.5 %) | −3.9 Wh (−5.6 %) | Needs Francis's ruling; not counted in the totals |
| 2 | C10 event-sensor attention dimming | −1.35 Wh (−1.9 %) | −1.65 Wh (−2.4 %) | S (behaviour) |
| 3 | CAM1 in-chassis camera port | −0.84 Wh (−1.2 %) | −1.12 Wh (−1.6 %) | A: ~0.6 W USB4/TB-class webcam link vs ~0.04 W C-PHY |
| 4 | H1 ZAM row-grain activation | −0.84 Wh (−1.2 %) | −1.02 Wh (−1.5 %) | R4 (~18.6 % of ZAM I/O energy; background traffic ~0.5 W assumed) |
| 5 | C5 GEMV in the kept ZAM base-die logic | −0.31 Wh | **−1.17 Wh (−1.7 %)** | S (0.4 pJ/bit internal) |
| 6 | C1 KV eviction + Kache placement (32k context) | −0.12 Wh | −0.43 Wh (−0.6 %) | R18 |
| 7 | AUD1 call beamforming on GNA | −0.11 Wh | −0.14 Wh | A |

LLM energy per token (8B INT4, 32k context): V1 52.7 mJ → +H1 43.1 → +C1 42.3 → +C5 24.6 → C5 + C1 **14.2 mJ** (3.7×).

## Findings
1. **Sleep is the laptop's hidden item, and it comes from ZAM's size.** Refreshing all 512 GB costs ~322 mW, which is ~4.8 Wh over a 15 h night (6.9 % of the pack). On the phone the whole standby floor was 18.9 mW. A 2 TB X9 laptop would need ~1.3 W in sleep. No V1 page mentions self-refresh or sleep power. This is the biggest single battery lever found in rounds 19-20, and it is not a tile: it is memory-controller and firmware behaviour.
2. **Two routes. (a) keeps Francis's never-gate rule; (b) needs his ruling.** His kept ZAM rule is "stacks are never gated: DVFS keeps the full capacity" (Elementalist targets.md).
   - **(a), the lead route:** the tile-tech research (research-overnight/tile-tech, C18/C29/C65) proposes requiring the decided 06E-M ZAM cells (kept for "long retention, low refresh power") to hold data ≥10× longer than JEDEC at ≤45 °C, plus temperature-compensated self-refresh. All contents stay, every stack stays powered, and refresh drops 10×: 512 GB from ~322 to ~32 mW, and 2 TB from ~1.29 W to ~0.13 W. The same requirement cuts the active-use refresh loss in tile-tech C29 (10/20/40/82 % → 1/2/4/8 % by temperature band). Must come true: 06E-M retention ≥10× JEDEC (S).
   - **(b), alternative only:** partial-array self-refresh stops refreshing arrays with no live data. It gates no stack and removes no capacity, but free memory loses its contents in sleep. It saves only ~0.2 Wh a night more than (a), so (a) is enough unless 06E-M falls short of 10×. Whether (b) fits the never-gate rule is Francis's call.
3. **If 06E-M reaches only 2× or 4×,** (a) saves ~2.4 or ~3.6 Wh a night, and (b) becomes the fallback.
4. **The LLM items matter more on a laptop with ZAM than on the phone** (C5 + C1 + H1 ≈ 3.7× less energy per token), but they only move the battery a lot on heavy AI days.
5. The display is again the biggest active item (~3 W of a ~5.8 W office load). As on the phone, only C10 touches it, and C10 is speculative.

## Must come true
- The ZAM self-refresh per GB (0.63 mW/GB, scaled from the floorplan's X9 stack figure) holds at 512 GB. LPDDR is ~0.3 mW/GB, for comparison (round 7 assumption).
- The OS keeps its live set under ~32 GB in sleep (A), and the memory controller can map live pages onto a few arrays.
- Display, radio and on-battery build/game watts are assumptions. They change the totals, not the ranking.

> **Update (round 114):** PH1-Z's 10× no longer rests only on 06E-M retention. Low-temperature refresh scaling (LPDDR MR4 class, ~4×, A) times retention-aware binning (RAIDR: 74.6 % fewer refreshes, G) gives ~15×, so 06E-M retention is margin. New requirement: an ECC scrub on sleep entry and exit (VRT cells; refresh keeps flips, the r86 lesson). Confidence 0.6 -> 0.7. See round114/119.
