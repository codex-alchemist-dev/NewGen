# Round 196: H2 second pass (LPDDR6-PIM command support in the MC)

> **Update (round 249):** Third pass: JEDEC still "close to finalizing" LPDDR6-PIM (TrendForce, Apr 2026), now framed for edge and data centre; no publication found through Dec 2026. MC support stays gated on the JESD release. No re-rank. See round249/280-H2-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 50 (after r195 moved XB2 down to 52), value 0.47, conf 0.7 (raised from 0.6 in r140). Status N. The no-ZAM counterpart of C5, for Atom, Atom Ultra and Core i500.

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for PIM, processing-in-memory and in-memory compute. **Zero hits** (count printed in this round's run). r140 stands: Atom SKUs list LPDDR6X-8600..10200, and V1 has no external-DRAM compute. G.

## New evidence
- **EE Times Japan** (Jun 5 2026, JEDEC JC-42.6 briefing):
  - The LPDDR6-PIM standard is **"nearly complete"** (完成間近). No date is given.
  - Chair Hung Vuong: PIM puts compute logic inside the memory chip to offload part of the processing.
  - Vice chair Osamu Nagashima: it cuts CPU/GPU<->DRAM data movement, the main AI bottleneck, and so lowers power.
  - No PIM bandwidth or energy figures are given. The article's 10-20 % bandwidth figure is for LPDDR6 itself, not PIM. G.
- Status timeline: "nearing completion" in Apr 2026 (r140, HotHardware) and still "nearly complete" in Jun 2026. I found no publication notice as of this pass (Dec 2026). A.

## What it changes
- JEDEC repeated its commitment two months after r140, so r140's conf 0.7 holds.
- But eight months have passed since the April statement without a confirmed release (as far as this search shows). The timing risk r140 labelled A is real, not hypothetical. That is not enough to lower confidence: JEDEC standards often take a year from "near completion" to publication (A).
- The 2-4x effective GEMV gain and the 17-20 -> 34-82 tok/s for Atom 8B stay A. No new PIM throughput figure was found.
- **No re-rank.**

## Rule (proposed, unchanged)
- The MC's external-DRAM controller on Atom, Atom Ultra and Core i500 adds JEDEC LPDDR6-PIM command sequencing, mode registers and a host-side reduction buffer (~0.2 mm2 on 14A-E, A).
- The HWTD arbitrates PIM bursts against normal traffic per bank group.
- Ships **gated on the JEDEC release**, so the MC follows the standard and never a vendor-private PIM.

## Still open
- JEDEC LPDDR6-PIM publication date.
- Francis question (r140): add PIM support on the no-ZAM families?
