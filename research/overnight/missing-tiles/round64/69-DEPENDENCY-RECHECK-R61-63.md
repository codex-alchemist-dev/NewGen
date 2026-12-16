# Round 64: dependency graph re-check after rounds 61-63

This is research only, and everything here is proposed. It checks round 42's graph (`round42/`) against the late findings. No script was needed, because the changes are a few hand-checked edges.

## Changes
| Edge | Kind | From |
|---|---|---|
| Q17 → B1 now also covers Kache's ECC: TEC-QED repack on all tiers, 8-way interleave, row sparing | Same parent, wider scope | r62-63 |
| Q17 sub-point: how much IGZO stays live in Supersaver, alongside tile-tech K4 and R18-3 | New coupling to tile-tech, not blocking | r63 |
| TH2 → A4 dock ramp gate (abort above 2.4× nominal contact resistance with A4 on package) | New soft edge: TH2 now feeds MF4 **and** the A4 dock case | r61 |
| DBG1 ↔ tile-tech K2 (the ring is allocated from K2's quota only while a trace is armed) | New coupling, not blocking | r61 |
| MF1 ↔ V1 V8 HyperBOOST (no scans on armed UHP cores) | Scheduling rule only | r61 |

## Unchanged
- A2 still unblocks the most (4), and Q17 still unblocks 3.
- The free-to-start list is the same 19 items.
- No new tile, and B6c is untouched.

## Net
TH2 rises in value: it is now a parent of two items, MF4 and the A4 dock ramp. That supports keeping it in the "Start here" set. The only external unknown added is the IGZO retention tail width, which per-die profiling handles at manufacture. It does not block design.
