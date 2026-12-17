# 2D Kanvas V2 round 3: 16K residency and ZAM-backed power with damage tracking

> **File status (round 18 audit, Dec 17):** Superseded for power by round 6 (measured frames, strict worst 0.85 W with 1 GB Kache). Kache residency (X6) still holds.

Status: **Proposed, awaiting Francis.** Script: `round-3-calc.py` (same energy inputs as round 2: ZAM 1.8 pJ/bit, Kache 0.4 pJ/bit, logic 15 pJ per layer-px, link 9.7 fJ/bit).

## 1. V1 Kache capacity vs the 16K residency need

- **V1 Kache per family** (`Intel/Eventide/SKU/skus.json`, `cache.bllcGB`): Core 500 0.5–3 GB · Core i500 1–4 GB · Core Ultra 500 2–4 GB · Xeon 500 3–4 GB · Atom and Atom Ultra none.
- **V1 16K-capable SKUs.** The generator (`eventide-sku-model.js`: `maxResW = gpuTiles >= 4 ? 15360`) gives 16K to three SKU pages: X9-599HKX (4 GB Kache), X9-597HX (4 GB) and U7-575HX (3 GB). Two things to note:
  - V1's 16K is **15360 × 9600** (16:10, up to 1,200 Hz), not 15360 × 8640. That is 11% more pixels than round 2 used.
  - U7-575HX getting 16K means it has `gpuTiles >= 4`. Core Ultra is up to ×1 E1080 in V1. This is a V1 inconsistency, noted here and not fixed.
- **Full residency need** at 15360 × 9600, 4 layers, 8 B/px, 2:1 is **2.36 GB**. That is 59% of a 4 GB Kache and 79% of a 3 GB one. It fits on paper, but it is too large a share of a cache every tile uses.
- **Verdict.** Kache is too small for full residency in practice, so 16K uses the fallback route below. 4K and 8K keep full residency: 0.13 GB at 4K and about 0.6 GB at 8K.
- **Round 2 correction at 15360 × 9600.** The worst full redraw from Kache becomes 0.99 W at 16K60 (round 2 had 0.89 W at 15360 × 8640). It is still just under 1 W, but full residency is no longer the plan for 16K.

## 2. Fallback route (16K, and any part short of Kache)

1. **Only active tiles stay resident in Kache.** These are layer tiles damaged within the last few frames, tracked by K1. At a 5–10% change rate with a short history, that is about 20% of tiles, roughly 0.5 GB at 16K (12–16% of Kache). Everything else lives in ZAM.
2. **CRC-unchanged tiles come from the last scan-out, not from the layers.**
   - On panels with Panel Replay selective update, unchanged tiles are neither read nor sent; the panel keeps them.
   - On panels that need a full scan every refresh, 2DKR keeps a compressed copy of each composed output tile (written once, when the tile is composed) and streams unchanged tiles from that copy. The layers under them are never re-read.
   - The copy is 0.59 GB at 3:1. It lives in ZAM, or in Kache where there is room.
3. **Static layers get deeper lossless compression.** A layer tile unchanged for N frames is re-encoded in the background with a stronger lossless codec (planning figure 3:1, against 2:1 for active tiles). Static residency in ZAM drops from 2.36 GB to 1.57 GB, and a tile pays this only once.

Precedent: Arm Transaction Elimination (CRC-skipped tiles), eDP Panel Replay selective update, and AFBC-style lossless framebuffer compression.

## 3. ZAM-backed worst-case watts with K1 (4 layers)

Two panel cases:

- **A:** the panel supports Panel Replay selective update.
- **B:** the panel needs a full scan every refresh, and the last-scan-out copy is used.

"All-ZAM" means nothing is held in Kache, which is the worst case.

| Target | Damage per frame | Layer reads | A: Panel Replay | B: full scan, copy in Kache | B: all-ZAM |
|---|---|---|---|---|---|
| 16K60 (15360 × 9600) | 5% | 7.1 GB/s | 0.13 W | 0.27 W | **0.66 W** |
| 16K60 (15360 × 9600) | 10% | 14.2 GB/s | 0.26 W | 0.39 W | **0.79 W** |
| 16K60 (15360 × 9600) | 100% | 141.6 GB/s | 2.58 W | 2.69 W | 3.09 W |
| 4K 1,000 Hz | 5% | 6.6 GB/s | 0.12 W | 0.25 W | **0.62 W** |
| 4K 1,000 Hz | 10% | 13.3 GB/s | 0.24 W | 0.37 W | **0.74 W** |
| 4K 1,000 Hz | 100% | 132.7 GB/s | 2.42 W | 2.52 W | 2.89 W |

- **Full-scan overhead.** In case B the unchanged composed tiles add about 33–35 GB/s of reads plus write-once traffic. That is what separates B from A.
- **Result.**
  - At a realistic desktop change rate of 5–10% of tiles per frame, **V1's "under 1 W" holds with everything in ZAM**: 0.62–0.79 W even on a panel without Panel Replay.
  - With Panel Replay it is 0.12–0.26 W.
  - The full-redraw-from-ZAM case (2.4–3.1 W) is still the stated worst case. It needs every pixel of a 16K or 4K-1000 desktop to change every frame, which on the desktop path mostly means full-screen video or games. Those go through the Display tile's direct-scanout planes, not 2DKR.
- **Must come true.**
  - Desktop change rates stay near 5–10% (typing, scrolling via K7 offsets, notifications).
  - The 3:1 static figure holds for UI content.
  - The last-scan-out copy needs no more than 0.6 GB of ZAM.

## 3b. At V1's other 16K size and colour depth (re-read, Dec 17)

| Case | Full redraw from Kache at 2:1 | 10% damage, all-ZAM |
|---|---|---|
| 16384×9600, 8 B/px | 1.06 W | 0.84 W |
| 16384×9600, 12 B/px (V1 96-bit) | 1.30 W | 0.95 W |
| 15360×9600, 12 B/px | 1.22 W | 0.89 W |
| 4K1000, 12 B/px | 1.14 W | 0.84 W |

Under 1 W holds at realistic damage for every V1 size and depth. A full redraw at V1 depth goes over 1 W.

## 4. Area

Unchanged from round 2:

- **10.8 mm² is the V1-equivalent size** (V1 parts, floorplan).
- V2 size scales with core count: about 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 cores.
- The fallback route adds a tile-age table and a background re-encoder. Estimated at under 0.3 mm², inside the 15% overhead.
