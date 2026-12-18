# 14A-E security additions

**Status:** approved by Francis (Dec 16, 20:07 PH), relayed by the coordinator. Limited to additions with zero cost to performance, efficiency or area. Logged in `DECISIONS.md` and `docs/v2/intel/eventide/FRANCIS-DECISIONS.md`.

## 1. Fault-injection detection (no new area)

- The glitch detectors on the 14A-E tiles are the same sensors approved for HWTD telemetry, so they add no silicon.
- A detected clock or voltage glitch raises an alert to the security tile on PSM (Pluton and EGP).
- The alert is advisory: it does not change clocks, voltages or performance in normal operation.

## 2. Power side channel (free benefit of decided parts)

- Each per-island regulator sits under its island and draws current from a higher-voltage, low-current input rail.
- The package pins therefore see the summed input current of the regulator edge tiles, not each island's current.
- This hides per-island activity from anyone probing the package pins. It does not hide total activity: summed input current still tracks the whole chip's load. Treat this as reduced leakage, not elimination.

## 3. Proposed, awaiting Francis

**Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now; his own decisions stand).** Kept for the record.

These carry area or cost, so they are not added:

- A separate clock-glitch detector bank, independent of the HWTD sensors. New area.
- Per-island current randomisation, to blur the summed input current further. New logic and possibly a performance cost.
