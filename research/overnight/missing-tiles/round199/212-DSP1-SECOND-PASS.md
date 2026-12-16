# Round 199: DSP1 second pass (phone panel link: MIPI DSI-2 TX on Atom)

> **Update (round 253):** Third pass: MIPI says C-PHY serves both CSI-2 and DSI-2 and is now at v3.1 (Dec 2025). 18-Wirestate is described for camera only, so the display trio runs standard C-PHY mode. Sharing with CAM1 holds. No re-rank. See round253/285-DSP1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 54, value 0.23, conf 0.7. Status N. r143 re-scoped it: V1's eDP 1.6 covers a 1-lane internal link, and the remaining gap is a MIPI DSI-2 v2.2 TX port sharing CAM1's C-PHY.

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped):
- **MIPI/DSI: 0 hits.** The gap stands. G.
- "eDP 1.6": 109 hits (the Display Engine line on every SKU, e.g. A3-533U "eDP eDP 1.6").
- "eDP 2.x": 107 hits, from the Thunderbolt line "supports Intel×Sony eDP 2.0 tunnel".
- So V1 names both eDP 1.6 (panel output) and eDP 2.0 (tunnelled over TB6). G (verbatim).

## New evidence
- **VESA Taipei Workshop deck (Oct 2025):**
  - "**eDP2.0 v1.0 published in September 2024**", based on DP 2.1 with 128b/132b encoding and UHBR10/13.5/20.
  - eDP has "~95% penetration in notebook PCs, used in many high-end tablets and now automotive".
  - Phones appear only under DP Alt Mode over USB-C, not eDP.
  - G (first 100k characters read).

## What it changes
- **Phone panels:** VESA itself places eDP in notebooks, tablets and cars, not phones. That moves r143's "phone OLEDs use MIPI DSI" from A toward G (by VESA's own market statement). The DSI-2 gap for Atom phones that use third-party panels is real.
- **Version note for Francis (not a correction):** VESA's real sequence went eDP 1.5 (2021) -> **eDP 2.0 (Sep 2024)**. There is no public eDP 1.6. V1 uses "eDP 1.6" on the Display Engine line and "eDP 2.0" on the TB6 tunnel line. Both can stand as written: 1.6 can read as a future minor revision in a 2028 product. If Francis wants the panel line to track VESA's real numbering, "eDP 2.0" (already used in V1's TB6 line) is the matching name. **Francis's call, and V1 is not overruled.**
- **No re-rank.** It is still low priority (idle is covered by V1 refresh-on-demand), and the panel-ecosystem question is still Francis's.

## Rule (proposed, unchanged)
- One MIPI DSI-2 v2.2 TX on the Atom display tile, sharing the CAM1 C-PHY block (one trio carries a 13.6 Gbps phone panel uncompressed).
- For third-party RGB panels only. NewGen 6-primary panels stay on iDP RGB+MCY (Puretone).

## Still open
- Francis Q (r143): DSI-2 for third-party panels, or eDP/iDP-only?
- The eDP version naming note.
