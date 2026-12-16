# Round 268: kept-decision reconciliation, last items + FINAL SUMMARY

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| A1 home tile for Xeon accelerators (QAT/DSA/IAA) | V1 Xeon SKU-page accelerators (no tile/node in V1); kept MC tile on 14A-E; kept node rule (busy compute 04A, mid-load 06E) | Whole item. Where it lives is still Francis question (b): the Xeon I/O tile or a 06E Data Engine | none |
| C3 photonic external I/O chiplet | Locked FOveros 2.0 (on-package fabric, comb lasers on the dock-cooled edge, replaceable light tile); dock-fibre encryption deferred to the I/O tile | Off-package photonic I/O that reuses the locked FOveros 2.0 parts. A new chiplet, not a node change | none |
| D2 compressed 2DKR layer surfaces | Floorplan 2DKR layer pipes with decompression (sizing, r145) | One shared compressed-surface format across producers | none |
| A8 high-speed Ethernet / RDMA + 1588 | V1 Intel 2.5GbE on the I/O tile | Xeon NIC + hardware timestamps; laptops via the dock | none |
| MF2+MF3 (check) | Approved FOveros 2.0 #3 Known-good stack gate, #4 Optical loopback test | Nothing; already listed under "Dropped as already decided in V2" | n/a |

## FINAL SUMMARY (reconciliation block r257-r268)

All 59 ranked items were checked against Francis's kept V2 decisions in origin/v2-docs. Every item is now worded as an extension of V1 or of a kept decision, with covered parts stripped.

**Re-scores (2):**
- PH1-Z ZAM sleep refresh: impact 3.0 -> 2.0, rank 20 -> 29. Francis already kept 06E-M long retention (>=10x JEDEC) and active power-down. Left: temperature-compensated self-refresh and periphery-floor gating, as a note for ZAM's own V2 topic.
- R1-R7 RAS bundle: impact 3.5 -> 2.0, rank 37 -> 47. Kept ECC + scrub, spare HWTD director cores, DICE latches and FOveros lane spares cover most of it. Left: poison containment and chipkill-class ZAM ECC.

**Top 10: unchanged** (B1, TH2, MF4, AUD1, TH1=T4, ST4+ST5, DBG1, XB6, A3+MF1, PW5+PH5). MORNING-BRIEF and HANDOFF not edited.

**Questions for Francis raised by this block:**
1. Withdraw R5 lockstep HWTD root? The kept spare director cores and DICE latches already cover it.
2. A1 home: Xeon I/O tile, or a 06E Data Engine?
3. Items that need area under the kept zero-cost security rule: P1 (memory integrity + anti-replay), P2 (secure biometric NPU mode), ST4+ST5 (inline storage crypto), B5 (iSIM in the PSM).
4. Node-lock items: CAM1 + DSP1 need a MIPI C-PHY added to the approved 14A-E PHY roster; C7 extends the 06E-only NV flops to 04A and 14A-E (04A RELIABILITY.md says they are not used on 04A).
5. Platform-power group (A4+PW2, PW1, PW3+PW4): all sit upstream of the kept per-island regulators. One owner (I/O tile or a power tile) is needed.

Overlaps with kept work that need no question: MF4 (medium per Q22), TH1/TH2 and PH3+TH3 (use the kept Island Sense Mesh), A3+MF1 (kept ageing monitors), PW5 (kept regulators as actuator), DBG1 (kept latency stamps), D1/A9/DSP3 (kept display tile), C1 (kept XMX5 KV + Kache tiers), ST1b (kept decompressor IP), P4 (approved UCIe), A7 (kept late-warp).
