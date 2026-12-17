# 2D Kanvas V2 round 4: full redraw at V1 16384×9600 and V1 96-bit

> **File status (round 18 audit, Dec 17):** Superseded by round 6 (measured compression, L5): the strict worst on real frames is 0.85 W.

Status: **Proposed, awaiting Francis.** Script: `round-4-calc.py`. Target unchanged: 16K60 at V1's 16384×9600, layers at V1's 96-bit (12 B/px). ZAM 1.8 pJ/bit, Kache 0.4 pJ/bit, link 9.7 fJ/bit (as in rounds 2–3).

Starting point (round 3): full redraw from Kache at 2:1 and 15 pJ per layer-pixel = **1.30 W**.

## Lever 1: Puretone-sparse lossless compression

- **What.** Each channel is compressed as its own plane, per tile. A tile-plane that is all zero is coded as a single flag (planning cost 1% of raw). The rest are compressed losslessly at 2:1.
- **Why it works.** Under Puretone a pixel lights the fewest pure primaries, so most tile-planes of the extra primaries are zero. Plain RGB content arrives with MCY at zero everywhere.
- **Estimate** (RGB planes 2:1; MCY planes zero-run coded):

| Share of MCY tile-planes that are all zero | Ratio at 96-bit |
|---|---|
| 50% (colour-heavy XCD-LED content) | 2.65:1 |
| **80% (planning figure for the desktop)** | **3.29:1** |
| 90% | 3.58:1 |
| 100% (plain RGB content) | 3.92:1 |

- **Must come true.** The 80% figure is my estimate. It needs a measurement on real Puretone-encoded desktop frames.
- **Precedent.** Per-plane and constant-colour tile coding in AFBC and in GPU delta colour compression; zero-run coding is standard in lossless image codecs.

## Lever 2: fewer pJ per layer-pixel

- **Model** (my estimate): 6 pJ fixed (fetch, decompress, pipe) plus 1.5 pJ per channel actually blended. With 6 channels that is V1's 15 pJ.
- **Skip zero channels.** Blend math is skipped on channels whose tile-plane is zero. That averages about 3.6 active channels, or **11.4 pJ**.
- **Opaque tiles.** An opaque tile is copied, not blended (about 4 pJ). The layers beneath it are **not fetched at all** (per-tile occlusion).
- **Zero-alpha tiles.** Skipped entirely.
- **Precedent.** Hidden-surface removal in tile-based GPUs; display-engine plane culling.

## Lever 3: active tiles held in Kache

In a full redraw every tile is active, so the read set is what has to fit in Kache. Two Kache budgets are shown: 1 GB (25% of a 4 GB part) and 2.5 GB.

## Result: full redraw, 16384×9600 at 60 Hz, 96-bit layers

| Case | Ratio | Read | Kache 1 GB | Kache 2.5 GB |
|---|---|---|---|---|
| Round 3 baseline (2:1, 15 pJ, all in Kache) | 2:1 | 226 GB/s | — | 1.30 W |
| **Desktop full redraw**: 4 layers, opaque and zero-alpha tiles skipped (1.6 layers read on average) | 3.29:1 | 55 GB/s | **0.29 W** | **0.29 W** |
| **Strict worst**: 4 translucent full-screen layers, MCY 80% zero | 3.29:1 | 138 GB/s | 1.75 W | **0.88 W** |
| Strict worst, colour-heavy (MCY 50% zero) | 2.65:1 | 171 GB/s | 2.28 W | 1.27 W |

Link to the Display tile: 9 mW in every case.

- **What holds.**
  - A desktop full redraw at V1's size and depth is **0.29 W**, well under 1 W, with only about 0.9 GB of Kache.
  - The strict worst case also holds (**0.88 W**) when 2DKR can hold about 2.3 GB of Kache, which is 58% of a 4 GB part.
- **What does not hold.**
  - The strict worst with only 1 GB of Kache: 1.75 W.
  - Colour-heavy strict worst: 1.27 W even with 2.5 GB.
  - Both need four translucent full-screen 16K layers in which every pixel changes every frame. On the desktop path that case has no real workload. Full-screen video and games go through the Display tile's direct-scanout planes.
- **Recommendation.** State V1's "under 1 W" against the desktop full redraw (0.29 W) and against realistic damage (round 3: 0.13–0.95 W). The strict worst stays in the notes with its conditions, at 0.88 W with 2.3 GB of Kache.
- **Must come true.**
  - Puretone sparsity is at least 80% on desktop content.
  - HWTD lets 2DKR's read set claim Kache dynamically: up to about 2.3 GB on a 16K X9 during a full redraw, and about 0.9 GB for a desktop full redraw.
  - The opaque and zero-alpha classification is stored per tile at compression time, so it costs no extra reads.

## Area

- Per-plane zero flags, per-tile opacity classes and occlusion are estimated at under 0.2 mm², inside the 15% overhead.
- Area stays as in rounds 2–3: 10.8 mm² is the V1-equivalent size, then about 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 cores.

## V1 conflicts recorded (v1-conflicts.md)

- **A10.** The Display page gives 16384×9600. The SKU generator gives 15360×9600.
- **A11.** The Display page describes RGB + C + Y as "a 5-channel display". The XCD-LED page describes 6-primary RGBMCY. The Display page's "32-bit precision" per R, G and B does not fit inside its own 96-bit total.
