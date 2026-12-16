# Handoff: "Find tiles Eventide may be missing" (overnight, Dec 15-16 2026)

Product research, not V2. **All proposed; Francis decides.** Nothing touched docs/v2, v2-docs, main or pages.

## Where everything is
- Folder: `/mnt/project-files/research-overnight/missing-tiles/`, copied to branch `claude/project-thread-5llci9` (no PR).
- Read first: `MORNING-BRIEF.md`. Detail: `MORNING-BRIEF-APPENDIX.md`. Files: `README.md`. Sources: `SOURCES-VERIFICATION.md`.
- Ranking: `ranking/23-CONSOLIDATED-RANKING.md` (53 live items).
- Questions: `round37/47-QUESTIONS-FOR-FRANCIS.md` (22, each with a default).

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
  - e. Atom: tags in 8 of LPDDR6's 16 metadata bits per 32 B (r92). i500 (DDR6 not public): reserve bits, or a 3.1 % carve-out + tag cache.
  - f. Xeon TDX MAC in a cached table (else 31 % redundancy, −14 %).
- **Q22 (14A-E/04A only; 06E has the kept NV flops):** MF4 needs 256 KB of NVM in the PSM (~0.19 mm²); 22FFL eMRAM fits (r97). C7 needs endurance, so NV saves on deep cuts only; one NVM for both → HZO (r103).
- **A4:** the 48 V on-package chain with tile-tech's IVR R4-5 reaches 94.6 % at 2 kW.
- **C1:** KV placement in Kache gives 2.05× (8B @128k). On low-end Core 500, C1 should keep less KV.
- **All levers:** X9 battery day 133 % → 99 % of the pack.

## Late findings (rounds 61-78; detail in the appendix)
- **Every family checked** (X9-Xeon, all SKUs). Nothing in the Start-here set is harmful anywhere.
- **Dock rules (X9, X7-579HKX):**
  - MF1 skips armed V8 cores.
  - TH2 gates the 1 s ramp with a live estimator (50 ms window) and 5 sensor pairs, and catches a bad contact by ~0.43 s at ≤1 kW. One pair would miss a half-pad gap that reaches 108.9 °C.
  - Abort lines are per SKU: X9 2.4-3.2×, X7 7.3-8.1×. No pad on non-V8 SKUs.
- **DBG1:** Jank Ledger trigger; ~7 frames needs a rate-sized ring (64-192 MB, armed only) or ZAM spill (r105); never over UPI.
- **IGZO refresh (r82-88):** in-array refresh keeps flips, so a correcting scrub is needed; temperature-binned, ~0.5 % of 594H Efficiency at idle.
- **Re-rank (r78, r93, r95):** B1 4.50 then TH2 4.25; top 5 unchanged.
- **Audits (r96-98), confidences kept:** TH2's undocked ping needs a raw sub-0.1 K readout (DTS shows 1 °C), phone ping ~1-2 W. MF4 on 22FFL-class eMRAM; keep STT-MRAM away from dock magnets. AUD1 needs speaker-feed decorrelation; AEC 0.03-6.3 mW.
- **Open:** IGZO tail width and Ea, and the LPDDR6/DDR6 metadata layout.

## Merged into tile-tech (10)
- Whole items (7): C2 → P1, C10 → I2, C5 → Z3, TH1 → T4, XB1 → DS1/DS2, C9 → W1 (kept), C4 → IO3.
- Partial merges (3): C6's NTN half → W2, CAM2 genlock → B3, ST1's P2P path → IO4.

## Fixes made overnight (no verdicts changed)
PW1 uses V1's 70 Wh pack; "chilled dock" dropped; PH5 no longer implies V8 on battery; on-battery gaming is an assumption (Q14); live count 53; IGZO at 12 GB, refresh needs a scrub (r86); estimator window 50 ms (RTD 0.1 K); X9 376 cores; LPDDR6 tags now in its 16 metadata bits (r92).

## Open requirements for other threads
- **Floorplan:** none. No new tile, and B6c is untouched.
- **Tile-tech W2:** attach to NTN only on demand (sitting attached costs ~1.4 % of the phone pack per hour).
