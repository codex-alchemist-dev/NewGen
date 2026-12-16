# Handoff: "Find tiles Eventide may be missing" (overnight, Dec 15-16 2026)

Product research, not V2. **Everything is proposed; Francis decides.** Nothing touched docs/v2, v2-docs, main or pages.

## Where everything is
- Folder: `/mnt/project-files/research-overnight/missing-tiles/` (copied to branch `claude/project-thread-5llci9` under `research/overnight/missing-tiles/`; no PR).
- Read first: `MORNING-BRIEF.md` (~850 words). Detail by round: `MORNING-BRIEF-APPENDIX.md`. File map: `README.md`. Sources: `SOURCES-VERIFICATION.md`.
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
- **Q17 (now 17a-f, one question):**
  - a. ZAM chipkill + tags at 25 % (−10 % usable).
  - b. Kache TEC-QED + tags, zero area.
  - c. Per-die IGZO tREF (0.2 s default, 5-53 mW).
  - d. Supersaver gates only empty or clean IGZO banks.
  - e. Atom/i500: reserve metadata bits, or a 3.1 % carve-out + 16 KB tag cache.
  - f. Xeon TDX MAC in a cached table (else 31 % redundancy, −14 %).
- **Q22:** MF4 needs 256 KB of NVM in the PSM (~0.19 mm², ~111 days of logs). 14A-E has no NVM today, so this is a proposal-space item: eMRAM or HZO ferroelectric.
- **A4:** the 48 V on-package chain with tile-tech's IVR R4-5 reaches 94.6 % at 2 kW.
- **C1:** KV placement in Kache gives 2.05× (8B @128k). On low-end Core 500, C1 should keep less KV.
- **All levers together:** the X9 battery day falls from 133 % to 99 % of the pack.
- **Families:** full fits per family are in `round49/`. Core i500 has no NPUs.

## Late findings (rounds 61-73)
- **Dock case (2 kW):** no new heat or bandwidth conflict. Two proposed rules:
  - MF1 never scans a UHP core while V8 is armed.
  - TH2 gates the 176 → 2,000 W ramp and aborts above 2.4× nominal contact resistance. This fits inside the 1 s canon: a live estimator (50 ms window, 0.1 K sensor noise) catches a bad contact by ~0.43 s, at ≤1 kW (rounds 65 and 67). It needs 5 sensor pairs, centre plus each edge mid (round 66): a single pair misses a half-pad gap that would reach 108.9 °C. Mid-pad debris stays under 105 °C (round 67). Abort lines are per SKU: X7 tolerates 7.3-8.1× (round 70). The U9-594H has no thermal-gate pad, so the gate doesn't apply there (round 71).
  - DBG1's 64 MB ring exists only while a trace is armed. Selective 8-core capture triggered by the Jank Ledger keeps ~7 frames; ZAM spill is the long mode; Atom uses a 256 MB LPDDR6X carve-out (round 69).
- **B1 in Kache:** a line-wide TEC-QED code plus the 16 tag bits fits in Kache's existing ECC bits on all tiers at zero area, for +1 cycle. It needs 8-way interleave and row sparing. Strip-at-fill is rejected.
- **IGZO refresh (12 GB):** tREF is sized from the retention tail, profiled per die (RAIDR precedent). That gives ~0.2 s by default and 1-4 s on good bins, for 5-53 mW. In Supersaver only empty or clean banks are gated; K4 and R18-3 banks keep refreshing, at ~2.2 mW per live GB.
- **U9-594H laptop:** IGZO refresh is 0.2-2.1 % of the 2.5 W Efficiency budget, so per-die tREF matters most here (round 71).
- **Phone (P9-599HF):** with no ZAM, B1 needs either LPDDR6 host metadata (free; JEDEC split not public) or a 3.1 % carve-out with a 16 KB tag cache (~0.8 % of the pack per day). ASYNC checking is the phone default (rounds 72-73).
- **Open, under Q17c/e:** the real IGZO tail width, and the LPDDR6/DDR6 metadata layout. At σ 0.7 decades, refresh is 75-750 mW.

## Merged into tile-tech (10)
- Whole items (7): C2 → P1, C10 → I2, C5 → Z3, TH1 → T4, XB1 → DS1/DS2, C9 → W1, C4 → IO3.
- Partial merges (3): C6's NTN half → W2, CAM2 genlock → B3, ST1's P2P path → IO4.

## Fixes made overnight (no verdicts changed)
- PW1 now uses V1's 70 Wh X9 pack.
- Dropped the "chilled dock" wording.
- PH5 no longer implies V8 HyperBOOST runs on battery.
- On-battery builds and gaming are marked as assumptions (question 14).
- The live count is corrected to 53.
- Round 63's IGZO refresh first used 2 GB; it was corrected to 12 GB (5-53 mW at the tail-sized tREF).
- Round 65's RTD noise went from 0.05 K to 0.1 K, so the estimator window moved to 50 ms (round 67).

## Open requirements for other threads
- **14A-E:** embedded NVM (question 22).
- **Floorplan:** none. No new tile, and B6c is untouched.
- **Tile-tech W2:** attach to NTN only on demand (sitting attached costs ~1.4 % of the phone pack per hour).
