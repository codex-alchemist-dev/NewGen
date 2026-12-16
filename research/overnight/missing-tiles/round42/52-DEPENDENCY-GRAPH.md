# Round 42: which proposals and questions unblock the most

Research only, not V2. Everything is **proposed**; Francis decides. Script: `dependency_graph.py` / `.out`. Each edge comes from an earlier round (cited in the script). "Needs" means the item can't deliver its claimed value without the parent.

## What unblocks most
| Parent | Kind | Unblocks | Why |
|---|---|---|---|
| **A2** sensor front end + batching into GNA | proposal (E, extends V1 LP Island) | **4**: G1, A7, PH3+TH3, TH4 | G1's battery claim needs batched fixes (r31). A7 shares the kHz IMU feed (r41), which also feeds tile-tech R5-3. Skin and ambient inputs ride A2 (r12). |
| **Question 17** (ZAM ECC organisation) | question | **3**: B1, P1, R1-R7 | Chipkill + tags fit at 25 % redundancy (r40). P1's MAC table is sized beside it. |
| **Question 3** (Xeon-only tiles) | question | 2: A1, C3 | Both are Xeon-only new tiles. |
| C7 (flop retention, MRAM) and TH2 | proposals | 1 each: MF4 | The RMA black box stores its records in C7 MRAM, and TH2's path resistance is one of those records (r13). |
| CAM1 | proposal | 1: XB4 | Hexa RAW video needs CAM1 or a TB6-class link (r39). |
| Questions 1, 2, 4, 7, 9, 10, 11, 14, 15, 18 | questions | 1 each | One item each (see the `.out`). |

## Reading it
- **A2 is the hub item.** It ranks 12th on value, but four other items depend on it. So if Francis takes only a few proposals, A2 belongs among them, even though its own score is middling.
- **Question 17 is the most valuable question.** One answer settles the memory-safety and RAS group (B1 is my #2).
- **19 items need nothing first**: TH2, A3+MF1, AUD1, ST4+ST5, XB6, PW5+PH5, DBG1, A2, A9, AUD2, D1, P2, PH2, H1, H2, C7, CAM1, R1 and D4. My top 5 except B1 are all on that list.
- **MF4** (#3 on value) is the only top-5 item with a proposal parent. It needs C7's MRAM in the PSM. If Francis drops C7, MF4 would need to store its records in another always-powered store (A); the PSM's own SRAM would lose them at power loss, so it would have to be MRAM or flash.

## Suggested order for the morning (proposal only)
1. Question 17, then B1.
2. A2, which unblocks G1, A7 and the thermal items.
3. C7 in the PSM, which unblocks MF4.
4. The free-to-start top items: TH2, A3+MF1, AUD1, ST4+ST5.

> **Update (round 115):** PH2 no longer depends on C7 MRAM. The LPDDR training cache can live in boot flash (coreboot MRC-cache pattern), MAC'd by the PSM. See round115/120.
