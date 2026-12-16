# 14A-E electrical sheet (control, internal)

**Every number here is a NewGen estimate.** Intel has published no absolute device or interconnect figures for 14A or 14A-E. The only Intel figures are relative (18A-P vs 18A). Literature anchors are named where used. Product copy does not use this sheet.

## 1. Device figures at Vdd 0.70 V (nominal; stated range 0.65–0.75 V)

| Quantity | 14A-E estimate | Working | Anchor |
|---|---|---|---|
| Ion, NMOS (µA/µm) | 855 | 14A estimate 950 × (1 − 0.10 haircut for wider rules, §11 of README) | Intel 18A-P is +5% NMOS over 18A (relative) |
| Ion, PMOS (µA/µm) | 600 | 14A estimate 670 × 0.90 | Intel 18A-P is +16% PMOS over 18A (relative) |
| Ioff (nA/µm, 25 °C) | 100 | Target for a mature high-performance-class device | None published |
| Subthreshold swing SS (mV/dec) | 68 | Relaxed-rules derivative of a ~65 mV/dec 14A estimate | Research record 60.3 mV/dec on GAA nanosheets, O3 quasi-ALE ([ResearchGate](https://www.researchgate.net/publication/387595844_Record_603_mVdec_Subthreshold_Swing_and_20_Performance_Enhancement_in_Gate-All-Around_Nanosheet_CMOS_Devices_using_O_3_-based_Quasi-Atomic_Layer_Etching_Treatment_Technique)); a research record, not production |
| Contact resistivity ρc (Ω·cm²) | 1.0 × 10⁻⁹ | Estimate for a Ti-silicide-class contact | None published |
| External resistance, NMOS (Ω·µm) | 60 | Estimate | Intel 18A-P is −20% NMOS external R vs 18A (relative; no baseline) |

## 2. Interconnect and backside figures

| Quantity | 14A-E estimate | Working | Anchor |
|---|---|---|---|
| Lower-metal resistance, M0–M1 (Ω/µm) | 50 | Estimate for narrow lower metal | Intel says "improved via resistance in critical lower-metal layers" (no value) |
| V0 via resistance (Ω/via) | 15 | Estimate | Intel gives "V0-V2 R reduction", no value |
| Buried power rail (PowerDirect) resistance (Ω/µm) | 5 | Estimate; backside rail is wider than frontside | None published |
| Effective PDN resistance per ancillary tile, backside (mΩ) | 1.0 | Estimate across ~50 mm² of backside rail | Intel: "~10× reduction in worst-case dynamic voltage droop" vs frontside (18A, relative) |
| Effective PDN resistance per ancillary tile, frontside (mΩ) | 10 | 10× the backside estimate | Same Intel relative figure, inverted |

## 3. IR-droop budget at 0.70 V (ancillary 14A-E and 06E tiles)

Budget: droop ≤ 3% of Vdd = 21 mV. Current I = P / V. The model is lumped: one resistance per tile domain, with the whole tile current flowing through it. Real power delivery is distributed over many bumps and local regulation, so these are conservative single-domain figures, not a grid solve.

| Tile (floorplan B6c) | Node | P (W) | I at 0.70 V (A) | Required R for 21 mV (mΩ) | Backside estimate, 1.0 mΩ: droop (mV, %) | Frontside estimate, 10 mΩ: droop (mV, %) |
|---|---|---|---|---|---|---|
| I/O | 14A-E | 8 | 11.4 | 1.8 | 11 (1.6%), passes | 114 (16%), fails |
| LP Island | 06E | 8 | 11.4 | 1.8 | 11 (1.6%), passes | 114 (16%), fails |

Reading: an ancillary tile meets the budget with backside rails at this estimate, and fails with frontside rails. The required resistance is about 1.8 mΩ, so the 1.0 mΩ backside estimate leaves margin and the 10 mΩ frontside estimate does not.

Caveat on the regulator: Eventide's on-package regulators deliver at a higher voltage and convert locally. In that case the droop above applies per domain after the regulator, at that domain's local Vdd and current. The 0.70 V rows here describe a tile fed directly at 0.70 V, which is the worst case for current.

Sensitivity on the 1.0 mΩ input (ancillary 8 W tile, 11.4 A):

| Backside PDN (mΩ) | Droop (mV) | Share of 0.70 V | Verdict |
|---|---|---|---|
| 1.0 | 11 | 1.6% | passes |
| 2.0 | 23 | 3.3% | fails narrowly |
| 3.0 | 34 | 4.9% | fails |

## 4. Open items

- Ion, Ioff, SS and ρc at 14A-E need Intel's own 14A electrical data. Until then all are estimates.
- The 1.0 mΩ backside PDN figure is the most sensitive input. The pass limit is about 1.8 mΩ for an 8 W tile at 0.70 V. Above that, the tile needs a regulator or a lower-current split.
- The 04A compute-tile power-delivery case is not in this sheet. It belongs in 04A's own sheet, because 04A runs at 0.25–0.5 V and is not a 0.70 V domain.

## 5. Operating range

Francis's cards (Dec 16, 20:42 PH, refined 12:43 UTC), applied to all four nodes:

- **Self-heating limit: Tj ≤ 105 °C,** enforced by HWTD thermal control. This is the temperature the chip holds itself to while generating its own heat.
- **External environment: −55 °C to 125 °C junction.** The package can be driven across this range from outside, including space-grade cold and automotive or space hot. 14A-E must work across the whole range.
- **The 30-year life is quoted on the mission profile.** The 105 °C self-heating limit is the design point for that profile, not a continuous-operation rating at 125 °C.
- **This sheet is at 25 °C only.** Hot and cold Ion and Ioff are open items. No hot or cold values are given here.
- **Cold-temperature inversion.** 14A-E runs at a higher supply (0.70 V nominal) than 04A (0.25–0.5 V) and 06E. More gate overdrive makes the cold-temperature inversion milder on 14A-E. This is NewGen reasoning, not a measured result.
- **Open:** hot and cold Ion, Ioff and SS at −55 °C and 125 °C; mission-profile derivation for the 30-year figure.
