# Round 21: video system figure, system split, scroll per frame, one ratio basis

File status: **current (Dec 18 2026).** Proposed, like everything here. Script: `round-21-calc.py` (run with `python3 -I`).

The coordinator set four review challenges on the V2 report.

## 1. Video: can the system ratio reach 1.5×?

### 2DKR's own floor
- 2DKR's always-on floor drops from **0.26 to about 0.06 mW**.
  - Its retained-rail regulator (0.20 mW) is the biggest part. It goes away when 2DKR shares the chip's 06E always-on regulator; Kache is held on that rail anyway.
  - What stays is a retention-only island: the damage table (0.002 mW), retention flops (0.01 mW) and the micro-core. The micro-core is clock-gated between damage events and HWTD wakes it on damage, so it takes 0.01–0.05 mW.
  - Everything outside the scan-out and compose path stays clock-gated.
- The 2DKR system is also charged Druid's fully-off floor of 0.05 mW. Druid is still on the chip, cut, with its L2 dropped.

### Why the system ratio stays low
The compositor is not what limits the video figure. In the 24 fps film case (Kache ring), the shared path costs **9.25 mW**:

| Shared path item | mW |
|---|---|
| Panel link | 3.54 |
| Panel drive | 3.98 |
| Memory (MFX frame read) | 1.19 |
| Display plane read and scale | 0.53 |

Against that, 2DKR's own cost is **0.12 mW**. Druid's is 3.83 mW warm-cut. Even a compositor that drew zero power would give at most **1.41×**.

### Video, system, with the same levers on both sides
| Case | 2DKR system | Druid system | Ratio |
|---|---|---|---|
| 60 fps, ZAM (round 20) | 33.9 mW | 37.4 mW | 1.10× |
| 60 fps, Kache ring, 2DKR floor 0.06 mW | 23.2 | 26.9 | 1.16× |
| 24 fps film, content-rate refresh | 9.37 | 13.07 | 1.40× |
| **24 fps film + damage-aware video, Druid warm-cut (3.7 mW)** | **5.67** | **9.37** | **1.65×** |
| Same, Druid deep-cut (1.7 mW) | 5.67 | 7.37 | 1.30× |
| Same, HWTD policy: Druid warm-cut while controls show (20%), fully off while they're hidden (80%) | 5.67 | 6.45 | **1.14×** |

**Damage-aware video** (new, proposed) applies K1's damage tiles to the video plane:
- MFX's zero-motion skip blocks and the letterbox become damage, so only changed 64 × 64 tiles are read, sent and driven. The panel uses partial update.
- Assumed changed fraction: 0.6. A 2.39:1 letterbox fills 25% of a 16:9 window, and zero-motion skips add about 15%.
- 2DKR builds the damage map; Display and the panel carry it. **If Display built the map on its own, a Druid system would get the same saving.** For that reason it is counted on both sides above.

**Answer.**
- ≥ 1.5× system holds only if Druid is held warm-cut through the whole film (1.65×).
- Under HWTD's own policy, which parks Druid fully off while the controls are hidden, the fair figure is **about 1.1×**.
- The report keeps video as a Display-plane job and doesn't claim 1.5×.

### Where the video win actually comes from
The big video win is on the whole path. One hour of a film in a window, system mW, with the owner of each lever:

| Step | mW | Owner |
|---|---|---|
| Druid + Display plane, ZAM, 60 Hz (round 20 baseline) | 37.4 | |
| Compositor → 2DKR | 33.8 | 2DKR |
| MFX → Kache ring | 23.4 | Kache / MFX |
| 2DKR floor 0.26 → 0.06 mW | 23.2 | 2DKR |
| Panel at content rate, 24 fps | 9.37 | Display (V1 refresh on demand) |
| Damage-aware video | **5.67** | 2DKR + Display |

**6.6× lower on the whole path**, but most of the levers belong to the Display tile, MFX and Kache, not to 2DKR.

## 2. System split
See the table above (24 fps, Kache ring). The panel's share is 7.5 of 9.4 mW, memory 1.2, Display 0.5 and 2DKR 0.12. Panel link and drive are four-fifths of the video system.

## 3. Scrolling at 120, 240 and 1,000 Hz, and typing while scrolling

### Per frame
Scroll speed is 2 screens/s. The figures are 4K SDR, whole display path, electrical link:

| Panel rate | Druid | 2DKR + plane | **2DKR + Scroll Store** | Ratio vs Druid | Per screen | Power |
|---|---|---|---|---|---|---|
| 120 Hz | 2,920 µJ | 848 | **454** | 6.4× | 27 mJ | 55 mW |
| 240 Hz | 2,920 | 846 | **450** | 6.5× | 54 mJ | 108 mW |
| 1,000 Hz | 2,920 | 845 | **447** | 6.5× | 223 mJ | 447 mW |

Panel drive is 373 µJ of every store frame. Per frame, the store path is almost all drive, so the cost per screen scales with the refresh rate. HWTD picks the rate (K8).

### Keypress to photon while a scroll is running (fast input path)
| Case | 120 Hz | 240 Hz | 1,000 Hz |
|---|---|---|---|
| (a) Caret in a fixed field (chat box) while the content scrolls: echo as an override block with Event Scan | **0.14 ms** | **0.14** | **0.14** |
| (b) Caret inside the scrolling surface: 2DKR places the echo at the origin its curve gives for that band's scan time | **0.14** | **0.14** | **0.14** |
| (c) The key itself scrolls (Enter at the bottom): app commit 0.26 ms, then a full rescan to the caret row | 12.3 (8.2 with scan on demand) | 6.3 (4.2) | 1.71 (1.21) |

- Cases (a) and (b) work because 2DKR runs both the echo and the scroll origin curve (K7), so it knows where the caret will be on the panel when its band is scanned.
- Case (c) moves every row, so it can't be a single-band insert. It is bound by scan time for every compositor.

## 4. One basis for 4.8× and 4.9×
Both ratios count the compositor, its memory, the panel link and the panel drive (damaged pixels × 45 pJ, SDR).

| 8 h desktop day | 2DKR | Druid | Ratio |
|---|---|---|---|
| Internal 4K panel | 0.046 + 0.055 = **0.101 Wh** | 0.43 + 0.055 = 0.485 Wh | **4.8×** |
| External 4K144, Panel Replay + inline DSC | 0.077 + 0.029 = **0.106 Wh** | 0.490 + 0.029 = 0.519 Wh | **4.9×** |

- In the external row, the SoC side (0.077 / 0.490) already holds the link PHY and DSC encode, which is the internal row's "panel link" term.
- 6.4× is the battery side only (no monitor drive), so it is not on this basis.
