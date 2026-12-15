# X9 B3 stacking study (Dec 15 2026, round 11a)

Driver: `stack_study.py` (imports `fp.py`; B3 itself is NOT re-packed). HotSpot 7, 64x64, detailed 3D.
Inputs = round 10 B3 (tile sizes before the 14A-E 14.0x update). Peak = hottest cell on ANY power layer
(top die, lower logic tier, base / SRAM tiers). "Stack" = hottest cell inside the stacked tiles.
Hot tier always on top (nearest the cold plate); logic splits put 60 % of the power in the top tier.
Tier-to-tier bond k = 60 W/mK (same as die-to-base); a BEOL-limited k = 5 sensitivity is shown.
Interlayer cooling = fraction f of the stacked tiles' power removed by coolant between tiers
(never reaches the cold plate). HotSpot is linear (no leakage), so f for 105 C comes from the f = 0 and
f = 0.5 runs. 175 W = laptop vapor chamber.

**DOCK CASES VOID (Dec 15):** the 2 kW columns below were run on a 30 C "normal dock" and a 20 C "chilled loop", which
Francis rejected. They are kept only as RELATIVE stack penalties (the deltas hold for any cold plate). Absolute 2 kW numbers
on the only valid case (V1 cooling dock, dry contact) are in `../round11/README.md`.

| Variant | Footprint freed | W/mm² per footprint (2 kW) | 175 W game / CPU stack (C) | 2 kW stack, void docks A / B (C) | vs flat B3 (relative, holds) | Interlayer removal for <=105 C (void docks A / B) |
|---|---|---|---|---|---|---|
| S0 B3 flat | 0 | CPU 2.79, E1080 0.90 | CPU 80.6 / 87.7 | CPU 138.7 / 99.9, GPU 126.1 / 87.9 | - |  |
| S1b Kache (2 SRAM tiers) under CPU rows, in place | 414 mm² | CPU block 2.31 (510 W / 221 mm²) | 80.8 / 88.0 | 140.2 / 101.5 | +1.5 / +1.6 | f 0.57 = 287 W, ~130-160 W/cm² / none |
| S1 same, CPU block closed up | 414 mm² | 2.26 | 81.4 / 93.1 | 166.4 / 122.9 | +27.7 / +23.0 | f 0.67 / 0.24 |
| S2b Kache as 4 SRAM tiers under the E1080s, in place | 414 mm² | GPU 0.93 | 79.6 / 82.6 | 125.9 / 87.9 | -0.2 / 0.0 | f 0.45 = 503 W, ~41 W/cm² / none |
| S2 same, CPU block closed up | 414 mm² | 0.93 | 79.8 / 86.0 (CPU 92.1) | 141.9 / 100.7 (CPU 162 / 119) | GPU +15.8 / +12.8 | GPU f 0.73 / none (CPU block then fails) |
| S3 CPU compute on 2 logic tiers | 85 mm² (4 x 21.4) | CPU 5.57 (top tier 3.34 + lower 2.23) | 82.4 / 91.8 | 165.0 / 125.9 | +26.3 / +26.0 | f 0.68 = 324 W, ~380 W/cm² / f 0.27 = 130 W, ~150 W/cm² |
| S4 E1080 logic on 2 tiers + 06E SRAM base | 610 mm² (4 x 152.5) | GPU 1.80 | 80.0 / 81.2 | 141.3 / 102.3 | +15.2 / +14.4 | f 0.45 = 495 W, ~81 W/cm² / none |

Tier-bond sensitivity (BEOL-limited k = 5): S3 +3.7 C, S4 +1.4 C.

Findings (cooling-independent; absolute 2 kW numbers are in ../round11/README.md)
1. Kache Kore as SRAM tiers is nearly free thermally (+1.5 C under the CPU rows, ~0 C under the E1080s). It frees
   414 mm² of top-layer area. Under the E1080s is the better home (they sit at 0.9 W/mm² per footprint, the CPUs at 2.8).
   RULED: Kache goes as 4 x 06E tiers under the E1080s.
2. Don't just close up the freed slot: pulling the CPU rows together costs +23-28 C on its own. RULED: keep the CPU-row
   spacing and fill the gap with low-power tiles.
3. Logic-on-logic CPU (5.6 W/mm² per footprint) adds +26 C. Interlayer coolant only fits in a Foveros die stack, not in
   monolithic 04A tiers. RULED: CPUs stay on 1 tier; ~95 W/tile is the monolithic 2-tier cap (linear estimate).
4. E1080 on 2 tiers (1.8 W/mm²) adds ~+15 C and frees 610 mm². CHOSEN by Francis.
5. Interlayer cooling precedent: ~200 W/cm² per pin-fin cavity layer (IBM/EPFL CMOSAIC era, approximate).
