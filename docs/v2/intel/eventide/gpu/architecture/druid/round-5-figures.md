# Druid V2 round 5: figures for the pages (proposed, awaiting Francis)

All figures are model estimates from `round5/round5.py` (output in `round5/results.txt`), not measurements. Sourced inputs are real benchmarks of today's Arc B390. Everything is a pitch.

## A. Game figure sheet, D390 V2

**Method.**
- Start from B390 native 1080p fps with the GPU near 38–40 W, ZenBook Duo (Notebookcheck; PC Gamer).
- Multiply by Druid's PPW against B390 and by 22/39, then scale to 8 and 15 W with the round 3 power curve.
- 1440p = 1080p × 0.63, assuming GPU-bound fps scales with pixels^−0.8 (an assumption: there is no B390 1440p data).

**The three bands.**
- **Worst**: the conservative line, 3.40×.
- **Median**: the lead, 4.03×, which is the worst-title chain.
- **Best**: 4.72×. That is the typical-title D4 (×1.15 instead of the ×1.03 floor) plus the clock-mesh reserve (×1.05).

**fps, worst / median / best:**

| Title (preset) | B390 1080p | 1080p 8 W | 1080p 15 W | 1080p 22 W | 1440p 8 W | 1440p 15 W | 1440p 22 W |
|---|---|---|---|---|---|---|---|
| Cyberpunk 2077 (Ultra) | 47.7 | 49/58/68 | 77/91/107 | 91/108/127 | 31/37/43 | 48/57/67 | 58/68/80 |
| Cyberpunk 2077 (Medium) | 64 | 66/78/91 | 103/122/143 | 123/145/171 | 42/49/58 | 65/77/90 | 77/92/108 |
| Baldur's Gate 3 (Ultra) | 44.6 | 46/54/64 | 72/85/100 | 86/101/119 | 29/34/40 | 45/54/63 | 54/64/75 |
| Final Fantasy XV (High) | 54.1 | 56/66/77 | 87/103/121 | 104/123/144 | 35/42/49 | 55/65/76 | 65/78/91 |
| Strange Brigade (Ultra) | 99.4 | 102/121/142 | 160/189/222 | 191/226/265 | 64/76/90 | 101/120/140 | 120/143/167 |
| F1 25 (Ultra) | 30 | 31/37/43 | 48/57/67 | 58/68/80 | 19/23/27 | 30/36/42 | 36/43/50 |
| F1 25 (High) | 92 | 95/112/131 | 148/175/205 | 176/209/245 | 60/71/83 | 93/111/130 | 111/132/155 |
| F1 24 (Medium) | 113 | 116/138/161 | 182/215/252 | 217/257/301 | 73/87/102 | 115/136/159 | 137/162/190 |
| Black Myth: Wukong (Medium) | 39 | 40/48/56 | 63/74/87 | 75/89/104 | 25/30/35 | 40/47/55 | 47/56/66 |
| Horizon Zero Dawn (Original) | 82 | 84/100/117 | 132/156/183 | 157/186/219 | 53/63/74 | 83/99/116 | 99/118/138 |
| Metro Exodus EE (High) | 49 | 50/60/70 | 79/93/109 | 94/111/131 | 32/38/44 | 50/59/69 | 59/70/82 |

**Across the 11 runs (median band):**

| | 8 W | 15 W | 22 W |
|---|---|---|---|
| 1080p: lowest / median / highest | 37 / 66 / 138 | 57 / 103 / 215 | 68 / 123 / 257 |
| 1440p: lowest / median / highest | 23 / 42 / 87 | 36 / 65 / 136 | 43 / 78 / 162 |

**CPU-bound titles** get no GPU estimate: GTA V (45.1 fps on B390), Dota 2 Reborn (111.8) and X-Plane 11.11 (41.2).

## B. XeSS 5.0 super resolution on Druid (XMX4E)

**Cost.** On an Arc A770, XeSS SR at 1080p Quality costs 0.84 ms (hwbusters). I scale it by INT8 matrix throughput: A770 ~262 TOPS, against XMX4E taken as half of V1's 553 TOPS INT4. That gives:
- **~0.80 ms at 1080p output**
- ~1.42 ms at 1440p
- ~3.2 ms at 4K

**Uplift.** Calibrated on B390 Cyberpunk Medium: native 64 → 92 fps with upscaling at Quality (PC Gamer; the article doesn't name the upscaler). Rendering at Quality then takes 0.578× native time.

Cyberpunk 2077 Ultra 1080p, D390 V2, median band:

| Power | Native | Quality (1.5×) | Balanced (1.7×) | Performance (2.0×) |
|---|---|---|---|---|
| 8 W | 58 fps | 93 (+60%) | 109 (+88%) | 134 (+130%) |
| 15 W | 91 | 140 (+54%) | 163 (+79%) | 197 (+117%) |
| 22 W | 108 | 163 (+50%) | 189 (+75%) | 228 (+110%) |

Caveat: the XMX4E's own power while upscaling is not taken out of the fixed W budget. At 8 W the uplift is likely a few points lower.

## C. Frame generation paced by the display tile (Xe-MFG 2.0 with Xe-sync XS6)

- **B390 today** (Notebookcheck, Cyberpunk Ultra 1080p, XeSS 3 MFG): 47.7 native, 83.5 at ×2, 111.3 at ×3, 121.5 at ×4. That works out to **~3.0 ms per generated frame**. The ×4 result looks capped.
- **Druid V2**: **~1.3 ms per generated frame**, scaled by matrix throughput.
- **Output at 22 W**, from a XeSS Quality base of 163 fps:

| Mode | Output | Slot every |
|---|---|---|
| ×2 | 269 fps | 3.71 ms |
| ×3 | 344 fps | 2.91 ms |
| ×4 | 399 fps | 2.51 ms |

- **Pacing.**
  - The display tile's hardware flip metering (KEPT) places each frame in an even slot. Slot error is **at most one scan line, 86.8 ns** (Display D10, Xe-sync XS6). Software pacing today jitters ~0.5–2 ms (assumed).
  - Fit to the panel: on 240 Hz, run ×2 paced to 4.167 ms slots; on 480 Hz, run ×4.

## D. Input-to-photon (Cyberpunk 2077 Ultra 1080p, D390 V2 at 22 W, median band)

Steps: HID poll 62.5 µs + direct input path 35 µs (2D Kanvas round 12) + game CPU 4 ms (assumed) + Druid frame + Quick Scan to mid-screen 0.42 ms (XS3: 0.833 ms full frame) + panel 0.1 ms. XeLL means no queued frame.

| Case | Input-to-photon |
|---|---|
| Native, XeLL, Quick Scan | **13.8 ms** |
| XeSS Quality, XeLL, Quick Scan | **10.7 ms** |
| XeSS Quality + MFG ×2, interpolation (holds one base frame) | 18.2 ms |
| XeSS Quality + MFG ×2, extrapolation (no held frame) | 12.0 ms |
| Camera turn through the late-warp engine (display tile, KEPT) | **~0.7 ms** |
| Reference: B390 laptop today (native 47.7 fps, one queued frame, 60 Hz LCD) | ~60 ms |

All of these stay inside the Lunar rule: none of Druid's V2 items adds latency. Frame generation's extra time is the cost of the user's chosen mode: interpolation adds one base frame and extrapolation adds none. It is shown so the user can choose.

## E. D17 and D18 fit Xe4E's own ISA (review)

Both are microarchitecture only. They add no new encodings, no new instructions and no compiler hints, and Xe4E binaries stay exactly as V1 defines them.
- **D17 register-file cache.** This is the hardware-managed form: Gebhart et al., ISCA 2011, where the cache is filled and evicted by hardware. Two things it is not:
  - Not the compile-time-managed register hierarchy from the same group (MICRO 2011), which needs operand-level encoding.
  - Not NVIDIA-style operand-reuse flags, which are bits in the instruction word.
  Druid's operand reuse is detected in hardware, by comparing source register numbers of consecutive instructions from the same thread.
- **D18 uniform detection.** The hardware checks values at writeback and tags the register as uniform (Xiang et al., ICS 2013, a hardware scheme). The instruction stream is unchanged.

## F. One table: per-technology PPW gains, worst title

Overlap is removed (D17+D18 counted once at ×1.07). Leakage on D10's +43% area is its own line. Voltage margin and conversion loss each appear once. Target: RTX 5060 Laptop-class at 22 W = **2.88× B390**. The ≥10% bar = **3.17×**. Script: `round5/gain_table.py`.

| Step | Gain | Cumulative vs B390 | Cyberpunk Ultra 1080p fps at 22 W | Margin over target | Meets ≥10%? |
|---|---|---|---|---|---|
| V1 D390 baseline (+58%, V1 claim) | x1.580 | 1.58x | 42.5 | -45% | no |
| D1 16 MB L2 (memory traffic -30%) | x1.080 | 1.71x | 45.9 | -41% | no |
| D4 binning, worst-title floor | x1.030 | 1.76x | 47.3 | -39% | no |
| D2 lane-group gating (beyond V1 per-EU gating) | x1.010 | 1.78x | 47.8 | -38% | no |
| 06E micro-voltage steps (voltage margin only) | x1.120 | 1.99x | 53.5 | -31% | no |
| D14 Stacked Islands (conversion loss only) | x1.086 | 2.16x | 58.1 | -25% | no |
| D10 20 cores wide-and-slow, dynamic energy only | x1.855 | 4.01x | 107.8 | +39% | yes |
| Leakage on +43% area (10% share, own term) | x0.914 | 3.66x | 98.5 | +27% | yes |
| RT compression into Kache (not on Atom) | x1.030 | 3.77x | 101.4 | +31% | yes |
| D17 + D18 RF cache + uniform detection (overlap removed) | x1.070 | 4.03x | 108.5 | +40% | yes |

The bar is crossed at D10. After leakage it still holds at +27%, and every later step adds to it. On Atom (no Kache) the end figure is 3.91×, +36%.

Sources: Notebookcheck Arc B390 performance and efficiency analysis; PC Gamer Panther Lake review; hwbusters FSR 4.1.2 vs XeSS on Arc A770 (XeSS SR 0.84 ms at 1080p Quality); Xe-sync pitch (docs/v2/intel/eventide/new-pages/PITCHES.md: XS3, XS6, D10); 2D Kanvas round 12.
