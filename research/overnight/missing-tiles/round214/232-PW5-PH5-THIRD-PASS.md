# Round 214: PW5+PH5 third pass (impedance fuel gauge + brownout current limit)

Rank 10. Research only, proposed; Francis decides.

## The assumption that could move
r158: the −20 °C internal-resistance multiplier (×3.5, A, weakest), only backed by an uncited 3-5× band.

## New evidence (this round)
- Novak and Mikolasek, Measurement Science Review 2026 (pulse-based internal resistance on commercial NMC811 cylindrical cells): covers 15-55 °C only; reports a 29 % rise at 15 % SOC and 15 °C vs mid-SOC. No sub-zero data.
- AAU, Batteries 11 (2025), EIS on Panasonic NCR18650GA from −20 °C to 20 °C: "the battery R0 increases with decreasing temperature", but the values are only in a figure, with no numbers in the text.
- So no primary numeric −20 °C/25 °C ratio was found. ×3.5 stays A.
- The 2026 paper does confirm the second axis of r54's table: resistance rises at low SOC even at mild temperatures (+29 % at 15 % SOC, 15 °C), so the low-SOC corner compounds the cold corner.

## Verdict
- No change: confidence 0.9, rank 10. r158's sensitivity (×5 makes PH5 more needed, not less) is what carries the verdict, so the exact multiplier cannot flip it.
- Not searching this number further; a bench measurement on the actual SilCa cell would settle it (Francis's call if wanted).
