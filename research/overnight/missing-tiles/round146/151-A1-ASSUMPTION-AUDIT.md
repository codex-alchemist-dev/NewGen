# Round 146: assumption audit of A1 (home tile for the Xeon accelerators)

Research only. Proposed; Francis decides. Not V2.

## What A1 is (r1)
V1 names QAT, DSA, IAA and DLB on the Xeon X7/X9 SKU pages, but gives them no tile, node or size. A1 gives them a home. r1 proposed one complex per ZAM controller on 14A-E, at 6-12 mm2 per complex.

## V1 and kept-decision check
- The X9-599HKX, X9-597HX, X9-598HK, X7-577HX, X7-578HK and X7-579HKX SKU pages list:
  - QAT ("cryptography and lossless compression, offloaded from the compute tiles")
  - DLB ("work-queue balancing across cores")
  - IAA ("filtering, compression, decompression for in-memory databases")
  - DSA
- V1 tile pages give none of them a tile. That gap stands.
- Solar Eclipse and Sunset Cove list ENQCMD (r1), the instruction that submits work to a DSA/IAA shared queue. V1 has the instruction on every SKU, but the device only on Xeon.
- **Since r1, two kept research decisions have shrunk A1:**
  - **DLB** is homed inside the TD tile on 06E (r136 A5). It leaves the complex.
  - **IAA filter primitives** are reused inline in the I/O-tile NVMe path (r141 ST2a). The complex keeps the in-memory instance. The I/O tile holds a filter-only slice.
- **The node is corrected.** r1 chose 14A-E. Francis's node rule (Dec 15): 14A-E is "used only for unimportant tiles that don't scale with size". Busy compute goes on 04A, and always-on or mid-load logic on 06E. The accelerators are throughput logic that scales with SKU, so the rule puts them on **06E**, not 14A-E. Putting them on the MC tile (14A-E, 82 % PHY) is ruled out for the same reason.

## Real-world precedent (web-checked)
- Granite Rapids and Sierra Forest (Hot Chips 2023, Intel): **DSA, IAA, QAT and DLB all sit on the I/O die**, beside UPI, CXL and PCIe, not on the Intel 3 compute die (slide 11). The fetched deck does not state the I/O die's node. Intel 7 is widely reported (A).
- Diamond Rapids (r1, Hot Chips 2026): two QAT+DSA+IAA complexes in each of its two Fabric Hubs.
- The lesson: Intel keeps the accelerators off the compute die, on the I/O or fabric die, near memory and I/O. In Eventide all tile-to-tile data is photonic (D9), so distance matters little: B6c hops are 2.6-2.9 ns. The tile can go wherever a slot is free.

## Proposed shape
- **"Data Engine" complex on 06E: QAT + DSA + IAA.**
  - X9 and X7 get 2 complexes, as in r1, one per ZAM controller row. This is now a count, not a placement.
  - Area ~3-6 mm2 per complex. This is r1's 6-12 mm2 at 14A-E, scaled by an assumed 2x logic-density gain on 06E. The 2x is A: 06E is #2 in density, but V2 gives no 06E/14A-E logic ratio.
- Placement is the floorplan thread's call: a free side slot or the I/O zone. **No locked B6c block moves.**
- A cut-down DSA-only instance (ENQCMD target) for non-Xeon SKUs stays a separate question, as in r1.

## What changes
- Cost 4.0 -> 3.0, because DLB is moved out and 06E density shrinks the complex. Value 0.13 -> 0.18. Rank stays 56. The reason comment is on the rank_all.py line.

## Trade-offs, stated up front
1. 06E costs more per mm2 than 14A-E. The node rule decides that, not cost.
2. QAT holds keys, so it needs a PSM key path (Key Locker-style handles, as in ST4). That is a security boundary to define.
3. Format alignment: A1's compression formats (Deflate, Zstd, LZ4, GDeflate) should match the kept Elementalist GPU decompressor (r1 overlap note) and D2's surface format.
4. Reach is still only 1 (Xeon) unless the DSA-only instance is approved for other SKUs.

## Open question for Francis
Q: Should the Xeon accelerators (QAT, DSA, IAA) get their own small 06E "Data Engine" tile (2 per X9/X7), with DLB staying in the Thread Director tile?

> **Update (round 201):** The Xeon 6 brief sets the baseline: DSA 2.0 (2x 1.0 throughput; CRC/DIF/delta transforms) and IAA 2.0. Proposed: the Data Engine targets 2.0-class or later and shares one DSA-class descriptor format with the I/O-tile ST2a/ST4 slices. No re-rank. See round201/215-A1-SECOND-PASS.md.
