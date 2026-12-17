# 2D Kanvas V2 round 6: measured frames, L5, 06E, lineage, native primitives, why no 3D axis

> **File status (round 18 audit, Dec 17):** Strict worst 0.85 W, the measured compression and the lineage still hold. The scroll row and the awake-Druid figures are superseded (notes inline; rounds 12, 14–16).

**Up front:** strict worst on measured frames = **0.85 W** with 1 GB of Kache (worst real page, L2 + L5, no L4). Noise floor for the lossless ratio: **3.3:1**.

Status: **Proposed, awaiting Francis.** Scripts: `round-6-calc.py`, `round-6-primitives.py`; measurement in `measure/`.

Francis (Dec 17, relayed): "Don't undersell 2DKR … one of my magnum opuses … The blitter. The 2D accelerator. Abandoned years ago. And I'm bringing it back … made from the ground up for modern use … Cutting away the 3D axis for full 2D efficiency and snappiness."

L4 (handing the strict worst to the Display tile planes) is **dropped**: 2DKR owns its worst case.

## 1. Measured frames (Chromium run, Dec 17)

### Method

- **Frames.** 14 real pages, captured with headless Chromium at 3840 × 2160 (1920 × 1080 at 2×). The montage is in `measure/frames-montage.jpg`.
  - 6 NewGen pages: hub, 2DKanvas, Display, XCD-LED, X9 SKU, home.
  - A code view.
  - BBC News, Hacker News, MDN, python.org, arXiv, apple.com, nasa.gov.
- **Colour.** sRGB is converted to linear and then to RGBMCY with idealised complements: C = G+B, M = R+B, Y = R+G. The model stands in for XCD-LED's Meridian mapping, and was run two ways:
  - **(a)** grey and white built from R+G+B;
  - **(b)** Puretone fewest tones, where grey and white use a secondary plus its complement. (b) is the one Puretone mandates.
- **Encoding.** 16 bits per channel, 6 channels = V1's 96-bit.
- **Compression.** Per 64 × 64 tile and per plane:
  - an all-zero or constant tile-plane costs a flag;
  - anything else is coded with a horizontal delta plus zstd level 3.
- **Stress run.** ±32 LSB of noise is added to every lit value. This emulates true high-bit-depth sources, since web frames come from 8-bit data and so flatter the ratio.

### Results at 96-bit (variant b)

| Measure | Worst page | Median (14) | Best |
|---|---|---|---|
| Lossless ratio, real frames | **5.67:1** (nasa.gov) | **52.7:1** | 98:1 (apple.com) |
| Lossless ratio, stress (noise on every lit value) | **2.84:1** (X9 SKU page) | **3.3:1** | 6.0:1 (arXiv) |
| MCY tile-planes all zero | 28% (nasa.gov) | 61% | 67% |
| Constant tile-planes (any value) | 30% | 59% | 91% (HN) |

### Findings

- **My 3.3:1 planning figure is confirmed as a floor.** It is the median of the stress run. Every real frame beats it, by 1.7× to 30×.
- **My 80% MCY-zero assumption was too high.** The measured median is 61%. The ratio holds anyway, because constant and flat planes compress far beyond 2:1.
- **Limits of the run.** The frames are 4K, not 16K; 16K content of the same kind would compress at least as well, since there is more flat area per tile. Desktop-app frames (native Windows/macOS UI) are not in the set. 3 of the 14 pages scroll-captured identically, so only the first frames are used.

## 2. L5: compressed-domain blending

- **What.** A tile-plane that is constant in a layer is blended once per tile, not per pixel, with no decompress. A plane that is zero in every layer of a tile is skipped entirely, both the read and the blend.
- **Why "every layer".** For an "over" blend a zero source plane still scales the destination. So the full skip needs the plane to be zero in all layers; one constant multiply covers the rest.
- **Energy model.** 15 pJ per layer-pixel × (1 − constant share), then × 0.91 for L2.
  - Worst page: 9.6 pJ.
  - Median page: 5.6 pJ.
- **Cost.** Per-tile constant flags are written at compress time; tile-rate blend logic. Est. < 0.1 mm².
- **Precedent.** Constant-colour tiles in AFBC and in GPU delta colour compression; Arm Transaction Elimination.

## 3. Strict worst, no L4, with L2 + L5 and measured ratios

Case: 4 full-screen layers, every tile changing, V1's 16384 × 9600 at 60 Hz, 96-bit.

| Content | Ratio | Read set | Kache 0.5 GB | **Kache 1 GB** | Kache 2 GB |
|---|---|---|---|---|---|
| Real-frame median | 52.7:1 | 0.14 GB | 0.25 W | 0.25 W | 0.25 W |
| **Worst real frame (nasa.gov)** | 5.67:1 | 1.33 GB | 1.18 W | **0.85 W** | 0.63 W |
| Stress median | 3.3:1 | 2.29 GB | 1.92 W | 1.59 W | 0.91 W |
| Stress worst | 2.84:1 | 2.66 GB | 2.33 W | 1.99 W | 1.32 W |

- **Measured content.** The strict worst is under 1 W with **1 GB** of Kache (25% of a 4 GB X9), and down to 0.25 W at the median. The 2.85 GB condition is gone.
- **The synthetic noise stress.** It needs about 2 GB (median) and stays over 1 W at its worst page. That case is noisy high-depth content full-screen on four layers, all changing.
- **Recommendation for the notes.** Strict worst: "under 1 W on measured content with 1 GB of Kache". The stress figures are kept as the bound.

## 4. 06E and 2DKR in V1

V1 never says in so many words that a 06E feature was built for 2DKR. What V1 does say:

- **LPNPU page.** "Running on the same LP Island as the LPE cores and 2DKR tile". The LP Island is 06E. Every other V1 page puts 2DKR on 14A-E. **New conflict A13**, and it backs Francis's line that parts of 06E were made with 2DKR in mind.
- **Hub AFFINITY Supersaver.** "LPE cores only … 2DKR Sole display renderer". The 06E LPE cores and 2DKR are the only silicon awake.
- **Atom families.** "just 2DKR-first efficiency" on a die that is the LP Island alone (06E).

V1 06E features and how 2DKR uses each:

| V1 06E feature (hub 06E card, Druid §04) | How 2DKR uses it |
|---|---|
| "Clockgate + power gate in <1ns; sub-µW idle per cluster" | HWTD gates Kanvas Cores between bands and frames. Under K1 most cores sleep most of each frame. |
| "granular per-cluster DVFS" | Per-Kanvas-Core voltage and clock, set by HWTD from K8 cadence telemetry. |
| "Multi-Vt adaptive body biasing; resonant clock mesh", "Adaptive Body Bias" | Low-leakage hold for the static desktop (V1 "<0.1W"); layer FIFOs retained at the lowest bias. |
| "Ultra-low standby leakage: <0.3nA/µm", "standby leakage below TSMC N5" | Static desktop with Refresh On Demand at 0 Hz costs close to nothing. |
| "Always-on", "GPU-switch safe" (Druid §04 badges) | TD's "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns" can land on either unit without a glitch. |
| "same metallization pitch … bond directly … without impedance-matching bridge logic" | 2DKR on or beside the LP Island would bond to it directly and share its always-on fabric. |
| LP Island partners on 06E (LPE, UHE, LPNPU, GNA) | The OS compositor thread runs on LPE while 2DKR draws (Supersaver). The GNA/LPNPU wake path resumes it on input (TD: "The next input resumes it"). |

**Q5 reopened for Francis (not decided).** V1 itself places 2DKR on the LP Island once, and Francis says 06E was made with 2DKR in mind. 14A-E is locked and lists 2DKR, so any move needs his explicit go-ahead.

Options:

- **(i)** Keep 2DKR on 14A-E (V1 majority).
- **(ii)** Move 2DKR onto the 06E LP Island (V1 LPNPU line). Logic power drops by 06E's "−48% active power vs 14A" (hub), and V2 06E adds Inversa 0.2 V.
- **(iii)** Split: an always-on Kanvas Core plus the layer pipes on 06E, and the scalable Kanvas Cores on 14A-E.

My recommendation is (iii) as the high option to put to him. The coordinator decides whether to raise it.

## 5. Lineage

| Era | Hardware | What it did | What it lacked that 2DKR has |
|---|---|---|---|
| 1985 | Amiga blitter ("One of the coprocessors in the Amiga … is a blitter") | DMA block moves with a Boolean op on three sources, on bitplanes | Alpha, true colour, AA text, layers. Sub-1-megapixel screens. |
| 1987 | Atari ST blitter; IBM 8514/A ("includes bit block transfer hardware") | First IBM PC-family BitBLT, 1024 × 768 | Same, plus no compositing at all |
| ~1991–mid 1990s | Windows accelerators: "line-drawing, blitter, clipping, font caching, hardware cursor support" | Offloaded GDI from the CPU | No alpha compositing, no HDR, no overlays, no power design |
| late 1990s–2007 | Absorbed into 3D GPUs: accelerators "have been superseded by multipurpose GPUs". Windows Vista: "GDI will always render on the CPU", and the desktop is composed by DWM on Direct3D. | 2D became a 3D-pipeline job | — (the dedicated 2D engine is gone) |
| 2009–today | Windows 7 WDDM 1.1 re-accelerates "text rendering, BitBlts, AlphaBlend…" **on the 3D GPU**. Direct2D runs over Direct3D. Display engines keep overlay planes (Lunar Lake: "six planes per pipeline") but do not render. | 2D lives inside the 3D axis | Shader cores must wake for every desktop frame |
| Eventide | **2DKR** | Dedicated shader-free 2D silicon again | **96-bit Puretone RGBMCY, 16K, 16 layers, sub-ms (7–28 µs band lead), under 1 W, scalable Kanvas Cores under HWTD, vector paths, blur, text, scroll by offset** |

Sources: Wikipedia "Blitter", "IBM 8514/A", "Windows accelerator"; Microsoft Learn "Comparing Direct2D and GDI Hardware Acceleration"; AnandTech Lunar Lake deep dive.

## 6. Native primitives

Per Kanvas Core at the assumed 1.25 GHz; all figures are my estimates.

| Primitive | Throughput | Latency | Energy | Note |
|---|---|---|---|---|
| **Glyph / text**: cached glyph blit | 10 Gpx/s per core | One character typed: < 10 µs to composed | ~1.5 nJ per glyph (14 pt at 2×, 384 px × 4 pJ) | A full 16K screen of text (~1.1 M glyphs) takes 5.2 ms ahead-of-time on 8 cores; inline it is band-paced |
| Glyph / text: new glyph rasterised | ~20 M glyphs/s per core (16 px/clk coverage) | ~50 ns per glyph | ~2.3 nJ per glyph | Glyph unit shared per 4 cores |
| **Vector paths, rounded rects** (K2) | 5 Gpx/s per engine (4 px/clk analytic coverage); 1 engine per 4 cores | Full 2560 × 1600 window 0.82 ms on one engine; damaged region only in practice | ~8 pJ/px plus blend | Fixed-function, no shaders |
| **Blur and backdrop** (K3, dual Kawase at quarter res) | 20 G quarter-px/s | Full-screen 4K 0.10 ms; 16K 1.97 ms ahead-of-time, inline at 2.4 G/s at 60 Hz with a 124 µs lead | ~6 pJ per full-res px | |
| **Scroll as a tile-offset move** (K7) | No recompose; only the revealed strip | Next band: 7–28 µs | 4K1000 at 4 px/frame **0.9 mW**; 16K60 at 40 px/frame **2.4 mW** (**superseded by round 14:** these count only the revealed strip; every on-screen pixel moves, so the whole screen is recomposed and sent each frame: 160 mW at 4K1000, 80 mJ per screen scrolled) | V1 "independently scrollable" layers |
| **Front-buffer racing** | Inline composition ahead of the beam | Input → composed: I/O tunnel (V1 "<100 μs") plus lead (7 µs at 4K1000, 28 µs at 16K60). Then the scan reaches that line: on average half a refresh (0.5 ms at 1,000 Hz) | No extra energy | Same timing as the Display tile's Kept beam-raced slice warp |

## 7. Why no 3D axis

> **Superseded in round 12.** Francis (Dec 17): HWTD power-cuts Druid whenever no 3D work is queued, so Druid is never kept awake for 2D. Every "awake floor" baseline is removed. Fair comparisons (Druid cut and woken per frame, 2DKR gated the same way, and V1 2DKR) are in round-12.md.

Energy per composited layer-pixel (6-channel FP16 blend, one layer). Estimates:

| Unit | Dynamic pJ per layer-px | Breakdown |
|---|---|---|
| **2DKR** | **15** (5.6–9.6 with L5; 4 for opaque copy) | Fixed-function fetch, decompress, blend; no write-back |
| Druid (Xe4E, 06E) | ~142 | ~24 shader ops × 1.28 pJ (V1: 22 W at 17.2 TFLOPS) = 31; texture path 15; render-target read-modify-write 24 B in L2 ≈ 96 |
| Elementalist (Xe5, 04A) | ~162 | Performance-node ops ~1.5× Druid's = 46; texture 20; RMW 96 |

**4K120 desktop, 4 layers** (4.0 G layer-px/s):

| Unit | Watts |
|---|---|
| **2DKR** | **0.06 W** |
| Druid | **0.56 W** (dynamic; HWTD cuts it between frames, wake cost in round 12) |
| Elementalist | **0.65 W** (dynamic) |

- Per pixel, 2DKR is about **9–11× cheaper in dynamic energy**. With both units gated per frame, round 12 gives the whole-day figure.
- The gap comes from what a 3D pipeline must carry for every 2D pixel: shader issue, texture filtering, and a render target it reads and writes back, plus a context restore every time HWTD wakes it to composite.
- V1's "−85% desktop idle W" is conservative against these figures.
- **Must come true.** These are my estimates, not measurements. They should be checked with GPGPU-Sim/AccelWattch (in the V2 toolbox) on a composition kernel.
