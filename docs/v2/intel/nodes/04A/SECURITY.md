---
name: 04a-security
description: 04A device-level security additions with zero performance, efficiency or area cost (Dec 2026)
---

# 04A device-level security

**Status:** Approved by Francis (Dec 16 20:07 PH, card), limited to additions with zero cost in performance, efficiency or area. Anything with a cost is listed under "REJECTED" and is not added.

## Product summary

04A protects its own islands against two physical attacks without adding silicon. Fault injection is caught by the sensors already used for thread-director telemetry. Power analysis is blunted by the on-package regulators and thick backside rails that are already part of the design, so each island's current does not reach the package pins.

## 1. Fault-injection detection at 0.25 V

At the 0.25 V floor, timing and logic margins are thin, so a voltage glitch, a laser pulse or an electromagnetic pulse is more likely to cause a fault than at nominal voltage. The design uses three sensors that are already approved for Hardware Thread Director telemetry:

- glitch detectors on each island's supply,
- laser detectors on the logic,
- electromagnetic detectors.

Hardware Thread Director forwards their alarms to the security tile. No new sensor and no new area are needed.

When an island raises a glitch alarm, the dynamic back gate can re-centre that island's threshold before it resumes (see `ELECTRICAL.md`, dual-Vt and back-gate section). This uses bias that already exists.

## 2. Power side channel

Each island has its own on-package regulator, fed from a higher-voltage, low-current rail (roster item 41). The regulator sits between the package pins and the island, so an island's switching current is drawn through the regulator and not directly at the pins. Thick backside rails carry the local current. The effect is that a probe at the package pins sees a smoothed, regulator-side current, not each island's activity. This is a free benefit of the regulator decision; it is not a separate countermeasure and does not guarantee resistance to power analysis on its own.

## Cost check

| Addition | New area | Performance or efficiency cost | Status |
|---|---|---|---|
| Glitch, laser and EM detector alarms | None (existing telemetry sensors) | None | Added |
| Forwarding alarms to the security tile | None (existing HWTD path) | None | Added |
| Back-gate re-centre after a glitch | None (existing bias) | None | Added |
| Power-side-channel hiding from regulators and rails | None (already decided) | None | Recorded as a benefit |

## REJECTED (Francis, Dec 18 2026)

Kept for the record only; not part of 04A.

- Dedicated per-island fault sensors beyond the approved detectors. These would add area, so they are not part of this change.

## Open items

- Detector sensitivity at 0.25 V is not measured.
- Power-analysis resistance of the regulator path is not measured.
