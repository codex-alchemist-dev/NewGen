# Deep dive A4: on-package power delivery for a 0.5 W ↔ 2,000 W package

Research note. Model: `power_model.py` (output in `power_model.out`). Loads use the floorplan thread's Unleashed split (GPU 4×275 W, CPU 4×119 W, ZAM 192 W at 20 TB/s from memory eventide-floorplan-x9.md); the other rail loads and all rail voltages are MY assumptions, labelled as such.

## The numbers
- 2,010 W at the rails ≈ **2,390 A** of core current (GPU alone ≈ 1,470 A at an assumed 0.75 V).
- Feeding that at core voltage through package balls: ~2,500 A → ~5,000 power+ground balls at ~1 A each. Not buildable on a laptop-class package.
- Feeding at 12 V: ~170 A → ~340 balls. At 48 V: ~42 A → ~84 balls. **So the dock must hand the package high voltage, and the package must convert it.**
- Final-stage regulator area at public current densities (1-4 A/mm² for integrated/vertical regulators): **600-2,400 mm²**, i.e. 15-57% of the B3 floorplan's 4,179 mm². This regulator layer has to sit UNDER the tiles (vertical), not beside them.
- Conversion heat at the package: 90% → 223 W, 95% → 106 W, 97% → 62 W. **Regulator efficiency is a thermal problem, not just a battery one**: at 90% the VR layer adds about as much heat as all four CPU blocks' worth of half power, and it sits under the hottest tiles.
- Low end: a 2,400 A regulator bank idling at 0.05% of rating wastes ~1 W, double the whole 0.5 W Supersaver budget. **The big bank must be fully gated off in battery modes**, and the LP Island needs its own small regulators straight from the battery.

## Route (grounded parts first)
1. **Dock stage (G):** dock converts mains to 48 V; GaN 48 V → 12 V intermediate bus near the package (Vicor Factorized Power / 48 V data-centre racks are the precedent).
2. **Package stage (G→S):** 12 V (or 48 V direct with a current-multiplier stage) → 0.7-1.1 V in a vertical regulator layer under each tile. Precedents: Tesla Dojo training tile (vertical power, ~15 kW), Cerebras WSE-3 (vertical power through the wafer), Empower IVR and Vicor VPD modules, Intel FIVR (on-die, Haswell→Tiger Lake). Pushing to the 4 A/mm² end needs coupled thin-film magnetic inductors + deep-trench capacitors in the FOveros base (S-leaning; deep-trench caps are G, high-current thin-film magnetics are emerging).
3. **Battery stage (G):** the LP Island, Druid floor, Klangkerne, PSM and LPNPU run from small switched-capacitor + LDO regulators fed by the battery bus, which stay efficient at milliamps (Lunar Lake on-package PMICs are the Intel precedent). In Supersaver the 2,400 A bank is not just idle but disconnected.
4. **Per-tile banks:** each tile's regulator slice power-gates WITH the tile. That matches AFFINITY's "full power-cut" language: when FOveros goes dark for a tile, so does its regulator.

## How it connects to V1 (additions only)
- Thread Director page already says "PMIC pre-programmed from predicted load". This layer is what the HWTD pre-programs: phase count and setpoint moved ahead of a V8 HyperBOOST burst or a GPU tile wake. V8 HyperBOOST's 8-40 ms bursts with 1-4-6-3-8-5-7-2 firing order are a gift to a multiphase regulator: the load steps are scheduled, so the regulator can pre-charge instead of reacting to droop.
- PowerVia 2.0 (V1, 04A) delivers power through the die backside; the vertical regulator layer sits directly behind PowerVia, so the last millimetre of path is microns long.
- PSM "Platform PUNIT" sequences sleep/wake; it would also sequence the regulator banks.

## What would have to come true
- ≥95% package-stage efficiency at ~2,400 A total (106 W heat) for the dock mode to stay inside the floorplan's thermal results; 90% would add ~220 W under the hottest tiles.
- ≥2 A/mm² vertical regulation (≈1,200 mm² under tiles) to fit the B3 footprint without growing the package.
- Clean separation: big bank physically gated in battery modes (≤10 mW leakage) so Supersaver's 0.5 W is untouched.

## Open question for the floorplan thread (not changed by me)
The HotSpot runs model tile power only. A vertical regulator layer adds 60-220 W in the base, under the GPUs. Worth one extra scenario when the floorplan work resumes.
