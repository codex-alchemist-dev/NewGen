# X9 B3 stacking study (Dec 15 2026, round 11a)

Driver: `stack_study.py` (imports `fp.py`; B3 itself is NOT re-packed). HotSpot 7, 64x64, detailed 3D.
Inputs = round 10 B3 (tile sizes before the 14A-E 14.0x update). Peak = hottest cell on ANY power layer
(top die, lower logic tier, base / SRAM tiers). "Stack" = hottest cell inside the stacked tiles.
Hot tier always on top (nearest the cold plate); logic splits put 60 % of the power in the top tier.
Tier-to-tier bond k = 60 W/mK (same as die-to-base); a BEOL-limited k = 5 sensitivity is shown.
Interlayer cooling = fraction f of the stacked tiles' power removed by coolant between tiers
(never reaches the cold plate). HotSpot is linear (no leakage), so f for 105 C comes from the f = 0 and
f = 0.5 runs. Docks: normal = 30 C loop, 0.008 K/W; chilled = 20 C loop, 0.004 K/W. 175 W = laptop vapor chamber.

| Variant | Footprint freed | W/mm² per footprint (2 kW) | 175 W game / CPU stack (C) | 2 kW stack normal / chilled (C) | vs flat B3 | Interlayer removal for <=105 C (normal / chilled) |
|---|---|---|---|---|---|---|
| S0 B3 flat | 0 | CPU 2.79, E1080 0.90 | CPU 80.6 / 87.7 | CPU 138.7 / 99.9, GPU 126.1 / 87.9 | - | (flat CPU already needs ~ the S1b figure on the normal dock) |
| S1b Kache (2 SRAM tiers) under CPU rows, in place | 414 mm² | CPU block 2.31 (510 W / 221 mm²) | 80.8 / 88.0 | 140.2 / 101.5 | +1.5 / +1.6 | f 0.57 = 287 W, ~130-160 W/cm² / none |
| S1 same, CPU block closed up | 414 mm² | 2.26 | 81.4 / 93.1 | 166.4 / 122.9 | +27.7 / +23.0 | f 0.67 / 0.24 |
| S2b Kache as 4 SRAM tiers under the E1080s, in place | 414 mm² | GPU 0.93 | 79.6 / 82.6 | 125.9 / 87.9 | -0.2 / 0.0 | f 0.45 = 503 W, ~41 W/cm² / none |
| S2 same, CPU block closed up | 414 mm² | 0.93 | 79.8 / 86.0 (CPU 92.1) | 141.9 / 100.7 (CPU 162 / 119) | GPU +15.8 / +12.8 | GPU f 0.73 / none (CPU block then fails) |
| S3 CPU compute on 2 logic tiers | 85 mm² (4 x 21.4) | CPU 5.57 (top tier 3.34 + lower 2.23) | 82.4 / 91.8 | 165.0 / 125.9 | +26.3 / +26.0 | f 0.68 = 324 W, ~380 W/cm² / f 0.27 = 130 W, ~150 W/cm² |
| S4 E1080 logic on 2 tiers + 06E SRAM base | 610 mm² (4 x 152.5) | GPU 1.80 | 80.0 / 81.2 | 141.3 / 102.3 | +15.2 / +14.4 | f 0.45 = 495 W, ~81 W/cm² / none |

Tier-bond sensitivity (BEOL-limited k = 5, 2 kW chilled): S3 125.9 -> 129.6 C, S4 102.3 -> 103.7 C.

Required interlayer heat-transfer coefficient at ~50 K wall-to-coolant: S3 normal ~7.6 W/cm²K, S3 chilled ~3.0,
S1b normal ~2.6-3.2, S4 normal ~1.6, S2b normal ~0.8. Lab precedent for interlayer (between-die) pin-fin cooling
is ~200 W/cm² per cavity layer (IBM/EPFL CMOSAIC era, approximate); manifold microchannels on a die back reach
~1.7 kW/cm² (EPFL 2020) but that is backside, not between tiers.

Findings
1. Kache Kore SRAM stacks are nearly free thermally (S1b +1.5 C under the CPUs, S2b ~0 C under the E1080s)
   and free 414 mm² of top-layer area. Under the E1080s is the better home (they sit at 0.9 W/mm²; the CPUs at 2.8).
2. The freed slot must NOT simply be closed up: pulling the CPU rows together (S1/S2) costs +23-28 C on its own.
   In B3 the Kache die spreads heat between the CPU rows; a re-pack should keep the CPU rows apart (put cool tiles
   or blank silicon between them).
3. Logic-on-logic CPU (S3) is the hard case: 119 W on 21 mm² = 5.6 W/mm² per footprint -> +26 C. It holds 105 C
   at 175 W but at 2 kW needs ~150 W/cm² interlayer removal even on the chilled dock (~380 W/cm² on the normal dock).
   That only works as a Foveros 2.0 die stack (level 2) with a pin-fin coolant cavity; monolithic tiers inside one
   04A die (level 1) have no room for coolant, so a monolithic 2-tier CPU needs a lower Unleashed CPU budget
   (~linear: chilled dock holds 105 C at about 119 x (105-20)/(125.9-20) ~ 95 W/tile).
4. E1080 split (S4) is fine on the chilled dock (102.3 C at 1.8 W/mm²) and saves 610 mm²; on the normal dock it
   needs ~81 W/cm² interlayer removal (modest, within precedent) or the chilled loop.
5. Rule of thumb from these runs (rule R5): the cold plate alone holds 105 C up to ~1.8-2 W/mm² per footprint on
   the chilled dock; ~0.9 W/mm² already reaches ~126 C on the normal dock at 2 kW (whole-package heating).
6. Note for the next round: if the V2 04A baseline is 2 monolithic logic tiers (coordinator input), then S3 and S4
   are the new baseline thermals for CPU and E1080, not options.

Photonic layer (Foveros 2.0) at the I/O edge (base layer under I/O + PSM + Killer 0, flat B3):
175 W game 76.6 mean / 77.8 max, 175 W CPU 79.5 / 81.4, 2 kW normal 91.3 / 106.6 (max at the CPU-side edge),
2 kW chilled 59.3 / 72.1 C. Under the 105 C limit except one edge cell on the normal dock at 2 kW.
