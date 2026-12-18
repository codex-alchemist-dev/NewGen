# 2D Kanvas Renderer (2DKR) V2: summary of rounds 1–21

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): all V2 proposals in this folder are rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Only decisions Francis picked himself stand (Display tile owns scan-out, Dec 15). See **V1-AUDIT.md** for the verbatim V1 re-read and every place this work missed or contradicted V1.

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected this pitch: like many V2 pitches, it assumed ZAM and Kache Kore on every family. V1 SKU pages: Atom 500 and Atom Ultra 500 have no ZAM and no Kache Kore (LPDDR6X on-package); Core i500 has no ZAM, no NPU and no LP Island (DDR6). Kept for the record only. The replacement is **V2-REPORT-R2.md** (per-family figures, round 22): Atom day 0.140 Wh vs Druid 0.569 (4.1× compositor only, 3.5× system); Core/Ultra/X7 4K 4.8× system; X9 16K 4.7×; worst case per family (X9 0.59 W at 60 Hz content).


Status: **everything here is Proposed.** Nothing is Kept until Francis decides. This doc consolidates rounds 1–18 (figures current as of the round 18 audit, Dec 17). Details and scripts are in the round files. Each round file now opens with a file-status line that says which of its figures still hold.

**How to read the ratios.** Two kinds are given, and they are labelled.
- **Compositor only:** the work the composing unit does (2DKR or Druid), plus its memory traffic and its wakes.
- **System:** the same, plus the panel link and panel drive. These are identical whichever unit composes, so they shrink every ratio. Panel drive uses the basis agreed with Display (PR 643): 15 pJ per subpixel write × damaged pixels × 3 writes for SDR (6 for wide-gamut or HDR), so a 4K SDR frame costs 373 µJ.

Rounds 1–15 quoted compositor-only ratios without saying so. Round 16 found this.

**Name options.** "Speculative echo" is the technique name in these docs. Display-facing name options for Francis: "instant echo" (already on his list) and "predictive echo".

## 1. Identity (V1, unchanged)
> "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."

V2 keeps every V1 identity line and adds no shader, 3D ALU or Z-buffer. V2 makes V1 more detailed, raises its numbers, and proves the "under a watt" and "sub-millisecond" claims with measured frames. Side-by-side table: round-8.md §1.

**Why it matters (lineage).** The dedicated 2D engine ran from the Amiga blitter (1985) and IBM 8514/A (1987) through the 1990s Windows accelerators. It was then absorbed into 3D GPUs, and today desktop 2D runs on the 3D axis. 2DKR brings it back as dedicated silicon at 16K, 96-bit and under 1 W.

## 2. Headline figures

| Claim | V1 | V2 (proposed) | Source |
|---|---|---|---|
| Power, every desktop case | <1 W active, <0.1 W idle | **Under 1 W**. Strict worst on measured frames **0.85 W** (1 GB Kache); 0.63 W (2 GB) | round 6 |
| Lossless compression of real desktop frames, 96-bit Puretone | — | Worst **5.67:1**, median **52.7:1** (14 real pages); noise floor **3.3:1** | round 6 |
| Composition latency | <0.3 ms | **7–31 µs** lead ahead of the beam (inline with scan-out) | round 2 |
| Typing input-to-photon, 120 Hz (chip side) | — | **6.0 ms**, vs 18.5 ms on Druid composition (3.1× faster) | rounds 8–9 |
| Scroll / drag, 1,000 Hz | — | **1.63 ms** (1.19 ms with an 8 kHz poll) | round 8 |
| Output targets | 8K60 | **16K60 · 8K240 · 4K 1,000 Hz** (8K120 / 4K 480 Hz on one-core parts) | round 1 K6 |
| Desktop day (8 h), every unit gated per frame by HWTD | — | **0.046 Wh** at 4K, **0.83 Wh** at 16K. Druid cut and woken per frame (its own D15 figures): 0.43 / 7.69 Wh, **9.5× / 9.2× compositor only; 4.8× / 4.7× system** (electrical panel link + SDR drive on Display's PR 643 basis: 0.055 / 1.04 Wh, the same for every compositor). V1 2DKR: 0.95 / 17.3 Wh (20.7× compositor, 10.0× system at 4K) | round 17 (was 0.10 / 1.12 in round 12, before round 13's 0.26 mW retention and per-core gating) |
| Scroll, per 4K screen at 1,000 Hz, whole display path (electrical link, SDR drive 373 µJ per frame) | — | **223 mJ** with the Panel Scroll Store, vs 423 mJ with Display planes, 433 mJ for 2DKR composing and 1,460 mJ for Druid composing (**6.5×**). Panel drive is most of it. The store gains 1.55× on Display's display-path basis (747 → 483 mW), 1.9× with the compositor counted, and 6.4× on link and compositor alone. At 120 Hz: 27 mJ. 2DKR's own share 0.35 mW | rounds 14–16, reconciled with Display PR 643 |
| One hour of 4K video in a window | — | Against a power-cut Druid that also uses a Display plane: **1.24–1.78×** compositor + memory, ~1.1× system (rounds 20–21; 1.65× only if Druid is held warm-cut). 4.9× only against Druid composing the video (round 14) | rounds 14, 20, 21 |
| Typing at 1,000 Hz, chip side | — | **0.14 ms** with speculative echo + Display Event Scan; 0.29 ms app path + Event Scan (Display's 0.25 ms is this path); 0.76 ms with beam racing alone. 2DKR's own share ~10 µs. See §7 | rounds 12–14 |
| Retained (always-on) power | — | **0.26 mW** (was ~5 mW): 06E 0.2 V retention + micro-core; office 4K 0.5 mW vs Druid 5.6 mW (**11×** compositor only, round 17; 13× in round 13) | rounds 13, 17 |
| Area | ~4 mm² | 10.8 mm² V1-equivalent; ≈ 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 Kanvas Cores | rounds 2–3 |

## 3. Why no 3D axis: same rule for every unit

HWTD power-cuts every unit that has no work (Francis, Dec 17). Druid is off whenever no 3D work is queued, and 2DKR is gated between frames too. So the comparison is **work per frame plus the cost of waking up for it**, never a unit kept awake.

| Unit | Dynamic pJ per layer-px | Wake per frame | 4K desktop day | 16K desktop day |
|---|---|---|---|---|
| **V2 2DKR** | 15 (5.6 with L5) | ~20 nJ rail recharge; state kept in a 0.26 mW retained part (round 13) | **0.046 Wh** | **0.83 Wh** |
| V1 2DKR | ~25 (from V1 "~0.8W" peak), full-frame recompose | same | 0.95 Wh | 17.3 Wh |
| Druid (Xe4E), cut and woken per frame | ~142 | ~0.5 µJ (Druid D15) + 3.7 mW warm-cut residual | 0.43 Wh | 7.69 Wh |

Compositor only. The panel link and drive add 0.055 / 1.04 Wh (electrical) or 0.032 / 0.61 Wh (iDP-Light) to every row (round 17, SDR drive at 15 pJ × 3 writes per pixel). V2 2DKR wins because each pixel costs about 10× less and because K1 recomposes only the changed tiles. Druid's wake is cheap (0.5 µJ); its per-pixel work is what costs. Elementalist (~162 pJ) is higher than Druid on the same basis. Details: round 12.

## 4. Proposals K1–K10

| # | Proposal | One line | Purpose check |
|---|---|---|---|
| K1 | Damage / tile elimination | Recompose only changed 64 × 64 tiles; CRC skips identical ones; changed list feeds Panel Replay | Same job, less work |
| K2 | Vector engine | Fixed-function analytic paths and rounded rects, 5 Gpx/s per engine | 2D only |
| K3 | Backdrop blur | Dual Kawase at quarter res; 4K full-screen 0.10 ms | 2D only |
| K4 | Six-channel composition | RGBMCY end to end at source precision; Puretone mapping stays in the panel's Meridian controller | Matches V1 96-bit iDP |
| K5 | Kanvas Cores | V1 pipeline becomes a core (10 G layer-px/s); 1 / 2 / 8 / 16 per SKU, HWTD-gated | Scalability through cores |
| K6 | Output targets | 16K60 · 8K240 · 4K 1,000 Hz | Raises V1 8K60 to the Display tile's 16K |
| K7 | Kanvas Motion | Scroll and drag from direct input as a layer-offset move. 2DKR rasterises only the revealed strip, 0.35 mW of its own at 4K 1,000 Hz. The Display reads the plane at a moving origin (D41), and the panel can scroll its own store (X9, round 16) | V1 "keeps scrolling silky while GPUs sleep" |
| K8 | Cadence telemetry | Refresh and damage cadence to HWTD | HWTD gates everything |
| K9 | Secure top layer | One layer reserved for the PSM security tile (in-use indicators, secure prompts); the OS cannot cover, move or read it | Zero-cost security |
| K10 | API routing | Adds Direct2D/DirectWrite, GDI, legacy 2D, Skia/Viz, Wayland to V1's table | Extends V1 table |

## 5. Levers (how the worst case stays under 1 W)

| Lever | What | Status |
|---|---|---|
| L1 | Per-tile input hash | Proposed |
| L2 | Exact narrow datapath | Proposed, in the strict-worst figure |
| L3 | Pre-flatten static layers | Proposed |
| L4 | — | Dropped (2DKR owns its worst case) |
| L5 | Compressed-domain blending (constant planes blended per tile, all-zero planes skipped) | Proposed, in the strict-worst figure |
| L6b | Bit-plane split for noisy content: stress worst 2.84 → 3.27:1, 1.01 W at 2 GB | Proposed |
| L6a | Raw path | Rejected (1.69:1, 2.86 W) |

## 6. Native primitives

| Primitive | Throughput | Latency | Energy |
|---|---|---|---|
| Cached glyph blit (subpixel, up to 6 coverage samples) | 10 Gpx/s per core | < 10 µs per typed character | ~1.5 nJ per glyph |
| New glyph raster | ~20 M glyphs/s per core | ~50 ns | ~2.3 nJ |
| Vector paths (K2, sparse strips) | 5 G boundary + 10 G span px/s per engine | 4K full screen 0.83 ms per engine | 4.0–5.3 pJ/px. Per burst against a power-cut Druid (wake, shader warm, hold, dynamic), with fine gating and Druid's measured shader warm (39 nJ/core, at least 4 cores): **29× icon, 17× button, 16× large**, compositor only (round 13) |
| Backdrop blur (K3) | 20 G quarter-px/s | 4K full screen 0.10 ms | ~6 pJ/px |
| Scroll as offset (K7) | Strip only (round 15) | Next band | 2DKR's own 0.35 µJ per 4K frame. System per screen at 1,000 Hz: 37 mJ with the Panel Scroll Store, 236 mJ with Display planes only (rounds 15–16) |
| Video-plane overlay | 16K60 video = 1 layer pipe | Flip-metered | ~3 pJ/px |
| Cursor plane | 256 × 256 layer | 4.8 ms at 120 Hz chip side | ≈ 0.1 mW |
| HDR tone-map (PQ/HLG/scRGB) | Full pipe rate | Inline, 0 added | ~2 pJ/px |

## 6b. Round 10 additions
- **Vector rasteriser (K2 detail).** Sparse strips in fixed function: flattener → 4 × 4 tiler → analytic coverage on boundary tiles only → interior spans to the blend units. A GPU has more raw raster throughput (~340 G px/s on Druid). 2DKR wins on energy per pixel (19–25×).
- **Glyph cache, measured** on 13 real pages (157,782 glyphs): **86.4% hit** on first load, 87.9% warm. Stress (round 12): 4 CJK sites (cold 30–53%) and a code editor with JetBrains Mono ligatures (cold 98–99%). **A 16 MB Kache glyph tier gives ≥ 95% steady hits on every page**, the worst included. Worst first screen: 660 new glyphs = **33 µs, 1.5 µJ**. Shaping stays on the CPU (HarfBuzz measured 5.9–9.0 M glyphs/s; largest first screen 0.29 ms). Analytic up to 48 px, MSDF above.
- **Multi-monitor.** 4K240 + 8K120 + 4K60 on independent scan clocks, EDF with cores partitioned per output. Full-redraw worst = 4 cores; typical = 1 core. Lead FIFOs (2.95 MB) fit the 16K budget.
- **Accessibility.** Zoom 0.5 mW typical (text re-rasterised sharp). Lens magnifier 1.7 mW. Colour filters, invert, greyscale, high contrast, large cursor and reduced motion add 0.
- **Vector engines (round 11).** 1.2 mm² each. One engine runs a 4K240 full-screen vector redraw at 20% of the frame, but 16K60 at 94%. So: 1 engine on 1–2-core parts, 2 on 16K parts, 4 on X9 (4.8 mm², 7% of the tile).
- **Page load, first byte to final pixel (rounds 11–12).** Display work only, 13 measured pages, every unit gated per paint: **2DKR 1.06 mJ vs Druid 28.0 mJ (26× compositor only; 18× if Druid also gets L3)** after round 13's retention, per-core gating and L5 + L3; round 12 had 10.7 mJ (2.6×). Dynamic work alone: 2.15 vs 22.5 mJ (10×). The 2DKR retained part (0.26 mW) over the 1.5 s load is 0.39 mJ of its total.
- **Video in a window (round 14).** One hour of 4K60 YouTube in a 2560 × 1440 window, zero-copy video plane: **17 mWh vs Druid compose 81 mWh (4.9× compositor only)**, and 1.8× against Druid plus Display-plane overlay (MPO). With MFX decoding into a Kache ring: **6.1 mWh, 11.5× vs Druid, 3.2× vs MPO**.
- **Scrolling (round 14).** Per 4K screen scrolled: **80 mJ at 1,000 Hz, 9.6 mJ at 120 Hz**, 14× under Druid (compositor only; 3.4× on the whole display path with SDR drive, round 16 §5). Every pixel moves, so the whole screen is recomposed each frame; this corrects round 6's 0.9 mW strip-only figure. A 4K 1,000 Hz scroll fills one Kanvas Core.
- **Window animations (round 14).** Exposé with 8 windows: 71 mJ at 1,000 Hz, 9.0 mJ at 120 Hz (10–11× compositor only). Window snap: 40 / 4.9 mJ (12× compositor only). Animation curves run in hardware (K7).
- **Scroll and window animation as Display planes (round 15).** 2DKR keeps the scrolled layer as a tall Kache surface; Display reads it at a moving origin per band, so 2DKR only rasterises the revealed strip: **0.35 mW of its own at 1,000 Hz** (round 6's strip figure is right for 2DKR's share). The system still reads and sends every pixel: per 4K screen scrolled at 1,000 Hz **44.8 mJ** (5:1) or **10.1 mJ** at the measured 52.7:1, vs round 14's 80. Exposé 37.9 / 8.3 mJ, Snap 27.1 / 5.5 mJ. On the like-for-like 5.6 pJ blend (X7 settled, Display PR 624) the plane path alone gains 1.0–1.9×; the 0.5 pJ figures above are blend-only. With planes, Druid + plane is within 1.0–1.8× of 2DKR + plane on scroll. Block Max sideband for Display accepted (X8): 64 KB per 16K plane from codec metadata.
- **Panel Scroll Store (round 16).** First a correction: the panel link and panel drive were never in 2DKR's figures. They are the same in every path, so ratios quoted without them are compositor-only. The fix: the TCON keeps a coded scroll store and drives rows from a moving origin (VGA/Amiga hardware-scroll lineage), so only the strip and override blocks for overlays cross the link (12× less traffic). Link and compositor per 4K screen at 1,000 Hz: 37 vs 236 mJ (6.4×). Whole display path on Display's agreed drive basis (PR 643, 15 pJ × 3 writes SDR): **223 vs 423 mJ (1.9×; Display's own display-path figure 1.55×)**. Scrolling is drive-bound, so the remaining lever is the rate HWTD picks (K8; 27 mJ per screen at 120 Hz). Shifting rows inside the IGZO pixels is rejected (analog copies drift; readback costs as much as the link). SRAM-in-pixel phones can shift in-pixel (7.8 µJ per frame).
- **External monitors (round 19).** System path = SoC side (compositor, display memory, DSC encode, PHY); the monitor's own power is mains. 8 h day on a 4K144 VRR monitor: Druid as today 1.50 Wh, 2DKR + Compressed Hold 0.57 Wh, **2DKR + Panel Replay + inline DSC 0.077 Wh**. Against Druid with the same display features: **6.4× (4K) / 6.9× (8K) with Panel Replay**, but only 2.0–2.7× without it, because the trained DP/HDMI PHY runs all day (0.32 Wh at 4K144) for every compositor.
- **Round 20 review.** Video is credited against a power-cut Druid on a Display plane (1.2–1.8×, not 4.9×). Panel scroll is 2DKR's feature: 2DKR drives the store, keeps subpixel text on its phase (origin moves in whole rows of the subpixel pattern) and writes partial redraws into the store. External 4K on the internal-panel basis is **4.9×**, matching the internal 4.8×; 6.4× is the battery-side-only figure.
- **Round 21 review.** Video system stays ~1.1× under HWTD's own policy (1.65× only with Druid held warm-cut); the shared path is 9.25 of 9.37 mW (panel 7.5, memory 1.2, Display 0.5, 2DKR 0.12), so even a zero-power compositor caps at 1.41×. Whole video path falls 6.6× (37.4 → 5.67 mW), mostly Display/MFX/Kache levers. Scroll per frame 454/450/447 µJ at 120/240/1,000 Hz (6.4–6.5× vs Druid). Typing while scrolling stays 0.14 ms unless the key itself scrolls (1.71 ms at 1 kHz). 4.8× and 4.9× share one basis.

## 7. Latency (chip side, ms; 1 kHz poll, OS 0.3, app 1.0)

| Task | Path | 60 Hz | 120 Hz | 240 Hz | 1,000 Hz |
|---|---|---|---|---|---|
| Typing | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | V1 2DKR | 18.8 | 10.4 | 6.27 | 3.10 |
| | **V2 2DKR** (beam racing, any panel state) | **10.2** | **6.01** | **3.92** | **2.34** |
| Scroll / drag | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | **V2 2DKR** | **17.3** | **8.96** | **4.80** | **1.63** |

**Keypress, one reconciled table (chip side, input to photon at the caret row, 1,000 Hz panel, ms).** Display's 0.25 ms figure is the app path row.

| Path | What happens | Mean | Where |
|---|---|---|---|
| **Speculative echo + Display Event Scan** | 2DKR draws the predicted glyph; Event Scan sends that one band at once | **0.14** | round 13 |
| Echo, Inter-style fonts (26% of keys flagged, wait for the app) | Mix of the two rows | 0.18 | round 14 |
| **App path + Display Event Scan** | App commits the glyph (fast path); Event Scan sends the band | **0.29** | rounds 13–14, Display D25 |
| Beam racing only, no Event Scan | Wait for the beam to reach the row (T/2) | 0.76 | round 12 |
| 120 Hz panel, beam racing | Same, at 120 Hz | 6.0 | rounds 8–9 |

Echo errors: 0 in 10,644 measured echoed keys once context-sensitive pairs are flagged at font install, and a held echo is replaced by the app's glyph if the app commits first (round 14 §4).

**Typing at 1,000 Hz, waterfall (round 12, µs):**
- HID 8 kHz poll: 62.5
- Direct input path to the CPU: 35
- App fast path: 150 (assumed)
- Glyph from cache plus tile blend: 1
- Command and commit to 2DKR: 2
- Compose lead: 7.4
- Beam to the caret row: 500 mean

Total **758 µs mean**, 258 µs best, 1,265 µs worst. Sub-1 ms mean holds while the app stays under 390 µs.

**Per-tile beam racing (round 9).** A damage group joins the current scan if its top is more than one lead below the beam; otherwise the whole group waits, so nothing tears. Mean wait is T/2 + t_lead. It misses 0.37% of the time at 120 Hz and 3.1% at 1,000 Hz. It costs a 64-entry swap table and about 3 MB of Kache spares, under 0.01 mm².

## 8. Questions for Francis
- **Q5 node** (reopened: V1's LPNPU page puts 2DKR on the 06E LP Island). The options:
  - (a) keep 14A-E;
  - (b) move it to 06E;
  - (c) split it: 1 always-on Kanvas Core plus 4 layer pipes on 06E (≈ 2.5 mm², ≈ 0.03 W static, 6.8 pJ/layer-px), with the scalable cores on 14A-E rail-cut and woken in under 1 µs. The split cut the gated desktop day from 0.10 to 0.07 Wh at 4K and from 1.12 to 0.97 Wh at 16K on round 12's basis. Round 13 already moved the retained part onto the 06E rail, so most of that gain is now inside the 0.046 / 0.83 Wh figures.

  14A-E is locked, so any move needs his go-ahead.
- **Q1 area**: V1's ~4 mm² against the parts-based 10.8 mm² and up.
- **Q7 output targets** (K6).
- **K1–K10**: keep or drop each one.

V1 wording items, logged in v1-conflicts.md:
- Stage 6 "Direct scanout to panel" (the Display tile owns scan-out).
- F-suffix "no GPU at all" (2DKR is still present).
- The IBM PC/AT lineage line (the first IBM blitter was the 8514/A).
- 16384 vs 15360 × 9600.

## 9. Cross-tile dependencies
See cross-tile-dependencies.md:
- Display tile scan counter with jitter ≤ 3 µs (met: Display D10, about 0.15 µs).
- Scan start on demand.
- 0.1 ms direct input path.
- Late-band repeat.
- Meridian mapping.
- Kache residency.
