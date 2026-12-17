# 2D Kanvas V2 round 5: the colour-heavy case

> **File status (round 18 audit, Dec 17):** Superseded by round 6, which measured 14 real pages (lossless 5.67:1 worst, 52.7:1 median).

> **Headline (coordinator, Dec 17): "under 1 W in every desktop case".** Strict worst kept in the notes. Round 6 update: on measured frames the strict worst is 0.85 W with 1 GB of Kache (L2 + L5, no L4), replacing the 2.85 GB condition; the synthetic noise stress still needs ~2 GB (see round-6-2dkr-native.md §3).

Status: **Proposed, awaiting Francis.** Script: `round-5-calc.py`.

Case: V1's 16384×9600 at 60 Hz with 96-bit layers, colour-heavy (MCY 50% zero, 2.65:1), 2DKR holding 2.5 GB of Kache. Round 4 put this at **1.27 W**.

## The three levers, priced

| Lever | What it does | Cost | Precedent | What must come true |
|---|---|---|---|---|
| **L1. Per-tile input hash** | A tile whose input layer tiles all carry last frame's hash is not recomposed. Its output comes from the last scan-out (or the panel, with Panel Replay). | Hashes are computed when each layer tile is compressed, so no extra reads; a small hash table. Est. < 0.1 mm². | Arm Transaction Elimination; K1. | Hash collisions negligible (64-bit per tile). |
| **L2. Precision on near-zero primaries** | Blend datapath runs narrow on channels whose tile values are near zero; full 96-bit on lit primaries. Bits dropped are only leading zeros, so the output is bit-exact and V1's lossless 96-bit holds. | Saves about half the blend energy on ~1.5 of the 4.5 active channels (12.75 → 11.6 pJ). Mode logic only. | Variable-precision datapaths in GPU/NPU ALUs. | The exactness rule is kept: no rounding, only skipped zero bits. |
| **L3. Pre-flatten static translucent layers** | Translucent layers that have not changed for N frames are composed once into one cached layer, so in steady state 4 layers become 2–3. | One extra cached layer (≈0.36 GB at 16K, 2.65:1) and a one-time compose; area est. < 0.1 mm². | Compositor layer flattening (Android SurfaceFlinger client composition, Chromium layer squashing). | Re-flatten when a static layer changes costs one frame of extra work, hidden by K5 headroom. |

## Watts (W), colour-heavy, Kache 2.5 GB

| Scenario | none | L1 | L2 | L3 | **L1+L2** | **L1+L3** | **L2+L3** | all three |
|---|---|---|---|---|---|---|---|---|
| Strict worst: 4 layers all changing, every tile | 1.27 | 1.27 | 1.23 | 1.27 | **1.23** | **1.27** | **1.23** | 1.23 |
| Full-screen animation: 2 changing + 2 static, every tile | 1.27 | 1.27 | 1.23 | 0.78 | 1.23 | 0.78 | **0.75** | 0.75 |
| Heavy desktop: 4 layers changing on 50% of tiles | 1.27 | 0.72 | 1.23 | 1.27 | **0.70** | 0.72 | 1.23 | 0.70 |
| Heavy desktop: 2 changing + 2 static, 50% of tiles | 1.27 | 0.72 | 1.23 | 0.78 | 0.70 | **0.47** | 0.75 | 0.46 |

- **Plain finding.** L1 and L3 save nothing on the strict worst case by its own definition: every layer and every tile changes every frame, so there is nothing unchanged to skip or flatten. Only L2 helps there, and it is small (1.27 → 1.23 W), because memory reads dominate.
- **Closing the strict worst.** It reaches **0.99 W** with L2 plus the whole read set (2.85 GB) held in Kache. That is 71% of a 4 GB X9 Kache, with 1% margin. It closes only if HWTD lets 2DKR claim that much Kache for as long as the case lasts.
- **Every other colour-heavy case** is under 1 W with any of the pairings shown in bold: 0.47–0.78 W.
- **Recommendation for the headline.** "Under 1 W in every desktop case" is backed: desktop full redraw 0.29 W (round 4), colour-heavy desktop 0.47–0.78 W, realistic damage 0.13–0.95 W (round 3). "Every case" including the strict colour-heavy worst needs the 2.85 GB Kache claim. It should be worded only with that condition stated, or left out.

## Measuring the 3.3:1 (and 2.65:1) ratio

No Puretone-encoded desktop frames exist yet (XCD-LED is a NewGen panel), so the measurement has two parts.

1. **Real screen content (RGB).**
   - The HEVC Screen Content Coding common-test-condition sequences (JCT-VC SCC CTC): desktop, console, web browsing, word editing, programming, map, slide show, flying graphics, mission control.
   - The SCID and SIQAD screen-content image databases.
   - My own 16K and 4K captures of real web pages and desktop apps rendered with headless Chromium in this container, including scrolling sequences for the damage rates.
2. **Puretone encoding.**
   - Each frame is mapped to RGBMCY with the approved CRT-VR Act 4 RGBMCY colour model (nearest pure primaries, the fewest primaries first), standing in for the XCD-LED Meridian mapping.
   - Then measured per 64 × 64 tile: the share of all-zero M, C and Y tile-planes, and the lossless ratio with a per-plane predictor and entropy coder (zstd as the stand-in codec).
   - Output: the measured zero share and ratio for each class of content (UI, web, photo-heavy, video stills), replacing my 80% and 50% planning figures.

I can run part 2 on the Chromium captures in this thread. That needs the coordinator's go-ahead, because it runs for roughly an hour on this container.
