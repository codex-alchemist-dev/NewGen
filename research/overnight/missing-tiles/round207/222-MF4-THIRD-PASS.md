# Round 207: MF4 third pass (signed RMA black box in MRAM over CSME out-of-band)

Rank 3. Research only, proposed; Francis decides.

## The assumption that could move
r97/r153 grounded area, retention and endurance on Intel 22FFL eMRAM. The open physics-side question behind Q22 (host node, Francis's call) is whether eMRAM exists near the advanced nodes Eventide uses, or whether MF4 must sit on a mature-node die. If eMRAM stopped at 22-14 nm, MF4 could only live on 14A-E-class dies or fall back to the kept 06E ferroelectric NV route.

## New evidence
- Samsung: "world's first 8-nm MRAM" unveiled Feb 2026; a 5 nm MRAM cell with performance verification presented at VLSI Symposium (Jun 13 2026), meeting AEC-Q100 durability, -40 to 150 °C; mass-production technology targeted for 2027 (Seoul Economic Daily, 12 Jun 2026). TSMC reportedly developed 12 nm MRAM and is moving to 5 nm.
- So eMRAM tracks leading logic to ~5 nm-class (G for the cell; volume A, 2027). The 150 °C rating also beats r97's 105 °C retention assumption.

## Verdict
- Q22 stays Francis's call, but the physics no longer forces a mature node: MF4's MRAM can sit with the PSM on 14A-E (as r97 assumed) and an advanced-node option exists. The ferroelectric 06E route remains the field-immune alternative for dock SKUs (r153).
- Confidence kept at 0.9. Rank 3 holds; top 10 unchanged.
