# Round 55: sweep for lines that contradict V1's battery profiles

Research only, not V2. Everything is **proposed**; Francis decides.

**V1 rules checked:**
- V8 HyperBOOST "requires external PSU + cooler, auto-disabled the instant the system goes on battery" (SKU/X9-599HKX).
- Phone 599HF: on battery, only Supersaver (0.05 W) and Efficiency (0.3 W); Balanced (6 W) and Performance (10 W) are charger-only.
- 594H: on battery, Supersaver (0.5 W) and Efficiency (2.5 W); Balanced (14 W) and Performance (25 W) are adapter-only.
- X9: on battery, Supersaver (0.5 W) and Efficiency (5.7 W); Balanced (55 W) and Performance (176 W) are adapter-only.

Grepped every .md and .py in this folder for V8, HyperBOOST, Performance, Balanced and "on battery". There were ~60 hits.

## Fixes (wording only; no number or verdict changed)
| File | Was | Now |
|---|---|---|
| round7/16-ATOM-PHONE-LENS.md (PH5) | "clipping V8-style bursts" | UHE turbo, radio and Druid/LPNPU peaks; V8 is off on battery (fixed in round 54) |
| round32/42-SPECULATION-LOOP-RANKS-6-10.md (PW5+PH5 push) | "reads before every V8 or turbo burst" | "before every turbo burst"; V8 is PSU-only |
| round22/34-DAY-BUDGETS-SUMMARY.md (594H heavy) | "Build on battery" | marked (A), since V1 lists Balanced/Performance as adapter-only |
| round22/34-DAY-BUDGETS-SUMMARY.md (phone heavy) | "Gaming (37 %)" | marked as assumed on-battery gaming; V1 lists it charger-only (question 14) |

## Checked and already consistent
- **Rounds 19, 20 and 28** already say that on-battery gaming and builds are assumptions, and why.
- **Round 21's X9 day** runs every on-battery activity at V1's 5.7 W Efficiency.
- **Round 11's PW1** runs Performance on the adapter only.
- **The A4/A3 V8 pushes** (06-INVENTIVE-PUSHES, loops, rounds 3, 18 and 22) are dock/PSU cases, and **round 22's X7 day** is docked.
- **06-INVENTIVE-PUSHES #5** keeps external optical lanes "dark on battery".

## Net effect
Two new wording fixes (round 32, round 22) on top of round 54's. No numbers or verdicts change.
