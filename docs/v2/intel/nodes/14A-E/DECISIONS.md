# 14A-E decisions log

Go-signals from Francis, as relayed by the coordinator. The full 14A-E decided and open log is in `README.md` §17. This file records post-lock changes.

## Dec 16 20:07 PH: device-level security additions (Francis go-ahead, zero cost)

- Fault-injection detection: glitch detectors reuse the HWTD telemetry sensors and alert the PSM security tile. No new area. Details in `SECURITY.md` §1.
- Power side channel: the approved regulator edge tiles hide per-island current from the package pins. Reduced leakage, not elimination. Details in `SECURITY.md` §2.
- Proposed, awaiting Francis (not added, carry area or cost): an independent clock-glitch detector bank; per-island current randomisation. Details in `SECURITY.md` §3.
