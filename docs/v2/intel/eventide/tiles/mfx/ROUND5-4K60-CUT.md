# MFX round 5: cutting the 4K60 decode line (PROPOSED)

Status: **Proposed, awaiting Francis.** Arithmetic: `../ipu/round5_calc.py`.

The families active ledger (PR 616) books MFX AV1 4K60 decode at **124 mW** (0.25 nJ/px × 0.498 Gpx/s), the largest line in the video case. That per-pixel figure comes from V1's peak (AV1 8K120 at 1.0 W, MX-1). It is the peak operating point, applied unchanged to a light load.

## Precedent
- ISSCC 2021 paper 4.8: "An Area and Energy Efficient 0.12nJ/Pixel 8K 30fps AV1 Video Decoder in 5nm CMOS Process". A 2021 AV1 decoder already runs at about **half** of MFX's 0.25 nJ/px. Its supply voltage was not found; this doc assumes 0.75 V.
- MIT 4K HEVC decoder (40 nm, 1.19 nJ/px normalised system power): on-chip reference caching saved 122 mW of DRAM access and cut DRAM bandwidth by 67%. Reference traffic is a real share of decode energy.

## Routes

| Route | 4K60 decode | Cut | V1 impact |
|---|---|---|---|
| Today (ledger) | 124 mW | — | — |
| **M1.** Light-load point at the bottom of 14A-E's stated range, 0.65 V (E ∝ V², from 0.75 V). One lane runs and HWTD cuts the rest (V1 power-cut). | 93 mW | 1.3× | None |
| **M2.** Decode lanes designed to the 2021 precedent (0.12 nJ/px), plus M1 | **45 mW** | **2.8×** | V1 CHANGE (downward): AV1 8K120 peak becomes about 0.48 W in place of 1.0 W |
| **M3.** Move the decode lanes to 06E at 0.30 V, scaling V1's 0.25 nJ/px by (0.30/0.70)² | 23 mW | 5.4× | V1 CHANGE: node. IPU precedent (Francis moved it to 06E). At 0.45 V: 51 mW (2.4×) |
| M2 + M3 at 0.30 V | 9.6 mW | 13× | Both changes. Shown as the bound |

M3 assumes equal switched capacitance on 06E and 14A-E, and that lanes sized for 0.30 V still reach 4K60 (0.5 Gpx/s); the lane count at 0.30 V is not sized.

## Memory traffic (a possible ledger gap)

- Reference reads are not in the ledger. AV1 4K60, 10-bit stored at 3 B/px, with references read at 2× the frame after the on-tile cache (assumption): **3.0 GB/s**.
- On ZAM at the ledger's 1.2 pJ/bit: **29 mW** (43 mW at 2DKR's 1.8 pJ/bit with controller and PHY). If the 0.25 nJ/px excludes them, the video case is short by that much.
- **M4. Kache-resident reference frames:** 9.6 mW at 0.4 pJ/bit (2DKR working figure). Add lossless reference compression (−40%, assumption, precedent ARM AFBC class): **5.7 mW**.
- Frame writes into a Kache ring are already in the ledger (13.4 → about 3 mW).

## Recommendation
- **M1 + M2 + M4, keeping 14A-E:** decode 45 mW, references 5.7 mW. The video case drops from about 231 mW to about **152 mW** (about 158 mW once the reference reads are counted). Francis rules on the lower 8K120 peak (a better figure, but a page spec change).
- M3 stays an option for Francis, with the IPU move as precedent.

## Sources
- [ISSCC 2021 4.8, 0.12 nJ/pixel 8K30 AV1 decoder, 5 nm](https://www.aminer.cn/pub/604b418891e0117f82f3dd5c/an-area-and-energy-efficient-nj-pixel-k-fps-av-video-decoder) (title only; the page did not load the abstract).
- [MIT 4K HEVC decoder, Tikekar (MTL annual report 2013)](https://mtlsites.mit.edu/annual_reports/2013/people/mehul-tikekar).
- [Energy review of video decoders, arXiv 2402.09001](https://arxiv.org/abs/2402.09001) (round 4 precedent).
- V2: 14A-E ELECTRICAL.md (0.65–0.75 V); 06E ELECTRICAL.md; families ACTIVE-LEDGER.md (PR 616).
