# Round 223: PH1-Z third pass (sleep refresh with 06E-M ZAM)

Rank 20. Research only, proposed; Francis decides. Kept rule respected: ZAM stacks are never gated (Francis); PASR stays an option only.

## The assumption that could move
r166 found self-refresh power at sleep temperatures is floor-dominated (Micron LPDDR4X: full array = 1/8 array at 25 °C), so a 10x refresh cut saves only 1.4-5.3x unless the periphery floor also falls. The floor fraction F in a modern part is the open number (A).

## New evidence
- JEDEC LPDDR6 release (JESD209-6, Jul 2025; Business Wire): a lower-voltage, low-power-capable VDD2 supply split into two VDD2 rails; DVFSL lowers VDD2 at low frequency; Dynamic Efficiency mode runs one sub-channel for low-bandwidth use; "partial self and active refresh" to cut refresh power. No self-refresh current figures in the release.
- Reading: JEDEC's own direction is to attack the periphery/supply floor (split, lower VDD2) as well as refresh count, which is exactly the lever r166 said PH1-Z needs. Still no published LPDDR6 IDD6 split, so F stays A.

## What changes
- Proposed refinement: PH1-Z's 06E base die should give the ZAM periphery a separate sleep rail (LPDDR6-style split VDD2) that drops to a retention voltage in self-refresh, while the arrays keep full capacity (no stack gating, per Francis). That targets the floor without touching the kept rule.

## Verdict
- Confidence kept at 0.6 (no new number for F). Rank 20 holds; top 10 unchanged.
