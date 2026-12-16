# Round 67: mid-pad debris, plus a sources pass for rounds 61-66

This is research only, and everything here is proposed.

## Part 1: mid-pad debris (`debris.py/.out`)
Round 66's model is reused from a read-only copy (`tilt_copy.py`). A particle props the pad off, so contact is lost inside a radius r. r is set by plate stiffness (A) and swept from 10 to 40 mm, which is 1-17 % of the pad. Two placements are tested: under the die, and 60 mm off it.

| Place | r | Tj at 2 kW | With A4 | 5-pair rule |
|---|---|---|---|---|
| Under die | 10 mm | 95.2 | 99.1 | pass |
| Under die | 30 mm | 97.9 | 101.8 | pass |
| Under die | 40 mm | 99.9 | 103.8 | **hold** (centre 1.65×) |
| Off die | 40 mm | 96.2 | 100.1 | pass (nearest edge pair 2.33×) |

**Result:** every mid-pad debris case stays under 105 °C even with A4, and the worst one (40 mm under the die) is caught by the centre-pair line. **The 5-pair layout needs no change.** Debris under the die costs 4-10× more than debris elsewhere, so the centre pair is the one that matters for debris, and the edge pairs matter for tilt.

## Part 2: sources pass (appended to `SOURCES-VERIFICATION.md`)
- **RAIDR** (Liu et al., ISCA 2012): verified on the CMU PDL abstract. It cuts refreshes by 74.6 %, DRAM power by 16.1 % and raises performance by 8.6 %, using bins built with Bloom filters (1.25 KB). This supports round 63's per-die profiled tREF as precedent. My use is coarser: per-die or per-bin tREF, not per-row.
- **imec IGZO 2T0C:** >10^3 s retention, >100 s at 14 nm, >10^11 endurance. Already verified in round 63.
- **BCH check bits:** binary BCH over GF(2^m) needs ≤ m·t check bits, plus 1 for extra detection. For a 528-bit message, m = 10, so DEC-TED needs 21 bits and TEC-QED needs 31. This matches round 62 (textbook bound; the patent hits found confirm DEC-TED BCH use in memories but give no single 512-bit figure).
- **RTD noise at 1 kHz:** Analog Devices shows a PRTD + 24-bit ADC reaching ~7 mK noise-free at 10 sps. At 1 kHz, noise scales by about √100, to ~70 mK. **Round 65's 0.05 K was slightly optimistic.**
  - Re-run at 0.10 K (`ramp_gate_noise010*.py`). With the 20 ms window, 2× contacts always abort (100/100), which would mean needless re-seats.
  - With a **50 ms window**: 0/100 aborts at nominal, 7/100 at 2×, 100/100 at 2.6×, and a 2.4× fault aborts at 425 ms, at ~950 W.
  - **Round 65 change: use a 50 ms estimator window.** It still fits the 1 s canon.

## Changes
- Round 65's estimator window goes from 20 ms to 50 ms, with sensor noise taken as 0.1 K.
- The HANDOFF line is updated.
