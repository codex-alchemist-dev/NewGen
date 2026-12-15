# X9 round 11b: B4 re-pack (Dec 15 2026)

B3's general layout, re-packed with the stacking rulings:
- Kache Kore 4 GB is no longer a top tile. It is 4 x 06E SRAM tiers (138 mm² each, 1 tier) hybrid-bonded
  under each E1080, below the 06E SRAM base (coordinator ruling).
- E1080 logic on 2 tiers (Francis): 152.5 mm² footprint (12.3 x 12.3), 60 % of the power in the top tier.
  `B4_1t` = single-tier fallback.
- The CPU rows keep B3's spacing (20.3 mm). The gap holds the low-power tiles: LP Island, LPNPU, HNPU, Druid, Klangkerne,
  MFX, BionzXR, IPU. CPUs stay on 1 logic tier (ruling; ~95 W/tile monolithic 2-tier cap noted).
- Off-package I/O (Killer x2, display, I/O, PSM) forms the top edge. The Foveros 2.0 photonic E/O zone sits in the base
  under the I/O tile at the coolest edge, and all fabric power goes there.
- ZAM bank at the bottom as before. The centre column takes the width the ZAM row leaves, so the CPUs spread wider.
- Inputs: 14A-E logic 14.0x; 06E always-on energy 0.052 (LP Island, LPNPU, Thread Director watts x0.52);
  Foveros 2.0 V2 hop model (router 0 ns circuit / 0.5 ns packet, confirmed).

Package: **B4 58.1 x 67.3 mm = 3,911 mm²** (B4_1t 58.1 x 70.7 = 4,107). B3 at round 10 was 4,142 mm² (4,261 with
14A-E at 14.0x). With Kache on 06E but kept flat, B3 would be 4,580 mm².

## Cooling cases (only these two)
- **Performance 176 W, laptop**: bare die, liquid-metal TIM, vapor chamber, fans (V1: "Active laptop cooling, fans audible"). Limit Tj 105 C (V1).
- **2 kW Unleashed, "V1 cooling dock (dry contact)"** (ASSUMPTION, coordinator + Francis): no coolant enters the laptop.
  The laptop's vapor chamber runs from the package lid to a ~300 cm² contact plate on its underside. The dock is a big
  radiator loop with no chiller: coolant 40 C nominal (25 C room), sweep 35-45 C. Lid to coolant 0.006 / 0.008 / 0.010 K/W.
  HotSpot is linear (no leakage), so the 35 / 45 C coolant cases are the 40 C numbers -/+ 5 K.
  Contact pad = **thermal gate (S)**: a ~0.3 mm Cu / diamond-Cu skin behind a switchable gas gap (or VC valve) that docking
  pressure closes. Undocked R_off >> 1 K/W, so the pad stays at room temperature. Dry vertically aligned CNT-array TIM on the
  dock face, 0.05-0.1 K·cm²/W (S). Skin time constant: 31 J/K x 0.0003 K/W ~ 10 ms. The 1 s limit is set by gate actuation
  (spec < 200 ms) and VC restart; HW Thread Director holds 176 W until the gate closes, then ramps to 2 kW.
  Steady state only; R_on is folded into the 0.006-0.010 K/W.
  (The earlier 30 C "normal dock" and 20 C "chilled loop" cases are deleted; Francis rejected both.)

## Results (peak over all tiers, C)
| Case | B4 (2-tier E1080) | B4_1t | B3 (round 10 tiles) |
|---|---|---|---|
| 176 W game | 80.6 | 81.5 | 80.6 (r10) |
| 176 W CPU render | 84.2 | 89.2 | 87.7 (r10) |
| 2 kW dock 0.006 K/W, 40 C | 120.9 (GPU lower tier) | 126.6 (CPU) | - |
| 2 kW dock 0.008 K/W, 40 C | 129.7 (GPU) | 135.9 (CPU) | 119.0 (CPU) |
| 2 kW dock 0.010 K/W, 40 C | 137.4 | 144.0 | - |
| 35 / 45 C coolant | -5 / +5 K | | |
B4 2 kW at 0.008: CPU 124.0, ZAM 113.7, MC 94.9. Photonic zone: 176 W 77.9 / 80.4 max; 2 kW 89.9 / 98.2 / 105.5 max (0.006 / 0.008 / 0.010).

**At 176 W everything is under 105 C** (B4 84.2 worst). The 2-tier E1080 is cooler than 1-tier at 176 W CPU load, because
the narrower GPUs let the CPU rows spread wider.

**At 2 kW nothing meets 105 C on the dry-contact dock**, including B3 (119.0). To hold 105 C with 40 C coolant, B4 needs
about 0.002 K/W lid-to-coolant (0.0034 at 35 C coolant). That is 3-4x better than the assumed range. Alternatively, a sustained cap of
~1.42 kW at 0.008 (~1.58 kW at 0.006), with 2 kW as a burst from the dock + VC thermal mass, under HW Thread Director.
That is a call for Francis / the coordinator.

## Hop table (B4, Foveros 2.0 V2: F 27.5 ps + 7 ps/mm + router)
| Path | mm | link | circuit | 1 packet router | electrical fallback |
|---|---|---|---|---|---|
| GPU -> MC (avg) | 51.6 | 389 ps | 0.39 ns | 0.89 ns | 5.1 ns |
| all -> MC (avg) | 45.3 | 345 ps | 0.34 ns | 0.84 ns | 4.8 ns |
| GPU -> Kache | 0 (vertical bond) | - | - | - | hybrid bond, < 2 ns class |
| GPU <-> GPU (avg) | 37.6 | 291 ps | 0.29 ns | 0.79 ns | 4.4 ns |
| longest | 92.0 | 672 ps | 0.67 ns | 1.17 ns | 7.1 ns |

Open: the gap between the CPU rows is mostly empty mold. Filling it with blank silicon (as in the stacking study) or more
tiles would help lateral spreading. Kache's old "touches LP Island / BionzXR / HNPU" wishes now mean "near an E1080".

## Routes to a sustained 2 kW at 105 C (B4, cumulative; coordinator ask, Dec 15)
| Step | Label | B4 2 kW peak | Note |
|---|---|---|---|
| Start: dry dock 0.008 K/W, 40 C coolant | S | 129.7 C | round 11b nominal |
| (a) Lidless: VC evaporator on the dies, liquid-metal TIM1, no IHS / TIM2 | G | 129.7 C | already how fp.py models it (bare die, LM TIM, VC), so no change |
| (b) Coolant 30 C (~4x480 mm radiator + strong fans, ~5 K over 25 C room) | G-leaning | 119.7 C | rejecting 2 kW at 5 K needs ~0.0025 K/W radiator-to-air |
| (c) Blank Si fill between the CPU rows | G | 119.6 C | CPU -1.0 C; peak is the E1080 lower tier, so barely helps |
| (d1) Lid -> coolant 0.006 K/W | S | 110.9 C | |
| (d2) Lid -> coolant 0.004 K/W (VC spans the full 300 cm² contact; ~1.2 K·cm²/W, h ~8,000 W/m²K on the dock plate vs 10-50k for microchannel plates) | G-leaning | **100.1 C** | under 105 C; CPU 93.3, ZAM 84.1, photonic zone 70.1 |

Sustained power that holds 105 C (linear scaling of the 2 kW mix): best combo (d2) **~2.10 kW**; with 0.006 K/W ~1.82 kW;
with 0.008 K/W ~1.65 kW (all with 30 C coolant). So the full 2 kW sustained needs every S step to come true, with ~5 K of margin.

**Pumped-dock case (canon until the VC-fin ruling, now a SENSITIVITY sweep):** the full combo, i.e. V1 cooling dock (dry contact), 30 C coolant,
0.004 K/W, blank-Si fill. B4 = **100.1 C sustained at 2 kW** (E1080 lower tier), so ~5 K under Tj max. Superseded as default by the VC-fin dock below.

## CANON 2 kW: "VC-fin dock", pumpless (Francis idea, Dec 15; coordinator ruling = canon + fp.py default) | G-leaning
The whole dock radiator is one vapor chamber: an evaporator under the contact pad boils at ~1e5 W/m²K over 300 cm², and the
fins are near-isothermal condenser surfaces. Francis's ruling: **flat, wick-driven loop** (a loop heat pipe, from the ROG
vapor-chamber lineage), with no gravity tower. 2 kW wick capacity is G-leaning (spacecraft loop heat pipes are flown at kW scale).
3D vapor chambers and thermosiphons are the precedent for the fins. The thermal gate is unchanged.
Model: ambient = vapor temperature T_v = 25 + 2000/(h·A); lid-side resistance = contact->vapor R (0.001-0.002, S) + LHP
0.0005 + CNT TIM 0.0003 K/W; blank-Si fill on.

| Point | h (W/m²K) | A (m²) | T_v | R | B4 2 kW peak |
|---|---|---|---|---|---|
| **Base** | 80 | 2.0 | 37.5 C | 0.0015 | **95.1 C** (run; CPU 88.3, ZAM 79.4, photonic zone 66.6) |
| Best corner | 100 | 2.5 | 33.0 C | 0.001 | 85.8 C (from runs) |
| Mixed | 100 | 2.5 | 33.0 C | 0.002 | 95.4 C (from runs) |
| Mixed | 60 | 1.5 | 47.2 C | 0.001 | 100.0 C (from runs) |
| Worst corner | 60 | 1.5 | 47.2 C | 0.002 | 109.0 C (run) |

Only the worst corner exceeds 105 C, and there it holds 105 C at ~1.88 kW sustained (T_v also falls with power).
The base point beats the canon pumped dock (100.1 C) by 5 K.
