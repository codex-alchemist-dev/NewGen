# Round 52: D1's render-side saving in Wh per day

Research only, not V2. Everything is **proposed**; Francis decides. Script: `d1_render.py` / `.out`.
Round 51 found that D1 (content-adaptive refresh governor) also removes rendered frames, and that round 24 counted only panel watts. This round puts the render side into Wh, in its own column.

## Method
- **Slow-content minutes come from round 24 itself**: D1's panel fraction ÷ 0.22, the same Samsung "up to 22 %" basis round 24 used. Both rounds therefore assume the same minutes.
- **Render power during active UI is assumed (A):** 0.15 W on the phone (D390 + 2DKR) and 0.40 W on the 594H. V1 gives 2DKR as "<1 W full composition".
- **Frame cut is 50 %** when refresh halves, for example 120 → 60 Hz (A).
- **E3 is a separate column.** E3 is tile-tech's frame-deadline DVFS, so its saving is tile-tech's, not D1's.

## Result
| Day | Slow-content hours | D1 render saving | With tile-tech E3 (upper bound) | Round 24 D1 panel saving | D1 total | % of pack |
|---|---|---|---|---|---|---|
| Phone typical | 1.05 | 0.08 Wh | 0.11-0.13 Wh | 0.31 Wh | 0.39 Wh | 2.1 % |
| Phone heavy | 1.30 | 0.10 Wh | 0.13-0.16 Wh | 0.41 Wh | 0.51 Wh | 2.7 % |
| 594H work day | 1.68 | 0.34 Wh | 0.46-0.55 Wh | 1.12 Wh | 1.46 Wh | 2.1 % |

## Reading it
- **The render side adds ~24-30 % to D1's panel saving.** In absolute terms it is small (0.08-0.34 Wh a day), because slow content is light work for the SoC.
- **D1's rank barely moves.** Its value was set by the panel saving; this raises its impact a little, which is within the score's rounding.
- **The round 27 all-levers totals are not changed.** They used round 24's panel figures, so adding ~0.1-0.3 Wh would only move them by fractions of a percent. This round records the number rather than reopening those tables.

## Net effect
No status changes. D1's total saving is now 0.39 Wh (phone typical), 0.51 Wh (phone heavy) and 1.46 Wh (594H work day), panel plus render.
