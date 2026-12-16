# Round 66: tilted-dock and debris partial contact on the thermal-gate pad

This is research only, and everything here is proposed. The script is `tilt.py` and its output is in `.out`. It answers round 65's open point. Only the canon VC-fin dock is used.

## Model (assumptions A)
- The 300 cm² pad is a 200 × 150 mm grid of 5 mm cells, with two layers.
- **Laptop side:** the lid → pad vapor chamber, with in-plane k_eff 10,000 W/mK × 3 mm (A). 2 kW enters over a 60 × 70 mm die footprint at the centre.
- **Contact:** the r61 chain's 0.0023 K/W, spread over the area that touches.
- **Dock side:** the fin VC (same k_eff, A), held at T_v 37.5 °C behind the canon 0.0008 K/W.
- **Faults:**
  - "Gap": debris or a step leaves 10-50 % of the area along one edge with no contact.
  - "Tilt": contact pressure falls linearly to zero toward one edge, over the same loss.
- At nominal, the laptop VC peaks at 50.3 °C and averages 43.7 °C, and the total contact resistance reads 0.0023 K/W.
- Each sensor pair's reading is compared with its own nominal, since the VC does not spread heat perfectly.

## Results at 2 kW (Tj = B6c 94.7 °C plus the laptop VC peak rise; A4 adds 3.9 K)
| Fault | VC peak rise | B6c Tj | With A4 | Centre pair | Pair at mid of faulty edge | Pair at mid of other edges |
|---|---|---|---|---|---|---|
| Gap 10 % | +0.3 K | 95.0 | 98.9 | 1.02× | 1.64× | 1.02× |
| Gap 30 % | +2.4 K | 97.1 | 101.0 | 1.16× | 3.88× | 1.16× |
| Gap 50 % | **+14.2 K** | **108.9** | **112.8** | 2.05× | 8.4× | 1.8× |
| Tilt 30 % | +2.8 K | 97.5 | 101.4 | 1.23× | 3.17× | 1.19× |
| Tilt 50 % | +7.3 K | 102.0 | **105.9** | 1.68× | 4.9× | 1.8× |

## Answer
- **One centre pair is not enough.** Round 65 assumed one pair. That pair reads only 2.05× when half the pad has no contact, which is under the 2.4× line, so it would let the package run at 108.9 °C.
- **Five pairs work:** one at the centre and one at the middle of each edge. A gap shows clearly at the pair on its edge, from 1.6× at 10 % to 8.4× at 50 %.
- The model is linear, so every ratio is the same at 1 kW as at 2 kW. Round 65's transient estimator runs per pair and decides by ~0.46 s, at ≤1 kW.

## Proposed rule
Hold the ramp and ask for a re-seat if:
- **any edge pair reads above 3.5×**, or
- **the centre pair reads above 1.5×**, or
- **the whole-pad estimate is above round 61's 2.4×** (3.2× without A4).

Against the cases above, this catches every case over 101 °C: gap 30 % (as a re-seat), gap 50 % and tilt 50 %. It lets through tilt ≤30 % and gap ≤20 %, which stay at ≤97.5 °C, or ≤101.4 °C with A4.

## Trade-off up front
- Five pairs instead of one means 10 RTDs, 5 on each side, plus 5 values per ms on the dock link. That is still trivial.
- The rule depends on the assumed VC spreading (k_eff·t = 30 W/K). A weaker VC makes partial contact worse and easier to see; a stronger one makes it milder.
- Edge pairs warm differently on each dock unit, so each pair needs a one-time nominal calibration when it first docks.
- Debris in the middle of the pad, rather than along an edge, is not modelled here.
