# Round 149: audit-pass summary (rounds 120-148)

Research only. Proposed; Francis decides. Not V2.

Every non-merged item in `ranking/rank_all.out` now has an assumption audit. Rounds 120-148 covered the tail, from PH3+TH3 (rank 17) to A8 (rank 59); earlier sessions covered the rest.

## Top 10 check
- **No round in r120-r148 touched an item in the value top 10.** That view is still B1, TH2, MF4, AUD1, TH1=T4 (merged), ST4+ST5, DBG1, XB6, A3+MF1, PW5+PH5.
- The brief's top 5 (B1, TH2, A3+MF1, G1, MF4) is judgment-based (r31, reconfirmed r78), and it stands.
- "53 live" stands.
- MORNING-BRIEF.md and HANDOFF.md are unchanged (852 and 708 words).

## Re-ranks (value view)
| Item | Old -> new value | Reason | Round |
|---|---|---|---|
| PW1 dual-EPR input | 1.12 -> 1.00 | No shipping laptop aggregates two USB-C inputs (conf 0.9 -> 0.8) | r126 |
| H2 LPDDR6-PIM in MC | 0.40 -> 0.47 | JEDEC says the LPDDR6-PIM standard is "nearing completion" (Apr 2026); conf 0.6 -> 0.7 | r140 |
| ST2 near-storage | 0.23 -> 0.20 | Device-side computational storage market stalled; conf 0.7 -> 0.6 | r141 |
| A4+PW2 48 V + GaN | 0.36 -> 0.42 | Intel 300 mm GaN chiplet with logic on the same chiplet (IEDM Dec 2025); conf 0.7 -> 0.8 | r142 |
| P4 UCIe partner port | 0.20 -> 0.23 | UCIe 3.0 manageability + Intel Foundry Chiplet Alliance; conf 0.6 -> 0.7 | r144 |
| D2 compressed surfaces | 0.13 -> 0.08 | Decode already in the kept floorplan 2DKR sizing; impact 0.5 -> 0.3 | r145 |
| A1 Xeon accelerators | 0.13 -> 0.18 | DLB moved out (r136), 06E density shrinks the complex; cost 4 -> 3 | r146 |
| C3 photonic external I/O | 0.13 -> 0.17 | L20-class fibre dock link reaches top laptops; reach 1.5 -> 2 | r147 |
| A8 high-speed Ethernet | 0.10 -> 0.05 | Laptops get it via TB6 and the dock; Xeon only; reach 2 -> 1 | r148 |

Every other round in r120-r148 kept its value. The reason comment for each change sits on its rank_all.py line.

## Re-scoped (meaning changed, value mostly not)
- **DSP1 (r143):** "iDP Lite" dropped. V1's eDP 1.6 is on every SKU, Atom included, and one lane plus DSC carries a phone panel. The remaining gap is an optional MIPI DSI-2 v2.2 port for third-party panels.
- **ST2 (r141):** split. ST2a is an inline I/O-tile filter that works with any NVMe drive. ST2b is driver-only NVMe Computational Programs support.
- **D2 (r145):** the hardware is covered. The residual is one shared lossless surface format across producers.
- **A1 (r146):** node corrected from 14A-E to 06E (Francis's node rule). The complex is QAT+DSA+IAA, with DLB in the TD tile.
- **C3 (r147):** gains a fibre dock link for the docked X9 (L20-class, ~6.4 Tbps, detachable fibre array).
- **A8 (r148):** Xeon-only on-die RoCE, folded into the C3 question.
- Earlier this session:
  - C1+H4 split into placement and eviction (r123).
  - XB4 keeps a 6-channel demosaic (r124).
  - B6=AUD3 shrinks to a TDM slot (r127).
  - R1-R7 gains R8, ZAM row-hammer management (r130).
  - B4 ships 802.15.4z first (r131).

## Open Francis questions raised (de-duplicated against round37/47-QUESTIONS-FOR-FRANCIS.md)
**Already covered by round 37:**
- A4: Q18, one power chain or pick one.
- P4: Q4. The default is updated to target UCIe 3.0.
- A1 and C3 on Xeon: Q3. A1 now sits on 06E.
- ST1b: Q10.
- CAM5: Q7 (default strengthened).
- XB2: Q11 (VDC-M covers up to ~870 Hz).

**New since round 37:**
1. **H2:** add LPDDR6-PIM command support to the external-DRAM controller on Atom, Atom Ultra and Core i500, as the no-ZAM counterpart of C5? (r140)
2. **ST2a:** add an inline near-storage filter (IAA-class) in the I/O-tile NVMe path? (r141)
3. **DSP1:** do Atom phones need a MIPI DSI-2 port for third-party panels, or are they eDP/iDP-only? (r143)
4. **C3 dock link:** give the docked X9 a fibre dock link (L20-class) in the magnetic dock? (r147)
5. **H1 / ZAM energy:** does the kept 1.2 pJ/bit assume full-row or fine-grained activation? (r129; for the coordinator first)
6. **PW1 alternative:** two USB-C inputs, or cap the package at ~150 W while charging? (r126)

## Floorplan-relevant findings (for the floorplan thread, via the coordinator)
1. **A4 conversion heat, corrected in r149.**
   - r35 already ran the A4 chain thermally: 48 V -> GaN 12 V -> R4-5 IVR = 94.6 %, 115 W, 98.6 °C at 2 kW.
   - r142's 400-550 W applies only if the FOveros 2.0 spine's per-tier SC stage (85-90 % in the V2 doc) **follows** that chain. In that case the loss is ~350-490 W, which has not been modelled.
   - Open: does the spine's SC stage replace R4-5's final step, or follow it?
2. **A1 Data Engine:** 2 small 06E tiles (~3-6 mm2 each, A) on X9/X7. They need a free side slot or space in the I/O zone. No locked B6c block moves.
