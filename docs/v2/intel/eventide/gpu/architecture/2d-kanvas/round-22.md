# Round 22: every figure redone per family, from the V1 SKU pages

File status: **current (Dec 18 2026).** Proposed, like everything here. Script: `round-22-calc.py` (run with `python3 -I`).

**Why.** Francis rejected the V2 pitches, this one included. Many of them assumed every family has ZAM and Kache Kore. This round reads every V1 family and SKU page (Intel/Eventide/Family, Intel/Eventide/SKU) and redoes each figure on the family's real memory, cache and display.

## 1. What V1 says, per family
| Family | Main memory | Kache Kore (L4) | LP Island | Native display max (V1 SKU pages) | 2DKR, Druid |
|---|---|---|---|---|---|
| Atom 500 (A3–A9), Atom Ultra 500 (P3–P9) | **LPDDR6X on-package. No ZAM** | **None** ("phone-scale package has no room for the bLLC interposer"); ~8 MB SRAM total, LP Island L3 8 MB | Yes | 5,120 × 2,880 @ 240 Hz, 2 displays | Both present |
| Core 500 (C3–C9) | ZAM | 0.5 GB (C3) to 3 GB (C9) | Yes (LP Island only) | 5K240 × 2 | Both present |
| Core i500 (I3–I9) | **DDR6 off-package. No ZAM** | 1–4 GB | **No** | 5K240 × 2 | Both present; no NPU |
| Core Ultra 500 (U3–U9) | ZAM (+ optional DDR6) | 2–4 GB | Yes | 5K240 × 2 | Both present |
| Xeon 500 X7 | ZAM | 3 GB | Yes | 7,680 × 4,320 @ 480 Hz × 4 | Both present |
| Xeon 500 X9 | ZAM | 4 GB | Yes | 15,360 × 9,600 @ 1,200 Hz × 6 | Both present |

**V1 conflict noted, not settled:** the SKU pages say "The LP Island is present on every Eventide SKU", but the Core i500 family page says "No Low Power Island". This round follows the family page for i500.

**Memory energy used** (assumptions, labelled):
- Kache: 0.4 pJ/bit.
- ZAM: 1.8 pJ/bit (as before).
- LPDDR6X on-package: 3.5 pJ/bit.
- DDR6 off-package: 10 pJ/bit. LPDDR draws about a third of DDR5's power ([Micron, via PC Gamer](https://www.pcgamer.com/hardware/memory/microns-low-power-dram-consumes-approximately-one-third-the-power-of-ddr5-in-ai-data-center-workloads-but-im-not-sure-thats-good-news/)).
- Druid and 2DKR always share the part's memory, so a change hits both sides.

## 2. What the rejected report got wrong
1. **Atom used Kache everywhere.** The 16 MB glyph tier, racing spares, the scroll surface, the video ring, the Compressed Hold and the 1 GB worst-case residency don't exist on Atom.
2. **Output targets.** "16K60 / 8K240 / 4K 1,000 Hz" is wrong. V1 fixes the native maximum per family: 5K240 on Atom, Core, Core i500 and Core Ultra; 8K480 on X7; 16K @ 1,200 Hz on X9. The 1,000 Hz scroll and beam-racing figures apply only to X9-class panels.
3. **Core i500 has no LP Island**, so the 06E retained rail (0.26 mW) doesn't exist there. It also has no LPE core, so X3b (key events to an LPE core) can't apply; X3c (key-down straight to 2DKR) still works.
4. **The worst case was quoted at 16,384 × 9,600** with 1 GB Kache. Only X9 has 16K, at 15,360 × 9,600 with 4 GB Kache.

## 3. New per-family proposals (proposed)
- **Atom, LP-L3 Kanvas partition.** HWTD sets aside a way-partition of 2 MB of the LP Island's 8 MB L3 for 2DKR's glyphs, descriptors and racing spares.
  - It is retained at 06E cost (0.15 mW/MB, so 0.3 mW) and costs no area.
  - Surfaces, video and the scroll surface stay compressed in LPDDR6X.
  - The glyph hit rate at 2 MB needs measuring on phone text.
- **Atom, scrolling.** Phone panels with SRAM in the pixel shift rows digitally (7.8 µJ a frame, round 16), so the panel does the job of the Panel Scroll Store.
- **Core i500, parked state.** With no LP Island, 2DKR parks its few KB of state in Kache when HWTD cuts it. A PSM-style HVT keeper on 14A-E holds the wake comparator (~0.03 mW), so the always-on cost is **~0.05 mW**.
  - A cold wake restores the state from Kache in up to ~17 µs, and that delay adds to echo latency.
- **Kanvas Cores per family.** Sized to the V1 display maximum, assuming full 4-layer redraw:

| Family | Kanvas Cores |
|---|---|
| Atom (phone panel), Atom Ultra | 1 |
| Core, Core i500, Core Ultra (5K240) | 2 |
| X7 (8K480) | 8 |
| X9 | 16 (full redraw at 16K up to 240 Hz; 1,200 Hz runs on damage, planes and scroll only) |

## 4. Figures per family
### Desktop day, 8 h, same mix as before, on each family's own memory and panel
| Family | Panel | 2DKR | Druid | Panel side | Compositor only | System |
|---|---|---|---|---|---|---|
| **Atom / Atom Ultra** | 1,440 × 3,120 | **0.140 Wh** | 0.569 | 0.030 | **4.1×** | **3.5×** |
| Core 500, Core Ultra 500, X7 | 4K | 0.046 | 0.434 | 0.055 | 9.5× | 4.8× |
| Core i500 | 4K | 0.044 | 0.434 | 0.055 | 9.8× | 4.9× |
| Xeon X9 | 16K (15,360 × 9,600) | 0.78 | 7.21 | 0.98 | 9.2× | 4.7× |

On Atom every read and the framebuffer traffic go to LPDDR6X. That costs 2DKR more, but costs Druid more too, since it also writes and reads its framebuffer.

### Strict worst case (worst measured real frame, 4 full layers, every tile changing)
| Family, max display | 60 Hz content | Every frame new at max rate |
|---|---|---|
| Atom at 5K240 | 0.24 W | **0.98 W** (LPDDR6X-bound) |
| Atom on its own phone panel, 120 Hz | **0.15 W** | |
| Core / i500 / Ultra at 5K240 | 0.06 W | 0.23 W |
| X7 at 8K480 | 0.13 W | 1.05 W |
| X9 at 16K | **0.59 W** | 11.7 W at 1,200 Hz, so HWTD caps full redraws and 1,200 Hz runs on damage and planes |

V1's "under a watt" holds on every family for 60 Hz content, and on every family's own panel.

### Video, one hour in a window, system
2DKR's credit stays small on every family:
- Against a Druid held warm-cut: 1.10–1.40×.
- Under HWTD's own policy: 1.01–1.09×.

Video is a Display-plane job everywhere.

### Scrolling, plane path, at each family's max refresh, system
| Family | 2DKR | Druid | Ratio |
|---|---|---|---|
| Atom, 240 Hz | 2,565 µJ/frame | 17,332 | **6.8×** (Druid's framebuffer round trip on LPDDR6X) |
| Core / i500 / Ultra, 240 Hz | 1,505 | 6,801 | 4.5× |
| X7, 480 Hz | 3,383 | 15,301 | 4.5× |
| X9, 1,200 Hz | 15,026 | 68,001 | 4.5× |

The Panel Scroll Store (X9) is optional. Phones use shifting in the pixel.

### Typing, input to photon at the caret
| Family | Echo + Event Scan | App path | Beam racing only |
|---|---|---|---|
| Atom, Core, Ultra (240 Hz) | 0.14 ms | 0.29 | 2.19 |
| Core i500 (240 Hz, cold restore from Kache) | 0.16 | 0.31 | 2.21 |
| X7 (480 Hz) | 0.14 | 0.29 | 1.15 |
| X9 (1,200 Hz) | 0.14 | 0.29 | 0.52 |

Event Scan needs a hot-standby panel (Display D14).
