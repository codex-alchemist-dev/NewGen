# Handoff: "Find tiles Eventide may be missing" (overnight, Dec 15-16 2026)

Product research, not V2. **Everything is proposed; Francis decides.** Nothing touched docs/v2, v2-docs, main or pages.

## Where everything is
- Folder: `/mnt/project-files/research-overnight/missing-tiles/`, copied to branch `claude/project-thread-5llci9` (no PR).
- Read first: `MORNING-BRIEF.md` (~850 words). Detail by round: `MORNING-BRIEF-APPENDIX.md`. File map: `README.md`. Sources: `SOURCES-VERIFICATION.md`.
- Ranking: `ranking/23-CONSOLIDATED-RANKING.md` (53 live items).
- Questions for Francis: `round37/47-QUESTIONS-FOR-FRANCIS.md` (22 questions, each with a default).

## Start here (rounds 42 and 45)
1. Question 17 (ZAM ECC organisation), then B1, memory tagging in the ECC bits (ChkTag-compatible).
2. A2 (sensor front end into GNA). It unblocks G1, A7, PH3+TH3 and TH4.
3. C7 (flop retention), then MF4 (signed RMA black box).
4. TH2, A3+MF1, AUD1 (now with echo cancellation), ST4+ST5. Three standby rules keep the set at +0.05 mW: A3 agents sleep with their tiles, MF1 never runs in Supersaver, and TH2 never injects a ping in standby (round 60).

Cost: Atom ~3.4 mm², X9 ~14 mm², no new tile, +0.05 mW phone standby. Top 5: B1, TH2, A3+MF1, G1, MF4.

## Key numbers
- **Q17 (now 17a-f, one question):**
  - a. ZAM chipkill + tags at 25 % (−10 % usable).
  - b. Kache TEC-QED + tags, zero area.
  - c. Per-die, temperature-binned IGZO refresh + correcting scrub (r86-88): 12 GB ≈ 13 mW at idle, ~50 mW at 60 °C, ~0.3 W at 95 °C; needs ≥1,000 s cells at 25 °C.
  - d. Supersaver gates only empty or clean IGZO banks.
  - e. Atom/i500: reserve metadata bits, or a 3.1 % carve-out + 16 KB tag cache.
  - f. Xeon TDX MAC in a cached table (else 31 % redundancy, −14 %).
- **Q22:** MF4 needs 256 KB of NVM in the PSM (~0.19 mm², ~111 days of logs). 14A-E has no NVM today, so this is a proposal-space item: eMRAM or HZO ferroelectric.
- **A4:** the 48 V on-package chain with tile-tech's IVR R4-5 reaches 94.6 % at 2 kW.
- **C1:** KV placement in Kache gives 2.05× (8B @128k). On low-end Core 500, C1 should keep less KV.
- **All levers together:** the X9 battery day falls from 133 % to 99 % of the pack.

## Late findings (rounds 61-78; detail in the appendix)
- **Every family checked** (X9 at 2 kW, X7 at 1,100 W, U9-594H, P9-599HF, Core 500, Core i500, Xeon 1S-8S). Nothing in the Start-here set is harmful anywhere.
- **Dock rules (X9, X7-579HKX):**
  - MF1 skips armed V8 cores.
  - TH2 gates the 1 s ramp with a live estimator (50 ms window) and 5 sensor pairs, and catches a bad contact by ~0.43 s at ≤1 kW. One pair would miss a half-pad gap that reaches 108.9 °C.
  - Abort lines are per SKU: X9 2.4-3.2×, X7 7.3-8.1×. No pad on non-V8 SKUs.
- **DBG1:** Jank Ledger trigger, ~7 frames in the 64 MB ring; ZAM spill for long captures; never over UPI.
- **B1 and memory ECC:** see Q17a-f above. IGZO refresh peaks at 6.2 % (594H) and 8.6 % (i500) of Efficiency at the periphery-inclusive 0.3 pJ/bit basis tile-tech uses (r82); one shared basis is proposed.
- **Re-rank (round 78):** TH2 and B1 tie at 4.25; the top 5 is unchanged.
- **Open:** the IGZO tail width (at σ 0.7 decades, refresh is 75-750 mW), and the LPDDR6/DDR6 metadata layout.

## Merged into tile-tech (10)
- Whole items (7): C2 → P1, C10 → I2, C5 → Z3, TH1 → T4, XB1 → DS1/DS2, C9 → W1, C4 → IO3.
- Partial merges (3): C6's NTN half → W2, CAM2 genlock → B3, ST1's P2P path → IO4.

## Fixes made overnight (no verdicts changed)
- PW1 uses V1's 70 Wh pack.
- "Chilled dock" wording dropped.
- PH5 no longer implies V8 on battery.
- On-battery gaming is an assumption (Q14).
- Live count is 53.
- IGZO refresh is at 12 GB, not 2 GB.
- RTD noise is 0.1 K, so the estimator window is 50 ms.
- X9 has 376 cores, not 372.
- Round 49's "tags ride LPDDR6X ECC" is unverified (Q17e).

## Open requirements for other threads
- **14A-E:** embedded NVM (question 22).
- **Floorplan:** none. No new tile, and B6c is untouched.
- **Tile-tech W2:** attach to NTN only on demand (sitting attached costs ~1.4 % of the phone pack per hour).
