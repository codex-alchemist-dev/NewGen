# 06E device-level security

Status: Francis go-ahead, Dec 16 20:07 PH. Docs only. Covers only items with zero cost to performance, efficiency or area. Anything with a cost is listed in "Proposed, awaiting Francis" and is not added.

## Summary (product voice)

Three device-level protections come with 06E at no added cost. The gain-cell storage has no shared capacitor plate, which makes disturb attacks weak. The fault detectors that already watch timing and voltage for health also catch glitch and fault injection. The per-island regulators keep each island's current off the package pins.

## 1. Disturb (IGZO gain cells)

- **Why it is weak.** DRAM stores charge on a capacitor whose plate is shared along a row. Repeated access to one row couples charge into neighbouring cells, which is the basis of hammer-style disturb. The IGZO 2T0C cell (Kache capacity tiers) stores charge on an isolated gate node with no shared capacitor plate [S, DEC16.md §3; Kache dossier]. There is no common plate to pump, so the row-coupling path is much smaller. [design reasoning]
- **ZAM is not covered by this argument (correction, Dec 17).** ZAM's 06E-M cell is a 1T1C DRAM cell: V1 calls ZAM "DRAM dies", and DEC16.md §5 decides "cell access transistors" with a 10× JEDEC retention target. Listing ZAM 06E-M as a 2T0C gain cell above was a cross-reference slip; §3 of DEC16.md covers Kache only. ZAM's disturb defence is Hammer Shield (eventide/memory/ZAM-V2-ROUND7.md §1–2, proposed, awaiting Francis).
- **Not quantified.** The repo has no measured disturb figure for IGZO 2T0C. The claim that disturb is "weak" is a design argument, not a number. [open]
- **Mitigation.** The correcting scrub and ECC already planned for the cold tiers cover residual upsets. No new hardware. [planned, per overnight research; not re-specified here]

## 2. Fault injection (glitch and fault detection)

- **Sensors.** The glitch and fault detectors are the sensors already approved for HWTD telemetry (Island Sense Mesh readings, plus Edge Verify shadow latches). Francis approved dense sensing for HWTD anyway (Dec 16 11:08 UTC), so these add no sensor area.
- **Routing.** HWTD forwards their alarms to the security tile. Routing alarms adds no new sensor area. [design; the security tile is an existing block in V1]

## 3. Power side channel

- **Free benefit.** Each island has its own on-package regulator (decided, Dec 16 19:33 PH, based on the C2VR). The regulator sits between the package pins and the island. The island's switching current is therefore drawn from the regulator, not the pins, which hides that island's current from a pin-level measurement. [design]
- **Limit.** The regulators' inputs still see the sum of all islands. Pin-level measurement reveals total chip activity, not the per-island split. [design]
- **Cost.** None added; the regulators are already decided.

## Proposed, awaiting Francis

These need area, power or cost, so they are not added here.

- **Dummy-load current masking.** Injecting random current to hide the sum of island activity at the pins. Costs power, so it is not in this doc. Needs Francis's go-ahead.

## Sources

- DEC16.md §3 (IGZO 2T0C cell, retention and endurance). **Read.**
- Kache dossier, tile-tech, 04-kache-kore (IGZO tiers). **Read.**
- ELECTRICAL.md §7b (regulator per island). **Read.**
- RELIABILITY.md (Island Sense Mesh readings feeding HWTD). **Read.**
