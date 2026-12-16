# 14A-E decisions log

Go-signals from Francis, as relayed by the coordinator. The full 14A-E decided and open log is in `README.md` §17. This file records post-lock changes.

## Dec 16 20:07 PH: device-level security additions (Francis go-ahead, zero cost)

- Fault-injection detection: glitch detectors reuse the HWTD telemetry sensors and alert the PSM security tile. No new area. Details in `SECURITY.md` §1.
- Power side channel: the approved regulator edge tiles hide per-island current from the package pins. Reduced leakage, not elimination. Details in `SECURITY.md` §2.
- Proposed, awaiting Francis (not added, carry area or cost): an independent clock-glitch detector bank; per-island current randomisation. Details in `SECURITY.md` §3.

## Dec 16 20:42 PH: operating range, all four nodes (Francis card, relayed by coordinator)

- Operating junction temperature −40 °C to 125 °C, auto grade. 125 °C is the rated maximum; the 30-year life is quoted on the mission profile. ELECTRICAL.md §5 states the range for 14A-E. Hot and cold Ion and Ioff are open, since the sheet is 25 °C only.
