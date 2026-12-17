# 2D Kanvas V2 round 15: scrolling and window animation as Display planes, and the Block Max sideband

> **File status (round 18 audit, Dec 17):** Use the 5.6 pJ rows: Display confirmed its 0.5 pJ is blend-only (round 16 §4). Whole display path: round 16 §5.

All items are PROPOSED. Arithmetic: `round-15-calc.py` (run with `python3 -I`). Unit models are round 14's. New inputs are Display's plane cores (Display D3, D23: 0.5 pJ per pixel-plane blend, 1.0 T blends/s, about 0.8 mm²) and its plane fences (D40: 16 planes per output × 6 outputs = 96 fence slots).

**V1 framing kept.** V1 gives 2DKR "independently scrollable" layers. In this round 2DKR still owns each scrolled layer: it rasterises it, keeps it in Kache, and owns its motion curve (K7). What changes is where the layer is read out. The Display tile reads it as a plane at scan-out, at a moving origin, so 2DKR does not recompose the screen each frame. The point of the tile does not change.

## 1. Scroll as a Display plane

**How it works.**
- 2DKR rasterises the page into a **tall surface** in Kache: the visible screen plus one screen above and one below. That is 57 MB at round 14's conservative 5:1 compression, or 5.4 MB at round 6's measured median of 52.7:1.
- The surface is one Display plane. Each band, the plane core reads it starting at **origin + scroll offset**. The offset comes from K7's curve, which Display evaluates per plane (§4, ask 1). A fling re-aims the curve on each input event over the HWTD path (V1 < 100 ns).
- 2DKR only rasterises the strip that scrolls into the margin. It wakes about 10 times a second for a batch, and is power-cut the rest of the time.
- **Latching.** By default, the offset is latched once per frame. As an option, it is latched per band. Per band is the correct timing for a rolling-scan panel, because each row shows where the content is when that row lights. The shear across the screen is speed ÷ rate: 4.3 px at 1,000 Hz and 36 px at 120 Hz.

**Settled in round 16:** Display PR 624 confirms that D3's 0.5 pJ is blend-only, so the 5.6 pJ rows are the like-for-like ones (gains 1.0–1.9×; round 16 §4). **The open number: blend cost.** Display's plane core blends a pixel-plane for 0.5 pJ (D3). 2DKR's own figure is 5.6 pJ per layer-px. The plane path's gain depends mostly on which is right, so both are shown. The two tiles should settle on one number.

Setup: 4K, 4,320 px/s, page layer plus ~20% chrome, per screen scrolled (2,160 px). Druid + plane means Druid rasterises the strip and Display does the plane work.

| Compression | Rate | Blend | Round 14 (2DKR recomposes) | **Plane path** | Gain | 2DKR's own share per frame | Druid + plane |
|---|---|---|---|---|---|---|---|
| 5:1 | 1,000 Hz | 0.5 pJ | 80.0 mJ | **44.8 mJ** | 1.8× | 0.35 µJ (0.35 mW) | 45.8 mJ |
| 5:1 | 1,000 Hz | 5.6 pJ | 80.0 | 70.1 | 1.1× | 0.35 µJ | 71.2 |
| 5:1 | 120 Hz | 0.5 pJ | 9.6 | **5.5** | 1.7× | 2.9 µJ (0.35 mW) | 6.5 |
| 52.7:1 (measured) | 1,000 Hz | 0.5 pJ | 45.4 | **10.1** | 4.5× | 0.24 µJ | 11.2 |
| 52.7:1 | 1,000 Hz | 5.6 pJ | 45.4 | 35.5 | 1.3× | 0.24 µJ | 36.6 |
| 52.7:1 | 120 Hz | 0.5 pJ | 5.5 | **1.3** | 4.1× | 2.0 µJ | 2.4 |

**What this shows.**
- **Round 6's strip-only figure is now right for 2DKR's own power.** 2DKR spends 0.35 mW scrolling at 1,000 Hz, against round 6's 0.9 mW. The rasterising load is 16.6 Mpx/s, 0.17% of one Kanvas Core; even a hard 50,000 px/s fling is 1.9%. The surface never runs out (no checkerboarding).
- **The system still moves every pixel.** Every panel pixel changes value, so the plane read from Kache, the link and the panel drive still cover the whole screen each frame. The panel drive is the same in every path and is not in the table (373 µJ per 4K SDR frame on Display's agreed basis, PR 643; this line first used the retired 1 pJ figure).
- **The biggest lever is compression, not planes.** The plane read is most of what remains. At the measured 52.7:1, the plane path is 4.5× under round 14 at 1,000 Hz.
- **Honest consequence: on scroll, 2DKR and Druid end up close.** Once Display reads the plane, the compositor's work mostly disappears, whichever unit it is. Druid + plane is 1.0–1.8× above 2DKR + plane (most at 120 Hz with good compression, where Druid's strip rasterising and wakes show). Round 14's 14× holds only against Druid composing the screen. The plane path is better for the whole chip. 2DKR's advantage on scroll is its rasterising and its cheap wake.

## 2. Sticky headers and fixed elements

Each one is its own plane, so the scroll surface underneath never has to be redrawn around them.

| Plane | Count | How it moves |
|---|---|---|
| Desktop / wallpaper | 1 | static |
| Taskbar | 1 | static |
| Browser chrome (tabs, toolbar) | 1 | static |
| Page scroll surface | 1 | origin = scroll offset |
| Nested scrollers (code block, side panel, map) | 2 | own offset each |
| Sticky header | 1 | origin = max(pin line, content position), evaluated per band, so it scrolls with the page and then pins |
| Fixed elements (floating button, cookie bar, chat bubble) | 2 | static over a moving plane; read every frame but small |
| Cursor (D35) | 1 | cursor path |
| Trusted top plane (D31) | 1 | static |
| **Total** | **11 of 16** | |

A page with more fixed or sticky elements than this has the extras flattened into the scroll surface, as today.

## 3. Exposé and Snap as scaled planes

**Scaler.** Display's D37 LUT stage changes colour, not geometry, so scaling is a new ask (§4, ask 2).
- To keep it small, 2DKR builds each window's **½ and ¼ MIP levels** once, at the start of the animation (+33% storage, about 21 µJ for 8 windows).
- The Display plane core then picks the nearest MIP level and filters it bilinearly. That needs only 2 line buffers per plane: 90 KB per plane. 8 scalable planes on the internal output come to **0.70 MB, 0.15 mm²** at Display's D24 density.
- 2DKR also renders the blurred, dimmed background (K3) once at the start. During the animation 2DKR is power-cut.

**Exposé** (8 windows, 250 ms). It uses 12 of 16 planes: 8 windows + background + taskbar + cursor + trusted plane. With more than about 12 windows, the extras are flattened in groups (L3), as in round 14.

| Compression | Rate | Round 14 | Plane, 0.5 pJ blend | Plane, 5.6 pJ blend |
|---|---|---|---|---|
| 5:1 | 1,000 Hz | 71.3 mJ | **37.9 mJ (1.9×)** | 55.9 mJ (1.3×) |
| 5:1 | 120 Hz | 9.0 | **4.6 (1.9×)** | 6.8 (1.3×) |
| 52.7:1 | 1,000 Hz | 46.8 | **8.3 (5.6×)** | 26.3 (1.8×) |
| 52.7:1 | 120 Hz | 6.0 | **1.1 (5.7×)** | 3.2 (1.9×) |

**Snap** (one window, 200 ms). It uses 2 planes, the window and the background behind it.

| Compression | Rate | Round 14 | Plane, 0.5 pJ | Plane, 5.6 pJ |
|---|---|---|---|---|
| 5:1 | 1,000 Hz | 40.5 mJ | **27.1 mJ (1.5×)** | 39.8 (1.0×) |
| 5:1 | 120 Hz | 4.9 | **3.3 (1.5×)** | 4.8 (1.0×) |
| 52.7:1 | 1,000 Hz | 23.2 | **5.5 (4.2×)** | 18.2 (1.3×) |
| 52.7:1 | 120 Hz | 2.8 | **0.66 (4.2×)** | 2.2 (1.3×) |

## 4. Asks to the Display tile (cross-tile item X7)

1. **Per-plane scan-out origin, read per band, with a curve evaluator.** One cubic curve (K7's format) per plane, evaluated at each band start. A fling re-aims it over the HWTD path. Fallback: the 2DKR always-on micro-core (round 13, 0.05 mW) writes the origin registers each band.
2. **Bilinear scaler on MIP planes.** 8 scalable planes on the internal output, 0.70 MB of line buffers, 0.15 mm².
3. **One blend cost for both tiles.** 0.5 pJ (Display D3) or 5.6 pJ (2DKR) per pixel-plane. It changes every gain in this round by up to 4×.
4. **Plane counts.** Scroll needs 11 and Exposé needs 12 of D3's 16 planes per output. That fits, and D40's 96 fence slots are unchanged. Nothing more is needed.

## 5. Block Max sideband (Display PR 602 round 7): accepted, almost free

Display asks for one 16-bit maximum per 64 × 75 block, handed over with each D40 plane fence and sent only for damaged blocks. It lets the Display tile know a frame's highlights before it scans, for zone hints and the peak power budget.

| Output | Blocks | Per full plane | At 1,000 Hz, full damage | Link energy (FOveros 2.0, V1 0.08 pJ/bit) |
|---|---|---|---|---|
| 4K | 1,740 | 3.4 KB | 27.8 Mbit/s | 2.2 µW |
| 16K | 32,768 | 64 KB | 524 Mbit/s | 42 µW |

**Where 2DKR gets the value.**
- 2DKR's lossless Puretone codec (round 6) stores each tile as a small palette of tones. A block's maximum is the largest palette entry, taken while the tile is encoded, so it costs a few compares per tile.
- 2DKR defines the value as the **largest linear drive level of any of the six primaries** in the block. That is what a zone backlight has to reach.
- Tiles that don't compress (photos, noise) are compared pixel by pixel as they are written: 6 compares per pixel at about 0.02 pJ. That is 19 µJ for a full 16K plane, 2.1% of composing it. It is the upper limit.

**Moving and scaled planes.**
- A scrolled plane's blocks are stored in surface space. When the offset isn't a multiple of 75 rows, a screen block overlaps two surface blocks, and Display takes the larger of the two. That is still an upper bound.
- For scaled planes (Exposé, Snap), 2DKR keeps a max-pyramid of the block maxima (+⅓; 85 KB at 16K), so Display reads one value per block at any scale.
- **One limit Display must handle:** a normal "over" blend never exceeds its brightest input, so the per-zone maximum is a safe bound. Additive blend modes can, so for those Display must add the values instead of taking the larger.
