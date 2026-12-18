# 2D Kanvas V2 round 1: proposals (awaiting coordinator check, then Francis)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): all V2 proposals in this folder are rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Only decisions Francis picked himself stand (Display tile owns scan-out, Dec 15). See **V1-AUDIT.md** for the verbatim V1 re-read and every place this work missed or contradicted V1.

> **File status (round 18 audit, Dec 17):** K1–K10 are still the proposal list. Their figures were refined in later rounds; current figures are in SUMMARY.md. K7's scroll power is now 0.35 mW of 2DKR's own at 4K 1,000 Hz (round 15).

Status of every item: **Proposed, awaiting Francis.** Nothing here is decided.
Each item names the V1 line it builds on (v1-framing.md), its precedent, its cost, and what must come true. Area figures are my estimates for 14A-E unless a source is named; the coordinator should check them.

V1's identity stays the frame: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers." Every item below is fixed-function. The aim of round 1: **the GPUs never wake for the desktop**, on any panel Eventide can drive.

## Purpose check (Francis rule, Dec 17)

V1's point for 2DKR: dedicated shader-free 2D silicon that renders and composites the whole desktop and the 2D overlays, at sub-millisecond latency and under a watt, so the 3D GPUs never spend work or power on it. Each item below is checked against that.

| Item | Purpose check |
|---|---|
| K1 damage / tile elimination | Fits. Same job, less work per frame. |
| K2 Vector Engine | Fits. More of the desktop stays on 2DKR; still fixed-function 2D. |
| K3 Backdrop Blur | Fits. Same reason as K2. |
| K4 RGB+MCY | Fits. Same composition, carried in full colour. |
| K5 Kanvas Cores | Fits. Same pipeline, scaled by cores (Francis's "scalability through cores"). |
| K6 output targets | Fits. V1's targets raised to the Display tile's. |
| K7 Kanvas Motion | Fits. Under the HWTD rule, 2DKR running scroll/animation playback when HWTD places that work there is V1 behaviour, not a role change. Direct input reuses V1's hardware input read (hub XeLL Pro+). Kept visible in Francis's report as the item that adds the most to 2DKR's command set. |
| K8 cadence telemetry | Fits. Reports what 2DKR already knows; HWTD decides. |
| K9 Secure Top Layer | Fits, with a note: adds a security use for one existing layer. Still composition; no new function on the tile. |
| K10 API routing | Fits. Extends V1's routing table. |
| Q3 (Druid fallback) | Withdrawn. Under the HWTD rule, HWTD can place desktop work on Druid or 2DKR whenever the OS needs; not a role question. |
| Q5 (06E) | Not proposed. |

None of K1–K10 changes the point of the tile.

---

## K1. Damage-driven composition with tile elimination
- **What.** 2DKR tracks dirty rectangles per layer and recomposes only the changed tiles of the output (e.g. 64 × 64 px). Each output tile carries a CRC; a recomposed tile that matches last frame is not written. The changed-tile list goes to the Display tile so the panel refreshes only those regions (Panel Replay selective update).
- **V1 check.** V1 has "<0.1W static desktop" and Refresh On Demand to 0 Hz (nothing changed). V1 has no partial recomposition while something *is* changing (a blinking cursor, a clock, a progress bar, a typing line). New.
- **Why.** Most desktop frames change a few percent of the screen. Today every refresh recomposes and writes the full frame.
- **Precedent.** Wayland/Weston damage tracking; Arm Mali Transaction Elimination (CRC per tile, skip write); eDP Panel Replay with selective update, shipped on Lunar Lake ("refreshing only the parts of the screen that change").
- **Cost.** A damage-rect list per layer, CRC per output tile, a small tile-status buffer. Est. < 0.2 mm².
- **Must come true.** The Display tile accepts a per-frame changed-region list (Display tile owner agrees). Apps that redraw whole windows still get tile elimination at the output.

## K2. Kanvas Vector Engine (fixed-function paths)
- **What.** A fixed-function analytic-coverage rasteriser for what modern UIs are made of beyond rectangles: rounded rectangles, Bézier paths and strokes, linear/radial gradients, drop shadows (box-shadow as an analytic blur of a rounded rect), clip paths. No programmable shading.
- **V1 check.** V1 rasterises rectangles scanline by scanline and has a glyph/subpixel-AA unit. Curves, gradients and shadows are not in V1. New.
- **Why.** Modern UIs (Fluent, Material, web) are rounded, shadowed and gradient-filled. Without this, HWTD has to place those frames on Druid, which wakes a 3D GPU for the desktop.
- **Precedent.** Fixed-function vector GPUs for OpenVG (e.g. VeriSilicon/Vivante GC355-class cores in embedded SoCs); analytic-coverage path rendering in Skia and Vello; Slug for GPU glyph and curve coverage.
- **Cost.** Est. 1.0–1.5 mm² (coverage evaluator, gradient and shadow LUT units). Power only when paths are on screen; HWTD gates it.
- **Must come true.** The driver maps Direct2D / Skia path ops onto the engine (K10) with matching anti-aliasing, so output matches the software reference.

## K3. Backdrop Blur Unit
- **What.** A fixed-function separable blur (dual-Kawase or Gaussian at reduced resolution, upsampled) for translucent "frosted glass" materials: acrylic, Mica-style backdrops, blurred notification and menu backgrounds. Runs on the composed layers beneath the blurred one.
- **V1 check.** Not in V1. New.
- **Why.** Backdrop blur is the most common desktop effect that needs more than blend-and-copy, so it is the likeliest reason a compositor wakes the 3D GPU.
- **Precedent.** Windows acrylic and macOS vibrancy materials (both GPU-rendered today); dual-Kawase blur (Arm, SIGGRAPH 2015 mobile course) as the cheap fixed kernel.
- **Cost.** Est. 0.3–0.5 mm² plus quarter-resolution line buffers.
- **Must come true.** Quality matches OS reference blur closely enough that OS vendors accept it.

## K4. Six-channel Puretone composition (RGB+MCY end to end)
- **What.** The blend units, layer pipes and line buffers carry six colour channels (RGB + MCY, FP16) so the desktop reaches the Display tile's 96-bit iDP path without being flattened to RGB. Subpixel text anti-aliasing reads the attached panel's subpixel layout (RGB stripe, RGBMCY, hexagonal) from the Display tile and renders to it.
- **V1 check.** V1 2DKR: "8K HDR composition", "gamma-correct sub-pixel anti-aliasing". V1 Display: "iDP Color Depth Up to 96-bit (RGB+MCY)". Six-channel composition and layout-aware subpixel text are new (conflict A3).
- **Why.** On an XCD-LED panel, a 3-channel compositor would throw MCY away for every window that is not a full-screen game or video.
- **Precedent.** Windows FP16 scRGB composition for HDR/wide gamut; ClearType layout tuning (RGB/BGR); Display tile's own MCY transport.
- **Cost.** Blend units and line buffers about 1.5× wider: est. +0.8–1.0 mm². MCY channels are gated off by HWTD when the panel is RGB-only.
- **Must come true.** Puretone mapping (nearest pure primaries) stays where V1 XCD-LED puts it: the panel's Meridian controller with its 6-primary gamut LUT. 2DKR carries the six channels untouched. Layers with full V1-depth MCY (16-bit) are stored at 12 B/px (see v1-reread.md).

## K5. Kanvas Cores (scalable 2D cores under HWTD)
- **What.** The V1 pipeline (rect dispatch + scanline raster + 8 blend units + glyph unit) becomes one **Kanvas Core**. Each 2DKR tile holds several; output tiles from K1 are spread across cores. HWTD powers cores on and off with load, like CPU cores. Starting point (revised round 2): Atom and small parts 1 core, 8K-capable parts 2, 16K-capable SKUs 8, X9 16. See round-2-k6-budget.md. The 16 layer pipes and the command front end stay shared.
- **V1 check.** V1 has one fixed pipeline. New, and it follows Francis's "scalability through cores".
- **Arithmetic.** One core at 8 px/clk and an assumed 1.25 GHz (V1 gives no clock) = 10 Gpix/s. 8K60 = 2.0 Gpix/s per full-screen layer, so one core covers 8K60 at up to 5 layers of overdraw. 16K60 = 8.0 Gpix/s per layer: 4 cores cover it at overdraw 5.
- **Precedent.** Multi-core CPU and GPU scaling; Thread Director core parking.
- **Cost.** Per extra core est. ~2.6 mm² (blend 0.9 + raster/blitter 1.1 + glyph 0.6, from the floorplan's parts list). X9 with 4 cores: ~10.8 + 7.8 ≈ 18.6 mm² before K2–K4. Idle cores are power-gated, so static power does not grow.
- **Must come true.** Output-tile spreading keeps per-tile ordering, and HWTD wakes a core within one frame.

## K6. Output targets that match the Display tile
- **What.** Replace "8K60 per output" and "120Hz scroll" with targets tied to the Display tile and K5. Starting point (for Francis): 16K60, 8K240 and 4K 1,000 Hz desktop composition on X9-class parts; 8K120 / 4K 480 Hz on one-core parts. With K1 and K7, most of those frames touch only changed tiles.
- **V1 check.** V1 "Max resolution 8K60 per output", "smooth 120Hz scrolling". Display tile: "16K at 1200Hz", "No upper refresh cap" (conflict A2). Numbers change; concept is V1's.
- **Precedent.** Shipping 4K 240 Hz and 1440p 500+ Hz desktop panels.
- **Cost.** Covered by K5.
- **Bandwidth (round 2).** Worst full redraw, 4 layers: 127 GB/s at 16K60 and 133 GB/s at 4K 1,000 Hz, read from Kache, no write-back. About 100 GB/s of composed stream goes to the Display tile over FOveros 2.0 at under 10 mW. Worst-case power is 0.89 W and 0.93 W. Detail in round-2-k6-budget.md.
- **Must come true.** Francis picks the figures (Q7).

## K7. Kanvas Motion (scroll and animation run in hardware)
- **What.** Apps and the OS hand 2DKR the motion, not the frames: an inertial-scroll curve, a spring or easing animation on a layer's position, opacity or scale. 2DKR plays it at the panel's rate. Pointer, wheel and touchpad deltas go straight to 2DKR over the Display tile's direct input path, so scroll and drag follow the hand with the CPU asleep. Scrolling uses V1's "independently scrollable" layers: the layer pipe moves its fetch offset and only the newly revealed strip is rendered.
- **V1 check.** V1: layers are "independently scrollable"; "2D Kanvas keeps scrolling silky while GPUs sleep". V1 does not run the scroll physics or animations in hardware or take input directly. New.
- **Why.** Today every animated frame wakes the CPU (app or compositor thread) even if the GPU sleeps. This takes the CPU out of the loop too, which is where the 0.5 W browsing headline is won or lost.
- **Precedent.** DirectComposition independent animations and the macOS/iOS render server (animations run off the app thread); Chromium compositor-thread scrolling; Elementalist V2's Kept "direct input path" to the Display tile (NewGen precedent).
- **Cost.** A small curve evaluator per layer pipe and a scroll-physics unit. Est. < 0.3 mm².
- **Must come true.** OS compositors hand animations down (driver work, K10). The app gets a callback when it must render new content for a revealed region.

## K8. Cadence and velocity telemetry to HWTD
- **What.** 2DKR reports each layer's update cadence and motion velocity to HWTD. HWTD uses it to pick the panel refresh rate (via the Display tile) and to pre-warm Kanvas Cores: 30–48 Hz while typing, full rate for scrolling, cadence-matched for windowed video, 0 Hz when still.
- **V1 check.** V1 has Refresh On Demand to 0 Hz and TD display coordination, but no rate policy for slowly changing content. Extension (overnight research item D1, rank 14).
- **Precedent.** Windows 11 Dynamic Refresh Rate (60 Hz writing, 120 Hz inking/scrolling); Android `setFrameRate()`.
- **Cost.** Counters only; telemetry is shared HWTD sensing (Francis, Dec 16).
- **Must come true.** VRR-capable panel; steps happen only on VRR boundaries so nothing flickers.

## K9. Secure Top Layer (zero cost)
- **What.** One of the 16 layers is reserved for the PSM security tile: camera/mic-in-use indicators and secure prompts are blended above every OS layer, and the OS cannot cover, move or read them.
- **V1 check.** Not in V1. New. Overnight research A9 names the need ("PSM indicator plane is blended after all OS planes").
- **Precedent.** Apple's hardware-enforced camera/mic indicator path on its secure exclave.
- **Cost.** No new area: one existing layer and a PSM-only write path. Fits the zero-cost-only security rule.
- **Must come true.** The Display tile's own planes (C3) stack below this layer, or the same rule is mirrored there.

## K10. Wider API routing
- **What.** Extend V1's routing table: Direct2D and DirectWrite (Windows 2D and text), GDI, legacy DirectDraw and DX7–9 2D/sprite passes, Chromium's Skia/Viz compositor, Wayland compositors on Linux. Each lands on 2DKR commands (rects, glyphs, K2 paths, K3 blur, K7 motion).
- **V1 check.** V1 routes DWM, DirectComposition, DXGI overlay surfaces and Windows.UI.Composition. The rest is new. Legacy DX7–9 2D on 2DKR already appears in Francis's own driver notes (graphics-driver/sources, Dec 16), so this item writes it down for 2DKR.
- **Precedent.** Android HWC and Linux KMS planes take composition from many front ends.
- **Cost.** Driver only (Intel Core Driver module).
- **Must come true.** The 2DKR command set covers enough of Direct2D/Skia that fallbacks to Druid are rare.

---

## Considered, not proposed
- **Any programmable shading in 2DKR.** Breaks V1's identity ("Zero shaders").
- **Keeping the whole frame on the tile in SRAM.** An 8K FP16 RGBA frame is ~265 MB; even a compressed 4K frame is tens of MB. Too big for a 14A-E tile; the panel's own frame buffer (Panel Replay) already holds the static image.
- **One shared compressed-surface format across producers.** Overnight research D2: the hardware half is already in the floorplan's FB compression; the rest is a format agreement, low value (rank 58).
- **Moving 2DKR to 06E.** See open-questions.md Q5; not proposed because 14A-E is locked and approved for 2DKR.
