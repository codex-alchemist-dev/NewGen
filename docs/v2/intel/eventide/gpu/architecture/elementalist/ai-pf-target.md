# XMX5: road to 100-120 PF FP4 dense on four tiles (Francis, Dec 15)

> XMX5 count SETTLED (Francis card, Dec 16 23:14 PH): 16 full-size XMX5 per core = 3,520 per E1080 tile, run wide-and-slow. AI-mode figures re-derived at the same XMX power in ai-pf-target.md ("16 per core, wide-and-slow"): ~305 PF FP4 dense / ~593 PF sparse on four tiles (pending coordinator check).

Today: 1,760 XMX5 per tile, ~3,850 FP4 ops/clk each (V1's 16,958 TOPS/tile at 2.5 GHz), so ~67.8 PF dense / ~135.7 PF sparse on four tiles. Target: 100-120 PF dense (1.5-1.8x).

## Methods researched
| # | Method | Gain | Gaming effect | Tag |
|---|---|---|---|---|
| A | **AI power shift + XMX5 clock domain**: in AI-only work, RTU5, ROPs, TMUs and most shader issue are idle, so HW Thread Director moves that tile power to XMX5, which runs in its own clock domain at ~3.0-3.3 GHz | ~1.2-1.3x | none. AI-mode ONLY: the 3.2 GHz XMX5 clock fits 2,000 W only because raster/RT power is shifted to it; games keep the normal split | grounded (separate DVFS domains, Turbo logic) |
| B | **Doubled K-depth for FP4/FP6** in each XMX5: each unit reduces twice as many products per clock at 4-6 bit only (FP4 multipliers are ~1/4 the area of FP8). Rubin doubled K-dimension throughput per Tensor Core (Tom's Hardware) | 2x at FP4/FP6 | more headroom for neural shaders, neural textures, NRC and frame gen when they run at FP4/FP6; idle area is power-gated | grounded (Rubin, Blackwell FP4 = 2x FP8); area ~+15-25% XMX5, ~+3-5% tile (speculative) |
| C | **Packed FP4 on XeAVX-2048 shader lanes** (8 per lane per clock) | +~4.5 PF per tile, ~+18 PF on four | lanes are busy shading in games, so nothing there | grounded (packed math) |
| D | **Digital SRAM compute-in-memory** in the 512 KB L1 AI SRAM for weight-stationary decode (GEMV) | 2-5x TOPS/W on decode, small peak gain | none | research (ISSCC/JSSC 2025-26 DCIM macros) |
| E | Photonic matrix multiply (Lightmatter, a NewGen member) | unknown | none | speculative moonshot, not proposed |

## Paths
- **A + C (no new area):** 67.8 x 1.25 + 18 = ~100 PF dense. Hits the bottom of the target; gaming untouched.
- **B (area):** 135.6 PF dense at base clock (~150 at 2.75 GHz). Overshoots 120; also helps neural rendering.
- **A + B + C:** ~190 PF dense, ~380 PF sparse. Power: FP4 energy/op is low, and A only reallocates tile power the GPU already has.

## DECIDED (Francis card, Dec 15): All of it
A (AI-mode power shift + XMX5 clock domain ~3.2 GHz) + B (doubled FP4/FP6 K-depth per XMX5) + C (packed FP4 on XeAVX lanes): ~187 PF FP4 dense, ~356 PF sparse on four tiles (coordinator check: XMX5 67.8 x 2 x 1.25 = ~169 dense, x2 sparse = ~338, + 18 PF XeAVX packed FP4 which has no sparsity hardware). Per tile ~47 PF dense. Gaming gets B (neural rendering at FP4/FP6); A is AI-mode only; C only when lanes are free.

## 16 per core, wide-and-slow (Francis card, Dec 16 23:14 PH)
16 full-size XMX5 per core (1:1 with the XVEs): 3,520 per E1080 tile, twice the V1 count. Re-derived at the SAME XMX power as the earlier AI-mode point (1,760 units at ~3.2 GHz).
- Method: 04A Ieff ladder (Vt 0.15 V, α 1.3, 565 µA/µm at 0.70 V), f ∝ Ieff/V anchored at 0.70 V ≈ 3.3 GHz (assumption, same as the node-impact list); power ∝ N·f·V²; dynamic power only, leakage not modelled.
- Old point: 3.2 GHz at ~0.67 V. New point (2N, same watts): **~2.65 GHz at ~0.52 V**. Throughput x2 x 2.65/3.2 = **~1.66x**.
- XMX5 FP4 dense on four tiles: 67.8 x 2 (K-depth) x 2 (units) x 2.65/2.5 = ~287 PF, plus ~18 PF packed FP4 on XeAVX = **~305 PF dense**. Sparse: 2 x 287 + 18 = **~593 PF**. Per tile ~76 PF dense / ~148 PF sparse.
- Gaming: XMX5 runs on the tile clock outside AI mode; neural-rendering throughput doubles at equal clock, and HWTD caps XMX power inside the tile budget.
- Area (estimate): XMX5 datapath assumed ~20% of the 198 mm2 core logic (~40 mm2 for 1,760 units) plus the doubled K-depth (+11-18 mm2). Doubling the units adds ~51-58 mm2, plus accumulators x2 (+6.3 mm2), x1.15 overhead: **~+66-74 mm2 per tile, ~+33-37 mm2 per 04A logic tier** (B6c two-tier split). Net logic ~309 -> ~375-383 mm2 (~188-192 mm2 per tier). The 20% XMX share is an assumption.
- **CLOSED (Dec 16): leakage on the doubled XMX5 area is under 1% of XMX power (HVT at 0.52 V, Tj 95 °C; ~1-2 W per tile at 125 °C), so 305 PF stands; see sku-pass.md §5.** Earlier note: the figures were dynamic power only. The ~20% XMX5 share of core logic is an assumption. Coordinator verified f(0.67 V) ≈ 3.20 GHz, f(0.52 V) ≈ 2.65 GHz, power ratio 0.998, throughput x1.66.
