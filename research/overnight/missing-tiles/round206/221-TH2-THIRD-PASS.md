# Round 206: TH2 third pass (online thermal-path resistance + HWTD thermal ping)

Rank 2. Research only, proposed; Francis decides.

## The assumption that could move
r150 left #1, sub-0.1 K raw sensor readout on die, as A with only discrete-part precedent. The undocked ping on small tiles needs to see ~0.37 K (r150 table), so a sensor floor near 0.1 K is the margin that decides whether the undocked mode works.

## New evidence
- ISSCC 2026, paper 21.4 (Toth and Makinwa, TU Delft): "A Background-Calibrated NPN-Based Temperature Sensor with 0.05 °C (3σ) Inaccuracy from −70 °C to 125 °C" (IEEE, DOI 10.1109/ISSCC49663.2026.11409074). On-chip CMOS-integrated, background-calibrated, so it holds over time without a factory re-trim.
- The ping needs only a relative step (ΔT before/after), which is easier than the absolute 0.05 °C figure.

## Caveat (trade-off up front)
- The paper uses NPN bipolars. Parasitic BJTs are weak or absent in a 2D-CFET logic tier (04A), so the sensor front ends belong on the 06E or 14A-E dies (or the 06E SRAM base dies) with thermal coupling to the tile, or use a MOSFET/resistor-based sensor on 04A. Placement is a design note, not a blocker (A).

## Verdict
- #1 moves from A to G (on-chip 0.05 °C, 3σ, demonstrated Feb 2026). The 0.37 K small-tile signal is ~7x the sensor's 3σ error.
- Confidence kept at 0.85 (#3 regulator power accuracy and #4 dock chain remain A/S). Rank 2 holds; top 10 unchanged.
