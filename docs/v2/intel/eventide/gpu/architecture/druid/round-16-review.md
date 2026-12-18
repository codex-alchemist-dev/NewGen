# Druid V2 round 16: answers to the coordinator's review (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> **Correction (round 18):** Atom has no ZAM. It refills from LPDDR6X. See round-18-family-audit.md §4.


Script: `round16/round16.py`, output `round16/results.txt`. Druid stays power-cut whenever it is idle. All figures are estimates.

## 1. What sets the 17 µs cold wake
The case is an AAA working set (16 MB) after a full cut, with D23, D24 and D25.

| Stage | Time |
|---|---|
| Rail ramp (D14 stack, staged) | 49–100 ns |
| HWTD sequencing | 50 ns |
| GPU Blink state restore (on-die NV flops, ~2 Mbit) | 5 ns |
| D24 instant-on clock | ~100 ns |
| **L2 refill from Kache (16 MB at ~1 TB/s, assumed)** | **16.8 µs** |

**The refill is 98% of the 17 µs.** Rail, clock and state restore together are ~0.3 µs. On Atom there is no Kache, so the refill comes from ZAM at 400 GB/s and takes 41.9 µs. The canvas case (1 MB) wakes in ~1.5 µs.

## 2. Inrush on the rail
- The stack's design current at 22 W is 22 / 1.05 V = **21 A**. The staged ramp peaks at **20 A** with di/dt ~**0.2 A/ns**, and moves ~0.97 µC (round 3 rail capacitance 3.7 µF).
- The D14 rail is Druid's own, fed by its per-island on-package regulators. Druid shares it with no other block. The step is inside the rail's normal operating current, so the regulator's output capacitance covers it.
- When HWTD predicts the wake (game launch, input to a 3D window, D22 vsync), it ramps slowly instead: **5 A peak over ~0.4 µs, ~0.01 A/ns**. The fast 20 A ramp is kept for unpredicted wakes only.

## 3. Wake energy and break-even, reconciled
| Wake | Energy | Beats clock-gated idle (0.2 W hot) for gaps over |
|---|---|---|
| Stack only (rail recharge 0.28 + state save 0.20 + restore 0.02 µJ) | 0.50 µJ | 2.5 µs (round 3's figure) |
| Stack + 4 cores warmed (**156 nJ = 4 × 39 nJ**) | 0.656 µJ | 3.3 µs |
| Stack + all 20 cores warmed | 1.28 µJ | 6.4 µs |

The three figures are one model. Round 3's 2.5 µs counted the stack alone. Policy: **gaps under ~6 µs stay clock-gated, and only inside a frame. Anything longer is a cut.**

## 4. Frame generation ×4 at 14.6 ms against native 10.7 ms
- **Why it is higher.** The 3 generated frames cost 3 × 1.30 ms of GPU time inside each base interval (6.13 → 10.03 ms). That delays the next real frame, which carries the game-state response (a click, a shot). Extrapolation holds no frame, so that delay is the whole cost.
- **Late-latch reprojection.** Camera input is late-warped by the display tile's late-warp engine at **~0.7 ms in every mode**. Turning feels the same at ×4 as native. Only the game-state response is 14.6 ms, or 12.4 ms with D19 band racing.
- **Default (proposed).** Frame generation is off for input-critical titles and ×2 extrapolation (12.0 ms) for the rest. ×3 and ×4 are the user's choice.
- **The "~60 ms" B390 laptop reference, now sourced.** TechPowerUp measured Overwatch with LDAT v2 at Epic settings, 61 fps GPU-bound, Reflex off: **82.3 ms average** end to end (RTX 2080 Super, i9-9900K). A B390 laptop at 47.7 fps GPU-bound with one queued frame should be at or above that. **~60 ms is a conservative floor.** The pages should say "60–80+ ms".

## 5. Menu gain, 4–6% against 10–13%
Both came from one model at two menu shares: 15% of the session in menus gave +4–6%, and 30% gave +10–13%. Both compared HWTD power-cut against a Druid kept awake in menus. Round 12 (PR 644) removed that comparison under the no-awake-baseline rule. The docs now give battery hours only, with Druid cut in menus: §7 below and round-5 §I, §L. **No "menu gain" figure remains.**

## 6. Path tracing, ~36–69 fps at 22 W
- **Scene.** One scene: the Cyberpunk 2077 RT Overdrive benchmark at 1080p, anchored to a desktop RTX 4060 (19.5 fps native, ~38 with DLSS Quality, The FPS Review).
- **The floor is the hardware factor, not a scene.** The low end assumes RTU4 reaches 0.6 of Ada's RT per raster-equivalent unit, and the high end 1.0. D20 gives ×1.09–1.21 and D21 ×1.03–1.08.
- **22 W is Druid alone** (GPU power), like every Druid figure here.
- **Native ≥60 fps without frame gen? No.** Native path tracing is **~17–29 fps**. 60 fps needs XeSS Quality plus Xe-MFG ×2 (~62–118), or XeSS Performance. The pages should not imply native 60.

## 7. D21's ×1.18, sourced
- Karras and Aila (HPG 2013) report that SBVH is "∼30% faster than SweepSAH" at best, so a plain SweepSAH tree is ~77% of SBVH: **×1.30**. The ×1.18 was assumed for driver fast-trace builds, which already sit above plain SweepSAH. It is kept as the conservative figure.
- With ×1.30 the static share falls to 23.1 nodes per ray, and the total to **~34 nodes/ray** instead of 36. Both are inside the round 10 range of 25–42.
- The dynamic ×1.8 rests on Karras and Aila's ~50% → >90% of SBVH (their method: 96% of SweepSAH; with 30% splits, 91% of SBVH).

## 8. The PPW chain itemised, 1.58× to 4.03× (worst title, × B390)
| Step | × | Cumulative | Cyberpunk Ultra 1080p fps at 22 W |
|---|---|---|---|
| V1 D390 (+58%, V1 claim) | 1.58 | 1.58 | 42.5 |
| D1 16 MB L2 | 1.08 | 1.71 | 45.9 |
| D4 binning, worst-title floor | 1.03 | 1.76 | 47.3 |
| D2 lane-group gating | 1.01 | 1.78 | 47.8 |
| 06E micro-voltage steps | 1.12 | 1.99 | 53.5 |
| D14 Stacked Islands | 1.086 | 2.16 | 58.1 |
| D10 wide and slow (dynamic only) | 1.855 | 4.01 | 107.8 |
| Leakage on +43% area | 0.914 | 3.66 | 98.5 |
| RT compression into Kache (not on Atom) | 1.03 | 3.77 | 101.5 |
| D17 + D18 | 1.07 | **4.03** | **108.6** |

There is no 2.94× step. The nearest is 2.88×, the RTX 5060 Laptop target (77.5 fps at 22 W). If 2.94× was read from somewhere, please send me the file.

## 9. Battery, 4.7 h itemised (75 Wh, GPU 8 W, 15% of the session in menus)
- **Play:** GPU 8 + CPU 4 + display 3 + ZAM 1.0 + other 1.5 = **17.5 W**.
- **Menus:** Druid cut 0.0037 + 2DKR 0.10 + CPU 2.0 + display 3 + ZAM 0.2 + other 1.5 = **6.80 W**.
- **Average:** 0.85 × 17.5 + 0.15 × 6.80 = **15.90 W**, so 75 Wh / 15.90 W = **4.72 h**.
- CPU, display, ZAM and other are assumptions (round 6).

## 10. Low end: 7.6 fps/W and 23 fps at 3 W
- Both figures are for **Cyberpunk 2077 Ultra, 1080p native, no upscaler, median band**.
- At 22 W: 108.4 fps, or 4.93 fps/W. At the 0.20 V floor, energy per operation is ×0.65 (06E alpha-power fit, 10% leakage). That gives **7.58 fps/W**, or 7.56 with 40 mW of uncore.
- At 3 W: **22.7 fps native**, or **~38 fps with XeSS Quality** (render ×0.578 plus 0.80 ms).
- **The "3 W 4-core" row** (4 cores at 1.39 GHz, 17.9 fps) came from round 13's first pass and was superseded inside round 13: 20 cores at the floor, cut between frames, wins. Its 156 nJ wake (4 cores) is §3 above.

Sources: TechPowerUp, NVIDIA Reflex tested with LDAT v2; Karras and Aila, HPG 2013 (NVIDIA Research); The FPS Review (RTX 40 Cyberpunk 2.0); Notebookcheck B390 analysis.
