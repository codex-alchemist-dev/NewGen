# Round 255: A1 third pass (home tile for Xeon accelerators: QAT/DSA/IAA "Data Engine" on 06E)

Item: A1, rank 56, value 0.18, conf 0.8. Second pass: round201/215. Last unreviewed third-pass item (ranks 57-59 done in r202-204).

## Movable assumption
r201's rule: a separate 06E "Data Engine" with **two complexes** of QAT + DSA + IAA on X9/X7. Intel's own next Xeon could put them elsewhere (or drop some), which would change the home or the count.

## Fresh source (G)
ServeTheHome, "Intel Diamond Rapids the 2027 Intel Xeon at Hot Chips 2026" (24 Aug 2026), fetched:
- Each **Fabric Hub tile** has "two accelerator complexes housing QAT, DSA, and IAA"; the package "stacks two Fabric Hub tiles".
- DLB is not mentioned. No engine versions given.

## Overlap check (read-only origin/v2-docs)
grep QAT|DSA|IAA in docs/v2/intel: only an ML-DSA (post-quantum signature) line in the 14A-E tech roster, unrelated. No kept accelerator home. **No overlap.**

## What it changes
- **Count confirmed:** "two complexes" per hub tile matches r201 exactly. G.
- **Home refined:** Intel puts the complexes on the I/O/fabric hub tile, not a separate accelerator tile. For Eventide, the matching home is the existing I/O tile, which also simplifies r201's shared DSA-descriptor rule with ST2a/ST4 (same tile). Proposed: A1 = two QAT/DSA/IAA complexes **on the Xeon I/O tile**, with a separate 06E Data Engine only if the I/O tile has no room (14A-E node rule would put busy accelerators on 06E, so this is Francis's node call). A.
- DLB: Diamond Rapids coverage doesn't mention it; Eventide keeps V1's DLB (r136, TD tile) either way.
- Reliability rule: no runtime cost when idle; no twins. Compliant.
- No re-rank. Conf stays 0.8.
