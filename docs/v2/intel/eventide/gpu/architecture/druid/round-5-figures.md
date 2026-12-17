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
| XeSS Quality + MFG ×2, interpolation (holds one base frame) | 18.2 ms (superseded: 19.5 ms, see §J) |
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

## G. Round 6: XeSS with XMX power netted out (review)

XMX4E active power at the V2 point is **1.6–2.7 W**: V1's "3–5 W during inference" × (262/357 mV)² = 0.54. I use the high end. XeSS keeps it busy ~0.8 ms per frame, and that average draw now comes out of the shader budget. Script: `round5/round6.py`.

Cyberpunk Ultra 1080p, median band:

| Power | Native | Quality | Balanced | Performance | XMX average draw |
|---|---|---|---|---|---|
| 8 W | 58 | **91** (+57%; gross was 93) | 106 (+83%) | 129 (+123%) | 0.20–0.28 W |
| 15 W | 91 | **138** (+52%) | 161 (+77%) | 194 (+114%) | 0.30–0.42 W |
| 22 W | 108 | **162** (+49%) | 188 (+73%) | 226 (+108%) | 0.35–0.49 W |

Netting XMX power out costs 1–4% at 8 W and ~1% at 22 W. The round 5 table in §B should be read with these values.

## H. Round 6: 1440p scaling sensitivity

fps at 1440p = fps at 1080p × 1.778^−e. Round 5 used e = 0.8. Titles that scale sub-linearly (CPU or geometry limits) sit near e = 0.6; fully fill-bound titles sit near e = 1.0.

| e | Factor | Cyberpunk Ultra, 22 W median | Lowest run (F1 25 Ultra), 22 W median |
|---|---|---|---|
| 0.6 | 0.708 | 77 | 48 |
| 0.7 | 0.668 | 72 | 46 |
| **0.8 (used)** | **0.631** | **68** | **43** |
| 0.9 | 0.596 | 65 | 41 |
| 1.0 | 0.562 | 61 | 38 |

The 1440p column in §A is therefore good to about **−11% / +12%**. Pages should quote 1440p as "about" figures, or give the e = 1.0 value as the floor.

## I. Round 6: battery life in gaming, Druid power-cut in 2D menus and loading screens

**Assumptions:**
- Platform power besides the GPU: CPU 4 / 6 W, display 3 W, ZAM 1.0 / 1.6 W and other 1.5 W, at 8 / 15 W GPU.
- 15% of a session is spent in 2D menus and loading screens. There, CPU drops to half and ZAM to 20%.
- With power-cut, Druid sits at 3.7 mW (D15) and 2D Kanvas draws the menu for ~0.1 W.
- Without it, Druid stays clock-gated at ~60% of its play power.
- Both cases use the same CPU and ZAM, so the difference is Druid alone.

| GPU power | Play / menu power (cut vs awake) | 60 Wh | 75 Wh | 99 Wh | Gain from power-cut |
|---|---|---|---|---|---|
| 8 W (Cyberpunk Ultra 1080p ~58 fps) | 17.5 W / 6.8 vs 11.5 W | **3.8 h** (3.6) | **4.7 h** (4.5) | **6.2 h** (6.0) | +4% |
| 15 W (~91 fps) | 27.1 W / 7.9 vs 16.8 W | **2.5 h** (2.3) | **3.1 h** (2.9) | **4.1 h** (3.9) | +6% |

Bracketed figures are without power-cut. The gain grows with menu share: at 30% menus it roughly doubles.

## J. Round 7: input-to-photon with Xe-MFG ×2, ×3 and ×4

**Model.** Cyberpunk Ultra 1080p at 22 W, median band, XeSS Quality.
- The base render is 6.13 ms and each generated frame costs 1.30 ms. Generated frames share the GPU, so one base interval = 6.13 + (N − 1) × 1.30 ms.
- Fixed path: HID 62.5 µs + direct input 35 µs + CPU 4 ms + Quick Scan to mid-screen 0.42 ms + panel 0.1 ms = 4.61 ms.
- **Interpolation** holds the newest real frame for one interval, so it adds a second interval. **Extrapolation** shows predicted frames after the real one and holds nothing.

| Mode | Output | Interpolation | Extrapolation |
|---|---|---|---|
| ×2 | 269 fps | 19.5 ms | **12.0 ms** |
| ×3 | 344 fps | 22.1 ms | **13.3 ms** |
| ×4 | 399 fps | 24.7 ms | **14.6 ms** |
| Camera turn via the late-warp engine, any mode | — | ~0.7 ms | ~0.7 ms |

This replaces the ×2 interpolation figure in §D (18.2 ms), which left the generated frame's GPU time out of the render path. With extrapolation, every MFG mode stays under 15 ms, against ~60 ms for a B390 laptop today.

## K. Round 7: quoted 1440p floor (e = 1.0)

Per review, pages quote **1440p = 1080p × 0.562** as the floor. The §A 1440p column (×0.631) stays as the typical value.

| 1440p floor, median band | 8 W | 15 W | 22 W |
|---|---|---|---|
| Lowest / median / highest of the 11 runs | 21 / 37 / 78 | 32 / 58 / 121 | 38 / 69 / 144 |

## L. Round 7: battery life at a 30% menu share

`python3 round5/round6.py 0.30`, output in `round5/battery30.txt`. Same assumptions as §I.

| GPU power | 15% menus: 60 / 75 / 99 Wh | 30% menus: 60 / 75 / 99 Wh | Gain from power-cut (15% → 30%) |
|---|---|---|---|
| 8 W | 3.8 / 4.7 / 6.2 h | **4.2 / 5.2 / 6.9 h** | +4% → **+10%** |
| 15 W | 2.5 / 3.1 / 4.1 h | **2.8 / 3.5 / 4.6 h** | +6% → **+13%** |

## M. Round 8: D19 Band-raced rendering, and a latency-optimal esports mode

### D19. Band-raced rendering (proposed)
- **What.** Druid finishes each frame top to bottom in Display bands and presents every band as soon as it is done. The display tile scans that band straight away: Event Scan D15 (block arrival to photon 5.6–6.5 µs), D34's present-at-band rule applied per band, with D26 atomic band commit so a band never shows half old and half new. The top of the screen is lit while the bottom is still rendering.
- **Why it is cheap on Druid.** D4 already bins the frame into 64 × 64 tiles. Geometry is processed once, then each tile is shaded on its own. Racing the beam only fixes the tile order: tile rows in scan order instead of a free order. The cost is some load balance between cores near the end of each band, about 2–5% of frame time (assumed). There is no geometry re-run, unlike slice rendering on an immediate-mode GPU.
- **V1 check.** Not in V1. Elementalist V2 has "scan-order sliced rendering" as a proposed item. D19 is Druid's version, built on D4 binning, with no ISA change.
- **Limit.** Only band-local work races: shading, XeSS (small halo) and per-pixel post. Passes that need the whole frame, such as bloom pyramids, auto-exposure and large blurs, must finish first. The share of band-local work, b, is assumed per title: ~0.6 for Cyberpunk-class, ~0.9 for esports. The middle of the screen then lights at about t × (1 − b/2) instead of t + 0.42 ms.
- **Lunar rule.** It cuts latency. Its efficiency cost is the load-balance loss above, so HWTD enables it in latency modes and with Xe-sync, and leaves it off in battery modes.

### Cyberpunk 2077 Ultra 1080p at 22 W, XeSS Quality, Xe-MFG ×4 extrapolation

| Basis | Before (round 7) | With D19 |
|---|---|---|
| Generation time counted before the real frame (round 7 basis) | 14.6 ms | **12.4 ms** |
| XeLL just-in-time start: the 3 × 1.30 ms of generation runs before the input is sampled | 10.7 ms | **8.5 ms** |

On the second basis, XeLL starts the CPU frame only when the GPU will be free, so frame generation sits outside the input-to-photon path. Round 7's 14.6 ms is the conservative figure.

### Latency-optimal esports mode (Valorant / CS2 class, 1080p)

**Settings.**
- No frame generation.
- No XeSS. At ~1–2.5 ms renders its 0.8 ms cost is larger than what it saves.
- XeLL just-in-time.
- D19 band racing.
- D3 frame-deadline clocking off: these frames are input-driven, as D3 already rules.
- Late-warp engine for camera turns.

**CPU-bound.** These titles are CPU-bound, so fps is set by the CPU: ~2 ms per frame assumed, a ~500 fps ceiling. Druid renders each frame in a short burst, then floor-then-cuts (D16) until the next one.

| Druid render time (assumed) | Quick Scan, whole-frame present | D19 band-raced | fps ceiling |
|---|---|---|---|
| 1.00 ms | 3.61 ms | **2.75 ms** | 500 |
| 1.75 ms | 4.36 ms | **3.17 ms** | 500 |
| 2.50 ms | 5.11 ms | **3.58 ms** | 400 |

A camera turn through the late-warp engine takes ~0.7 ms in every mode. Steps: HID 62.5 µs, direct input 35 µs, CPU 2 ms, render to mid-screen, one band 6.5 µs, panel 0.1 ms. Script: `round5/round8.py`.

### Block Max sideband on Druid (cross-tile ask from Display, PR 602)

Display asks every source to send one 16-bit maximum level per 64 × 75 px block with each plane fence (D40), so it can set HDR zone hints and give HWTD a light-power prediction.

**Where Druid computes it.**
- In the render-target write path of the final output pass: the pass that writes the swap-chain plane, after tone-map or XeSS output.
- Each pixel written is reduced to its level as max(R, G, B) in the plane's encoding (scRGB FP16 or PQ). That level is compared into a per-block accumulator.
- A D4 bin is 64 × 64 and a Display block is 64 × 75, so a bin overlaps at most 2 blocks. Each bin therefore keeps 2 accumulators, chosen by the row.
- Accumulators fold into the block table when the bin flushes.
- This is fixed-function: 3 × 16-bit comparators per output pixel lane. No shader code, no ISA change.

**Cost (estimates).**

| Item | Figure |
|---|---|
| Compare energy | ~0.01 pJ per 16-bit compare at 262 mV (Horowitz 45 nm, 0.9 V ≈ 0.05 pJ per 16-bit add, scaled by V² and node; rounded up) → ~0.03 pJ per pixel |
| Per frame, 1080p (2.07 Mpx, 450 blocks) | ~62 pJ compute + 900 B sideband (~9 nJ at ZAM's 1.2 pJ/bit) ≈ **~10 nJ** |
| Per frame, 4K (8.3 Mpx, 1,740 blocks) | ~0.25 nJ + 3.5 KB (~33 nJ) ≈ **~35 nJ** |
| Full 16K plane (32,768 blocks, 64 KB) | ~0.63 µJ for the sideband write |
| Power at 1080p 240 fps | **~2.4 µW** |
| Area | ~0.01 mm² of comparators across the output lanes |
| Latency | **None.** Values are ready when the plane, or under D19 each band, is fenced. Per-band maxima arrive with each band present, ahead of the zone-hint deadline (2 bands, 13 µs). |

Only damaged blocks are sent, as Display specifies. Status: proposed; Druid agrees to the cross-tile item, subject to Francis.

## N. Round 9: ray tracing and path tracing on Druid

### What V1 already has (not new)
- RTU4 with hardware BVH traversal, area-light importance sampling, and a 10–15 W RT budget (V1 page).
- DXR 1.2. Its Shader Execution Reordering (standardised by Microsoft in 2025) sorts **hits** before shading. Intel GPUs have had a Thread Sorting Unit for this since Arc Alchemist (Intel's ray tracing developer guide).
- So hit sorting is V1 and Intel heritage, not a V2 item. V2 already proposes D5 (BVH8), D6 (reservoir sampling) and D1 (16 MB L2 for node traffic).

### D20. Ray sorting before traversal, SoRT-style (proposed)
- **What.** Each RTU4 bins incoming rays by origin cell and direction octant in a small on-chip queue, then traverses each bin together. Rays in a bin share BVH nodes, so a small per-RTU L0 node store (treelet) serves most fetches. This is the same idea that the SoRT V2 thread found **mandatory** for its small caches (locality trace: ~33× on Atom only with ray sorting).
- **Precedent.** Meister et al. (arXiv 2506.11273, 2025): ray reordering gives **1.3–2.0× trace speed** on recent GPUs. In software, the sorting overhead is hard to recover. That is the case for doing it in the RTU's own queue, where the overhead is the bin logic (estimate: a few kB of queue per RTU). The approved RTU5 items in Elementalist V2 (ray and hit sorting, treelet prefetch) are the Xe5 counterpart.
- **V1 check.** Not in V1. RTU4 microarchitecture only; no ISA or API change.
- **Lunar rule.** Binning waits for a bin to fill. To keep that from adding latency, a bin flushes after a fixed short window (~1 µs, assumed) or when it is full, whichever comes first.

### Figures (estimates)

| Figure | Value |
|---|---|
| RTU4 node rate (80 units, one BVH8 node per 4 clocks, 1.68 GHz) | 33.6 G nodes/s |
| Incoherent rays/s at 30 / 50 / 80 nodes per ray | 1.12 / 0.67 / 0.42 G unsorted; with D20 1.46–2.24 / 0.87–1.34 / 0.55–0.84 G |
| Rays per joule at 12 W RT active (50 nodes/ray, sorted ×1.3) | ~73 M rays/J |
| Frame gain from D20 if traversal is ~35% of path-tracing work | ×1.09–1.21 |

**Path tracing, anchored to a real card.** Cyberpunk 2077 RT Overdrive at 1080p on a desktop RTX 4060: 19.5 fps native, ~38 fps with DLSS Quality and ray reconstruction (The FPS Review).
- I put D390 V2 at 22 W at ~1.4× an RTX 4060 in raster (round 4, 5060 Laptop-class +40%).
- RTU4 may not match Ada per raster unit, so I give its RT a 0.6–1.0 factor.

| Cyberpunk 2077 RT Overdrive, 1080p, D390 V2 at 22 W | fps |
|---|---|
| Native | ~16–27 |
| XeSS Quality (scaled like DLSS Quality's 1.95×) | ~32–53 |
| XeSS Quality + D20 ray sorting | **~35–64** |
| + Xe-MFG ×2 (round 5 costs) | roughly ~60–110 |

A per-ray model (`round5/round9.py`) gives 40–194 fps at XeSS Performance across optimistic and pessimistic inputs. That spread is too wide to quote. **The 4060-anchored range is the figure to use**, and a measured Overdrive-class anchor on an Intel iGPU stays open.

**Hybrid RT** (V1's AO, soft shadows and reflections), 1080p native, Cyberpunk Ultra at 22 W (108 fps raster): 0.5 / 1.0 / 1.5 rays per pixel give ~94 / 83 / 74 fps. That assumes 40 nodes/ray, D20 ×1.3, and RT shading at 1.5× trace time.

## O. Round 10: BVH quality on the Symbiotic BVH Pipeline (borrowing SoRT's T7)

**V1 base.** The Elementalist V1 page already puts BVH construction, refit, pruning and residency on the Symbiotic BVH Pipeline. Stage 1 (top-tree rebuild and resort) runs on Sunset Cove, or UHE/Lunar Eclipse when those are gated. Stage 2 (bulk leaf refit) runs on other core classes. "RT silicon never builds trees." That holds for Druid too, so this item changes only **which builder the pipeline runs**. No Druid silicon changes.

### D21. Trace-quality builds on the pipeline (proposed)
- **Static BLAS** (requested as fast-trace in DXR): build at load time with spatial splits (SBVH) plus SAH, then collapse to BVH8 for D5. This is the graphics form of SoRT's T7.
- **Dynamic BLAS** (fast-build plus refit): keep the per-frame refit on the frame path, unchanged. Treelet-restructure each tree in the background every few frames on Lunar Eclipse cores, so quality never decays with refits.
- **Precedent.**
  - Karras and Aila, HPG 2013: fast GPU builders reach only ~50% of SBVH's ray-tracing performance. Treelet restructuring recovers over 90%, averaged over 20 scenes.
  - SoRT T7 (round-4.md): an SAH tree took its worst scene from ~59× to ~125×, about 2× fewer node visits.
- **V1 check.** V1 names no build heuristic, and builds already run off the RT silicon on the pipeline. This item adds no hardware.

### Node visits per ray (estimates)

| | Static share | Dynamic share | Nodes per ray |
|---|---|---|---|
| Round 9 baseline (driver-style mix) | 30 | 20 | **50** |
| Static at SBVH quality (×1.18: typical fast-trace SAH ≈ 85% of SBVH, assumed) | 25.4 | — | |
| Dynamic restructured (×1.8: ~50% → >90% of SBVH, Karras and Aila) | — | 11.1 | |
| **With D21** | | | **~36** (range 25–42) |

So yes: about **36 nodes per ray, −27%**. That reaches SoRT's ~2× (25 nodes) only on scenes that today use fast-build heavily.

**Costs.**
- Tree size grows +10–30% with spatial splits (assumed from SBVH reports).
- Load-time build is seconds of CPU on the pipeline, once per level.
- Background restructure takes a slice of Lunar Eclipse time.
- No frame-path latency: refit stays as V1 has it, and the restructured tree swaps in at a frame boundary.

### Path tracing restated (Cyberpunk 2077 RT Overdrive, 1080p, D390 V2 at 22 W)

**Per-ray model.** 36 nodes/ray: 0.93 G rays/s unsorted, 1.21–1.87 G with D20. That is a ×1.39 trace gain over 50 nodes/ray.

**Anchored range.** The RTX 4060 anchor already reflects NVIDIA's own driver builder, which is good. So I credit D21 only ×1.1–1.3 on the ~35% traversal share, which is ×1.03–1.08 per frame.

| | fps |
|---|---|
| Native | ~17–29 |
| XeSS Quality + D20 (round 9) | ~35–64 |
| **XeSS Quality + D20 + D21** | **~36–69** |
| + Xe-MFG ×2 | roughly ~62–118 |

Quote the 4060-anchored range, as the coordinator asked.

Sources (round 10 adds Karras and Aila, HPG 2013, and SoRT round-4.md T7; round 9 adds The FPS Review, Cyberpunk 2077 2.0 DLSS 3.5 tested across RTX 40; Meister et al., arXiv 2506.11273; Microsoft DirectX SER blog, May 2025; Intel Arc real-time ray tracing developer guide): Notebookcheck Arc B390 performance and efficiency analysis; PC Gamer Panther Lake review; hwbusters FSR 4.1.2 vs XeSS on Arc A770 (XeSS SR 0.84 ms at 1080p Quality); Xe-sync pitch (docs/v2/intel/eventide/new-pages/PITCHES.md: XS3, XS6, D10); 2D Kanvas round 12.
