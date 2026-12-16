# Round 171: second-pass summary for ranks 16-21 (r166-r170)

Research only; everything here is proposed. Francis decides. C10 (rank 18) is merged into tile-tech I2, so it was skipped. PH1-Z was rank 16 when its pass began and dropped to rank 20 after it.

## Results
| Rank now | Item | Conf before → after | Weakest number checked | Fresh source | Correction / new rule |
|---|---|---|---|---|---|
| 16 | D1 refresh governor | 0.75 → 0.75 | Saving size ("up to 22 %") | LG 1-120 Hz content-adaptive LCD (Mar 2026); Dell XPS 14 43 h browsing on 70 Wh | Static share = V1 ROD's; D1's edge = pre-composition hints; **rule: hint the panel over eDP/iDP** |
| 17 | AUD2(+XB5) speaker protection | 0.95 → 0.95 | Benefit never quantified | TI SLYP715 ("doubles SPL", bass extension) | ~+3-6 dB quoted; **rule: PSM-signed per-SKU speaker models** |
| 19 | CAM3-4 S-Log3 + APV | 0.9 → 0.9 | "Sony phones ship S-Log3" (A) | Xperia 1 VII help guide (S-Cinetone only); Samsung APV on S26 Ultra (Mar 2026) | Resolved: Sony's phone has **no** S-Log3, which gives a stronger lineage pitch; APV 8K30 + APV Log |
| 20 | **PH1-Z sleep refresh** | **0.7 → 0.6** | Low-temperature 4× factor (from memory) + the hidden "SR power ∝ refresh rate" | Micron LPDDR4/4X datasheet (MR4 table; IDD6 by array fraction) | **Main finding, see below** |
| 21 | P2 secure biometric mode | 0.85 → 0.85 | Time-shared LPNPU safety | Whispering Pixels (2024); GATEBLEED (MICRO 2025) | **Rules: scrub registers/accumulators, pin power/clocks, constant-time match** |

## Main finding: the self-refresh floor (PH1-Z)
- Micron's LPDDR4X IDD6 table shows the same self-refresh current at 25 °C for the full array and for 1/8 of it: 0.40 mA on VDD1 and 0.90 mA on VDD2. **So sleep-temperature self-refresh is dominated by a non-refresh floor.** Refresh is ~67 % of self-refresh power only when hot (95 °C).
- A 10× refresh cut therefore gives only 1.4-5.3× (floor 70-10 %). "322 → 32 mW" also needs the periphery floor gated to ≤~5 %. The kept 06E base-die periphery is the right place to do it. Proposed, and it costs wake latency.
- **Relevance to the floorplan thread (read-only note for the coordinator):** its ZAM self-refresh figure (0.161 W per 256 GB stack, 0.63 mW/GB) is probably mostly floor. Micron's typical is 0.43 mW/GB at 25 °C. Don't scale it linearly with refresh rate or retention.

## Outcome
- One confidence change (PH1-Z 0.7 → 0.6, documented in rank_all.py). Everything else is kept. **The top 10 and the brief's top 5 are unchanged**, so MORNING-BRIEF and HANDOFF are untouched.
- Five new design rules: the D1 panel hint, AUD2 signed speaker models, CAM3 paired with 10-bit APV/ProRes, P2 register scrub + power pinning + constant time, and PH1-Z periphery gating.

## Possible questions for Francis (proposed; collect with r37, r149, r165)
1. **PH1-Z:** should the ZAM sleep state gate its periphery to reach ~32-50 mW per 512 GB, at the cost of a longer resume? Or accept ~120-180 mW with the faster resume?
- P2's dedicated slice vs time-shared LPNPU was already asked in r116. r170 makes the dedicated slice the safer default where area allows.

## Sources
- No new sources; this collects r166-r170.
