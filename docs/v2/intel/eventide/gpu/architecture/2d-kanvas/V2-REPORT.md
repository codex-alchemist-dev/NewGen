# 2D Kanvas Renderer (2DKR) V2: complete report

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): all V2 proposals in this folder are rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Only decisions Francis picked himself stand (Display tile owns scan-out, Dec 15). See **V1-AUDIT.md** for the verbatim V1 re-read and every place this work missed or contradicted V1.

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected this pitch: like many V2 pitches, it assumed ZAM and Kache Kore on every family. V1 SKU pages: Atom 500 and Atom Ultra 500 have no ZAM and no Kache Kore (LPDDR6X on-package); Core i500 has no ZAM, no NPU and no LP Island (DDR6). Kept for the record only. The replacement is V2-REPORT-R2.md.


Status: **complete as a V2 report, Dec 18 2026 (round 20 and round 21 reviews included). Every item is Proposed until Francis decides.** Where a question was not a node decision, this report takes the best default and marks it *proposed default* (§8). Questions that need Francis are on the morning list (§9) and don't block anything here.

This is the single document to read. Detail, scripts and measurements are in the round files (index in §11). SUMMARY.md is the short version.

**How to read the ratios.** Every ratio is labelled.
- **Compositor only:** the composing unit's own work, its memory traffic and its wakes.
- **System:** the same plus the panel link and panel drive, which are identical whichever unit composes.
- Panel drive uses the basis agreed with the Display tile (its PR 643): 15 pJ per subpixel write × damaged pixels × 3 writes for SDR (6 for wide-gamut or HDR).
- Baselines follow Francis's rule (Dec 17): HWTD power-cuts Druid whenever no 3D work is queued. Druid is compared cut and woken per frame, never kept awake. 2DKR is gated the same way.

---

## 1. Identity (V1, unchanged)

> "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."

V2 keeps every V1 identity line. It adds no shader, no 3D ALU and no Z-buffer. V2's job, in Francis's words, is to "follow through with V1… more detailed, and if possible, improve", and never to "change the entire point of a tile". The V1 framing, quoted verbatim, is in v1-framing.md and round-8.md §1.

**Lineage.** The dedicated 2D engine ran from the Amiga blitter (1985) and IBM 8514/A (1987) through the 1990s Windows accelerators. It was then absorbed into 3D GPUs, so today desktop 2D runs on the 3D axis. 2DKR brings the blitter back as dedicated silicon at 16K, 96-bit and under 1 W. In V2 it also brings back hardware scrolling, in the line of the VGA start-address register and the Amiga scroll registers (§3.9).

## 2. V2 at a glance

| Claim | V1 | V2 (proposed) |
|---|---|---|
| Power, every desktop case | <1 W active, <0.1 W idle | **Under 1 W.** Strict worst on measured frames **0.85 W** (1 GB Kache) |
| Lossless compression, real desktop frames, 96-bit Puretone | — | worst **5.67:1**, median **52.7:1** (14 real pages); noise floor 3.3:1 |
| Composition latency | <0.3 ms | **7–31 µs** lead ahead of the beam, inline with scan-out |
| Typing, input to photon, 1,000 Hz panel | — | **0.14 ms** with speculative echo + Display Event Scan; 0.29 ms through the app |
| Typing at 120 Hz | — | **6.0 ms** vs 18.5 ms on Druid composition |
| Desktop day, 8 h | — | **0.046 Wh** at 4K, **0.83 Wh** at 16K. Druid: 0.43 / 7.69 Wh. **9.5× / 9.2× compositor only; 4.8× / 4.7× system** |
| Retained (always-on) power | — | **0.26 mW** |
| Scroll, per 4K screen at 1,000 Hz, system | — | **223 mJ** with the Panel Scroll Store, vs 1,460 mJ for Druid composing (**6.5×**) |
| External monitor day, 4K144 | — | **0.077 Wh** with Panel Replay + inline DSC: **4.9×** under Druid on the internal-panel basis (6.4× counting the battery side only) |
| Video in a window, 1 h | — | About **1.1× system** against a power-cut Druid that also uses a Display plane (1.65× only if Druid is held warm-cut). The whole path falls **6.6×** (37.4 → 5.7 mW), mostly through Display, MFX and Kache levers (round 21) |
| Output targets | 8K60 | **16K60 · 8K240 · 4K 1,000 Hz** |
| Area | ~4 mm² | ≈ **16 / 19 / 39 / 66 mm²** for 1 / 2 / 8 / 16 Kanvas Cores (10.8 mm² is the V1-equivalent build) |

## 3. Architecture

### 3.1 Kanvas Cores (K5): scalability through cores
- V1's pipeline becomes a **Kanvas Core** at 10 G layer-px/s. Parts carry 1, 2, 8 or 16 cores.
- HWTD gates each core on its own, between bands and between frames. Per V1, HWTD schedules every unit independently; that is day-1 behaviour, not a V2 change.
- Each core has V1's "Alpha blend units: 8 parallel". V1's 16 hardware layers ("each independently scrollable, alpha-blendable, and addressable") stay as 16 layer pipes per tile.
- Multi-monitor (4K240 + 8K120 + 4K60): earliest-deadline-first scheduling, cores partitioned per output. Full-redraw worst 4 cores; typical 1.

### 3.2 Inline composition on scan-out (K6)
- 2DKR composes each band 7–31 µs before the beam reaches it and hands it to the Display tile, which owns scan-out (V1 Display page: the display engine is its own tile).
- **Per-tile beam racing** (round 9): a damage group joins the current scan if its top is more than one lead below the beam; otherwise the whole group waits, so nothing tears. Mean wait T/2 + lead. Cost: a 64-entry swap table and ~3 MB of Kache spares, under 0.01 mm².
- **Output targets:** 16K60, 8K240, 4K 1,000 Hz on 4-core parts; 8K120 and 4K 480 Hz on 1-core parts.

### 3.3 Damage and levers (K1, L1–L6b)
- **K1:** only changed 64 × 64 tiles are recomposed; a CRC skips identical ones.
- **L1:** per-tile input hash.
- **L2:** an exact, narrow datapath.
- **L3:** static layers are pre-flattened.
- **L5:** blending in the compressed domain. Constant planes are blended once per tile and all-zero planes are skipped. This takes the cost from 15 to 5.6 pJ per layer-px.
- **L6b:** bit-plane split for noisy content (stress worst 2.84 → 3.27:1).
- L4 was dropped, because 2DKR owns its own worst case. L6a (a raw path) was rejected at 1.69:1 and 2.86 W.

### 3.4 Six-channel composition (K4)
- RGBMCY end to end at source precision, matching V1's 96-bit iDP.
- Puretone mapping stays in the panel's Meridian controller, per V1 XCD-LED. 2DKR carries the channels untouched and reads the subpixel layout only for glyph coverage.

### 3.5 Vector engine (K2) and blur (K3)
- **K2:** fixed-function sparse strips (flattener → 4 × 4 tiler → analytic coverage on boundary tiles only → interior spans). 5 G boundary + 10 G span px/s per engine, 4.0–5.3 pJ/px, 1.2 mm² per engine.
  - Engines per part: 1 on 1–2-core parts, 2 on 16K parts, 4 on X9.
  - Per burst against a power-cut Druid (wake, measured shader warm 39 nJ per core for at least 4 cores, hold, dynamic): **29× (icon), 17× (button), 16× (large)**, compositor only.
- **K3:** dual Kawase blur at quarter resolution, ~6 pJ/px. A full 4K screen takes 0.10 ms.

### 3.6 Text
- **Glyph cache, measured** on 13 real pages (157,782 glyphs): 86.4% hit on first load.
- **Stress:** CJK pages and a ligature code editor. A **16 MB Kache glyph tier gives ≥ 95% steady hits on every page.**
- **Cost and rendering:** the worst first screen is 660 new glyphs (33 µs). Shaping stays on the CPU. Glyphs are analytic up to 48 px and MSDF above.
- **Misses never show.** A keypress miss takes ~50 ns, inside the compose lead. The worst cold CJK page (3,887 glyphs) takes 0.19 ms, 4.6% of a 240 Hz frame.

### 3.7 Speculative echo (typing)
- **What it does.** On key-down, 2DKR draws the predicted glyph at the caret before the app commits. Display's Event Scan (D25) then sends that one band at once.
- **Measured with HarfBuzz.** Pairs whose shaping depends on context are flagged once per font, at install. Flagged keys wait for the app. The result is **0 wrong in 10,644 echoed keys** (bound 0.1%).
- **Safety.** An echo is held until its latest deadline, so if the app's glyph arrives first, the app's glyph is drawn.
- **Coverage.** Inter-style fonts echo 74% of keys, for a 0.18 ms mean. DejaVu and JetBrains Mono echo 93–99%.
- **Name.** The technique name in docs is "speculative echo". Name options for the product, "instant echo" and "predictive echo", are on Francis's list.

### 3.8 Kanvas Motion (K7) and cadence telemetry (K8)
- **K7:** scroll and drag come from the direct input path as a layer-offset move, and animation curves (Exposé, snap) run in hardware. The OS hands 2DKR the curve, not per-frame positions.
- **K8:** refresh and damage cadence go to HWTD as telemetry. HWTD picks each output's rate. Since panel drive is paid per frame, the rate is the main remaining scroll lever (§4.6).

### 3.9 Scrolling: a 2D Kanvas feature (Display planes and the Panel Scroll Store)
- **Display planes** (round 15; Display D41 origin curve, D42 MIP scaler). The scrolled layer is a tall Kache surface, and Display reads it at a moving origin per band. 2DKR rasterises only the revealed strip: **0.35 mW of its own at 4K 1,000 Hz**.
  - Sticky headers and fixed elements are their own planes: 11 of Display's 16 per output.
  - Exposé uses 12 planes, Snap 2, with ½ and ¼ MIP levels built once by 2DKR.
- **Panel Scroll Store** (round 16; Display D45). The panel's TCON keeps a coded scroll store (2–11 MB at 4K) and drives rows from an origin. A new iDP Scroll Region command carries a rectangle, an origin and the new strip.
  - Overlays arrive as override blocks composed by Display.
  - Link traffic at 4K 1 kHz falls from 82.9 to 6.8 Gbit/s.
- **It is 2DKR's feature** (round 20), following V1's "each independently scrollable" layers. 2DKR keeps the surface, rasterises strips with six-channel subpixel coverage, runs the origin curve and issues the Scroll Region commands; Display carries them. The origin moves in whole rows of the subpixel pattern (2 rows on XCD-LED's hexagons), so stored text stays on its subpixel phase. Content that changes inside the scrolled surface is written into the store as small damage blocks (partial redraw). Only those blocks cross the link.
- **Rejected:** shifting rows inside the IGZO pixels. Analog copies drift, and readback costs as much as the link. Phones with SRAM in the pixel can shift digitally (7.8 µJ per frame).

### 3.10 Secure top layer (K9) and API routing (K10)
- **K9:** one layer is reserved for the PSM security tile (in-use indicators, secure prompts). The OS cannot cover, move or read it. It is zero-cost security: it reuses a layer pipe.
- **K10:** adds Direct2D/DirectWrite, GDI, legacy 2D, Skia/Viz and Wayland to V1's routing table. WebGL and WebGPU still go to Druid or Elementalist (V1 routing).

### 3.11 Accessibility
- Zoom 0.5 mW typical, with text re-rasterised sharp. Lens magnifier 1.7 mW.
- Colour filters, invert, greyscale, high contrast, large cursor and reduced motion add 0.

### 3.12 Node, area, memory
- **Node:** 14A-E, as V1 places it and as locked. The retained part (§4.1) sits on the 06E rail. Moving more of 2DKR to 06E is Q5 on the morning list.
- **Area:** ≈ 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 Kanvas Cores, parts-based (rounds 2–3). The V1-equivalent build is 10.8 mm².
- **Kache residency (X6):** the read set at the worst real frame is up to 1.33 GB, and 1 GB gives the 0.85 W strict worst. Kache also holds the 16 MB glyph tier and about 3 MB of racing spares, plus the Compressed Hold (8.3 / 33 MB) while an external monitor is attached.

## 4. Power and energy

### 4.1 Unit models
| Unit | Dynamic | While working | Wake | Always on |
|---|---|---|---|---|
| **V2 2DKR** | 5.6 pJ/layer-px (L5) | 5 mW/mm² of powered blocks only | ~20 nJ | **0.26 mW** |
| Druid (Xe4E), cut per frame | ~142 pJ/layer-px | 3 W while composing | 0.5 µJ (its D15) | 3.7 mW warm-cut residual |

**Where the 0.26 mW comes from** (round 14). V1's 06E figure "<0.3 nA/µm" gives 0.018 nW per bit at the 0.2 V retention rail, or 0.15 mW/MB. The parts:
- damage table and descriptors: 0.002 mW;
- always-on micro-core: 0.05 mW;
- retention flops: 0.01 mW;
- retained-rail regulator: 0.2 mW, which is conservative.

The 16 MB glyph tier costs 2DKR nothing, because Kache is retained for the whole chip anyway.

### 4.2 Worst case
Strict worst on measured frames: **0.85 W** with 1 GB Kache (0.63 W with 2 GB). That holds V1's "under a watt" on real pages, the worst one included.

### 4.3 Desktop day, 8 h (browse 3 h, office 3 h, video 2 h)
| | 4K | 16K |
|---|---|---|
| **V2 2DKR** | **0.046 Wh** | **0.83 Wh** |
| Druid, cut and woken per frame | 0.43 Wh | 7.69 Wh |
| V1 2DKR | 0.95 Wh | 17.3 Wh |
| Panel link + SDR drive (same for all) | 0.055 Wh | 1.04 Wh |
| **V2 vs Druid** | **9.5× compositor only, 4.8× system** | **9.2× / 4.7×** |

Office at 4K: 2DKR 0.5 mW vs Druid 5.6 mW (11×, compositor only).

### 4.4 Page load, bursts, video
- **Page load** (13 measured pages, first byte to final pixel, display work only): **2DKR 1.06 mJ vs Druid 28.0 mJ (26×, compositor only)**, or 18× if Druid also gets L3.
- **Vector bursts:** 29× / 17× / 16× (§3.5).
- **Video in a window**, one hour of 4K60 in a 2560 × 1440 window. Fair baseline: a power-cut Druid that also puts the video on a Display plane (round 20). **1.24× (MFX to ZAM) to 1.78× (MFX to a Kache ring) on compositor and memory, about 1.1× on the system.** Druid's excess is almost all its warm-cut residual (3.7 vs 0.26 mW). Against Druid composing the video it is 4.9× (round 14), but that is not the fair case.

- **Round 21, video system figure.** 2DKR's floor drops to ~0.06 mW (shared 06E always-on regulator, retention-only island, micro-core clock-gated and woken by HWTD on damage). The video system is set by the shared path, not the compositor: at 24 fps it splits **panel link 3.54, panel drive 3.98, memory 1.19, Display 0.53, 2DKR 0.12 mW**. A zero-power compositor would cap the ratio at 1.41×. With damage-aware video (K1 tiles on the video plane, from MFX skip blocks and letterbox, proposed), system is **1.65×** against a Druid held warm-cut, 1.30× against deep-cut, and **1.14× under HWTD's own policy** (Druid fully off while the controls are hidden). The report claims about 1.1×. The whole path drops 6.6× (37.4 → 5.67 mW), with the owner of each lever named in round-21.md.

### 4.5 Window animations (compositor only)
- **Exposé, 8 windows over 250 ms:** 71 mJ at 1,000 Hz, 9.0 mJ at 120 Hz (10–11×).
- **Snap:** 40 / 4.9 mJ (12×).
- **As Display planes**, at the like-for-like 5.6 pJ blend: a further 1.0–1.9×.

### 4.6 Scrolling, whole display path
Per 4K screen at 1,000 Hz, electrical link, SDR drive:

| Path | mJ per screen |
|---|---|
| Druid composes | 1,460 |
| 2DKR composes | 433 |
| 2DKR + Display plane | 423 |
| **2DKR + Panel Scroll Store** | **223** |

- **Scrolling is bound by panel drive**, because every pixel is rewritten each frame.
- **The store's gain:** 1.9× over the plane path with the compositor counted, 1.55× on Display's display-path-only basis, and 6.4× on link and compositor alone.
- **At 120 Hz:** 27 mJ per screen. HWTD picks the rate (K8).
- **Per frame** (round 21; 2 screens/s; store path vs Druid): 120 Hz **454 µJ** vs 2,920 (6.4×, 55 mW); 240 Hz **450 µJ** (6.5×, 108 mW); 1,000 Hz **447 µJ** (6.5×, 447 mW). Drive is 373 µJ of each frame.

### 4.7 External monitors (system = SoC side: compositor, display memory, DSC encode, PHY)
| 8 h day | 4K144 VRR | 8K60 |
|---|---|---|
| Druid, display as today | 1.50 Wh | 3.87 Wh |
| 2DKR + Compressed Hold | 0.59 Wh | 1.27 Wh |
| **2DKR + Panel Replay + inline DSC** | **0.077 Wh** | **0.21 Wh** |

- **Against Druid with the same display features:**
  - with Panel Replay and inline DSC: **6.4× (4K) and 6.9× (8K) on the battery side**. With the monitor's drive counted on the internal-panel basis, it is **4.9×**, matching the internal panel's 4.8× (round 20);
  - with Panel Replay alone: 4.8–4.9×;
  - without Panel Replay: 1.65–2.7×. A trained DP/HDMI link runs all day for every compositor (0.32 Wh at 4K144).
- **Hold write:** with Compressed Hold on, damaged slices are still written once, compressed, into the hold copy. That is in the hold rows.

### 4.8 One basis for 4.8× and 4.9× (round 21)
Both count the compositor, its memory, the panel link and the panel drive (damaged pixels × 45 pJ, SDR).
- Internal 4K: 0.046 + 0.055 = **0.101 Wh** vs 0.43 + 0.055 = 0.485 Wh → **4.8×**.
- External 4K144 (Panel Replay + inline DSC): 0.077 + 0.029 = **0.106 Wh** vs 0.490 + 0.029 = 0.519 Wh → **4.9×**.
- The external SoC figure already includes the link PHY and DSC encode. 6.4× is the battery side only.

## 5. Latency (chip side)

| Task | Path | 60 Hz | 120 Hz | 240 Hz | 1,000 Hz |
|---|---|---|---|---|---|
| Typing | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | V1 2DKR | 18.8 | 10.4 | 6.27 | 3.10 |
| | **V2 2DKR**, beam racing | **10.2** | **6.01** | **3.92** | **2.34** |
| Scroll / drag | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | **V2 2DKR** | **17.3** | **8.96** | **4.80** | **1.63** |

Assumptions for the table above: 1 kHz poll, OS 0.3 ms, app 1.0 ms. The rows below use the fast paths (8 kHz HID poll, direct input, app fast path).

| Keypress at 1,000 Hz, input to photon at the caret row | ms |
|---|---|
| **Speculative echo + Display Event Scan** | **0.14** |
| Echo on Inter-style fonts (26% wait for the app) | 0.18 |
| App path + Event Scan (Display's 0.25 ms figure is this path) | 0.29 |
| Beam racing only | 0.76 |

**Typing while a scroll runs** (round 21):
- Caret in a fixed field (chat box), or inside the scrolling surface: still **0.14 ms** at every rate. 2DKR runs both the echo and the origin curve, so it places the echo where the caret will be when its band is scanned.
- A key that itself scrolls (Enter at the bottom) needs a full rescan: **1.71 ms** at 1,000 Hz (1.21 with scan on demand), 6.3 / 4.2 at 240 Hz, 12.3 / 8.2 at 120 Hz. This holds for every compositor.

V1's "<100 μs" is the I/O tile's display-tunnel bound, not an input-to-photon figure.

## 6. Cross-tile dependencies (status)

| # | Partner | Item | Status |
|---|---|---|---|
| X1 | Display | Scan-line counter, jitter ≤ 3 µs | **Met** (D10, ~0.15 µs) |
| X2 / X2b | Display | Scan start on demand; Event Scan / D25 single-band insert | Agreed |
| X3 / X3b / X3c | I/O, OS | Direct input path; key events to an LPE core; key-down straight to 2DKR | Proposed (I/O owns X3) |
| X4 | Display | Late-band safety | **Met** by In-Pixel Hold (16K replay buffer dropped) |
| X5 | XCD-LED panel | Puretone mapping stays in Meridian | Matches V1 |
| X6 | Kache | Residency for the read set | Proposed |
| X7 | Display | Plane origin curve, MIP scaler, one blend figure | **Accepted** (D41, D42; 5.6 pJ like-for-like) |
| X8 | Display | Block Max sideband from Puretone metadata | **Accepted** by 2DKR |
| X9 | Display + panel maker | Panel Scroll Store, iDP Scroll Region | **Accepted** as proposed (D45); needs the panel maker |
| X10 | Display | Inline DSC from 2DKR's stream; Compressed Hold in Kache | **Accepted** |

## 7. What must come true
- **Kache:** about 1 GB of residency for the worst real frame, the 16 MB glyph tier, and 8–33 MB for an external monitor's hold.
- **OS:** the OS hands 2DKR animation curves and scroll offsets (as DirectComposition and Core Animation already do), registers the focused text field for echo, and routes 2D APIs to 2DKR (K10).
- **Fonts:** the font service builds the echo flag table at install, about 1 KB per font.
- **Panel maker:** a TCON scroll store (2–11 MB at 4K, reads ≤ ~0.5 pJ/bit), the iDP Scroll Region command, and In-Pixel Hold (Display D13/D14).
- **External monitors:** Panel Replay with selective update (DP 2.0+) for the 6.4× case.
- **Display tile:** D10, D25, D41, D42, D45 and inline DSC, as agreed.

## 8. Proposed defaults taken (not node decisions; Francis can change any)
| Question | Proposed default |
|---|---|
| Q1 area | Carry the parts-based figure per SKU: ≈ 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 cores. V1's ~4 mm² is recorded as the V1 figure. |
| Q2 two layer stacks | 2DKR composes the desktop and hands composed layers to the Display tile's planes. The Display tile is the final stack and does scan-out. |
| Q4 F-suffix | F parts keep 2DKR (the machine still needs a desktop); the wording becomes "no 3D GPU". |
| Q6 lineage | Cite the Amiga blitter (1985) and IBM 8514/A (1987), not "every PC from the IBM PC/AT". |
| Q7 output targets | 16K60 / 8K240 / 4K 1,000 Hz on 4-core parts; 8K120 / 4K 480 Hz on 1-core parts. |
| Q8 "no competitor" | Keep it, worded as "the whole desktop", which no shipping chip composes without its GPU. |
| K1–K10 | Keep all ten. Each passed the purpose check against V1 (v1-reread.md). |
| Levers | Keep L1, L2, L3, L5, L6b. L4 dropped, L6a rejected. |
| Panel drive basis | Display PR 643: 15 pJ × 3 writes SDR, 6 HDR. |

## 9. Morning list for Francis
1. **Q5, node** (a node decision, so his). V1's LPNPU page puts 2DKR on the 06E LP Island. The options:
   - (a) keep 14A-E, which is locked and is this report's working assumption;
   - (b) move 2DKR to 06E;
   - (c) split: one always-on Kanvas Core plus 4 layer pipes on 06E, with the scalable cores on 14A-E.

   The retained part already runs on the 06E rail (round 13).
2. **V1 wording** (v1-conflicts.md):
   - Stage 6 "Direct scanout to panel": the Display tile owns scan-out.
   - F-suffix "no iGPU at all": 2DKR is still present.
   - The IBM PC/AT lineage line.
   - 16384 vs 15360 × 9600.
3. **Name for the typing feature:** "instant echo" or "predictive echo". The technique name stays "speculative echo".
4. **K1–K10 and Q1/Q7:** confirm the defaults in §8 or change any of them.

## 10. Corrections made along the way (so earlier figures aren't reused)
- Round 6's 0.9 mW scroll counted only the revealed strip. It is right only as 2DKR's own share (round 15). The whole screen still moves (round 14).
- Rounds 1–15 quoted compositor-only ratios without saying so (round 16). All ratios are now labelled.
- The 9.7 fJ/bit "link" was the FOveros 2.0 hop to the Display tile, not the panel link (round 16).
- Panel drive: round 2's 1 pJ per write is retired. The basis is Display PR 643.
- Awake-Druid baselines (24 Wh, 4.5 J, the 3 W floor) were removed in round 12, after Francis's rule.
- Druid has 20 cores, and its measured shader warm is 39 nJ per core with at least 4 cores (Druid PRs 560, 565).

## 11. File index
- SUMMARY.md: short version.
- v1-framing.md, v1-reread.md, v1-conflicts.md, inherited.md: V1 sources and checks.
- round-1-proposals.md to round-21.md: the work. Each round file opens with a file-status line saying what still holds.
- cross-tile-dependencies.md: X1–X10.
- open-questions.md: the Q list, with the defaults from §8.
- measure/: measured pages, glyph corpora, echo flags.
- Scripts: round-N-calc.py (run with `python3 -I`).
