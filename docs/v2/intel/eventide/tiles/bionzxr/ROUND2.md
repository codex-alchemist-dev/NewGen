**REJECTED (Francis, Dec 18): every unapproved V2 proposal is rejected pending a verbatim V1 audit. See `V1-AUDIT.md`. Decisions Francis picked himself still stand.**

# BionzXR V2 · round 2: pushing the heights (PROPOSED)

Status: every item PROPOSED. Arithmetic: `round2_calc.py`. Answers the coordinator's four review challenges and adds three new uses. Memory per family stays as in `V2-BIONZXR.md` §5b (Atom Ultra: LPDDR6X only, no ZAM, no Kache).

## 1. Quality: hardware AV2 that matches slow-preset software (BX-21)

| | Bits at equal PSNR-YUV | Bits at equal VMAF |
|---|---|---|
| AV1 reference encoder | 100 | 100 |
| SVT-AV1 preset 4 (assumption: 5% more bits than the AV1 reference) | 105 | 105 |
| AVM v13 (AV2 reference, arXiv 2605.15800) | 70.2 | 66.2 |
| **BionzXR AV2 Quality preset, within 5% of AVM** | **73.7 (−26.3%)** | **69.5 (−30.5%)** |
| Same, against SVT-AV1 preset 4 | **−29.8%** | **−33.8%** |

- How the hardware gets within 5% of the slow reference: the Quality preset is capped at 8K60, a quarter of the engine rate, so it has **4× the cycles per pixel** of the Speed preset. Those cycles go to a wider motion search, full rate-distortion mode choice and the Lookahead core's two-pass rate control.
- This tightens round 1's 10% design point (BX-7) to 5% for the Quality preset. Speed preset keeps 10%.
- Sourced: hardware AV1 today is within about ±5% of real-time software (arXiv 2511.18686). The 5% gap to AVM and the SVT preset 4 offset are design figures to measure.

## 2. Call encode itemised: 12.2 → 4.3 mW (BX-22)

1080p30, 62.2 Mpx/s, one core:

| Step | mW |
|---|---|
| One core on the 0.25 V Vmin Ladder (0.70 nJ/px) | 43.4 |
| Call preset: one reference, low delay, narrow search (×0.70) | 30.4 |
| Subject ROI: subject 25% at full cost, background 20% (round 1 figure) | 12.2 |
| **Static-block skip:** 60% of the frame is static and costs only a skip check (3%); 15% moving background at 20% | 9.1 |
| **ISP motion reuse:** the core's own 3D noise reduction already finds motion; the encoder reuses it on the subject, cutting motion search (40% of encode energy) by 75% there | 6.8 |
| **Near threshold, 0.20 V** (06E floor, Francis-approved) | **4.3** |

- Clock check: the core still processes 13.9 Mpx/s of full-cost pixels; one core at 0.20 V gives about 160 Mpx/s.
- Lookahead core: off in the Call preset, so 0 mW and 0 added latency (§4).
- Design figures to measure: preset ×0.70, the 60/15/25 frame split, 3% skip cost, 40% motion-search share, 75% reuse.

## 3. Beyond V1's 1.2 mW/MHz: Wide cores, 8K480 or 16K120 at 18 W (BX-23)

- V1: 8 cores × 1,875 MHz × 1.2 mW/MHz = 18 W for 7.96 Gpx/s (2.26 nJ/px).
- **Wide core:** two pixel lanes per core sharing one control, entropy and buffer path, at the same 1,875 MHz. Shared control saves 25% per lane (design figure); the Speed preset prunes 34% of motion and mode candidates (design figure).
- Per core: 2.25 W × 2 lanes × 0.75 × 0.66 = **2.23 W**, so **8 cores hold 18 W (17.8 W)** and deliver **15.9 Gpx/s = 8K480 = 16K120 = 4K1920**.
- Energy: **1.12 nJ/px**, half of V1. In V1's own unit: still 1.2 mW/MHz per core, now at two pixels per clock.
- Cost: the codec engines grow 60% (8 × 1.3 mm² × 0.6 = 6.2 mm²). Tile area 44.5 mm² against V1's 42 mm². **V1 change, question for Francis.** Without wide cores, candidate pruning alone gives 8K240 at about 11.9 W instead.
- Teaming (BX-13 Gang mode) is how a single 8K480 or 16K120 stream uses all 16 lanes.

## 4. Lookahead core: its own power and latency (BX-14 detail)

| Preset | Lookahead depth | Added latency | Lookahead power |
|---|---|---|---|
| Quality (recording) | 16 frames at 60 fps | 267 ms | 249 mW at the 8K240 base peak; 0.50 W at the 8K480 wide-core peak |
| Live streaming | 4 frames at 60 fps | 67 ms | scales with pixel rate |
| VRV, Transport and Call | off | **0 ms** | **0 mW (power-cut by HWTD)** |

- It analyses at quarter resolution: 1/16 of the pixels, 0.50 Gpx/s at the 8K240 peak, at 0.5 nJ per analysed pixel (design figure).
- The call and VR paths never wait for it.
- At a full-rate Speed preset the Lookahead core is off, so the tile holds 18 W (17.8 W wide). Left on, the tile draws 18.25 W at 8K240 or 18.3 W at 8K480 (coordinator check, Dec 18).

## 5. New uses on the same silicon

| ID | Use | Figures |
|---|---|---|
| BX-24 | **Stills burst engine:** HEIF, AVIF and JPEG XL from the same cores (α0 has "120fps HEIF 16K hardware") | α1 50 MP at 120 fps = 5.97 Gpx/s = 75% of the 8K240 base peak, 38% of the 8K480 wide-core peak |
| BX-25 | **Multi-view VRV:** three or more views with inter-view prediction for volumetric capture (V1: "volumetric capture", "light field streaming") | 3 views of 8K60 = 5.97 Gpx/s (75% of base, 38% of wide); second-view bit saving to measure (MV-HEVC precedent) |
| BX-26 | **Always-on Replay:** one core keeps the last 5 minutes of gameplay or screen at 1440p60 | 0.22 Gpx/s on one 0.25 V core = 154 mW; 750 MB ring buffer at 20 Mb/s. Fits Atom Ultra's single core, buffer in LPDDR6X |

## 6. New questions for Francis

1. Wide cores (BX-23): 8K480 / 16K120 at 18 W, but 44.5 mm² against V1's 42 mm².
2. Always-on Replay (BX-26): a gaming feature that holds one core awake at 154 mW while in use.
