# Round 78: re-rank with the late findings (rounds 61-77)

Only three scores change (`ranking/rank_all.py`, with a reason comment on each):

| Item | Change | Reason |
|---|---|---|
| TH2 | Impact 3.0 → 3.5; cost 0.5 → 0.7 | It now parents MF4 and the A4 dock ramp gate, and it catches a half-pad fault that would reach 108.9 °C (rounds 64-66). It needs 10 RTDs plus a dock-link field |
| B1 | Confidence 0.9 → 0.85 | The LPDDR6/DDR6 metadata layout is not public, and the Xeon TDX MAC fit is open (Q17e/f, rounds 72-76) |
| DBG1 | Impact 2.5 → 3.0 | The Jank Ledger trigger gives ~7 frames of pre-trigger trace in the existing ring (round 69) |

## Result
In the value view, TH2 and B1 are now tied at 4.25 (before: 5.10 and 4.50). MF4 and AUD1 follow at 3.60. DBG1 rises from below 10 to #7 (2.70).

**The top 5 doesn't change.** The value-view order is the same (TH2, B1, MF4, AUD1, then T4, merged), and the brief's judgment-based top 5 (B1, TH2, A3+MF1, G1, MF4) stands. The brief and HANDOFF are unchanged. The ranking file's value view was regenerated.

> **Update (round 105):** ~7 frames holds at 100 MB/s per core. At real PT rates of hundreds of MB/s it needs a rate-sized 64-192 MB ring or ZAM spill. The impact of 3.0 is kept. See round105/110.
