# Round 7: interaction effects between top-10 items (all PROPOSED; Francis decides)

## What compounds
- **97% IVR + 06E-M at 10× retention (C34, C29):** the full 42 TB/s ZAM peak at 101 °C, with ~2% refresh loss.
- **V8 Redline + Zero-fJ rings (C35):** short firing cycles stop thermal ripple within ~0.2 mm, so rings a few mm away see none.
- **Tree Draft & Verify + ZAM (C38):** about 5× less decode bandwidth. That means cooler ZAM, less refresh, and more bandwidth left for the GPUs.
- **97% IVR + rings (C37):** the photonic band stays as cool as with board regulators.

## What conflicts, and the fix
1. **88% IVR + ZAM at 42 TB/s overruns Tj (107.7 °C, C34).**
   - Fix: set the regulator floor to ≥92% for SKUs that run the full ZAM peak, or let HWTD budget ZAM and compute power jointly. HWTD then treats ZAM watts as part of the same 2 kW envelope.
   - This tightens the R4-5 floor from 88% to 92% for X9 Unleashed.
2. **Per-cylinder regulators + V8 pulses mean 8× conduction loss (C36).**
   - Fix: one shared multi-phase regulator per octet with per-core power gates. Crossplane Power becomes phase interleave inside that regulator.

## Correction carried through
- I had quoted the floorplan's 98.9 °C as the ZAM temperature at 42 TB/s. It is the **package peak**; the ZAM itself reaches **88.8 °C** (C34).
- So the JEDEC-retention refresh loss at peak is ~20%, not ~40%. With 06E-M at 10× retention it is ~2%.
- Fixed in C11, R2-ZAM-1 and INDEX.
