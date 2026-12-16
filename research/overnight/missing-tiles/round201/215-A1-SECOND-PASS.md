# Round 201: A1 second pass (home tile for the Xeon accelerators: QAT/DSA/IAA "Data Engine" on 06E)

> **Update (round 255):** Third pass: Diamond Rapids (Hot Chips 2026, STH) puts "two accelerator complexes housing QAT, DSA, and IAA" on each Fabric Hub tile. The two-complex count matches; the home refines to the Xeon I/O tile (06E Data Engine only if no room; node call is Francis's). No kept-doc overlap. No re-rank. See round255/288-A1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 56, value 0.18, conf 0.8 (cost cut 4.0 -> 3.0 in r146). Status E (V1 SKU-page Xeon accelerators).

**Extension framing kept:**
- V1 names QAT, DSA, IAA and DLB on the six Xeon X7/X9 SKU pages without a tile. A1 only gives them a home.
- DLB stays where r136 put it (TD tile). r191 re-specified client task queues as ADM-style HWTD messaging, with Xeon keeping V1's DLB.
- No locked B6c block moves.

## V1 re-check
Counted QAT, DSA, IAA and DLB on the six Xeon SKU pages (X9-599HKX, X9-597HX, X9-598HK, X7-577HX, X7-578HK, X7-579HKX; counts printed in this round's run). All four are present on each, and no tile page names them. r146 stands. G.

## New evidence
- **Intel Xeon 6 (6700/6500 P-core) product brief** (intel.com, Feb 2025):
  - **DSA 2.0** "provides double the throughput for a given workload compared to Intel DSA 1.0" and adds transform operations: move, fill, compare, **CRC, DIF**, delta and flush.
  - **IAA 2.0** has "significantly improved data bandwidth" over 1.0 (no number).
  - QAT and DLB are described qualitatively only.
  - No per-socket counts or SKU enablement in the brief.
  - G (paraphrased by the fetch tool).

## What it changes
- It sets the **feature baseline** for the Data Engine: at least DSA 2.0 / IAA 2.0-class. A 2028 Eventide Xeon offering 1.0-class engines would trail Intel's own 2025 parts.
- **DSA 2.0's CRC and DIF transforms overlap the storage path.** DIF (T10 data-integrity fields) and CRC are what ST2a's inline filter and ST4 inline crypto would otherwise duplicate in the I/O tile. Proposed: for Xeon, the I/O tile's ST2a/ST4 slices and the Data Engine share one DSA-class descriptor format. Software then sees a single engine type, whichever tile runs it. A.
- **No re-rank.** The precedent was already counted in r146 (Granite Rapids puts the accelerators on the I/O die), and reach is still Xeon-only.

## Rule (proposed)
- Data Engine on 06E: QAT + DSA (2.0-class or later) + IAA (2.0-class or later), two complexes on X9/X7.
- One shared DSA-class descriptor format across the Data Engine and the I/O-tile ST2a/ST4 slices.
- QAT keys via the PSM (Key Locker-style handles).

## Still open
- Francis Q (r146).
- Whether non-Xeon SKUs get a DSA-only ENQCMD target (V1 has ENQCMD on every SKU).
