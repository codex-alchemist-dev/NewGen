# Round 249: H2 third pass (LPDDR6-PIM command support in the MC)

Item: H2, rank 50, value 0.47, conf 0.7. Second pass: round196/208. Rank 49 (C4) is merged and skipped.

## Movable assumption
JEDEC LPDDR6-PIM publication timing (r196: "nearly complete" in Apr and Jun 2026; no release found). A publication would firm H2; a quiet withdrawal would cut it.

## Fresh source (G)
TrendForce, "JEDEC Previews LPDDR6 Enhancements, Develops SOCAMM2 Standard for AI Memory" (24 Apr 2026), fetched: "JEDEC is close to finalizing an LPDDR6 Processing-in-Memory (PIM) standard", "which integrates compute functions directly into memory, reducing data movement", aimed at "inference performance and energy efficiency for both edge and data center workloads". No figures or date. HPCwire's copy of the JEDEC release failed to load. A fresh search found **no publication notice** through Dec 2026.

## What it changes
- Still "close to finalizing" with no public JESD number eight months on. The timing risk stays A; no evidence of withdrawal.
- JEDEC now frames PIM for **edge and data center**, so PIM-capable LPDDR6 parts may come first in data-centre LPDDR (SOCAMM2-class), not phones. For Atom that means the parts may arrive later than the standard. A.
- Rule unchanged: the MC support ships **gated on the JEDEC release**; the ~0.2 mm2 is only taped in once the JESD is public. That keeps the reliability rule (no area spent on a block that never runs) satisfied.
- No re-rank. Conf stays 0.7.
