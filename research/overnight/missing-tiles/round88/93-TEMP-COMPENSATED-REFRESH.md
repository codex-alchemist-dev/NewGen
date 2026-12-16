# Round 88: temperature-compensated IGZO refresh

Proposed research, not decided. Francis decides. G = grounded, A = assumption. Script: temp_refresh.py/.out (round 86 refresh + correcting scrub optimum, 12 GB, TEC-QED, 100 FIT, σ 0.5).

## Inputs
- G: imec 2T0C retention >400 s (2020), >1,000 s (2021), >100 s at 14 nm gate length. The pages read do not give the test temperature or activation energy; imec says only that the mechanisms have "different time kinetics and activation energies".
- G (pessimistic bound): a TU Wien SISPAD 2023 simulation of a 7-layer stacked 2T0C array finds retention "drops below 64 ms at 360 K" (87 °C), a temperature it says a stacked array reaches easily.
- A: those imec figures are taken as 25 °C medians, with Arrhenius Ea 0.4-0.7 eV. 0.55 eV is about one halving per ~12 °C near 60-90 °C, which matches loops/10's earlier assumption.
- Kache temperatures: Supersaver ~40 °C (A). X9 B6c 176 W 84-90 °C and 2 kW VC-fin dock ~95 °C (floorplan notes, read only).

## Results: 12 GB refresh + scrub (mW)
| Kache temperature | 25 °C median 1,000 s (Ea 0.4 / 0.55 / 0.7) | 25 °C median 100 s (Ea 0.4 / 0.55 / 0.7) |
|---|---|---|
| 40 °C (Supersaver) | 10 / 13 / 18 | 110 / 149 / 199 |
| 60 °C | 25 / 48 / 91 | 281 / 535 / 1,020 |
| 85 °C (176 W) | 70 / 194 / 543 | 784 / 2,186 / 6,101 |
| 95 °C (2 kW dock) | 101 / 323 / 1,040 | 1,133 / 3,628 / 11,625 |

## What it means
1. **Round 86's "default bin" (100 s median) is a ~60 °C Kache with imec's 1,000 s room-temperature cell.** At that point both models give ~50 mW. Round 86's numbers stand, but they now have a temperature attached.
2. **Idle runs cool, so idle refresh is cheaper than round 86 said.** At ~40 °C, 12 GB costs ~10-18 mW: ~0.5-0.7 % of U9-594H's Efficiency budget (was ~2 %). In Supersaver that is ~1.1 mW per live GB (was ~4).
3. **Under load, refresh grows 15-60×, but the budget grows more.** At 176 W and 85 °C it is ~0.07-0.54 W (≤0.3 %). At 2 kW and 95 °C it is 0.1-1.0 W (≤0.05 %).
4. **Cell requirement (proposed).** Kache IGZO cells need about imec-2021-class retention: ≥~1,000 s at 25 °C with Ea ≤~0.55 eV. A 14 nm-scaled 100 s cell would cost 2-12 W of refresh when hot, and refresh periods of ~1-8 ms. That is still workable at 2 kW, but it is not a design point to choose. Stacked-tier self-heating (the SISPAD bound) argues for keeping the IGZO tiers at the bottom of the Kache stack, nearest the base and away from hot logic. This needs no move of the locked central Kache position.

## Proposed temperature-binned schedule (25 °C median 1,000 s, Ea 0.55; set per die at test, read from per-tier thermal sensors, like DRAM's 2× refresh above 85 °C)
| Tier temperature | In-array refresh | Correcting scrub | 12 GB |
|---|---|---|---|
| ≤45 °C | ~0.5 s | ~12 s | ~13 mW |
| 45-70 °C | ~0.15 s | ~3 s | ~50 mW |
| 70-90 °C | ~35 ms | ~0.8 s | ~0.2 W |
| >90 °C | ~20 ms | ~0.5 s | ~0.3 W |

The thresholds move with each die's profiled tail (round 63's per-die rule). Hysteresis of ~3 °C between bins (A) avoids flapping.

## Edits
- Q17c now carries the temperature bins and the cell requirement. HANDOFF line c updated. The brief's ~2 % figure now says "at ~60 °C; ~0.6 % at idle temperatures".
- SOURCES entry. Ranking unchanged.
