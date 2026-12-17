# 2D Kanvas V2 round 7: dynamic cost, noise lever, Q5 split, more primitives, desktop day

> **File status (round 18 audit, Dec 17):** The noise lever and the Q5 split still hold. The desktop day is superseded by round 17 (0.046 / 0.83 Wh).

Status: **Proposed, awaiting Francis.** Scripts: `round-7-calc.py`; noise-lever measurement in `measure/measure3.py` and `measure/results-pass3-noise-lever.json`.
Up front, carried from round 6: strict worst on measured frames = **0.85 W** with 1 GB of Kache. Lossless noise floor = **3.3:1**.

## 1. Why no 3D axis: two separate costs

Dynamic energy only. Same work throughout: a 4K120 desktop, 4 layers = 4.0 G layer-px/s.

**(a) Dynamic energy per composited layer-pixel**

| Unit | pJ per layer-px | Watts at 4K120 × 4 layers |
|---|---|---|
| **2DKR** | 15 (5.6 median with L5) | **0.06 W** (0.02 W with L5) |
| Druid | ~142 | 0.57 W |
| Elementalist | ~162 | 0.65 W |

> **Superseded in round 12.** Francis (Dec 17): HWTD power-cuts Druid whenever no 3D work is queued, so Druid is never kept awake for 2D. Every "awake floor" baseline is removed. Fair comparisons (Druid cut and woken per frame, 2DKR gated the same way, and V1 2DKR) are in round-12.md.

- **Dynamic.** Per pixel, 2DKR is about 10× cheaper.

## 2. The noise-stress page and the L6 lever

**Is it realistic?**

- **Partly.** The stress run adds ±32 LSB of noise to *every lit value on every layer*, flat UI included. Real desktops are not like that. Real noise lives in photos, film-grain video and camera feeds: one layer, part of the screen.
- **Full-screen film grain on four changing layers** is the only way to hit the stress figure. It stays in the notes as the bound, not as a desktop case.

**L6, measured on all 14 stressed pages.** A per-tile noise detector (mean |delta| ≥ 24) sends a noisy tile-plane down one of two paths:

| Path | Worst page (X9 SKU) | Median | Verdict |
|---|---|---|---|
| zstd only (round 6) | 2.84:1 | 3.3:1 | — |
| **L6a: raw planar** (skip the failed delta+zstd attempt) | **1.69:1** | ~2.3:1 | **Rejected.** It saves about 1 pJ/px of decode, but raw tiles are larger, so reads rise 68% and power goes up (1.31 → 2.86 W at 2 GB). |
| **L6b: bit-plane split** (noisy low 4–7 bits sent raw, high bits delta+zstd) | **3.27:1** | **3.67:1** | **Proposed.** It beats zstd on every page. |

Strict worst under stress, with L6b (16384 × 9600, 96-bit, L2 + L5):

| Case | Ratio | Kache 1 GB | Kache 2 GB |
|---|---|---|---|
| Worst stressed page | 3.27:1 | 1.68 W | **1.01 W** |
| Median stressed page | 3.67:1 | 1.39 W | **0.72 W** |

- **Cost.** A detector and a bit-split packer in the layer pipe's decoder. Est. < 0.1 mm².
- **Precedent.** Bit-plane separation of noisy LSBs in lossless image coders (e.g. JPEG-LS near-flat handling, FFV1-style context coding).

## 3. Q5, the split option in full (for Francis's morning list)

**What sits where**

| | Always-on part, on the **06E LP Island** | Scalable part, on **14A-E** |
|---|---|---|
| Blocks | Front end, **1 Kanvas Core** (6-channel), glyph unit, **4 of the 16 layer pipes** (desktop, cursor, taskbar, notifications), K1 damage/CRC, K7 Motion, K8 telemetry, 8K-class line buffers, glyph cache | Kanvas Cores 2…N, the other 12 layer pipes, K2 vector engines, K3 blur, 16K line buffers, FB compression encoder |
| Area | 6.45 mm² logic + 1.45 mm² SRAM at 14A-E → **≈ 2.5 mm² on 06E** (logic ÷ 4.3, SRAM ÷ 2.1, +15%) | X9 (16 cores): ≈ 66 − 9 ≈ **57 mm²**; 8-core: ≈ **30 mm²** |
| Energy per layer-px | 15 × 0.45 = **6.8 pJ** (2.5 pJ with L5) | 15 pJ (5.6 with L5) |
| Static | 0.08 W × 0.39 = **≈ 0.03 W** (V1: 06E "−61% idle leakage vs 14A") | **0**: rail cut, dark links. V1: "Full tile power-gate (FOveros 2.0) <1 µs" |
| Wakes | Always on, like the LPE cores and LPNPU beside it | Woken by HWTD in under 1 µs when load passes one core (full redraw at 8K+, K2 paths, K3 blur, 16K video) |

The floorplan's node factors give 06E/14A-E logic density 60/14 = 4.3×, SRAM 2.1× and energy/op 0.10/0.22 = 0.45×.

**Desktop day** (§5 below):

| | 2DKR all on 14A-E | Split |
|---|---|---|
| 4K | 0.68 Wh | **0.28 Wh** |
| 16K | 1.39 Wh | **0.87 Wh** |

**What it rests on in V1**

- LPNPU page: "same LP Island as the LPE cores and 2DKR tile".
- AFFINITY Supersaver: "LPE cores only … 2DKR Sole display renderer". In the split option those are physically the same island.
- Atom ("2DKR-first", LP Island only) gets the always-on part as its whole 2DKR.

**Cost and risk**

- 2DKR becomes two pieces, with an output-tile hand-off over FOveros 2.0 (≈ 9.7 fJ/bit, negligible).
- 14A-E is locked and lists 2DKR, and 06E is locked. This changes the tile assignment, not either node. It needs Francis's explicit go-ahead.

**Must come true**

- The 06E Kanvas Core reaches about 8 G layer-px/s at 06E clocks (1.0 GHz × 8 px/clk).
- The LP Island has room for about 2.5 mm².

## 4. More native primitives

| Primitive | How | Throughput | Latency | Energy | Note |
|---|---|---|---|---|---|
| **Text shaping + subpixel glyph cache** | Shaping (HarfBuzz/DirectWrite) stays on the CPU (LPE). 2DKR takes positioned glyph runs. Glyphs are cached at 4 horizontal subpixel phases, with a coverage sample per panel subpixel (3 for RGB stripe, up to 6 for RGBMCY): about 4.6 KB per glyph-phase at 14 pt × 2. On-tile cache ~0.7 MB; working set (2 fonts × 3 sizes × 200 glyphs × 4 phases ≈ 22 MB) in Kache. | 10 Gpx/s per core from cache; ~20 M new glyphs/s per core | One typed character: < 10 µs composed | ~1.5 nJ per cached glyph | Subpixel layout read from the Display tile (K4) |
| **Video-plane overlay** | A layer pipe reads YUV 4:2:0 10-bit straight from MFX/BionzXR output, scales it (8-tap polyphase) and converts it to RGBMCY. No copy. | 10 Gpx/s per pipe: **16K60 video = 9.4 Gpx/s = 1 pipe** | Paced by the Display tile's Kept flip metering | ~3 pJ/px. A 4K60 window ≈ 1.5 mW logic + 13 mW reads | V1 routes decode to the media engine; this is how it lands in a window |
| **Cursor plane** | A dedicated 256 × 256 layer. Its position comes from the direct input path and is applied at the next band. | — | Input → composed: I/O tunnel (V1 "<100 μs") + 7–28 µs lead | ≈ 0.1 mW (one tile per refresh, Panel Replay region update) | Works while the rest of the screen sits at 0 Hz |
| **HDR tone-map** | Per layer: PQ / HLG / scRGB / SDR → panel nits through a 4,096-entry 1D LUT per channel, a 6 × 6 RGBMCY matrix and a per-layer SDR white level. Per-frame dynamic metadata (HDR10+ Ultra, Dolby Vision 2) from MFX. | Full layer-pipe rate | Inline, 0 added | ~2 pJ/px | Puretone mapping itself stays in the panel's Meridian controller |

## 5. Desktop-day energy budget

> **Superseded in round 12.** Francis (Dec 17): HWTD power-cuts Druid whenever no 3D work is queued, so Druid is never kept awake for 2D. This table also used a fixed 0.08 W 2DKR static; round 12 gates 2DKR per frame too. Fair comparisons (Druid cut and woken per frame, 2DKR gated the same way, and V1 2DKR) are in round-12.md.


**Day:** 3 h browsing, 3 h office, 2 h video in a browser window.

| Activity | Refresh (set by K8) | Layers | Damage per refresh | Other |
|---|---|---|---|---|
| Browsing | 120 Hz | 4 | 8% | Scrolling via K7 offsets |
| Office | 40 Hz | 3 | 1% | — |
| Video | 48 Hz (24 fps cadence) | 3 | 50% (video window) | Video layer read at 24 fps |

**Assumptions**

- Damaged content at 3.3:1 (the noise floor, conservative).
- Reads from Kache.
- Panel Replay, so only damaged tiles are sent.
- L5 median 5.6 pJ.
- Static 0.08 W on 14A-E.

| | Browse | Office | Video | **8-hour day** |
|---|---|---|---|---|
| 4K, all on 14A-E | 86 mW | 80 mW | 91 mW | **0.68 Wh** |
| 4K, Q5 split | 36 mW | 31 mW | 40 mW | **0.28 Wh** |
| 16K, all on 14A-E | 186 mW | 83 mW | 290 mW | **1.39 Wh** |
| 16K, Q5 split | 118 mW | 34 mW | 207 mW | **0.87 Wh** |

- **The whole desktop, all day, costs 0.3–1.4 Wh.** That is about 1–4% of a 40 Wh laptop battery.
- 16K browsing and video wake one 14A-E Kanvas Core in the split option; that is included.

**Must come true**

- Real damage rates near these assumptions.
- K8 is allowed to drop office refresh to 40 Hz.
- Panels support Panel Replay. Without it, add round 3's full-scan copy: about +0.1–0.3 W.
