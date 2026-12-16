# Round 147: assumption audit of C3 (photonic external I/O chiplet)

> **Update (round 202):** Second pass: L200/L200X still 2026 availability, no volume confirmation; Lightmatter in NVLink Fusion. No V1 page names external optical I/O. Rank 57 unchanged (round202/216).

Research only. Proposed; Francis decides. Not V2.

## What C3 is (r1, r18)
A co-packaged optics chiplet on the FOveros 2.0 base. It carries data off the package over fibre: a dock link, multi-package (Xeon 1S-8S) clustering and optical memory expansion. r18 used Lightmatter Passage L200 (32 Tbps) and L200X (64 Tbps), "available 2026", which is 8-17x V1 Xeon UPI.

## V1 and kept-decision check
- V1 FOveros 2.0 (FiberOptic-VEROS) is the photonic fabric inside the package. V1 gives no optical port off the package: 0 hits for co-packaged, optical port, external optical, optical I/O or fibre port. Off the package V1 has TB6 (160 Gbps, 240 boost) and, on Xeon 500 SKUs, UPI at 24 GT/s with up to 4 links (SKU pages, per the sku-tech notes).
- FOveros 2.0 V2 docs (read-only) have an **external laser module**, an ELSFP-class faceplate pluggable that brings light IN (PROPOSED-TECHNOLOGIES). They also have kept decisions P4 (~312 fibres for 1 Pbps) and P10 (gen 1 = 448 Tbps over 140 fibres). None of them sends data out of the package. C3 stays distinct, as r18 said.

## Real-world status (web-checked this round)
- **Lightmatter + Flex, OCP Global Summit Oct 2026:** a 204.8 Tbps CPO switch tray (8 Passage CPO engines, Guide DR external laser modules, ORv3). It is a validation platform. **Lightmatter's first production sampling year is 2027** (Futurum, 13 Oct 2026). (G)
- **Passage L20, 12 Mar 2026:** 6.4 Tbps for near-packaged and near-board optics, sampling late 2026. Announced with **vClick**, a detachable fibre array unit for high-volume CPO assembly and field service (DCD). (G)
- L200 / L200X were announced in Apr 2025. No 2026 shipping confirmation was found, so r18's "available 2026" becomes "announced; production sampling 2027" (A). Eventide is a 2028 product (V1 SKU footer), so the timing still fits.

## What changes
- **Two sizes:**
  - Xeon clustering: L200-class, 32-64 Tbps (as before).
  - **NEW, dock link on top laptops:** an L20-class 6.4 Tbps engine, 800 GB/s. That is 40x TB6's 160 Gbps (27x the 240 boost). With a vClick-style detachable fibre array as the dock connector, the docked X9 gets a fibre link at package-class bandwidth. Uses include dock-side GPU or memory modules and 16K iDP displays (r139), without a copper cable limit.
- The dock link fits the kept thermal-gate dock pad: fibre and contact pad together in the same magnetic dock (A). Light-in (laser module) and data-out (C3) can share one faceplate.
- **Re-rank:** reach 1.5 -> 2.0, because the L20-class dock link reaches the top laptops (the thermal-gate dock SKUs), not only Xeon. Value 0.13 -> 0.17, rank 57. The reason comment is on the rank_all.py line.

## Trade-offs, stated up front
1. Cost stays high (5.0): a new chiplet plus fibre attach. Production sampling begins only in 2027.
2. Fibre in a laptop dock connector has to survive many dock cycles and dust. vClick is a data-centre FAU, so this is S for consumer docking.
3. The external laser is still needed. The V2 external laser module (or R3's integrated laser) must also feed C3's lanes.
4. Software: the protocol over the link (CXL 3.x for memory, PCIe/iDP tunnelling) must be defined. C4/A8 overlap stays as in r1.

## Open question for Francis
Q: Should the docked X9 get a fibre dock link (L20-class, ~6.4 Tbps, detachable fibre array in the magnetic dock), alongside the Xeon L200-class clustering port?
