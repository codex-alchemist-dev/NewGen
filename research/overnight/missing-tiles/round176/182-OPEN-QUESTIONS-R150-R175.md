# Open Francis questions raised in r150-r175 (running list)

Research only; everything is proposed. One line each, with a round reference. [r37] or [r149] means the question was already listed in round37/47-QUESTIONS-FOR-FRANCIS.md or round149/154-AUDIT-PASS-SUMMARY.md, so it is not repeated as new.

## Already listed earlier (status update only)
- PW5+PH5: on-battery gaming profile (Q14) [r37]. r158 makes the cold/low-charge case stricter.
- P1: PSM MAC width, 56-64 b (recommended) or 28 b. [r110] r164 shows area is not a factor.
- P2: dedicated LPNPU slice or time-shared secure mode. [r116] r170 makes the dedicated slice the safer default.
- XB6: sub-2 ms Wi-Fi audio canon vs ~42 ms shipping. [r151, open]
- H2 PIM, ST2a filter, DSP1 DSI-2, C3 dock link, H1 ZAM pJ/bit basis, PW1 ~150 W cap. [r149]

## New in r150-r175
1. **G1:** GNSS L1+L5, or L1+L5+L6 (free dm-cm corrections, ~+0.5-1 mm²) on phone/Atom SKUs? (r160)
2. **A9:** a hard camera/mic cut switch on privacy SKUs? It affects Ceraluminesium sealing and the IP rating. (r162)
3. **TH4:** a fan tonality spec (blade-pass TNR ≤ ~10 dB, Noctua-lineage blades) to unlock ~+29-45 % at 40 dBA? (r163)
4. **PH1-Z:** gate the ZAM sleep periphery (~32-50 mW per 512 GB, slower resume), or keep a fast resume at ~120-180 mW? (r166)
5. **ST3:** a standby-to-hibernate timer on TB SKUs (~1-2 h ungated, ~5 h gated)? This follows from question 4. (r173)
6. **B5:** iSIM-first with an eUICC fallback footprint, or eSIM-only until operators accept iSIM? (r174)
7. **PH3+TH3:** accept metal-class touch limits as the cost of the all-sapphire Ceraluminesium skin? Or do grip zones get a different finish? (r175; any finish change must respect Ceraluminesium V2 rules: the outer skin is always full doped sapphire)

## Notes for the coordinator (not Francis questions)
- r166: the floorplan's ZAM self-refresh figure (0.161 W/stack) is mostly floor, so do not scale it with refresh rate.
- r172: UFS 5.0 inline hashing is host-side (UFSHCI 5.0).
