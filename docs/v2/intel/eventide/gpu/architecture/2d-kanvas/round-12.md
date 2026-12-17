# 2D Kanvas V2 round 12: fair baselines (Druid cut per frame, V1 2DKR), sub-1 ms typing at 1,000 Hz

> **File status (round 18 audit, Dec 17):** Superseded figures: desktop day is now 0.046 / 0.83 Wh at 4K / 16K (round 17; 9.5× / 9.2× vs Druid compositor only, 4.8× / 4.7× system). The retained part is now 0.26 mW, not 5 mW (round 13). Page load is now 1.06 mJ (round 13). The fair-baseline method (Druid cut and woken per frame) still holds.

Status: everything here is **Proposed**. Script: `round-12-calc.py`.

**Rule (Francis, Dec 17, verbatim):** "Also druid does NOT have to stay awake. Again. It can shut off when no 3d acceleration is needed." HWTD power-cuts Druid whenever no 3D work is queued. So every earlier "Druid awake floor" baseline is removed: the 24 Wh desktop day (round 7), the 4.5 J page load (round 11), and the 3 W / ≥ 5 W floors (rounds 6–7). The same rule applies to 2DKR, which HWTD also gates between frames. Its old fixed 0.08 W static is replaced by a small retained part.

## 1. Models (same work for every unit)

| | V2 2DKR | V1 2DKR | Druid, cut and woken per frame |
|---|---|---|---|
| Work per frame | Changed tiles only (K1), 5.6 pJ/layer-px with L5 | Whole frame on any change, ~25 pJ/layer-px (from V1 "~0.8W" peak at 16 layers 8K60) | Changed tiles, ~142 pJ/layer-px (round 6) |
| Awake while working | 0.08 W leakage for compose time at 10 G layer-px/s per core | same | V1 "3W sustained active floor" level for compose time at ~20 G layer-px/s (covers its dynamic) |
| Wake per frame | Rail recharge ≈ 20 nJ (16 mm², 3 nF/mm², 0.65 V); no context restore | same | **Druid's own figures** (Druid V2 D15): warm-cut wake ~104 ns, **~0.5 µJ per wake**, cut pays off for gaps over 2.5 µs |
| Always-on part | ≈ 5 mW retained (command ring, damage table, scan-counter link) on 14A-E; ≈ 2 mW on 06E (Q5 split) | ≈ 5 mW | **3.7 mW warm-cut residual** (D15; 1.7 mW deep, L2 retention 0.7 mW) |
| Memory and link | Same for all: layer reads from Kache, Panel Replay of damaged tiles. Druid also writes and reads back its composed output. | | |

Druid's wake and residual come from the Druid thread (D15). My own estimates (sensitivity in the script): 2DKR gated capacitance 1–5 nF/mm², Druid composition rate 10–40 G layer-px/s, 2DKR retained part 2–10 mW.

## 2. Desktop day, 8 hours (browse 3 h at 120 Hz / 8% damage, office 3 h at 40 Hz / 1%, video 2 h at 48 Hz / 50%)

| | Browse | Office | Video | **Day** | vs V2 |
|---|---|---|---|---|---|
| **4K V2 2DKR** | 13 mW | 5 mW | 21 mW | **0.10 Wh** | — |
| 4K V2 2DKR, Q5 split | 9 mW | 2 mW | 16 mW | **0.07 Wh** | — |
| 4K V1 2DKR | 214 mW | 57 mW | 68 mW | 0.95 Wh | 9.8× |
| 4K Druid, cut per frame | 61 mW | 6 mW | 116 mW | 0.43 Wh | **4.5×** |
| **16K V2 2DKR** | 159 mW | 10 mW | 306 mW | **1.12 Wh** | — |
| 16K V2 2DKR, Q5 split | 137 mW | 6 mW | 268 mW | **0.97 Wh** | — |
| 16K V1 2DKR | 3,964 mW | 996 mW | 1,206 mW | 17.3 Wh | 15.5× |
| 16K Druid, cut per frame | 1,097 mW | 39 mW | 2,139 mW | 7.69 Wh | **6.9×** |

What it says:
- **V2 2DKR is 4.5× (4K) to 6.9× (16K) lower than a Druid that HWTD cuts every frame.** It is 10–15× lower than V1 2DKR, mostly from K1 (changed tiles only) and L5.
- **Office at 4K is the one close case:** Druid 6 mW vs 2DKR 5 mW (2 mW with the Q5 split). At 1% damage and 40 Hz there is almost no work, so the always-on parts decide it: Druid's 3.7 mW residual against 2DKR's ≈ 5 mW retained part. That makes this the strongest argument yet for Q5's always-on 06E part.
- **Where Druid loses most:** browsing and video, where every frame has work. With D15 its wake is only 0.5 µJ, so the gap is almost all per-pixel work: 142 pJ against 5.6 pJ per layer-pixel.

## 3. Page load, first byte to final pixel (round 11 workload, 13 measured pages)

Every unit is gated per paint (8 paints over 1.5 s).

| | Work + wake | Always-on part over 1.5 s | **Total** | vs V2 |
|---|---|---|---|---|
| **V2 2DKR** | 3.21 mJ | 7.5 mJ | **10.7 mJ** | — |
| V2 2DKR, Q5 split | 1.38 mJ | 3.0 mJ | **4.4 mJ** | — |
| V1 2DKR | 8.92 mJ | 7.5 mJ | 16.4 mJ | 1.5× |
| Druid, cut per paint | 23.6 mJ | 5.5 mJ (3.7 mW residual) | 29.1 mJ | **2.7×** (6.6× vs split) |

- The work itself is **7× cheaper** on 2DKR (3.2 vs 23.6 mJ). Most of 2DKR's total is its retained part over the 1.5 s, which is why the Q5 split matters here too.
- These replace round 11's totals, which assumed Druid stayed awake.

## 4. Sub-1 ms chip-side typing at 1,000 Hz (beam racing)

Waterfall for one keystroke, mean case, 4K at 1,000 Hz:

| Step | µs | Running total |
|---|---|---|
| HID report into the I/O tile (8 kHz poll, mean wait) | 62.5 | 62.5 |
| Direct input path to the CPU: I/O tile → HWTD → LPE core, no OS stack (30–40 µs budget) | 35 | 97.5 |
| App handles the key and issues the glyph run (text-editor fast path, **assumed**) | 150 | 247.5 |
| Glyph from the cache (cold raster also ~0.05 µs) + 1 tile blend | 1 | 248.5 |
| Command to 2DKR over FOveros 2.0 + damage-group commit | 2 | 250.5 |
| Compose lead (band ahead of the beam) | 7.4 | 257.9 |
| Beam reaches the caret row: mean T/2 (round 9), lead-window miss 3.1% included in the worst case | 500 | **757.9** |

- **Mean 0.76 ms. Best 0.26 ms** (beam just above the caret row). **Worst 1.27 ms** (lead-window miss, one extra frame).
- **2DKR's own share is about 10 µs** (glyph, commit, lead). The rest is the poll, the input path, the app and the scan.
- **Sub-1 ms mean holds while the app's keystroke handling stays under about 390 µs.** The app time is the one assumption outside the chip's control. It needs a native editor fast path or the OS text-input service.
- Compared with round 8–9 (2.34 ms at 1,000 Hz), the gain comes from the 8 kHz poll (−0.44 ms), the direct input path replacing the 0.3 ms OS stack, and a 150 µs app instead of 1 ms.

**What must come true:**
- The I/O tile delivers key events to an LPE core in 30–40 µs without the OS input stack. That goes to the I/O thread as dependency X3b.
- The app commits one glyph run per key.
- The Display tile scan counter (X1, met) and on-demand scan start (X2) hold.

## 5. Vector raster vs a power-cut Druid (replaces round 10's ~20×)

This is per burst: one redraw of one shape, with each unit woken for it and cut after. Druid's costs come from D15:
- **Wake:** 0.5 µJ.
- **Shader warm:** I-cache and constants refill, about 1 µs at its 3 W active level, so 3 µJ. L2 stays retained in a warm cut.
- **Hold before re-cut:** about one wake's worth, by D15's 2.5 µs break-even.
- **Dynamic:** ~100 pJ/px (round 10 model).

2DKR's costs:
- **Wake:** rail recharge about 20 nJ.
- **Leakage while drawing:** 0.08 W.
- **Dynamic:** sparse-strip figures from round 10.

| Shape | Druid wake | warm | hold | dynamic | **Druid total** | 2DKR wake | leakage | dynamic | **2DKR total** | **Ratio** |
|---|---|---|---|---|---|---|---|---|---|---|
| Icon, 48 px | 0.50 | 3.00 | 0.50 | 0.18 | **4.18 µJ** | 0.020 | 0.010 | 0.010 | **0.039 µJ** | **106×** |
| Button 400 × 96 | 0.50 | 3.00 | 0.50 | 3.84 | **7.84 µJ** | 0.020 | 0.275 | 0.169 | **0.464 µJ** | **17×** |
| Card 1200 × 800 | 0.50 | 3.00 | 0.50 | 96.0 | **100 µJ** | 0.020 | 7.55 | 3.94 | **11.5 µJ** | **9×** |
| Full-screen 4K SVG | 0.50 | 3.00 | 0.50 | 829 | **833 µJ** | 0.020 | 65.7 | 33.2 | **98.9 µJ** | **8×** |

- **Small, frequent UI redraws (icons, buttons, a spinner) are where 2DKR wins by 17–106×.** There, Druid's fixed cost of waking and warming its shaders outweighs the drawing itself.
- **Large vector content comes out about 8–9×.** That is lower than round 10's 19–25×, because 2DKR's own leakage while it draws (0.08 W for 0.8 ms on a full screen) is now counted. With the Q5 06E split, that leakage falls by 61%.
- The shader-warm figure is my estimate. D15 gives wake and residual only.

## 6. Glyph cache: corpus, stress cases, sizing for ≥ 95%

**Corpus** (all captured here with Playwright at 1920 × 1080 × 2, every visible non-space glyph):
- **13 real pages:** 6 NewGen (Eventide hub, 2DKanvas, Display, XCD-LED, SKU X9, home), BBC News, Hacker News, MDN CSS, python.org, arXiv cs.GR list, apple.com, nasa.gov. Data in `measure/glyphs.json.gz`.
- **Stress, CJK-heavy:** people.com.cn (Chinese), Yahoo! Japan News, asahi.com (Japanese), naver.com (Korean). Data in `measure/glyphs-cjk.json.gz`. Wikipedia and NHK did not load from here.
- **Stress, code editor with ligatures:** two real source files from this repo, `generate-eventide-skus.js` and `eventide-sku-model.js`, shaped with HarfBuzz in **JetBrains Mono with `calt` ligatures on** at 14 px × 2. Ligatures such as `=>`, `!=` and `===` become their own glyph IDs, so the cache is keyed on glyph ID, not character.

**Method.** The cache is keyed on font, size, glyph and subpixel phase, with LRU eviction by bytes (4.6 KB per glyph-phase at 14 pt × 2, scaled by area). Each page is drawn top to bottom, then scrolled back up. Two hit rates:
- **Cold:** the first pass. Every new glyph is a compulsory miss, so no cache size can beat 1 − unique/total.
- **Steady:** the second pass. This is the hit rate the cache size controls.

| Page | Glyphs | Unique | Cold (max possible) | Working set | Steady hit, 1 MB | 2 MB | 4 MB | 8 MB | 16 MB |
|---|---|---|---|---|---|---|---|---|---|
| NewGen Eventide hub | 43,794 | 5,693 | 87.0% | 21.5 MB | 71.2% | 76.6% | 83.5% | 90.8% | **95.8%** |
| NewGen 2DKanvas | 4,957 | 1,153 | 76.7% | 5.2 MB | 76.3% | 90.1% | 98.7% | 100% | 100% |
| NewGen Display | 7,222 | 1,668 | 76.9% | 8.3 MB | 66.5% | 76.4% | 88.7% | 99.3% | 100% |
| NewGen XCD-LED | 14,055 | 1,670 | 88.1% | 8.1 MB | 80.6% | 87.3% | 95.3% | 99.8% | 100% |
| NewGen SKU X9 | 3,652 | 1,270 | 65.2% | 3.7 MB | 79.3% | 96.1% | 100% | 100% | 100% |
| NewGen home | 25,285 | 3,615 | 85.7% | 14.3 MB | 76.6% | 86.0% | 89.7% | 94.1% | 100% |
| BBC News | 7,083 | 973 | 86.3% | 3.6 MB | 79.1% | 91.2% | 100% | 100% | 100% |
| Hacker News | 2,918 | 472 | 83.8% | 0.8 MB | 100% | 100% | 100% | 100% | 100% |
| MDN CSS | 23,756 | 536 | 97.7% | 2.7 MB | 98.5% | 99.6% | 100% | 100% | 100% |
| python.org | 3,249 | 1,103 | 66.1% | 3.9 MB | 72.7% | 85.6% | 100% | 100% | 100% |
| arXiv list | 14,059 | 1,180 | 91.6% | 3.1 MB | 81.2% | 96.1% | 100% | 100% | 100% |
| apple.com | 4,730 | 788 | 83.3% | 5.5 MB | 89.2% | 93.5% | 97.2% | 100% | 100% |
| nasa.gov | 3,022 | 1,340 | **55.7%** (worst of 13) | 9.3 MB | 58.4% | 63.0% | 75.9% | 97.8% | 100% |
| **CJK** people.com.cn | 5,166 | 3,132 | 39.4% | 12.4 MB | 33.2% | 44.0% | 57.9% | 78.8% | **100%** |
| **CJK** Yahoo! Japan | 5,346 | 2,639 | 50.6% | 7.1 MB | 43.5% | 62.3% | 79.0% | 100% | 100% |
| **CJK** asahi.com | 8,183 | 3,887 | 52.5% | 10.6 MB | 43.6% | 54.1% | 67.8% | 87.2% | **100%** |
| **CJK** naver.com | 1,988 | 1,393 | **29.9%** (worst overall) | 3.8 MB | 41.9% | 64.2% | 100% | 100% | 100% |
| **Code** generate-eventide-skus.js | 52,139 | 462 | 99.1% | 2.1 MB | 93.9% | 100% | 100% | 100% | 100% |
| **Code** eventide-sku-model.js | 26,063 | 394 | 98.5% | 1.8 MB | 94.4% | 100% | 100% | 100% | 100% |

**Sizing.**
- **A 16 MB glyph tier in Kache gives ≥ 95% steady-state hits on every page here, the worst included.** The worst cases are the Eventide hub (95.8%, held back by large hero text), people.com.cn and asahi.com (100%). 8 MB covers every page except the hub, people.com.cn and asahi.com. 16 MB is 0.4–3% of V1's 0.5–4 GB Kache. The 0.7 MB on-tile cache (round 7) stays as the hot tier for body text.
- **Code editors are easy:** under 500 unique glyph IDs even with ligatures, and 2 MB is enough.
- **CJK is the stress case.** Thousands of distinct characters push the cold hit rate down to 30–53%, but 16 MB holds them all.
- **No cache can lift the cold first load above its compulsory limit** (30% on naver.com). The cost of those misses is small, though: the worst CJK page has 3,887 new glyphs, about **0.19 ms and 9 µJ** to rasterise on one core. A miss costs 2.3 nJ against 1.5 nJ for a hit. So the cache mostly saves time, not energy.
