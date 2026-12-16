# Round 140: assumption audit of H2 (LPDDR6-PIM command support in the MC)

Research only. Proposed; Francis decides. Not V2.

## What H2 is
A command-set addition to the external-DRAM controller (the MC's dual-channel LPDDR/DDR controller), so that the MC can issue processing-in-memory (PIM) commands to LPDDR6/6X-PIM parts. On the families with no ZAM or Kache (Atom, Atom Ultra) and on Core i500 (DDR6, no ZAM), the matrix-vector work of LLM decode runs inside the DRAM banks, so it is no longer limited by the external bus.

## V1 check (grep of Intel/Eventide/**)
- Atom SKUs list LPDDR6X-9800 (26 SKUs), 9400 (23), 9000 (22), 8600 (20) and 10200 (4). (G, V1)
- V1 names no PIM, no in-memory compute and no near-DRAM compute for the external DRAM. It is a true gap, not a re-proposal.
- Correction: round 18 used LPDDR6X-10400, which no V1 SKU lists. This round uses the V1 range 8600-10200.
- Counterpart: C5 (logic in the ZAM base die, an extension of the kept Elementalist "logic in ZAM base die") is the ZAM version. H2 covers only the families without ZAM.

## Arithmetic (64-bit-class bus, A; 8B model at INT4 = 4 GB of weights read per token)
| LPDDR6X | Bandwidth | Base tok/s | PIM 2x | PIM 4x |
|---|---|---|---|---|
| 8600 | 68.8 GB/s | 17.2 | 34 | 69 |
| 9800 | 78.4 GB/s | 19.6 | 39 | 78 |
| 10200 | 81.6 GB/s | 20.4 | 41 | 82 |
- 2x to 4x is the effective internal-bandwidth gain for GEMV (A, after bank contention). Samsung's per-bank 8x figure is unverified and is not used.
- So Atom 8B goes from 17-20 to 34-82 tok/s (r18 said 21 -> 42-83 at 10400).

## Precedent
- JEDEC is "nearing the completion" of an LPDDR6-PIM standard (HotHardware, Apr 2026, JEDEC LPDDR6 roadmap). No date was given; chairman Mian Quddus said "stay tuned". (G for the status, A for timing)
- Samsung and SK hynix are pushing it jointly (r18). Samsung claims ~70 % energy saving (vendor claim, A).
- Samsung LPDDR5X-PIM was shown at Hot Chips 2026 (r3).

## Trade-offs, stated up front
1. Depends on outside parts: the DRAM vendors must ship PIM parts, and the JEDEC standard must land. The MC side alone does nothing.
2. MC cost is small: PIM command sequencing, mode registers and a host-side reduction buffer, ~0.2 mm2 on 14A-E (A).
3. Bank contention: PIM operations block normal accesses to the same banks. The MC needs a PIM/normal arbitration policy, and HWTD needs to know when a decode burst owns the DRAM.
4. Reach is narrow: Atom, Atom Ultra and Core i500 (2 of 6 reach points).
5. The software path (model layout in the banks, PIM-aware runtime) is non-trivial and is shared with C5.

## Ranking
Confidence raised from 0.6 to 0.7 because JEDEC now confirms a standard close to completion. Value rises from 0.40 to 0.47 (rank 51). Reason comment is on rank_all.py line 57.

## Open question for Francis
Q: Should the external-DRAM controller on Atom / Atom Ultra / Core i500 add LPDDR6-PIM command support (follows JEDEC), as the no-ZAM counterpart of C5?

> **Update (round 196):** EE Times Japan (Jun 2026): JEDEC JC-42.6 again says LPDDR6-PIM is "nearly complete", with no date and no PIM figures. No publication found as of Dec 2026 (A). Conf 0.7 held. Proposed: the MC support ships gated on the JEDEC release. See round196/208-H2-SECOND-PASS.md.
