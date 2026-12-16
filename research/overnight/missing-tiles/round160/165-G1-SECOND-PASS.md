# Round 160: G1 second pass (dual-frequency GNSS on the Killer S1)

> **Update (round 215):** Third pass: Galileo HAS corrections also come free over the Internet (GSC), so the L6/E6 RF option only adds value offline. Re-scoped to offline-capable SKUs. Rank 11 unchanged (round215/234).

Research only; everything here is proposed. Francis decides. G1 is rank 11 (value 2.25, confidence 0.9), the first item past the top 10. Its first audit was r101 (round101/106). Its numbers were re-checked across r9, r26, r31, r33, r53 and r101.

## V1 check (first)
- I re-grepped Intel/Eventide/**, with style and script stripped, for GNSS, GPS, L5, NavIC, BeiDou, Galileo and UWB: **0 hits.** This matches r9: V1's Killer S1 has no positioning radio. G1 stays N (new), and this is not a re-proposal.

## A/S numbers still open
| # | Number | Label after r101 | Status |
|---|---|---|---|
| 1 | Continuous L1+L5 6 mW, batched ~0.6 mW | G (BCM4778, GPS World) | Kept |
| 2 | Batching in A2 | A (design) | Kept; dependency on A2 |
| 3 | UWB on demand only; ~1.5 mm² (r9) | A | Kept |
| 4 | **GNSS + UWB ~3-4 mm² on the S1 (14A-E)** | A, unbounded | **Weakest: checked this round** |
| 5 | GNSS time/frequency for W2 NTN | A, standard | Kept |

## Weakest number: area
- **The BCM4778 product brief gives no die area.** It gives a 7 nm process and a 2.4 × 2.7 mm FCBGA package (~6.5 mm²) that holds an integrated switching regulator and LNAs, so no external PMU or interstage SAW is needed. The package is an upper bound on a complete L1+L5 receiver die.
- 14A-E is the RF/analog node (Francis's node rule). The digital correlators shrink there, but the LNA, mixers, PLL and ADC barely do.
  - The proposed GNSS block is therefore ~3-4 mm² on its own (A, bounded by the 6.5 mm² package).
  - Add r9's ~1.5 mm² UWB and the G1+U1 total is **~4.5-5.5 mm²**, not 3-4.
- **Effect:** this is a small area on the 14A-E S1. Francis said 14A-E is for unimportant tiles that don't scale with size, and that holds here. Cost stays in the 1.0 band. **No re-rank.** The r101 line "~3-4 mm²" becomes "~4.5-5.5 mm² (A, bounded by BCM4778's 6.5 mm² package)".

## Fresh 2026 context (an option, not a change)
- Qualcomm's X105 modem-RF (OnQ, 10 Jun 2026) ships **quad-frequency GNSS (L1/L2/L5/L6)**.
  - L6 (Galileo E6 / QZSS) gives free decimetre-to-centimetre correction data.
  - Qualcomm claims **−25 % GNSS power** vs the previous generation, about +100 tracking hours on a 5,000 mAh battery.
- **Option for Francis (proposed):**
  - G1 could be specified as L1+L5+L6 instead of L1+L5, which gives free high-precision positioning (e.g. for Ford/ASUS lineage use cases).
  - The cost is one more RF front-end band, ~+0.5-1 mm² (A), and slightly higher tracking power while L6 is active.
  - Leave it as an option. It does not change the rank.
- Trade-off up front: a 2026 shipping modem already offers quad-band, so L1+L5 alone would be behind shipping phones by Eventide's timeframe. That argues for the L6 option on phone/Atom SKUs at least.

## Verdict
- Confidence stays at 0.9 and value at 2.25, rank 11. Area is corrected to ~4.5-5.5 mm² (A, now bounded). The L6 option is noted.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Broadcom BCM4778 product brief: https://docs.broadcom.com/doc/4778-PB1 (fetched; 7 nm, 2.4 × 2.7 × 0.65 mm FCBGA, integrated switching regulator, no mW figures).
- Qualcomm OnQ, "Quad-frequency GNSS" (10 Jun 2026): https://www.qualcomm.com/news/onq/2026/06/quad-frequency-gnss-location-accuracy (fetched; X105, L1/L2/L5/L6, −25 % power).
- GPS World BCM4778 power (via r101).
