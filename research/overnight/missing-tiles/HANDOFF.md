# Handoff: "Find tiles Eventide may be missing" (overnight, Dec 15-16 2026)

Product research, not V2. **Everything is proposed; Francis decides.** Nothing touched docs/v2, v2-docs, main or pages.

## Where everything is
- Folder: `/mnt/project-files/research-overnight/missing-tiles/` (copied to branch `claude/project-thread-5llci9` under `research/overnight/missing-tiles/`; no PR).
- Read first: `MORNING-BRIEF.md` (~840 words). Detail by round: `MORNING-BRIEF-APPENDIX.md`. File map: `README.md`. Sources: `SOURCES-VERIFICATION.md`.
- Ranking: `ranking/23-CONSOLIDATED-RANKING.md` (53 live items).
- Questions for Francis: `round37/47-QUESTIONS-FOR-FRANCIS.md` (22 questions, each with a default).

## Start here (rounds 42 and 45)
1. Question 17 (ZAM ECC organisation), then B1, memory tagging in the ECC bits (ChkTag-compatible).
2. A2 (sensor front end into GNA). It unblocks G1, A7, PH3+TH3 and TH4.
3. C7 (flop retention), then MF4 (signed RMA black box).
4. TH2, A3+MF1, AUD1 (now with echo cancellation), ST4+ST5. Three standby rules keep the set at +0.05 mW: A3 agents sleep with their tiles, MF1 never runs in Supersaver, and TH2 never injects a ping in standby (round 60).

This set costs Atom ~3.4 mm² and X9 ~14 mm², adds no new tile, and adds +0.05 mW in phone standby.

Top 5 by value: B1, TH2, A3+MF1, G1, MF4.

## Key numbers
- **Q17:** chipkill-class ZAM plus tags fit at 25 % redundancy (AmpereOne SymbolECC precedent). That costs ~10 % usable ZAM, or ~11 % more raw bits.
- **Q22:** MF4 needs 256 KB of NVM in the PSM (~0.19 mm², ~111 days of logs). 14A-E has no NVM today, so this is a proposal-space item: eMRAM or HZO ferroelectric.
- **A4:** the 48 V on-package chain with tile-tech's IVR R4-5 reaches 94.6 % at 2 kW.
- **C1:** KV placement in Kache gives 2.05× (8B @128k). On low-end Core 500, C1 should keep less KV.
- **All levers together:** the X9 battery day falls from 133 % to 99 % of the pack.
- **Families:** full fits per family are in `round49/`. Core i500 has no NPUs.

## Merged into tile-tech (10)
- Whole items (7): C2 → P1, C10 → I2, C5 → Z3, TH1 → T4, XB1 → DS1/DS2, C9 → W1, C4 → IO3.
- Partial merges (3): C6's NTN half → W2, CAM2 genlock → B3, ST1's P2P path → IO4.

## Fixes made overnight (no verdicts changed)
- PW1 now uses V1's 70 Wh X9 pack.
- Dropped the "chilled dock" wording.
- PH5 no longer implies V8 HyperBOOST runs on battery.
- On-battery builds and gaming are marked as assumptions (question 14).
- The live count is corrected to 53.

## Open requirements for other threads
- **14A-E:** embedded NVM (question 22).
- **Floorplan:** none. No new tile, and B6c is untouched.
- **Tile-tech W2:** attach to NTN only on demand (sitting attached costs ~1.4 % of the phone pack per hour).
