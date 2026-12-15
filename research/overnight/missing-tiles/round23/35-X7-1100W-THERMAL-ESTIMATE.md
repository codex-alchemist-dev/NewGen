# Round 23: X7 at 1,100 W, first thermal number (budget arithmetic, Dec 16)

Research only, not V2. No HotSpot run and no floorplan file touched. fp.py and its JSON were copied to `/tmp/x7fp` and read there. Model: `x7_thermal_budget.py` → `x7_thermal_budget.out`.

## Why
V1 gives X7-579HKX a 1,100 W Unleashed ceiling on the dock, but the floorplan work covers only X9 (B6c). Round 22 flagged that X7's docked case had no thermal number.

## Method
- **Power check.** Keep X9's Unleashed per-tile watts (compute 119 W each, E1080 254 W each), but use X7's V1 tile counts (2 compute tiles, 2 E1080) and the kept ZAM ladder (6 stacks at half clock, ~15.9 TB/s). The total is **1,112 W**, which matches V1's 1,100 W ceiling. So the X7 ceiling is the X9 tile recipe at half count, with no tile pushed harder.
- **Dock base.** The canon VC-fin dock preset gives a vapour temperature of 25 + P/160 °C plus a 0.0023 K/W contact chain. At 2 kW that is 42.1 °C; at 1,100 W it is **34.4 °C** (vapour 31.9 °C). The dock runs cooler at lower power, because its fins see less heat.
- **Local rise.** Each block's rise above the dock base is taken from the B6c 2 kW HotSpot result (floorplan round 14). Upper case: the rise is held. Lower case: 30 % of the rise is lateral crosstalk through the vapour chamber and scales with total power (A).

## Result
| Block | X9 at 2 kW (B6c, HotSpot) | X7 at 1.1 kW, upper | X7 at 1.1 kW, lower |
|---|---|---|---|
| CPU block (119 W on 43 mm²) | 94.7 °C | **87.0 °C** | 79.9 °C |
| E1080 | 92.5 | 84.8 | 78.0 |
| ZAM | 83.3 | 75.6 | 70.0 |
| MC | 66.4 | 58.7 | 55.4 |

- **First number: X7 at 1,100 W peaks at ~80-87 °C**, 18-25 K under Tj 105 °C, on the same dock that holds X9 at 2 kW.
- The CPU block is still the limit. In the upper case, rise grows about linearly with block watts at fixed area, so each X7 compute tile could take **~160 W** before 105 °C, against 119 W at the ceiling. That headroom is Francis's to use or not (for example a higher X7 ceiling, or the same ceiling with quieter dock fans). I'm not proposing a number.

## Must come true / caveats
- X7 is on V1's 58.5 × 51 mm package with a layout nobody has drawn. Its local rises could differ from B6c's: fewer GPUs means less neighbour heat, but a tighter pack could mean more. A HotSpot run on a drawn X7 layout (the floorplan thread's tool and call) would replace this estimate.
- The 30 % crosstalk share is an assumption. The upper case needs no such assumption.
- The dock preset's hA = 160 W/K and 0.0023 K/W come from the canon VC-fin dock label. If an X7 dock is smaller (fewer fins), the vapour temperature rises: a dock with half the hA gives +6.9 K.
