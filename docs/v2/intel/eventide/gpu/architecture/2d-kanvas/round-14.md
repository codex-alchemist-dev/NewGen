# 2D Kanvas V2 round 14: video in a window, smooth scrolling at 1,000 Hz, window animations, echo at 240 Hz, retention source

> **File status (round 18 audit, Dec 17):** All ratios here are compositor only. Whole display path (panel link and SDR drive added, round 16 §5): scroll vs Druid is 3.4×. Scrolling as planes and with the Panel Scroll Store: rounds 15–16.

Status: everything here is **Proposed**. Script: `round-14-calc.py`. Unit models are the same as rounds 12–13:
- **2DKR:** gated per frame, retained part 0.26 mW, leakage only in the blocks that are powered.
- **Druid:** cut per frame, with its D15 wake and residual and its measured shader warm (PR 565).

**V1 check.** V1 routes "Video decode (H.266/AV1) → Media Engine (shared)", and its power table lists "120Hz scroll smoothing <0.5W". V1 layers are "independently scrollable". V1 does not give figures for video in a window, 1,000 Hz scroll or window animation. These add detail.

## 1. One hour of 4K YouTube in a window

**Setup:** 4K60 video, 10-bit 4:2:0, in a 2560 × 1440 window on a 4K panel running at 60 Hz (K8 matches the video cadence). The rest of the desktop is static. MFX decode is the same for every path and is not counted.

**2DKR path (zero copy).** A layer pipe reads the decoded frame straight from MFX's output buffer. It scales it to the window (8-tap polyphase), converts YUV to RGBMCY, blends any UI on top (controls, captions) and composes inline. Only the window's tiles are damaged (K1). Nothing is copied and no render target is written.

**Druid path.** Druid samples the video as a texture, converts and scales it in a shader, writes a render target, and the Display tile reads that back.

| Case | 2DKR | Druid composes | Ratio |
|---|---|---|---|
| Video only | 16.2 mW | 74.6 mW | 4.6× |
| Controls or captions over the video | 17.9 mW | 106 mW | 5.9× |
| **One hour, overlays shown 20% of the time** | **17 mWh** | **81 mWh** | **4.9×** |
| Same hour, Druid + Display-plane overlay (MPO) when nothing overlaps the video, Druid composing when UI shows | 17 mWh | 30 mWh | **1.8×** |

**Being honest about MPO.** When nothing covers the video, putting it on a Display tile plane (as Windows MPO does today) leaves the compositor almost idle. In that case 2DKR's edge is small. 2DKR still wins whenever anything overlaps the video (controls, captions, rounded corners, notifications), because it composes those inline instead of waking Druid. Overall it comes out 1.8× better than MPO.

**Most of the hour is the source read, not composition.** Reading each decoded 4K frame from ZAM costs 13.4 mW in every path. 2DKR's own share is only about 3 mW.

**Lever: decode into Kache.** MFX writes into a Kache ring of 3 × 15.5 MB 10-bit 4K frames instead of ZAM. That cuts the source read from 13.4 to 3.0 mW for every path.

| With the Kache ring | 2DKR | Druid composes | Druid + MPO |
|---|---|---|---|
| One hour | **6.1 mWh** | 70 mWh (**11.5×**) | 20 mWh (**3.2×**) |

## 2. Smooth scrolling: energy per scrolled screen

**Setup:** 4K, one screen is 2,160 px, scrolled at 4,320 px/s (a firm flick).

**Correction to round 6.** Round 6 gave "4K1000 at 4 px/frame 0.9 mW". That counted only the newly revealed strip. While a page scrolls, **every pixel on screen moves**, so the whole screen has to be recomposed and sent to the panel every frame. K7's offset move saves re-rasterising the content (text, paths). It does not save the recomposition or the link. The figures below include both. (Round 16 note: "the link" here is the 2DKR-to-Display hop over FOveros 2.0. The panel link and panel drive are outside these figures, as in every round; round 16 adds them.)

| Rate | Frames per screen | 2DKR per frame | **2DKR per screen** | Druid per frame | **Druid per screen** | Ratio |
|---|---|---|---|---|---|---|
| **1,000 Hz** | 500 | 160 µJ (160 mW) | **80 mJ** | 2,215 µJ (2.2 W) | **1,108 mJ** | **14×** |
| 120 Hz | 60 | 160 µJ (19 mW) | **9.6 mJ** | 2,215 µJ (266 mW) | **133 mJ** | **14×** |

- **The per-frame work is the same at any rate, so energy per screen scales with frame count.** At 1,000 Hz a screen costs 8× what it costs at 120 Hz. K8 lets HWTD pick the rate.
- **V1 check:** "120Hz scroll smoothing <0.5W". V2 does it in 19 mW.
- **Throughput:** a 4K 1,000 Hz scroll is 10 G layer-px/s, which **fills one Kanvas Core completely**. One-core parts can only just do it. Parts sold for 1,000 Hz panels need 2 cores (round 2 already puts 2 on 8K-capable parts).
- **Druid:** 2.2 W while scrolling at 1,000 Hz. It is composing for 50% of every frame, so cutting it between frames saves little.

## 3. Window animations

**Exposé-style overview.** 8 windows animate from their places into a grid over 250 ms, over a dimmed, blurred background (K3). K7 plays the animation curves in hardware, so the CPU does nothing per frame. Each window is its own layer, and the layer-pipe scaler shrinks it.

| Rate | Frames | Kanvas Cores | 2DKR per animation | Druid per animation | Ratio |
|---|---|---|---|---|---|
| 1,000 Hz | 250 | 2 | **71 mJ** (285 mW) | 766 mJ (3.1 W) | **11×** |
| 120 Hz | 30 | 1 | **9.0 mJ** (36 mW) | 92 mJ (368 mW) | **10×** |

**Window snap.** One half-screen window slides and scales into its slot over 200 ms. A scaled snapshot is used during the motion, and the app re-lays out once at the end (as macOS does).

| Rate | Frames | 2DKR | Druid | Ratio |
|---|---|---|---|---|
| 1,000 Hz | 200 | **40 mJ** (202 mW) | 489 mJ (2.4 W) | **12×** |
| 120 Hz | 24 | **4.9 mJ** (24 mW) | 59 mJ (294 mW) | **12×** |

- **Layer limit.** V1's 16 layer pipes let about 13 windows animate as their own layers, alongside the background, taskbar and cursor. With more windows, the extras are pre-flattened in groups (L3) for the length of the animation.
- **What must come true.** The OS hands 2DKR the animation (start and end rects, curve) rather than per-frame positions; DirectComposition and Core Animation already work this way. Window snapshots stay resident in Kache during the animation: 8 windows at about 4 MB compressed each is 32 MB.

## 4. Echo at 240 Hz: a wrong or missing glyph never reaches the panel

Two different misses matter here. They are handled separately.

**(a) Echo misprediction** (round 13: pair-aware echo wrong on 0.2–1.9% of keys).

**Fix: flag context-sensitive pairs once, at font install.** For each font, every pair of printable ASCII characters is shaped after every one-character left context. If any context changes the result (a ligature, a contextual alternate, or a position off by ≥ ¼ device px), that pair is flagged. Flagged keys skip the echo and wait for the app. This is `round-14-echo-flags.py`, run with HarfBuzz on the round-13 corpus.

| Font (corpus) | Pairs flagged | Keys echoed | Wrong among echoed | Wrong per key |
|---|---|---|---|---|
| Inter, kern + liga + calt (prose) | 2,177 of 8,930 (24.4%) | 74.3% | **0 of 2,972** | **0** |
| DejaVu Sans (prose) | 223 (2.5%) | 93.2% | **0 of 3,728** | **0** |
| JetBrains Mono, code ligatures (code) | 130 (1.5%) | 98.6% | **0 of 3,944** | **0** |

- Measured misses fall from 0.2–1.9% to **zero in 10,644 echoed keys** (95% upper bound ≈ 0.1% for Inter, 3/n).
- The cost is coverage: Inter echoes 74% of keys. The other 26% take the app path (0.29 ms instead of 0.14 ms), so Inter's mean is about **0.18 ms**. DejaVu and JetBrains Mono stay at ~0.15 ms.
- The flag table is ~1 KB per font (one bit per pair). It is built by the OS font service, not on chip.

**Deadline hold.** Even an unflagged echo is not shown early. 2DKR holds it until the latest moment it can still make the scan: beam arrival at the caret row minus the compose lead (7–31 µs). If the app's commit arrives first, the app's glyph is drawn and the echo is dropped. An echo can therefore only be seen if the beam reaches the row before the app commits. At 240 Hz (T = 4.17 ms) with a 0.39 ms app path that chance is at most 0.39 / 4.17 = **9.4%**. Multiplied by a measured echo error of 0 (bound 0.1%), a wrong echo shows on **fewer than 1 in 10,000 keys**, and then for one frame only (4.17 ms) before the app's commit replaces it.

**(b) Glyph-cache miss** (the glyph is not in the on-tile cache or the 16 MB Kache tier).

| Case | Service time | Budget | Share |
|---|---|---|---|
| One new glyph on a keypress (rasterise, ~50 ns) | 0.05 µs | Compose lead 7–31 µs | < 1% of the lead |
| Worst cold page, every glyph new (CJK, 3,887 glyphs, one core) | 0.19 ms | One 240 Hz frame, 4.17 ms | **4.6%** |
| Same page, 1,000 Hz frame | 0.19 ms | 1.0 ms | 19% |

- A keypress miss is served inside the compose lead, so the glyph is drawn in the same band. **A cache miss never shows as a missing or late glyph on the panel.**
- The worst cold page fits easily in one 240 Hz frame, and in one 1,000 Hz frame on a single core. It does not depend on the 95% steady hit rate.

## 5. Where the 0.26 mW retained figure comes from

**Source.** V1's 06E leakage figure, from the Lunar Eclipse page: "ultra-low standby leakage under 0.3 nA/µm". (The 06E V2 round 2 review flags this as about 300× worse than Intel's real 22FFL ultra-low-leakage family, so using it is conservative.)

**Per bit.**
- A 06E retention cell has about 0.3 µm of leaking width, so 0.3 nA/µm × 0.3 µm = **0.09 nA**.
- At the 0.2 V retention rail: 0.09 nA × 0.2 V = **0.018 nW per bit**.
- Per MB: 8.39 M bits × 0.018 nW = **0.15 mW/MB**.

**Items (round 13's table, now with the arithmetic):**

| Retained item | Size | Derivation | Power |
|---|---|---|---|
| Damage table, layer descriptors, ring pointers | ~16 KB at 4K (~170 KB at 16K) | × 0.15 mW/MB | 0.002 mW (0.025 at 16K) |
| Always-on micro-core (wake FSM, HWTD and scan-counter listener) | ~0.02 mm² at 0.2 V | Leakage of ~0.02 mm² of 06E logic, plus clocked listener at a few MHz | 0.05 mW |
| Config registers in retention flops | ~4 KB | × ~2.5 for flops over SRAM cells | 0.01 mW |
| Retained-rail regulator and clock gating | — | Budgeted. A low-quiescent LDO is µW, so this is conservative | 0.2 mW |
| **Total** | | | **0.26 mW at 4K, 0.28 mW at 16K** |

**The 16 MB glyph tier's share: 0 mW to 2DKR.**
- The tier is 16 MB of Kache. Kache is retained for the whole SoC whenever the chip is on, whether or not 2DKR uses it. 2DKR only takes 16 MB of its capacity.
- If 2DKR had to keep it alive by itself, it would cost 16 × 0.15 = **2.4 mW**. That would put the retained figure at 2.7 mW and office at 4K at about 2.9 mW, still 2× under Druid's 6 mW.
- The 0.7 MB on-tile glyph cache is a copy of glyphs already in the Kache tier, so it is simply dropped on cut and costs 0. (Round 13 said "written back"; glyphs are never changed on the tile, so there is nothing to write back.)
