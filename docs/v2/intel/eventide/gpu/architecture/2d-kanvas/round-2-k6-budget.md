# 2D Kanvas V2 round 2: making V1's point hold at K6's targets

> **File status (round 18 audit, Dec 17):** The time budget and core counts here still hold. Its energy inputs (15 pJ per layer-px, link 9.7 fJ/bit) are superseded: L5 gives 5.6 pJ (round 6), and 9.7 fJ/bit is only the FOveros 2.0 hop to the Display tile (round 16). The panel link and drive are outside these figures.

> Round 3 update: V1's 16K is 15360 × 9600 (+11% pixels), which puts the full redraw from Kache at 0.99 W. Full 16K residency (2.36 GB) is too large a share of a 3–4 GB Kache, so 16K uses the fallback route in round-3-residency.md.

Status: **Proposed, awaiting Francis.** Nothing here is decided. The K6 targets are not trimmed.
V1's point: the whole desktop composited in under 1 ms and under 1 W, with no shaders ("rendering the desktop at sub-millisecond latency while consuming less than a watt"; "<0.3ms Frame Latency").
Script for every number: `round-2-calc.py` in this folder.

## Assumptions (all mine, for the coordinator to check)

| Input | Value | Basis |
|---|---|---|
| Kanvas Core rate | 8 layer-pixels per clock × 1.25 GHz = **10 G layer-px/s** | V1's 8 blend units; V1 gives no clock. At 1.0 GHz, multiply core counts by 1.25. |
| Worst case | 4 full-screen layers, **every pixel changes every frame** | Coordinator's case. |
| Layer storage | 8 B/px for 6-channel layers (RGB+MCY at 10 bit + alpha); 4 B/px for 8-bit sRGB UI; 12 B/px only if stored as FP16 | Composition stays FP16 inside the pipe; storage stays at source precision. |
| Lossless compression | 2:1 planning figure for desktop layers; 1:1 shown as the floor | Flat UI compresses far better than 2:1; photos about 1.3–1.5:1. |
| Memory energy | ZAM 1.8 pJ/bit (1.2 pJ/bit DRAM, memory/NOTES.md, plus controller and PHY); Kache 0.4 pJ/bit incl. link | Kache figure is my estimate; no V2 number exists yet. |
| Link to Display tile | ~9.7 fJ/bit (FOveros 2.0 ledger) | elementalist/multi-tile.md |
| Logic energy | 15 pJ per layer-pixel (6-channel); 10 pJ for 3-channel | My estimate. Cross-check: V1's "~0.8W" peak (16 layers, 8K60) works out to 32 G layer-px/s × 15 pJ ≈ 0.48 W of logic. |

## 1. Time

Three fixes, all applied:

- **(a) More Kanvas Cores, gated by HWTD.** The recommendation is 8 cores on 16K-capable SKUs and 16 on X9 (two 16K outputs at a full redraw). Idle cores are power-gated.
- **(b) "Under 1 ms" means from damage to composed.** It is measured against K1 damage regions, and the worst case is stated below.
- **(c) Composition runs inline with scan-out.** 2DKR composes each band of lines a short lead ahead of the Display tile's scan position and streams it over FOveros 2.0. No full frame is composed ahead of time. Precedent: display engines already blend their planes on the fly during scan-out, and the Display tile's beam-raced slice warp (Kept) runs on the same timing.

| Target (4 layers, full redraw) | Layer-px/s | Cores needed | Load on 8 cores | Lead buffer (16 lines) |
|---|---|---|---|---|
| 16K60 | 31.9 G | 3.2 | 40% | 31 µs |
| 8K240 | 31.9 G | 3.2 | 40% | 15 µs |
| 4K 1,000 Hz | 33.2 G | 3.3 | 41% | 7.4 µs |

The 2.5× headroom on 8 cores is for K2 paths, K3 blur and several displays at once.

- **Latency with inline composition.** Any change, a full redraw included, is composed one lead window (7–31 µs) before its lines scan out. **Under 1 ms holds at every K6 target.** The panel's own refresh time is not 2DKR's to cut.
- **A typical damage region.** A 1,024 × 1,024 change across 4 layers is 4.2 M layer-px: 0.42 ms on 1 core, 52 µs on 8.
- **Stated worst case: a full frame composed ahead of time.** This happens only when the output is not a live scan-out, as in screen capture, recording or remote desktop.

| Frame composed ahead (4 layers) | 8 cores | 16 cores |
|---|---|---|
| 16K | 6.6 ms | 3.3 ms |
| 8K | 1.66 ms | 0.83 ms |
| 4K | 0.41 ms | 0.21 ms |

Under 1 ms holds up to 8K on 16 cores and up to 4K on 8 cores. At 16K it does not, and that is stated plainly.

- **What must come true.** Band timing locks to the Display tile with low jitter. A late band is covered by repeating the previous band (Panel Replay), so the screen never tears. K3 blur needs a deeper lead, about 64 full-res lines: 124 µs at 16K60.

## 2. Bandwidth and power

All of the following fixes are applied:

- **Lossless compression on every layer.** The layer pipes already decompress (floorplan).
- **Layers held in Kache.** 4K and 8K layers stay in Kache. 16K layers stay in Kache only where Kache is at least 4 GB.
- **No write-back.** Composition happens on scan-out, which saves 95.6 GB/s at 16K60 (1.38 W at ZAM) and 99.5 GB/s at 4K1000 (1.43 W). The composed stream still goes to the Display tile, at 7–8 mW over FOveros.
- **K1 CRC tile reuse.** Unchanged tiles are not read or sent, because the panel keeps them through Panel Replay. In the full-redraw worst case reuse is zero by definition, so the tables below take no credit for it.
- **Storage at source precision (new in round 2).** Layers are stored at 8 B/px, not FP16. This removes a third of the bytes.

**16K60, 4 layers, full redraw** (logic 0.48 W, link 7 mW):

| Storage | Compression | Read | From Kache | From ZAM |
|---|---|---|---|---|
| 12 B/px (coordinator's case) | 1:1 | 382 GB/s | 1.71 W | 5.99 W |
| 8 B/px | 1:1 | 255 GB/s | 1.30 W | 4.15 W |
| **8 B/px** | **2:1** | **127 GB/s** | **0.89 W** | 2.32 W |
| 4 B/px (sRGB UI) | 2:1 | 64 GB/s | 0.69 W | 1.40 W |

The Kache residency these need: 2.1 GB at 8 B/px and 2:1, or 6.4 GB raw.

**4K 1,000 Hz, 4 layers, full redraw** (logic 0.50 W, link 8 mW):

| Storage | Compression | Read | From Kache | From ZAM |
|---|---|---|---|---|
| 12 B/px | 1:1 | 398 GB/s | 1.78 W | 6.24 W |
| 8 B/px | 1:1 | 265 GB/s | 1.35 W | 4.33 W |
| **8 B/px** | **2:1** | **133 GB/s** | **0.93 W** | 2.42 W |
| 4 B/px | 2:1 | 66 GB/s | 0.72 W | 1.46 W |

The Kache residency these need: 133 MB, which fits on every SKU with Kache (smallest 0.5 GB).

**Result.** The worst full redraw stays under 1 W at both 16K60 (0.89 W) and 4K 1,000 Hz (0.93 W). That holds when:

- layers are stored at source precision,
- they compress at least 2:1,
- they sit in Kache, and
- composition runs inline.

Where it breaks:

- Incompressible content read from ZAM costs about 4.2 W at 16K60.
- A 16K desktop on a part with less than about 2 GB of Kache reads from ZAM, at about 2.3 W.

Full-screen video and games normally skip 2DKR through the Display tile's direct-scanout planes (Kept), so the incompressible full-screen case is rare on the desktop path. K7 scrolling moves a layer's fetch offset rather than redrawing it.

- **Static desktop.** K1 and Panel Replay mean no reads at all, so V1's "<0.1W" holds.

**Bandwidth line for K6.** Worst full redraw, 4 layers: 127 GB/s at 16K60 and 133 GB/s at 4K 1,000 Hz, read from Kache. No write-back. About 100 GB/s of composed stream goes to the Display tile over FOveros 2.0, at under 10 mW.

## 3. Area (14A-E, my estimates scaled from the floorplan's parts list)

Per block:

| Block | mm² | Note |
|---|---|---|
| Kanvas Core: scanline raster + blitter 1.1, 8 blend units at 6 channels 1.35 (V1 0.9 × 1.5) | **2.45** per core | K5. The 6-channel share is +0.45. |
| Glyph / subpixel-AA unit | 0.6 per 4 cores | Shared by a cluster of cores, not one per core |
| K2 Vector Engine | 1.2 per 4 cores | Range 1.0–1.5 |
| K3 Backdrop Blur | 0.4 + 0.2 buffers = **0.6** per tile | |
| K4 six channels | +0.45 per core (in the core figure), +1.1 on the layer pipes (4.5 → 5.6), +50% on line buffers | |
| 16 layer pipes (fetch, decompress, scaler, HDR) | 5.6 | 6-channel |
| Front end (command ring, rect dispatch, DMA/MMU) | 0.9 | |
| FB compression enc/dec | 0.6 | Kept for capture and recording |
| Line buffers at 16K: layer FIFOs 1.2, output lead 0.9, blur lead 0.2 | 2.3 | 1.25 on parts capped at 8K |
| Glyph/tile cache | 0.2 | |
| K1 + K7 | 0.5 | |
| Integration overhead | +15% | Same ratio as the floorplan (9.4 → 10.8) |

Per SKU class:

| Configuration | Total |
|---|---|
| V1 content only (3-ch, 1 pipeline) | **10.8** (floorplan), recorded as the V1-equivalent size |
| 1 core, 8K-capable (Atom, small parts) | ~16 |
| 2 cores, 8K-capable | ~19 |
| 8 cores, 16K-capable | **~39** |
| 16 cores (X9) | **~66** |

- **~4 vs 10.8 mm².** V1's own parts do not fit in 4 mm²: the 16 layer pipes alone are 4.5 mm². The recommendation is to record 10.8 mm² as the V1-equivalent size and then size each SKU by core count. The X9 at ~66 mm² is about 1.7% of the 3,778 mm² package.
- **Cost of the area.** Gated cores leak close to nothing, so the larger tile does not raise idle power.

## 4. K7

K7 stays as written. Under the HWTD rule (any unit runs its own work whenever HWTD places it), K7 is not a role change. In Francis's report it is still listed as the item that adds the most to 2DKR's command set: animation playback, plus pointer, wheel and touchpad input through V1's existing hardware input read.
