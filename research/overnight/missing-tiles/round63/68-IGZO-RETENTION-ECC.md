# Round 63: retention-error model for Kache's IGZO gain-cell tiers

This is research only, and every item here is proposed for Francis to decide. The script is `igzo_retention.py` and its output is in `.out`. It checks round 62's caveat on whether a line-wide TEC-QED code is safe on the IGZO tiers.

## Published anchors
- imec IEDM 2021, 2T0C IGZO: retention ">10^3 s", ">100 s" retention kept at 14 nm gate length, and endurance ">10^11".
- No published source gives retention tails by temperature, or spatial clustering. arXiv 2610.16255 says row and column effects are "not identifiable" from its data.

So the model sweeps the spread instead of assuming one.

## Model (assumptions marked A); revised after the coordinator's check
**Correction:** the first pass assumed 2 GB of IGZO at 0.01 pJ/bit and got ~2.7 mW at 64 ms. That capacity conflicts with round 51, which gives X9 12 GB of IGZO room (C1's 0.84 GB = 7 %). The revised run (`igzo_retention_v2.py/.out`) uses:
- 12 GB = 201 M lines, which is 14.5 GB moved per refresh pass including ECC.
- Read-restore energy swept over 0.01, 0.05 and 0.1 pJ/bit (A).
- Retention lognormal with a median of 100 s (the conservative 14 nm figure) or 1,000 s (imec's headline), and σ of 0.3, 0.5 or 0.7 decades (A).
- tREF **sized from the tail**: the longest interval that keeps uncorrectable lines below 1e-7/h, about 100 FIT (A).

At DRAM-habit 64 ms, refresh moves 226 GB/s and costs **18 / 91 / 181 mW** at the three energies. 2.7 mW was wrong.

## Results: longest safe tREF, and refresh power at that tREF
| Median | σ | TEC-QED max tREF | Per-word SECDED max tREF | Refresh at TEC tREF (0.01 / 0.05 / 0.1 pJ/bit) |
|---|---|---|---|---|
| 100 s | 0.3 | 2.7 s | 0.83 s | 0.4 / 2.2 / 4.3 mW |
| 100 s | 0.5 | 0.22 s | 0.026 s | 5.3 / 27 / 53 mW |
| 100 s | 0.7 | 15 ms | 0.6 ms | 75 / 374 / 749 mW |
| 1,000 s | 0.3 | ≥10 s (sweep cap) | 9.3 s | ≤0.1 / 0.6 / 1.2 mW |
| 1,000 s | 0.5 | 2.5 s | 0.32 s | 0.5 / 2.4 / 4.7 mW |
| 1,000 s | 0.7 | 0.19 s | 8.5 ms | 6.2 / 31 / 62 mW |

At every point, TEC-QED allows a tREF **3-25× longer** than per-word SECDED, and refresh power falls by the same factor. This holds for independent retention failures. **This reverses round 62's caution:** the line-wide code is the stronger one on the IGZO tiers.

The coordinator's suggested 1-4 s tREF holds only if the median is near imec's 10^3 s headline at hot Tj with σ ≤ 0.5, or σ is ≤ 0.3 at 100 s. At a 100 s median with σ 0.5, the limit is ~0.2 s.

## Clustering
- Use 8-way column interleave, which is standard SRAM soft-error practice. A physical cluster of up to 8 cells then lands as one bit in each of 8 lines, so both codes survive.
- Without interleave, a 4-cell cluster defeats TEC-QED, and a 2-cell cluster defeats per-word SECDED.
- A whole weak row defeats both codes. Such rows have to be found at test and by refresh-time scrub, then spared.

## Proposed
- TEC-QED with B1 tags on **all** Kache tiers, which drops round 62's +2.8 % IGZO fallback. This needs 8-way column interleave and row sparing.
- **Retention-profiled tREF:** each die's tail is measured at test and tREF is set per die or bin. This follows RAIDR-style retention-aware DRAM refresh (Liu et al., ISCA 2012). The default is 0.2 s, and the target is 1-4 s on good bins.
- **Supersaver rule (conditional, sits alongside tile-tech K4 and R18-3):** tile-tech relies on IGZO staying live in low-power states. K4 keeps bulk retention there, and R18-3 holds a Druid snapshot (context for Francis's Druid question). So the IGZO is **not** drained wholesale. Instead:
  - Empty and clean-only banks are power-gated; clean lines can be re-fetched.
  - Banks occupied by K4 or R18-3 data keep refreshing.
  - Refresh power scales with occupancy, ~27 mW × (occupied GB / 12) at 0.2 s and 0.05 pJ/bit. For example, 1 GB kept live is ~2.2 mW, or 0.45 % of a 0.5 W Supersaver budget.
  - Supersaver runs at low Tj, so retention there should be longer and tREF could stretch further. That is not modelled here.

  Whether K4/R18-3 occupancy is worth its refresh cost is Francis's call. It is listed under Q17.

## Trade-off up front
If real IGZO tails are σ 0.7 decades with a 100 s median, the safe tREF is ~15 ms, and refresh costs 75-750 mW at full Kache. That is a real power line on Balanced and Performance. The spread needs measured array data, and is flagged to Francis as a sub-point of Q17.

## Sources
- Liu et al., "RAIDR: Retention-Aware Intelligent DRAM Refresh", ISCA 2012 (precedent for profiled refresh).
- imec, "Capacitor-less IGZO-based DRAM cell with excellent retention, endurance and gate length scaling" (IEDM 2021): https://www.imec-int.com/en/articles/capacitor-less-igzo-based-dram-cell-excellent-retention-endurance-and-gate-length-scaling
- arXiv 2610.16255: https://arxiv.org/pdf/2610.16255

> **Update (round 82):** tile-tech R18-3 uses 0.1-0.3 pJ/bit (periphery included). With 0.3 the 12 GB refresh at 0.2 s is up to ~155 mW, and 1 GB live in Supersaver up to ~13 mW (2.6 %). Rules unchanged; 17c/17d matter more. See round82/87-CROSS-FOLDER-CHECK.md.

> **Update (round 86):** these tREF values assume every refresh writes back corrected data. A plain in-array 2T0C refresh does not, so flips build up. The proposed fix is a cheap in-array refresh every ~0.13 s plus a correcting scrub every ~3 s on the default bin: 12 GB ≈ 50 mW central (21-184). See round86/91-IGZO-REFRESH-ENERGY.md.
