# 2D Kanvas V2 round 11: vector engines vs area, page-load energy

Status: everything here is **Proposed**. Script: `round-11-calc.py`. Glyph counts are measured (`measure/glyphs.json.gz`).

## 1. How many vector engines (K2)

Each engine is **1.2 mm² at 14A-E** (round 2 area table; range 1.0–1.5). Per-pixel energy is the same at any engine count. Idle engines are HWTD power-gated, so the extra cost is **area only**.

Worst case is a **full-screen vector redraw every frame**, for example a full-screen SVG or canvas animation:

| Engines | Area | 4K240 | 8K120 | 16K60 (16384 × 9600) |
|---|---|---|---|---|
| 1 | 1.2 mm² | 0.83 ms (20% of frame) | 3.32 ms (40%) | 15.7 ms (**94%**) |
| 2 | 2.4 mm² | 0.41 ms (10%) | 1.66 ms (20%) | 7.86 ms (47%) |
| 4 | 4.8 mm² | 0.21 ms (5%) | 0.83 ms (10%) | 3.93 ms (24%) |

**Recommendation.** This keeps round 2's one engine per 4 Kanvas Cores:
- **1 engine** on 1–2-core parts (up to 8K), which have 60% headroom at 8K120.
- **2 engines** on 8-core 16K parts, since one engine at 94% of a 16K60 frame leaves no margin for anything else.
- **4 engines** on X9 (16 cores), to cover several panels or 16K at higher rates.

At 4.8 mm², four engines are 7% of the 66 mm² X9 tile. Everyday UI paths are small and limited by damage. Round 10 shows a button takes 3.4 µs, so extra engines only matter for full-screen vector content.

## 2. Browser page load: first byte to final pixel

**What is counted.** Only the display work: glyph raster and blits, fills and paths, image blits, composition of the progressive paints, and the unit's awake floor. Network, parsing, style, layout, JavaScript, shaping and image decode are left out. They are the same on both paths and run on the CPU and media engine.

**Assumptions** (same for both paths):
- 4K screen, with the first screen plus one screen of raster-ahead margin rendered (Chromium-style).
- Overdraw 2×, images covering 30% of the area, 4 layers.
- 8 progressive paints at 50% damage, inside a 1.5 s load window.
- Glyph counts measured for those two screens on each of 13 real pages: 284–4,958 glyphs, 184–1,222 of them unique.

**Per-unit energy.** 2DKR figures come from rounds 6, 7 and 10. Druid's are a model: raster ~100 pJ/px (round 10), image sample and write ~50 pJ/px, composition ~142 pJ/layer-px (round 6), and the V1 "3W sustained active floor".

| Component (mean page) | 2DKR | Druid |
|---|---|---|
| Text: new glyphs + glyph draws | ~0.01 mJ | ~0.1 mJ |
| Fills and paths (2 screens × 2 overdraw) | 0.14 mJ | 3.3 mJ |
| Image blits | 0.015 mJ | 0.25 mJ |
| Composition, 8 paints | 1.99 mJ (0.74 with L5) | 18.8 mJ |
| **Dynamic total** | **2.15 mJ** | **22.5 mJ (10×)** |
| Awake floor over 1.5 s | 120 mJ on 14A-E (≈ 45 mJ with the Q5 06E split) | 4,500 mJ |
| **Total, first byte → final pixel** | **122 mJ** (≈ 47 mJ split) | **4,523 mJ (37×)** |

What it says:
- The **per-pixel work is 10× cheaper** on 2DKR. Even so, both dynamic totals are a few millijoules.
- **The awake floor decides the result.** Druid kept awake for the 1.5 s load costs 4.5 J, against 0.12 J for 2DKR on 14A-E and about 0.05 J with the Q5 split. That is **37× less**, or about 95× with the split.
- **Text barely matters.** The measured glyph counts change the total by less than 1% from page to page. Glyph work is microjoules; composition and the floor are what count. This is why the per-page totals come out nearly identical.
- A fairer best case for Druid is to gate it between paints, which leaves only dynamic energy (22.5 mJ) plus wake costs. 2DKR is still 10× lower there, and it needs no wake/sleep cycling to get its number.

**What must come true.** Browsers send their raster and composition to 2DKR (K10: Skia/Viz routing). Pages that use WebGL or WebGPU still go to Druid or Elementalist by design (V1 routing: Direct3D/Vulkan → Arc). Only the 2D content is counted here.
