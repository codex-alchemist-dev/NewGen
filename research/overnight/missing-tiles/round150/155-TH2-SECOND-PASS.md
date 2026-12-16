# Round 150: second pass on TH2 (lowest-confidence non-merged item in the value top 10)

> **Update (round 206):** Third pass: on-chip sensor floor grounded by ISSCC 2026 21.4 (TU Delft, 0.05 °C 3σ, background-calibrated NPN). NPN front ends sit on 06E/14A-E dies, not 2D-CFET 04A. Rank 2 unchanged (round206/221).

Research only. Proposed; Francis decides. Not V2.

## Why TH2
Value top 10, non-M, lowest confidence: TH2 (0.85, rank 2) and XB6 (0.85, rank 8). The tie goes to the higher rank, so TH2. Its first audit was r96 (round96/101).

## A/S numbers TH2 depends on (from r12, r31, r61, r65-70, r96)
1. Sub-0.1 K raw sensor readout (r96 requirement; A, with shipping discrete precedent)
2. Dock RTDs 0.05-0.1 K rms at 1 kHz (G-derived, r67)
3. Power known to ±1 % from regulator telemetry (A)
4. Dock chain 0.0023 K/W, contact τ ~119 ms (A/S, coordinator canon)
5. Die-to-VC ~0.15 K/W per small tile, ZAM ~0.4 K/W (A, "not checked against HotSpot per tile", r96)
6. Ping 20 W laptop / 1-2 W phone (A)

## Check of #3 (web, this round)
Current multiphase controllers report current over PMBus/SVID with per-phase IMON calibration:
- TI TPS536C9T: Intel VR14 SVID, "multi-slope gain calibration".
- TI TPS546C25: READ_IOUT = gain-calibrated average switch current, updated every 95 µs.
Neither public page states an accuracy figure. The TPS536C9T full datasheet is NDA-only. **#3 stays A.** r96 already showed that ±3 % power error moves R by ±3 %, which cannot change the verdict. No further search is worth it.

## Check of #5 (my own 1-D calculation, the weakest number with a verdict effect)
Assumed: lidless B6c (bare die + liquid-metal TIM + VC, per the floorplan); Si 0.3 mm at k 130; LM TIM 25 µm at k 20 plus ~0.75e-6 m²K/W contact (A).

| Die | Si (K/W) | TIM (K/W) | Sum | 10 % TIM rise at a 20 W ping |
|---|---|---|---|---|
| Small tile, 10.8 mm2 (2DKR-class) | 0.21 | 0.19 | **0.40** | **0.37 K** |
| CPU block, 43 mm2 | 0.05 | 0.05 | 0.10 | 0.09 K |
| ZAM die, 166 mm2 | 0.01 | 0.01 | 0.03 | 0.02 K |

**Finding 1: the small-tile number holds.** r31's 0.15 K/W is low against a 1-D 0.40 K/W. But a TIM fault changes only the TIM share (0.19 K/W), so a 10 % TIM rise shows as ~0.37 K at 20 W. r96 had 0.30 K, which is consistent. The ping on a small idle tile works with r96's sub-0.1 K readout.

**Finding 2: correction to r96's ZAM figure.** r96 credited a 10 % rise on ZAM with 0.80 K, which treated the whole lumped 0.4 K/W stack as changing. A TIM fault on ZAM changes only ~0.01 K/W, so the 20 W ping shows ~0.02 K, which cannot be seen. Large dies cannot be pinged undocked.

**Finding 3: why that is acceptable.** For a TIM fault, ΔT = (TIM share of R'') × heat flux. Detection sensitivity and thermal consequence are the same quantity: a TIM fault that a ping cannot see on ZAM also barely heats ZAM.
- ZAM at 42 TB/s runs at ~51 W/die (floorplan round 14: 410 W over 8 dies), ~0.31 W/mm2. A 10 % TIM rise costs ~0.05 K.
- The CPU block at Unleashed (119 W on 43 mm2, ~2.8 W/mm2) would show ~0.5 K. That is visible from ordinary load steps, which is TH2's first mode (R = ΔT/ΔP from normal power steps), with no ping needed.
- So the high-flux tiles, where TIM faults matter, are the ones TH2 can see.

**What stays uncovered undocked:** VC-wide degradation (dry-out, loss of spreading). It raises every tile together, which looks like a total-path rise and not a local TIM rise. The dock ramp gate (5 sensor pairs, r66) catches it when docked. Undocked, the ping on several small tiles sees a common-mode rise, which separates it from a local fault (A).

## Verdict
- Confidence **kept at 0.85**. Value 4.25, rank 2, top 5 unchanged.
- Re-stated method:
  - Undocked pings go on small high-flux tiles only.
  - Large dies are monitored through ordinary load steps (CPU block) or the dock ramp (ZAM, VC).
  - A common-mode rise across ping tiles flags the VC.
- No change to MORNING-BRIEF.md or HANDOFF.md. Their TH2 lines ("online TIM/dock resistance (sub-0.1 K raw readout, r96)") remain true.
