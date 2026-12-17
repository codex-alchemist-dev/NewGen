# 2D Kanvas V2 round 10: vector rasteriser, glyph cache, multi-monitor, accessibility

> **File status (round 18 audit, Dec 17):** Glyph-cache and vector-engine results still hold. Page-load energy is superseded: rounds 12–13 give 2DKR 1.06 mJ vs Druid 28.0 mJ, compositor only.

Status: everything here is **Proposed**. Script: `round-10-calc.py`. Measurements: `measure/glyphs.js` (Playwright), `measure/glyphs.json.gz` (data), `measure/shape.py` (shaping timing).

**V1 check.** V1 lists "gamma-correct sub-pixel anti-aliasing" and a blitter that does "blend, scale and composite". The Display tile has "6 Simultaneous Displays", and "Any GPU handles any display". V1 says nothing about how vector paths are rasterised, how the glyph cache works, how scheduling runs across several outputs, or accessibility. So (a)–(d) add detail to V1 lines and change no V1 purpose. (a) refines K2. (b) refines the round-7 glyph cache.

## (a) Hardware vector rasteriser: sparse strips (refines K2)

**How.** It follows the sparse-strip approach in Vello and the tile approach in Pathfinder, built as fixed-function units with no shaders:
1. **Flattener.** Béziers become lines under an error bound, 1 segment per clock.
2. **Tiler.** Segments are binned into 4 × 4 tiles in 4-px-tall strips and sorted by position.
3. **Coverage unit.** Only boundary tiles get exact analytic area coverage (trapezoid area per pixel, non-zero or even-odd winding), 4 px per clock.
4. **Span fill.** Each tile's winding count (the backdrop) turns interior runs into solid spans. They go straight to the blend units at 8 px per clock, with no coverage work.

Output feeds the normal blend path, so paths, gradients and clips compose like any other layer content. This serves SVG, canvas 2D, and UI shapes such as rounded rects, icons and borders.

**Figures** (one engine at 1.25 GHz: 5 G boundary px/s, 10 G span px/s, 1.25 G segments/s):

| Shape (device px) | Boundary share | HW energy | Time, 1 engine | GPU compute raster on Druid | HW advantage |
|---|---|---|---|---|---|
| Icon circle, 48 px | 33% | 5.3 pJ/px | 0.12 µs | ~100 pJ/px | 19× |
| Rounded-rect button 400 × 96 | 10% | 4.4 pJ/px | 3.4 µs | ~100 pJ/px | 23× |
| Card 1200 × 800 | 2% | 4.1 pJ/px | 94 µs | ~100 pJ/px | 25× |
| Full-screen 4K SVG | 1% | 4.0 pJ/px | 0.82 ms | ~100 pJ/px | 25× |

GPU figure: a Vello-style compute pipeline needs about 50 shader ops per output pixel across its flatten, bin, coarse and fine stages. At 1.28 pJ per op that is 64 pJ (V1 Druid: 22 W at 17.2 TFLOPS). Tile and output traffic through L2 adds about 36 pJ. Elementalist comes out about 10% higher. This is a model, not a measurement.

**Honest comparison.** A GPU has far more raw raster throughput. Druid's 17.2 TFLOPS is about 340 G px/s at 50 ops/px, against 5–10 G px/s for one engine. 2DKR's advantage is not speed. It is **19–25× less energy per pixel**, and no 3 W GPU floor kept awake to draw an icon (round 7). UI paths are small and damage-limited, so one engine is more than enough: a 4K full-screen redraw takes 0.83 ms on one engine and 0.21 ms on X9's four.

**What must come true.** Flattening error under 0.1 px is enough to match software references (Skia, Vello CPU) pixel for pixel at 8-bit. Very complex paths (> 1 M segments) are split by the driver.

## (b) Glyph rendering into the subpixel cache

**Rasteriser choice.**
- **Analytic outline rasterisation for text up to 48 CSS px.** It is exact and has sharp corners. Each glyph is rendered at its real size and subpixel phase, with one coverage sample per panel subpixel. This reuses the (a) coverage unit with a glyph front end, at ~50 ns and ~2.3 nJ per glyph (round 6).
- **MSDF (multi-channel signed distance field) for text above 48 px and for zoom animations.** One 64 × 64 × 3 B field (12 KB) per glyph serves every size and phase. MSDF rounds very small text and thin strokes, which is why it is only used for large sizes.

**Measured hit rates.** The data covers every visible glyph on 13 real pages (6 NewGen, 7 public sites), 157,782 glyphs at 1920 × 1080 × 2. The cache key is font, weight, style, size, character and subpixel phase (4 phases, all used about equally).

| Page | Glyphs | Unique | Page hit rate | 1st screen glyphs | 1st screen unique | Cold raster, 1 core | Working set (analytic) | With MSDF > 48 px |
|---|---|---|---|---|---|---|---|---|
| NewGen Eventide hub | 43,794 | 5,693 | 87.0% | 1,715 | 660 | 33 µs | 22.0 MB | 13.5 MB |
| NewGen 2DKanvas | 4,957 | 1,153 | 76.7% | 385 | 255 | 13 µs | 5.4 MB | 3.4 MB |
| NewGen Display | 7,222 | 1,668 | 76.9% | 336 | 229 | 11 µs | 8.5 MB | 7.2 MB |
| NewGen XCD-LED | 14,055 | 1,670 | 88.1% | 260 | 126 | 6 µs | 8.3 MB | 6.5 MB |
| NewGen SKU X9 | 3,652 | 1,270 | 65.2% | 380 | 284 | 14 µs | 3.7 MB | 2.6 MB |
| NewGen home | 25,285 | 3,615 | 85.7% | 316 | 152 | 8 µs | 14.6 MB | 14.2 MB |
| BBC News | 7,083 | 973 | 86.3% | 210 | 148 | 7 µs | 3.7 MB | 3.7 MB |
| Hacker News | 2,918 | 472 | 83.8% | 1,361 | 350 | 18 µs | 0.9 MB | 0.9 MB |
| MDN CSS | 23,756 | 536 | 97.7% | 1,145 | 245 | 12 µs | 2.7 MB | 2.7 MB |
| python.org | 3,249 | 1,103 | 66.1% | 470 | 258 | 13 µs | 4.0 MB | 4.0 MB |
| arXiv list | 14,059 | 1,180 | 91.6% | 715 | 434 | 22 µs | 3.2 MB | 3.2 MB |
| apple.com | 4,730 | 788 | 83.3% | 109 | 83 | 4 µs | 5.6 MB | 4.0 MB |
| nasa.gov | 3,022 | 1,340 | 55.7% | 291 | 147 | 7 µs | 9.6 MB | 7.6 MB |
| **All** | **157,782** | | **86.4%** cold, **87.9%** warm across pages | | | | | |

What it says:
- **Within a page, 86% of glyph draws hit the cache** on first load (56–98%). After a glyph is first drawn, redraws from scrolling, typing and animation hit 100% until the font or size changes.
- **Cold start is tiny.** The worst first screen has 660 new glyphs: **33 µs** on one core and **1.5 µJ**, well inside one 120 Hz frame.
- **Shaping is the real cold cost, and it stays on the CPU.** HarfBuzz measured here runs at 5.9–9.0 M glyphs/s on one 2.3 GHz cloud core, including Python overhead. The largest page shapes in 7.4 ms. The largest first screen shapes in **0.29 ms**.
- **Working sets live in Kache:** 0.9–22 MB per page. Large hero text dominates the biggest sets, and MSDF above 48 px cuts the Eventide hub from 22.0 to 13.5 MB. The 0.7 MB on-tile cache from round 7 holds the hot body-text set.

## (c) Multi-monitor: three panels, each on its own scan clock

Each output has its own scan clock from the Display tile (X1 counter per output), its own 16-line lead FIFO, and its own band deadlines. 2DKR schedules bands earliest-deadline-first and partitions cores per output. K1 already spreads one band's tiles across cores, so a large output can use more than one core.

Worst case: **every pixel on all three panels changing every frame**, 4 layers each.

| Panel | Full-redraw load | Band period | Band work, 1 core | Utilisation | Cores |
|---|---|---|---|---|---|
| Internal 4K, 240 Hz | 8.0 G layer-px/s | 30.9 µs | 24.6 µs | 0.80 | 1 |
| External 8K, 120 Hz | 15.9 G | 30.9 µs | 49.2 µs | 1.59 | 2 (0.80 each) |
| External 4K, 60 Hz | 2.0 G | 123.5 µs | 24.6 µs | 0.20 | shares the 4th |
| **Total** | **25.9 G** (2.6 cores) | | | | **4 cores** |

- The scan clocks are independent, so band deadlines drift against each other and the worst coincidence is all three at once. Partitioning per output makes that harmless: no core serves two tight deadlines.
- **Typical desktop (8% damage): 0.21 cores, so one Kanvas Core runs all three panels.** HWTD wakes more cores only when the damage needs them (K8).
- **Buffers:** the lead FIFOs total 2.95 MB at 12 B/px, under the 3.15 MB already sized for one 16K output. No new SRAM.
- Each panel keeps its own refresh rate, VRR and Refresh On Demand. A static external monitor sits at 0 Hz while the internal panel scrolls at 240 Hz.

## (d) Accessibility as tile-offset and LUT operations

| Feature | How 2DKR does it | Added cost |
|---|---|---|
| **Full-screen zoom** | Each layer pipe already has an 8-tap polyphase scaler (round 7). Zoom becomes a per-layer scale plus offset at fetch, and panning is a K7 offset move. Text and paths routed to 2DKR (K10) are re-rasterised at the zoomed size, so they stay sharp rather than being upscaled bitmaps. MSDF covers smooth zoom animation. | +1.5 pJ/layer-px: **0.5 mW** typical, 6 mW full-redraw pan at 4K120 |
| **Lens magnifier** | One spare layer pipe recomposes the lens area from the source layers at the zoom factor. It follows the pointer through the cursor-plane input path (round 7), with sub-frame latency. | 600 × 400 lens, 4 layers, 120 Hz: **1.7 mW** |
| **Colour filters, invert, greyscale, colour-blindness filters** | The same per-layer 6 × 6 matrix and 1D LUT stage that does HDR tone-map (round 7), applied on the output. Filters act before the panel's Meridian Puretone mapping. | **0**: the stage already runs |
| **High contrast** | OS theme colours (app-level, as today) plus an optional output contrast curve in the same LUT | **0** |
| **Large cursor** | The cursor plane is 256 × 256 | **0** |
| **Reduced motion** | An OS flag clamps K7 animation curves (snap or crossfade instead of slide) in hardware | **0** |

Precedent: Windows Magnifier and Color filters, and macOS Zoom and colour filters, all of which run today in the GPU-composed desktop. On 2DKR they cost milliwatts or nothing, and they keep working with every 3D GPU powered off.

Sources: Vello sparse strips (https://skia.googlesource.com/external/github.com/linebender/vello/+/refs/heads/main/sparse_strips); HarfRust README on HarfBuzz shaping performance (https://raw.githubusercontent.com/harfbuzz/harfrust/main/README.md). Shaping speed measured here with uharfbuzz 0.57.
