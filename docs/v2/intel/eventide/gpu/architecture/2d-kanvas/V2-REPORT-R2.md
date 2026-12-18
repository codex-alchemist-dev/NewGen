# 2D Kanvas Renderer (2DKR) V2: report, revision 2 (per family)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): all V2 proposals in this folder are rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Only decisions Francis picked himself stand (Display tile owns scan-out, Dec 15). See **V1-AUDIT.md** for the verbatim V1 re-read and every place this work missed or contradicted V1.

Status: **Dec 18 2026, updated by round 23 (family pages win over the generated SKU pages, Francis). Replaces V2-REPORT.md, which Francis rejected** because it (like many V2 pitches) assumed ZAM and Kache Kore on every family. Every figure here is built on each family's memory and cache from the V1 family, hub and tile pages (rounds 22–23). Everything is **Proposed** until Francis decides; non-node questions carry a *proposed default* (§9).

**Ratios** are labelled **compositor only** (the composing unit, its memory traffic, its wakes) or **system** (plus panel link and panel drive, identical whichever unit composes; drive basis Display PR 643: 15 pJ per subpixel write × damaged px × 3 writes SDR). Baselines: HWTD power-cuts Druid whenever no 3D work is queued; Druid is compared cut and woken per frame, never awake.

---

## 1. Headlines
V2 headlines, identity lines and taglines are Francis's to set; this report proposes none and claims no V1 wording carries over. V1's own text is quoted for reference in v1-framing.md.

## 2. The families (V1 family pages; hub and tile pages where those are silent)

| Family | Main memory | Kache Kore | LP Island | Kanvas Cores (proposed) |
|---|---|---|---|---|
| **Atom 500 / Atom Ultra 500** (phones) | **LPDDR6X, no ZAM** | **None** | Yes (8 MB LP Island L3, 06E) | 1 |
| **Core 500** (fanless) | ZAM | 2–12 GB | Yes (LP Island only) | 2 |
| **Core i500** | **DDR6, no ZAM** | 4–12 GB | **No** (no NPU) | 2 |
| **Core Ultra 500** | ZAM (+ optional DDR6) | 8–12 GB | Yes | 4 |
| **Xeon 500** | ZAM (+ DDR6) | 12 GB (X7) / 16 GB (X9) | Yes | 16 |

- Kache sizes are the canonical V2 table (Kache Kore README, Francis's Dec 17 card: min(4 × V1, 12 GB), X9 16 GB); Atom and Atom Ultra have none. 4 GB was V1's figure. 2DKR needs ≤ 1.25 GB and the smallest Kache is 2 GB, so no figure moves.
- Display: no family page sets a per-family maximum; the Display tile gives iDP 1.0 up to 16K @ 1,200 Hz and six displays. Figures below are **per panel class** (phone 120 Hz, 5K240, 8K480, 16K1200). A family with fewer cores drives the big classes on damage, planes and scroll.
- Memory energy: Kache 0.4, ZAM 1.8, LPDDR6X 3.5, DDR6 10 pJ/bit (assumptions; LPDDR ≈ ⅓ of DDR5 power per Micron).

## 3. V2 at a glance (per family)

| Claim | Atom / Atom Ultra | Core / Core i500 / Core Ultra | 8K480 panel | 16K1200 panel |
|---|---|---|---|---|
| Desktop day, 8 h | **0.140 Wh** on a 1,440 × 3,120 phone panel; Druid 0.569 (**4.1× compositor only, 3.5× system**) | **0.046 Wh** at 4K (i500 0.044); Druid 0.434 (**9.5× / 4.8×**; i500 9.8× / 4.9×) | as Core at 4K | **0.78 Wh** at 16K; Druid 7.21 (9.2× / 4.7×) |
| Strict worst, 60 Hz content | 0.15 W on its phone panel; 0.24 W at 5K | 0.06 W at 5K | 0.13 W at 8K | **0.59 W** at 16K |
| Strict worst, max refresh, every frame new | 0.98 W at 5K240 | 0.23 W | 1.05 W at 480 Hz | 11.7 W at 1,200 Hz: HWTD caps full redraws; 1,200 Hz runs on damage and planes |
| Typing (echo + Event Scan) | 0.14 ms | 0.14 ms (i500 0.16) | 0.14 ms | 0.14 ms |
| Beam racing only | 2.19 ms @ 240 Hz | 2.19 (i500 2.21) | 1.15 @ 480 Hz | 0.52 @ 1,200 Hz |
| Scroll, plane path, system | **6.8×** vs Druid @ 240 Hz | 4.5× @ 240 Hz | 4.5× @ 480 Hz | 4.5× @ 1,200 Hz |
| Video in a window, system | ~1.0–1.1× (HWTD policy) | ~1.0–1.1× | ~1.0–1.1× | — |
| Always-on | 0.56 mW (0.26 + 2 MB LP-L3 partition 0.30) | 0.26 mW (i500 ~0.05, parked in Kache) | 0.26 mW | 0.26 mW |
| Lossless compression (measured, 96-bit Puretone) | worst 5.67:1, median 52.7:1 on 14 real pages (all families) | | | |

## 4. Architecture

### 4.1 Kanvas Cores (K5), per family
- V1's pipeline becomes a Kanvas Core at 10 G layer-px/s; HWTD gates each core on its own (V1 day-1 behaviour). Each core has V1's "Alpha blend units: 8 parallel"; 16 layer pipes per tile.
- **Per family** (proposed, round 23): 1 core on Atom/Atom Ultra; 2 on Core 500 and Core i500; 4 on Core Ultra 500; 16 on Xeon 500. **Per panel class** (full 4-layer redraw): 5K240 needs 2 cores (14.2 G layer-px/s), 8K480 needs 8, 16K needs 16 up to 240 Hz; at 1,200 Hz only damage, planes and scroll. A family with fewer cores than its panel class needs runs that panel on damage, planes and scroll.
- Area, parts-based: ≈ 16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 cores. V1's ~4 mm² stays the V1 figure. **The 1-core figure is large for a phone package: flagged for Francis (§10).**

### 4.2 Inline composition on scan-out (K6)
- 2DKR composes each band 7–31 µs ahead of the beam and hands it to the Display tile, which owns scan-out. Per-tile beam racing (round 9): mean wait T/2 + lead, no tearing.
- **Racing spares:** in Kache on Kache families (~3 MB at 16K, ~0.3 MB at 5K); in the LP-L3 partition on Atom.
- **Outputs:** whatever the Display tile drives (iDP 1.0 up to 16K @ 1,200 Hz). The rejected report's separate 2DKR targets are withdrawn.

### 4.3 Damage and levers (K1, L1–L6b)
- **K1:** only changed 64 × 64 tiles are recomposed; a CRC skips identical ones.
- **L1:** per-tile input hash.
- **L2:** an exact, narrow datapath.
- **L3:** static layers are pre-flattened.
- **L5:** blending in the compressed domain. Constant planes are blended once per tile and all-zero planes are skipped. This takes the cost from 15 to 5.6 pJ per layer-px.
- **L6b:** bit-plane split for noisy content (stress worst 2.84 → 3.27:1).
- L4 was dropped, because 2DKR owns its own worst case. L6a (a raw path) was rejected at 1.69:1 and 2.86 W.

### 4.4 Six-channel composition (K4)
- RGBMCY end to end at source precision, matching V1's 96-bit iDP.
- Puretone mapping stays in the panel's Meridian controller, per V1 XCD-LED. 2DKR carries the channels untouched and reads the subpixel layout only for glyph coverage.

### 4.5 Vector engine (K2) and blur (K3)
- **K2:** fixed-function sparse strips (flattener → 4 × 4 tiler → analytic coverage on boundary tiles only → interior spans). 5 G boundary + 10 G span px/s per engine, 4.0–5.3 pJ/px, 1.2 mm² per engine.
  - Engines per part: 1 on 1–2-core parts, 2 on 4-core parts, 4 on 16-core parts.
  - Per burst against a power-cut Druid (wake, measured shader warm 39 nJ per core for at least 4 cores, hold, dynamic): **29× (icon), 17× (button), 16× (large)**, compositor only.
- **K3:** dual Kawase blur at quarter resolution, ~6 pJ/px. A full 4K screen takes 0.10 ms.

### 4.6 Text and glyphs, per family
- Measured on 13 real pages (157,782 glyphs): 86.4% first-load hit; worst first screen 660 new glyphs (33 µs). Shaping stays on the CPU; analytic glyphs to 48 px, MSDF above. A keypress miss takes ~50 ns, inside the lead.
- **Kache families:** a 16 MB Kache glyph tier gives ≥ 95% steady hits on every page, CJK and ligature editors included.
- **Atom (no Kache): LP-L3 Kanvas partition (new, proposed).** HWTD way-partitions 2 MB of the LP Island's 8 MB L3 for glyphs, descriptors and racing spares, retained at 06E cost (0.15 mW/MB = 0.30 mW), no new area. Phone text is smaller, but the 2 MB hit rate must be measured; misses re-rasterise from LPDDR6X.

### 4.7 Speculative echo (typing)
- **What it does.** On key-down, 2DKR draws the predicted glyph at the caret before the app commits. Display's Event Scan (D25) then sends that one band at once.
- **Measured with HarfBuzz.** Pairs whose shaping depends on context are flagged once per font, at install. Flagged keys wait for the app. The result is **0 wrong in 10,644 echoed keys** (bound 0.1%).
- **Safety.** An echo is held until its latest deadline, so if the app's glyph arrives first, the app's glyph is drawn.
- **Coverage.** Inter-style fonts echo 74% of keys, for a 0.18 ms mean. DejaVu and JetBrains Mono echo 93–99%.
- **Name.** The technique name in docs is "speculative echo". Name options for the product, "instant echo" and "predictive echo", are on Francis's list.

### 4.8 Kanvas Motion (K7) and cadence telemetry (K8)
- **K7:** scroll and drag come from the direct input path as a layer-offset move, and animation curves (Exposé, snap) run in hardware. The OS hands 2DKR the curve, not per-frame positions.
- **K8:** refresh and damage cadence go to HWTD as telemetry. HWTD picks each output's rate. Since panel drive is paid per frame, the rate is the main remaining scroll lever (§4.6).

### 4.9 Scrolling: a 2D Kanvas feature, per family
- 2DKR owns scrolling (V1: layers "each independently scrollable"). It keeps the scroll surface, rasterises revealed strips with six-channel subpixel coverage, runs the origin curve (K7) and drives the panel commands; the origin moves in whole rows of the subpixel pattern, so text stays on its subpixel phase. Partial redraws land as damage blocks.
- **Where the surface lives:** Kache on Kache families; compressed in LPDDR6X on Atom.
- **Display planes** (Display D41/D42) on every family. **Panel Scroll Store** in the TCON (Display D45) is optional, worth most on 1,200 Hz panels. **Atom phones:** panels with SRAM in the pixel shift rows digitally (7.8 µJ a frame, round 16), doing the store's job.
- Typing while a scroll runs stays at 0.14 ms (caret in a fixed field or inside the surface). A key that itself scrolls needs a full rescan: T/2 + 0.95 T + 0.26 ms (1.5 ms at 1,200 Hz, 6.3 ms at 240 Hz; less with scan on demand).

### 4.10 Secure top layer (K9) and API routing (K10)
- **K9:** one layer is reserved for the PSM security tile (in-use indicators, secure prompts). The OS cannot cover, move or read it. It is zero-cost security: it reuses a layer pipe.
- **K10:** adds Direct2D/DirectWrite, GDI, legacy 2D, Skia/Viz and Wayland to V1's routing table. WebGL and WebGPU still go to Druid or Elementalist (V1 routing).

### 4.11 Accessibility
- Zoom 0.5 mW typical, with text re-rasterised sharp. Lens magnifier 1.7 mW.
- Colour filters, invert, greyscale, high contrast, large cursor and reduced motion add 0.

### 4.12 Node, retention, memory, per family
- **Node:** 14A-E as V1 places it. Q5 (move to 06E or split) applies only to families with an LP Island.
- **Retention:** on LP-Island families the retained part sits on the 06E rail: 0.26 mW (round 13); round 21's 0.06 mW option (shared 06E always-on regulator) stays proposed. **Core i500 (no LP Island, new, proposed):** 2DKR parks its few KB of state in Kache at cut; a PSM-style HVT keeper on 14A-E holds the wake comparator (~0.03 mW); always-on ~0.05 mW; cold wake up to ~17 µs.
- **Memory:** Kache residency (X6) for the worst read set: 125 MB at 5K, 281 MB at 8K, 1.25 GB at 16K, inside every Kache size (2 GB smallest). **Atom:** everything not in the LP-L3 partition is compressed in LPDDR6X.

## 5. Power and energy

### 5.1 Unit models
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

On Atom, read the memory term at LPDDR6X (3.5 pJ/bit) for both units; on Kache families at Kache (0.4 pJ/bit).

### 5.2 Desktop day, 8 h (browse 3 h, office 3 h, video 2 h), each family on its own memory and panel
| Family | Panel | 2DKR | Druid, cut and woken per frame | Panel link + drive | Compositor only | System |
|---|---|---|---|---|---|---|
| **Atom / Atom Ultra** | 1,440 × 3,120 | **0.140 Wh** | 0.569 Wh | 0.030 Wh | **4.1×** | **3.5×** |
| Core 500, Core Ultra 500, Xeon 500 (4K panel) | 4K | **0.046** | 0.434 | 0.055 | 9.5× | 4.8× |
| Core i500 | 4K | **0.044** | 0.434 | 0.055 | 9.8× | 4.9× |
| 16K1200 panel (Xeon 500) | 15,360 × 9,600 | **0.78** | 7.21 | 0.98 | 9.2× | 4.7× |

### 5.3 Strict worst case (worst measured real frame 5.67:1, 4 full layers, every tile changing)
| Family | 60 Hz content | Every frame new at max refresh |
|---|---|---|
| Atom, own phone panel (120 Hz) | **0.15 W** | |
| Atom at 5K240 | 0.24 W | 0.98 W (LPDDR6X-bound, 30 GB/s) |
| Core / i500 / Ultra at 5K240 | 0.06 W | 0.23 W |
| 8K480 panel | 0.13 W | 1.05 W |
| 16K1200 panel | **0.59 W** | 11.7 W at 1,200 Hz |

V1's "under a watt" holds on every family's own panel and for 60 Hz content at every family's maximum. Above that, HWTD caps full-redraw rate (K8); high refresh runs on damage, planes and scroll.

### 5.4 Page load, bursts, animations
Compositor-only ratios from rounds 10–14 (page load 26×, vector bursts 29× / 17× / 16×, Exposé and Snap 10–12×) were measured on Kache. On Kache families they stand. On Atom the memory term moves to LPDDR6X for both units: 2DKR's per-px cost rises but Druid's framebuffer round trip rises more, so the ratios hold or rise. Atom re-measure is listed in §8.

### 5.5 Window animations (compositor only)
- **Exposé, 8 windows over 250 ms:** 71 mJ at 1,000 Hz, 9.0 mJ at 120 Hz (10–11×).
- **Snap:** 40 / 4.9 mJ (12×).
- **As Display planes**, at the like-for-like 5.6 pJ blend: a further 1.0–1.9×.

### 5.6 Video, one hour in a window, system
Video goes on a Display plane on every family. 2DKR's credit is small everywhere: 1.10–1.40× against a Druid held warm-cut, **1.01–1.09× under HWTD's own policy** (Druid fully off while the controls are hidden). The shared path (panel link and drive, memory, Display) sets the figure; on Atom the frame read is LPDDR6X, not a Kache ring. Round 21's whole-path levers (content-rate refresh, damage-aware video) apply on every family and belong mostly to Display, MFX and memory.

### 5.7 Scrolling, plane path, at each family's maximum refresh (system, 2 screens/s)
| Family | 2DKR | Druid | Ratio | Panel drive per frame |
|---|---|---|---|---|
| Atom, 5K240 | 2,565 µJ | 17,332 µJ | **6.8×** | 664 µJ |
| Core / i500 / Ultra, 5K240 | 1,505 | 6,801 | 4.5× | 664 |
| 8K480 panel | 3,383 | 15,301 | 4.5× | 1,493 |
| 16K1200 panel | 15,026 | 68,001 | 4.5× | 6,636 |

With a Panel Scroll Store (1,200 Hz panels) the link and compositor terms fall further (round 16/21: 447 µJ/frame at 4K, 6.5×).

### 5.8 External monitors
Round 19's case (Panel Replay + 2DKR inline DSC) holds on Kache families: 4.9× system on the internal-panel basis. The **Compressed Hold** lives in Kache there; **on Atom it goes to LPDDR6X** (or Panel Replay alone). Atom phones drive an external display mainly when docked.

## 6. Latency (chip side), per family

| Family (max refresh) | Echo + Event Scan | App path + Event Scan | Beam racing only |
|---|---|---|---|
| Atom, Core, Core Ultra (240 Hz) | **0.14 ms** | 0.29 | 2.19 |
| Core i500 (240 Hz; cold restore from Kache) | **0.16** | 0.31 | 2.21 |
| 8K480 panel (480 Hz) | **0.14** | 0.29 | 1.15 |
| 16K1200 panel (1,200 Hz) | **0.14** | 0.29 | 0.52 |

Event Scan (Display D25) needs a hot-standby panel (D14). Speculative echo: 0 wrong in 10,644 echoed keys (HarfBuzz; context pairs flagged at font install). V1's "<100 μs" is the I/O tile's display-tunnel bound, not input-to-photon.

## 7. Cross-tile dependencies (status)

| # | Partner | Item | Status |
|---|---|---|---|
| X1 | Display | Scan-line counter, jitter ≤ 3 µs | **Met** (D10, ~0.15 µs) |
| X2 / X2b | Display | Scan start on demand; Event Scan / D25 single-band insert | Agreed |
| X3 / X3b / X3c | I/O, OS | Direct input path; key events to an LPE core (not on Core i500, which has no LPE); key-down straight to 2DKR | Proposed (I/O owns X3) |
| X4 | Display | Late-band safety | **Met** by In-Pixel Hold (16K replay buffer dropped) |
| X5 | XCD-LED panel | Puretone mapping stays in Meridian | Matches V1 |
| X6 | Kache | Residency for the read set, on Kache families only (Atom has no Kache: LP-L3 partition instead) | Proposed |
| X7 | Display | Plane origin curve, MIP scaler, one blend figure | **Accepted** (D41, D42; 5.6 pJ like-for-like) |
| X8 | Display | Block Max sideband from Puretone metadata | **Accepted** by 2DKR |
| X9 | Display + panel maker | Panel Scroll Store, iDP Scroll Region | **Accepted** as proposed (D45); needs the panel maker |
| X10 | Display | Inline DSC from 2DKR's stream; Compressed Hold in Kache | **Accepted** |

## 8. What must come true
- **Kache families:** Kache residency for the worst read set (≤ 1.25 GB at 16K), the 16 MB glyph tier, racing spares and any external Compressed Hold.
- **Atom:** HWTD way-partitions 2 MB of LP Island L3 for 2DKR; glyph hit rate at 2 MB measured on phone text; phone panels with SRAM-in-pixel shifting or plane scrolling.
- **Core i500:** state parking in Kache plus a 14A-E HVT keeper; X3c key-down straight to 2DKR (no LPE core).
- **OS:** curves and scroll offsets handed to 2DKR, focused text field registered for echo, 2D APIs routed to 2DKR (K10). **Fonts:** echo flag table at install (~1 KB per font).
- **Panel makers:** In-Pixel Hold / hot standby for Event Scan (D13/D14); TCON scroll store on 1,200 Hz panels (optional).
- **Display tile:** D10, D25, D41, D42, D45 and inline DSC, as agreed.
- **Re-measure on Atom:** page load, bursts and animation ratios on LPDDR6X.

## 9. Proposed defaults taken (not node decisions; Francis can change any)
| Question | Proposed default |
|---|---|
| Q1 area | Parts-based per family: 1 core (Atom) ≈ 16 mm², 2 cores (Core 500, i500) ≈ 19, 4 (Core Ultra) ≈ 26, 16 (Xeon) ≈ 66 mm². V1 ~4 mm² recorded. |
| Q2 layer stacks | 2DKR composes; the Display tile is the final stack and does scan-out. |
| Q4 F-suffix | F parts keep 2DKR (wording is Francis's). |
| Q6 lineage facts | The first dedicated 2D engines were the Amiga blitter (1985) and IBM 8514/A (1987); how a page uses this is Francis's. |
| Q7 output targets | No separate 2DKR targets: whatever the Display tile drives; cores per family as §4.1. |
| Atom memory | LP-L3 2 MB partition + LPDDR6X (no Kache, no ZAM). |
| Core i500 retention | Parked in Kache + 14A-E keeper (no LP Island). |
| K1–K10, levers | Keep all ten; L1, L2, L3, L5, L6b; L4 dropped; L6a rejected. |

## 10. Morning list for Francis
1. **Q5, node** (LP-Island families only): keep 14A-E (working assumption), move 2DKR to 06E, or split (one always-on core + 4 pipes on 06E).
2. **Atom area:** is ~16 mm² of 14A-E acceptable on a phone package, or should Atom carry a cut-down core (no vector engine, fewer pipes)?
3. **V1 wording:** stage 6 "Direct scanout to panel" (Display owns scan-out); F-suffix "no iGPU at all"; IBM PC/AT line; 16384 vs 15360 × 9600
4. **Typing feature name:** his to choose; options so far "instant echo", "predictive echo" (technique name in docs: "speculative echo").
6. **Headlines and wording** (Q8 "no competitor" line and all V2 headlines): his.
5. Confirm the defaults in §9.

## 11. Corrections (so rejected figures aren't reused)
- **Atom has no ZAM and no Kache Kore** (V1 family, hub and CPU pages). Every Atom figure is now on LPDDR6X plus a 2 MB LP-L3 partition.
- **Core i500 has no ZAM and no LP Island** (family page, settled by Francis); DDR6 plus Kache. Its retention moved to Kache parking.
- **Generated SKU pages are not a source** (Francis): per-family Kache sizes and display maxima taken from them are withdrawn (round 23).
- **Output targets** are panel classes (phone, 5K240, 8K480, 16K1200), not per-family maxima; the 4K 1,000 Hz figures apply only to 1,200 Hz panels.
- **Worst case** is now quoted per panel class; the old 0.85 W (16,384 × 9,600, 1 GB Kache) is replaced by the 16K1200 panel's 0.59 W (15,360 × 9,600, 16 GB Kache on X9).
- Earlier corrections stand: round 6's 0.9 mW scroll was strip-only; ratios are labelled; 9.7 fJ/bit is the FOveros 2.0 hop; panel drive per Display PR 643; awake-Druid baselines removed.

## 12. File index
- **Deck (revision 2, 15 slides, no filler):** https://claude.ai/artifact/WXUWnq5ZJrtytQN1awbHNL. The rejected deck (https://claude.ai/artifact/5V4ra4W3GE2sDGcg5T32Yi) carries a REJECTED banner.
- **round-22.md / round-22-calc.py:** the per-family figures. **round-23.md:** family pages over SKU pages.
- V2-REPORT.md: the rejected report, kept for the record. SUMMARY.md: short version.
- v1-framing.md, v1-reread.md, v1-conflicts.md, inherited.md: V1 sources and checks.
- round-1-proposals.md to round-21.md and their scripts: the earlier work (Kache-based figures there apply to Kache families only).
- cross-tile-dependencies.md, open-questions.md, measure/.
