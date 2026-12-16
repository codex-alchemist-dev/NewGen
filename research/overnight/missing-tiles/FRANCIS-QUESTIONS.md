# Questions for Francis (missing-tiles research, consolidated after r268)

Research only, not V2. Every option is proposed; Francis decides. Premises re-checked against the round docs and origin/v2-docs (read-only) on Dec 16.

## 1. Withdraw R5, the lockstep HWTD root? (r256, r264)
- **A. Withdraw R5 (proposed).** Gain: no duplicate root core, no area or power. Your kept spare director cores (one acts as root) and the DICE latches on director state already cover a root failure. Cost: a failed root is replaced by a spare after detection, not masked in the same cycle.
- **B. Keep R5.** Gain: same-cycle masking of a root fault. Cost: a second root core running in lockstep, which breaks the kept "no runtime cost" reliability rule.

## 2. Where do the Xeon accelerators (QAT, DSA, IAA) live? (r146, r255, r268)
V1 lists them on Xeon SKU pages with no tile or node.
- **A. A 06E Data Engine tile (proposed).** Gain: follows the kept node rule (mid-load logic on 06E); one tile, reusable across Xeon SKUs. Cost: a new tile in the Xeon package.
- **B. Inside the Xeon I/O tile.** Gain: no new tile; Granite Rapids puts its accelerators on the I/O die. Cost: the I/O tile is on 14A-E, which you reserve for parts that don't scale with size.

## 3. Security items that need area (r164, r174, r256, r261, r262)
Your Dec 16 rule adds only zero-cost security; anything with area waits for you. These four need area:
- P1 memory integrity + anti-replay in the PSM (r164: ~0.01-0.05 mm²).
- P2 secure biometric mode on the LPNPU.
- ST4+ST5 inline storage encryption (top-10 item 6).
- B5 iSIM in the PSM.
- **A. Approve all four (proposed).** Gain: closes the gaps against shipping phones (Apple SEP memory protection, Secure Neural Engine). Cost: small PSM/LPNPU area.
- **B. Approve per item.** Gain: tighter control. Cost: four separate calls.

## 4. Changes to locked nodes (r244, r253, r265-r267)
- **4a. Add a MIPI C-PHY (camera in, DSI-2 out) to the approved 14A-E PHY roster?** Needed by CAM1 (multi-sensor cameras) and DSP1 (phone-panel link on Atom). The roster today has SoundWire and UCIe, no camera PHY.
  - **A. Add it (proposed).** Gain: one PHY serves both; C-PHY v3.0/3.1 is a real standard. Cost: a node-lock change.
  - **B. Keep cameras on another link.** Gain: no node change. Cost: CAM1 and DSP1 need a different route.
- **4b. Extend the 06E ferroelectric NV flops to 04A and 14A-E tiles (C7)?** 04A's RELIABILITY.md states they are 06E-only.
  - **A. Keep them 06E-only (proposed for now).** Gain: no lock change. Cost: 04A/14A-E tiles lose state on a full power cut.
  - **B. Extend them.** Gain: instant resume everywhere; HZO meets the 30-year life (r248). Cost: a node-lock change on two nodes.

## 5. Who owns platform power? (r250, r263, r264, r267)
A4+PW2 (48 V input stage), PW1 (two-charger input) and PW3+PW4 (charge-aware AFFINITY, bypass charging) all sit upstream of your kept per-island regulators.
- **A. A power tile beside the replaceable regulator edge tiles (proposed).** Gain: one owner, serviceable like the kept edge tiles. Cost: one more edge tile.
- **B. The I/O tile.** Gain: no new tile. Cost: power stages on a mixed I/O tile.

## Earlier open questions (still open, not repeated here)
- round37/47-QUESTIONS-FOR-FRANCIS.md (incl. Q14 on-battery gaming profile).
- round149/154 audit: H2 PIM, ST2a filter, C3 dock link, H1 ZAM pJ/bit basis, PW1 ~150 W cap.
- round176/182-OPEN-QUESTIONS-R150-R175.md: G1 L6 band, A9 hard cut switch, TH4 fan tonality, PH1-Z sleep periphery gating (now a ZAM V2 topic note), ST3 hibernate timer, B5 iSIM vs eSIM, PH3+TH3 touch limits on the sapphire skin.
- XB6: sub-2 ms Wi-Fi audio canon vs ~42 ms shipping (r151).
