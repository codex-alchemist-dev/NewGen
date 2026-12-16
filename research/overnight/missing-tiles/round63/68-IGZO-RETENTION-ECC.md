# Round 63: retention-error model for Kache's IGZO gain-cell tiers

This is research only, and every item here is proposed for Francis to decide. The script is `igzo_retention.py` and its output is in `.out`. It checks round 62's caveat on whether a line-wide TEC-QED code is safe on the IGZO tiers.

## Published anchors
- imec IEDM 2021, 2T0C IGZO: retention ">10^3 s", ">100 s" retention kept at 14 nm gate length, and endurance ">10^11".
- No published source gives retention tails by temperature, or spatial clustering. arXiv 2610.16255 says row and column effects are "not identifiable" from its data.

So the model sweeps the spread instead of assuming one.

## Model (assumptions marked A)
- Retention is lognormal with a 100 s median at hot Tj (A). This is the conservative 14 nm figure, below the ">10^3 s" headline.
- The spread σ is swept over 0.3, 0.5 and 0.7 decades.
- Kache's IGZO capacity on X9 is 2 GB, about 33.6 M lines (A).
- Refresh costs 10 fJ/bit (A).
- The target is fewer than 1e-7 uncorrectable lines per hour per device, about 100 FIT (A).

## Results (uncorrectable lines per hour)
| σ | tREF | Per-word SECDED | Line TEC-QED | Refresh |
|---|---|---|---|---|
| 0.5 | 64 ms | 2.7e-4 (**misses target**) | 3.8e-19 | 2.7 mW, 524 M line-ops/s |
| 0.5 | 250 ms | 94 | 1.8e-7 | 0.7 mW |
| 0.3 | 1 s | 4.2e-7 | 1.4e-23 | 0.2 mW |
| 0.7 | 64 ms | 2.5e5 | 0.31 (**misses target**) | 2.7 mW |

For independent retention failures, TEC-QED beats per-word SECDED whenever the per-bit failure probability is below ~2e-3, which covers every usable operating point. **This reverses round 62's caution:** the line-wide code is the stronger one on the IGZO tiers, not the weaker one.

## Clustering
- Use 8-way column interleave, which is standard SRAM soft-error practice. A physical cluster of up to 8 cells then lands as one bit in each of 8 lines, so both codes survive.
- Without interleave, a 4-cell cluster defeats TEC-QED, and a 2-cell cluster defeats per-word SECDED.
- A whole weak row defeats both codes. Such rows have to be found at test and by refresh-time scrub, then spared.

## Proposed
- TEC-QED with B1 tags on **all** Kache tiers, which drops round 62's +2.8 % IGZO fallback.
- This holds only with 8-way column interleave and row sparing.
- tREF is 64 ms. Refresh then takes about 2.7 mW and roughly 1 % of Kache's access slots (A).

## Trade-off up front
If real IGZO tails are as wide as σ 0.7 decades, both codes fail at 64 ms, and tREF would have to drop to about 16-32 ms. Refresh power would stay in single-digit mW. The spread needs measured array data, and is flagged to Francis as a sub-point of Q17.

## Sources
- imec, "Capacitor-less IGZO-based DRAM cell with excellent retention, endurance and gate length scaling" (IEDM 2021): https://www.imec-int.com/en/articles/capacitor-less-igzo-based-dram-cell-excellent-retention-endurance-and-gate-length-scaling
- arXiv 2610.16255: https://arxiv.org/pdf/2610.16255
