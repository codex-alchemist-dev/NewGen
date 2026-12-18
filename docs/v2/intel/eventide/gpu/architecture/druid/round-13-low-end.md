# Druid V2 round 13: the low end (8 W and below) and casual 3D at 3–5 W (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> **Correction (round 18):** the Atom package powers are V1's 1/2 W (A3/A5) and 2/3 W (A7/A9), and the phone pack is V1's 18.5 Wh with LPDDR6X counted. See round-18-family-audit.md §5–6.


Script: `round13/round13.py`, output `round13/results.txt`. Model: the round 3 06E alpha-power fit, D390 V2 anchored at 22 W (20 cores, 1.68 GHz, 262 mV, 108 fps in Cyberpunk 2077 Ultra 1080p, median band), 10% planning leakage, D15 wake 0.5 µJ and 3.7 mW residual, D16 floor 0.20 V = 1.05 GHz. Assumed: 40 mW of uncore while awake. These are estimates.

## Where Druid runs at the low end (V1 generator)
| Family | SoC base power | Druid |
|---|---|---|
| Atom 500 A3 / A5 / A7 / A9 | 3 / 4 / 5 / 6 W | D310 / D330 / D360 / D390 |
| Atom Ultra 500 P3 / P5 / P7 / P9 | 5 / 6 / 6 / 8 W | D330 / D360 / D390 / D390 |
| Core 500 C3 / C5 / C7 / C9 | 9 / 12 / 15 / 18 W | D310 / D330 / D360 / D390 |

V1 D-series envelopes: D380 "2W–15W", D310 "1W–8W"; Druid card "3W sustained active floor".

## 1. Finding: below ~9 W, D16 floor-then-cut is the whole power curve
- All 20 cores at the 0.20 V floor draw ~8.9 W. Below that, the best policy is **not** fewer cores at a higher voltage. It is all cores at the floor for part of each frame, then a whole-stack cut (D16). Energy per operation at the floor is 0.65× that at 262 mV.
- The result is a straight line: **~7.6 fps per watt from 0.5 W to ~9 W**, against 4.9 fps/W at 22 W. That makes Druid V2 ~1.5× more efficient at 8 W and below than at its peak.
- It also helps latency, so it passes the Lunar rule. At 3 W, a Cyberpunk Ultra frame renders in **14.8 ms** with all 20 cores at the floor. With 4 cores held at 1.39 GHz it would take **55.7 ms**.

| GPU W | D390 (20c) | D360 (16c) | D330 (12c) | D310 (8c) | V1 D390 |
|---|---|---|---|---|---|
| 1 | 7.5 | 7.5 | 7.5 | 7.5 | 4.3 |
| 2 | 15.1 | 15.1 | 15.1 | 15.0 | 8.7 |
| 3 | 22.7 | 22.7 | 22.6 | 22.5 | 13.7 |
| 5 | 37.8 | 37.8 | 37.7 | 32.5 | 21.3 |
| 8 | 60.5 | 57.6 | 50.8 | 41.3 | 27.8 |

Cyberpunk 2077 Ultra 1080p fps, median band. These are the hardest-title numbers, quoted to show the curve. In the V1 column, V1 is given the same floor and per-EU gating.
- **Die size stops mattering below a die's floor knee.** The knee is about 0.44 W per core: D310 ~3.6 W, D330 ~5.4 W, D360 ~7.1 W, D390 ~8.9 W. Above its knee a smaller die has to raise its voltage. At 8 W, D310 is −32% against D390.
- **V2 against V1 at the low end: ~1.7–1.8× at 1–5 W**, rising to 2.2× at 8 W and 2.55× at 22 W. When both GPUs sit at the floor, D10's wide-and-slow gain disappears. What remains is the per-frame work cut (D1, D4, D17, D18 and the rest).

## 2. Casual 3D on D390 V2 at 1080p (work per frame as a share of a Cyberpunk Ultra frame, assumed)
| Load | Work | 60 fps | 120 fps | Render time | Race at 2.4 GHz instead |
|---|---|---|---|---|---|
| Browser WebGL / 2.5D UI | 1% | **0.08 W** | 0.16 W | 0.15 ms | 0.22 W at 60, 0.06 ms |
| Light 3D (indie, esports at low) | 3% | **0.24 W** | 0.48 W | 0.44 ms | 0.65 W, 0.19 ms |
| Mobile-class 3D (medium) | 8% | **0.64 W** | 1.27 W | 1.19 ms | 1.72 W, 0.52 ms |
| Older AAA at low | 15% | **1.19 W** | 2.38 W | 2.22 ms | 3.23 W, 0.97 ms |

- **Casual 3D never reaches the 3–5 W band.** Even an older AAA title at 120 fps fits in ~2.4 W. In the 3–5 W band Druid is running real games: 23–38 fps in Cyberpunk Ultra, which is ~39–62 fps at XeSS Quality (round 5 §B factor).
- **Race-to-idle at 2.4 GHz costs ~2.7× the power** and saves 0.1–1.3 ms of render time. Floor-then-cut stays the default. The latency-optimal esports mode (round 5 §M) remains the user's switch for racing.
- **All four dies draw the same power on these loads** (round 13 §3 in results). Casual 3D sits below every die's knee.

## 3. Phone and Atom battery, casual 3D at 60 fps
This is Atom Ultra P7/P9 (D390). The assumed rest of the platform is display 0.9 W plus CPU, modem and other 0.8 W, on a 5,000 mAh (19.4 Wh) battery.

| Load | GPU | Platform | Hours |
|---|---|---|---|
| Browser WebGL | 0.08 W | 1.78 W | **10.9 h** |
| Light 3D | 0.24 W | 1.94 W | **10.0 h** |
| Mobile-class 3D | 0.64 W | 2.34 W | **8.3 h** |
| Older AAA at low | 1.19 W | 2.89 W | **6.7 h** |

## 4. Checked and not proposed
- **Minimum-energy point.** The fit's minimum energy per operation is at ~159 mV (0.52 GHz), 18% below the 0.20 V floor. It is not proposed, for two reasons. It doubles render time, which breaks the Lunar rule. And 06E's low-voltage SRAM cell is specified at 0.2 V.
- **Smaller dies for efficiency.** There is no gain at casual loads (§2), and they lose above their knee (§1).

## 5. For Francis (Q2 input, not decided)
D14 stacks 4 electrical layers, which works only when a die's core count is a multiple of 4. Scaling the generator's 14/12/10/7 by 20/14 gives 20/17/14/10. The nearest D14-legal set is **20/16/12/8** (modelled here), or 20/16/16/12. This belongs with Q2 (lineup) on the morning list.
