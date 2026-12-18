# Arc E performance vs NVIDIA, AMD, Apple, Qualcomm (DRAFT, Dec 16; nothing here is decided)

Francis (Dec 16): "Give me the performances of those SKUs, their cuts, also their NVIDIA, AMD, APPLE, and QUALCOMM competitors... the performance and PPW comparisons." and "Performance AND PPW* those arent the same."

Every Arc E- figure is my estimate (unchecked). Names: E1070 = 176-core cut, E1060 = 150-core cut (Francis card, Dec 17). Hosts (Dec 17): every Core Ultra part carries one Elementalist (die-plan.md §4; HK/HX keep a Druid too); X7/X9 = E1080. The laptop rows below use fixed 25/35 W envelopes; per-SKU budgets from the V1 generator are in sku-pass.md §6, where E770, E1070, E1060 and E1080 run 0.85-1.6 GHz. Dies: die-plan.md. Clocks: clocks.md.

## Method
- **FP32 TFLOPS** = Xe5 cores × 512 lanes × 2 × clock.
- **Raster vs RTX 5090** = (our lanes × clock) / (21,760 × 2.41 GHz) × 2.28 (V1 architecture factor), the same method as headlines.md. The X9 row uses the headlines.md compute-bound figure (~45x; ~30x typical when memory-bound).
- **RT vs RTX 5090 (effective)** = 10.45x per E1080 tile at 2.5 GHz (headlines.md: V1 6.7x × BVH8/OBB 1.3 × treelet 1.2), scaled by cores × clock.
- **FP4 dense** = cores × 131.5 TOPS/GHz (123.3 XMX5 + 8.19 packed XeAVX) × clock. E1080 tiles use the 2.65 GHz AI-mode clock; other rows use their base.
- **GPU power** (sku-pass.md V/f model: 04A α-power law, E1080 anchor 1.53 W/core at 2.5 GHz, P ∝ f·V²):
  - Docked rows: modelled power at the docked base.
  - Laptop rows: the clocks.md envelope (25 W cut tiles and single E1080, 35 W small dies). E390, E380 and E310 fit at their docked base, so their row uses modelled power.
  - X9 undocked: a 100 W GPU share of the 176 W chip is my assumption, which gives 0.82 GHz on 880 cores.
- **Competitor performance index** (raster class, RTX 5090 desktop = 1):
  - NVIDIA: FP32 = CUDA cores × 2 × boost ÷ 104.9 TFLOPS. Same architecture, so paper FP32 tracks raster. Laptop parts use their top boost at their top power.
  - AMD RX 9070 XT: set equal to RTX 5070 Ti (review parity, Tom's Hardware). RX 9060 XT is scaled from it by FP32 (25.6/48.7). AMD's dual-issue FP32 overstates game performance, so I did not use paper FP32.
  - Apple and Strix Halo are anchored to Notebookcheck's measurement that the M5 Max GPU ≈ RTX 5070 Laptop:
    - Radeon 8060S = 0.73 × M5 Max (Cyberpunk 2077 fps: 0.66 fps/W × 103.5 W vs 0.681 × 136.7 W).
    - M5 Pro and M5 are scaled from M5 Max by FP32 (8.3 and 4.15 vs 16.6 TFLOPS).
    - M5 Ultra = 2 × M5 Max (two Max dies; my assumption).
  - Adreno X2-90 = 1.05 × M5 GPU (Notebookcheck: the 1,850 MHz part is "slightly faster" than the M5 GPU).
- **Qualcomm (V1 rule, coordinator Dec 18):** the Adreno X2-90 is compared "on efficiency/TOPS only". Its cells show PPW only; no raw performance ratio is given.
- **Perf ratio** = our raster index ÷ theirs.
- **PPW ratio** = perf ratio × (their power ÷ our power). Shown only where the competitor has a published or measured power figure; otherwise "—".
- **Competitor power figures:**
  - NVIDIA desktop: Total Graphics Power.
  - NVIDIA laptop: top of the GPU subsystem power range.
  - AMD: typical board power.
  - Radeon 8060S: GPU TDP.
  - M5 Max and M5 Pro: measured peak GPU power.
  - Adreno X2-90: measured peak iGPU power.
- **Pairing:** each docked row is matched to the closest desktop part from each vendor (Apple: Mac Studio-class chips; Qualcomm has only the X2-90). Each laptop row is matched to the closest laptop part.

## Docked (Unleashed / dock base)
| SKU | GHz | FP32 TFLOPS | Raster vs 5090 | RT vs 5090 (effective; raw ≈ 0.63×) | FP4 dense PF | GPU power | vs competitors: perf / PPW |
|---|---|---|---|---|---|---|---|
| E1080 x4 (X9, docked) | 2.50 | 2,253 | ~45x (~30x memory-bound) | 41.80x | 306.6 | 1,346 W | RTX 5090: 45.0x / 19x · RX 9070 XT: 107.5x / 24x · M5 Ultra: 109.2x / — · X2-90: efficiency only / 15x |
| E1080 x1 (U9 HX, docked) | 2.50 | 563 | 12.24x | 10.45x | 76.7 | 337 W | RTX 5090: 12.2x / 21x · RX 9070 XT: 29.3x / 26x · M5 Ultra: 29.7x / — · X2-90: efficiency only / 17x |
| E1070, 176 cores (docked) | 2.70 | 487 | 10.58x | 9.03x | 62.5 | 349 W | RTX 5090: 10.6x / 17x · RX 9070 XT: 25.3x / 22x · M5 Ultra: 25.7x / — · X2-90: efficiency only / 14x |
| E1060, 150 cores (docked) | 2.80 | 430 | 9.35x | 7.98x | 55.2 | 338 W | RTX 5090: 9.3x / 16x · RX 9070 XT: 22.3x / 20x · M5 Ultra: 22.7x / — · X2-90: efficiency only / 13x |
| E770 (docked) | 3.30 | 162 | 3.53x | 3.01x | 20.8 | 202 W | RTX 5090: 3.5x / 10x · RX 9070 XT: 8.4x / 13x · M5 Ultra: 8.6x / — · X2-90: efficiency only / 8x |
| E750 (docked) | 3.20 | 72 | 1.57x | 1.34x | 9.3 | 82 W | RTX 5080: 2.9x / 13x · RX 9070 XT: 3.7x / 14x · M5 Ultra: 3.8x / — · X2-90: efficiency only / 9x |
| E580 (docked) | 3.10 | 57 | 1.24x | 1.06x | 7.3 | 59 W | RTX 5080: 2.3x / 14x · RX 9070 XT: 3.0x / 15x · M5 Ultra: 3.0x / — · X2-90: efficiency only / 10x |
| E560 (docked) | 3.00 | 37 | 0.80x | 0.68x | 4.7 | 35 W | RTX 5070 Ti: 1.9x / 16x · RX 9070 XT: 1.9x / 17x · M5 Max: 3.9x / 8x · X2-90: efficiency only / 11x |
| E390 (docked) | 2.90 | 30 | 0.65x | 0.55x | 3.8 | 26 W | RTX 5070: 2.2x / 21x · RX 9060 XT: 2.9x / 18x · M5 Max: 3.1x / 9x · X2-90: efficiency only / 11x |
| E380 (docked) | 2.80 | 23 | 0.50x | 0.43x | 2.9 | 18 W | RTX 5060 Ti: 2.2x / 22x · RX 9060 XT: 2.3x / 20x · M5 Max: 2.4x / 10x · X2-90: efficiency only / 13x |
| E310 (docked) | 2.70 | 17 | 0.36x | 0.31x | 2.1 | 12 W | RTX 5060: 2.0x / 24x · RX 9060 XT: 1.6x / 22x · M5 Pro: 3.6x / 11x · X2-90: efficiency only / 14x |

## Laptop envelope
| SKU | GHz | FP32 TFLOPS | Raster vs 5090 | RT vs 5090 (effective; raw ≈ 0.63×) | FP4 dense PF | GPU power | vs competitors: perf / PPW |
|---|---|---|---|---|---|---|---|
| E1080 x4 (X9, undocked, 100 W GPU assumed) | 0.82 | 739 | 16.06x | 13.71x | 94.9 | 100 W | RTX 5090 Laptop: 37.2x / 56x · Radeon 8060S: 106.8x / 85x · M5 Max: 78.0x / 56x · X2-90: efficiency only / 74x |
| E1080 x1 (U9 HX laptop) | 0.80 | 180 | 3.92x | 3.34x | 23.1 | 25 W | RTX 5090 Laptop: 9.1x / 54x · Radeon 8060S: 26.1x / 83x · M5 Max: 19.0x / 55x · X2-90: efficiency only / 72x |
| E1070, 176 cores (laptop) | 0.90 | 162 | 3.53x | 3.01x | 20.8 | 25 W | RTX 5090 Laptop: 8.2x / 49x · Radeon 8060S: 23.4x / 75x · M5 Max: 17.1x / 49x · X2-90: efficiency only / 65x |
| E1060, 150 cores (laptop) | 1.00 | 154 | 3.34x | 2.85x | 19.7 | 25 W | RTX 5090 Laptop: 7.7x / 46x · Radeon 8060S: 22.2x / 71x · M5 Max: 16.2x / 47x · X2-90: efficiency only / 62x |
| E770 (laptop) | 1.95 | 96 | 2.08x | 1.78x | 12.3 | 35 W | RTX 5090 Laptop: 4.8x / 21x · Radeon 8060S: 13.9x / 32x · M5 Max: 10.1x / 21x · X2-90: efficiency only / 28x |
| E750 (laptop) | 2.50 | 56 | 1.22x | 1.04x | 7.2 | 35 W | RTX 5080 Laptop: 3.7x / 16x · Radeon 8060S: 8.1x / 19x · M5 Max: 5.9x / 12x · X2-90: efficiency only / 16x |
| E580 (laptop) | 2.70 | 50 | 1.08x | 0.92x | 6.4 | 35 W | RTX 5080 Laptop: 3.2x / 14x · Radeon 8060S: 7.2x / 16x · M5 Max: 5.3x / 11x · X2-90: efficiency only / 14x |
| E560 (laptop) | 3.00 | 37 | 0.80x | 0.68x | 4.7 | 35 W | RTX 5070 Ti Laptop: 3.2x / 11x · Radeon 8060S: 5.3x / 12x · M5 Max: 3.9x / 8x · X2-90: efficiency only / 11x |
| E390 (laptop) | 2.90 | 30 | 0.65x | 0.55x | 3.8 | 26 W | RTX 5070 Laptop: 3.1x / 12x · Radeon 8060S: 4.3x / 13x · M5 Pro: 6.4x / 10x · X2-90: efficiency only / 12x |
| E380 (laptop) | 2.80 | 23 | 0.50x | 0.43x | 2.9 | 18 W | RTX 5060 Laptop: 3.2x / 18x · Radeon 8060S: 3.3x / 15x · M5 Pro: 5.0x / 10x · X2-90: efficiency only / 13x |
| E310 (laptop) | 2.70 | 17 | 0.36x | 0.31x | 2.1 | 12 W | RTX 5050 Laptop: 2.8x / 23x · Radeon 8060S: 2.4x / 16x · M5: 7.0x / — · X2-90: efficiency only / 14x |

## AI (FP4 dense), where the competitor publishes a figure
- NVIDIA "AI TOPS" are sparse FP4, so I halved them.
- AMD publishes no FP4, so its rows use dense INT4.
- Apple and Qualcomm publish no GPU FP4 figure.
- X9 vs **Rubin R200**: 306.6 vs 35 PF dense NVFP4 (NVIDIA "training" figure; rubin-compare.md) = **~8.8x**. PPW is blank because NVIDIA publishes no R200 power.

| SKU | Our FP4 dense PF | vs competitor: FP4 perf / PPW |
|---|---|---|
| E1080 x4 (X9, docked) | 306.63 | RTX 5090 1.68 PF: 183x / 78x · RX 9070 XT 0.78 PF: 394x / 89x |
| E1080 x1 (U9 HX, docked) | 76.66 | RTX 5090 1.68 PF: 46x / 78x · RX 9070 XT 0.78 PF: 98x / 89x |
| E770 (docked) | 20.83 | RTX 5090 1.68 PF: 12x / 35x · RX 9070 XT 0.78 PF: 27x / 40x |
| E750 (docked) | 9.26 | RTX 5080 0.90 PF: 10x / 45x · RX 9070 XT 0.78 PF: 12x / 44x |
| E580 (docked) | 7.34 | RTX 5080 0.90 PF: 8x / 50x · RX 9070 XT 0.78 PF: 9x / 49x |
| E560 (docked) | 4.73 | RTX 5070 Ti 0.70 PF: 7x / 58x · RX 9070 XT 0.78 PF: 6x / 53x |
| E390 (docked) | 3.81 | RTX 5070 0.49 PF: 8x / 74x · RX 9060 XT 0.41 PF: 9x / 57x |
| E380 (docked) | 2.95 | RTX 5060 Ti 0.38 PF: 8x / 78x · RX 9060 XT 0.41 PF: 7x / 64x |
| E310 (docked) | 2.13 | RTX 5060 0.31 PF: 7x / 84x · RX 9060 XT 0.41 PF: 5x / 69x |
| E1080 x1 (U9 HX laptop) | 23.14 | RTX 5090 Laptop 0.91 PF: 25x / 152x |
| E770 (laptop) | 12.31 | RTX 5090 Laptop 0.91 PF: 13x / 58x |
| E750 (laptop) | 7.23 | RTX 5080 Laptop 0.67 PF: 11x / 46x |
| E580 (laptop) | 6.39 | RTX 5080 Laptop 0.67 PF: 10x / 41x |
| E560 (laptop) | 4.73 | RTX 5070 Ti Laptop 0.50 PF: 10x / 31x |
| E390 (laptop) | 3.81 | RTX 5070 Laptop 0.40 PF: 10x / 37x |
| E380 (laptop) | 2.95 | RTX 5060 Laptop 0.29 PF: 10x / 57x |
| E310 (laptop) | 2.13 | RTX 5050 Laptop 0.22 PF: 10x / 81x |

## Where a V2 small die loses (flags)
- **Raster method (headlines.md):** no Arc E- SKU loses to its paired competitor, docked or laptop.
- **Every small-die win depends on the V1 2.28x architecture factor.** On paper FP32 alone, these docked parts fall behind:
  - E560: 36.9 vs RTX 5070 Ti 43.9 and RX 9070 XT 48.7 (43.9 parity).
  - E390: 29.7 vs RTX 5070 30.8.
  - E380: 22.9 vs RTX 5060 Ti 23.7 and RX 9060 XT (23.1 parity basis).
  - E310: 16.6 vs RTX 5060 19.2 and RX 9060 XT.
  - No laptop row loses on FP32.
- **Memory is unmodelled for the small dies.** ZAM stacks per host are still open in the ZAM notes thread, so their raster could be memory-bound. The RTX 5060 has 448 GB/s and the RX 9060 XT 320 GB/s.
- **The PPW leads are large** (docked ~8-24x, laptop ~8-85x). They rest on two things:
  - the efficiency route (whole-chip.md: ~8-10x data-movement efficiency on 04A/06E) plus the 2.28x architecture factor;
  - the laptop rows running 0.8-1.0 GHz near 0.25 V. That is the bottom of the 04A Vmin ladder, where the α-power model is least certain.
- **The X9's own PPW vs RTX 5090 (~19x)** is lower than a single docked E1080 tile's (~21x), because SFR scaling across four tiles is ~90-95%.

## Sources (competitor figures)
- NVIDIA desktop cores, boost, AI TOPS, RT TFLOPS: https://www.nvidia.com/en-eu/geforce/graphics-cards/compare/
- NVIDIA TGP:
  - RTX 5090 575 W: https://nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090
  - RTX 5070 Ti 300 W, RTX 5070 250 W: https://www.nvidia.com/en-gb/geforce/graphics-cards/50-series/rtx-5070-family
  - RTX 5060 Ti 180 W, RTX 5060 145 W: https://nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5060-family
  - RTX 5080 360 W: https://www.tomshardware.com/pc-components/gpus/leakers-revise-rtx-5090-and-rtx-5080-power-draw-to-575w-and-360w-respectively-up-to-27-percent-higher-than-last-generation-rtx-40-gpus
- NVIDIA laptop cores, boost, subsystem power, AI TOPS: https://nvidia.com/en-us/geforce/laptops/compare/
- Rubin R200 (50 PF inference / 35 PF training NVFP4, FP32 130 TF, no power published): https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ and https://glennklockwood.com/garden/processors/r200
- AMD:
  - RX 9070 XT (64 CU, 48.7 TFLOPS, INT4 779 dense, 304 W, 640 GB/s): https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9070xt.html
  - RX 9060 XT (25.6 TFLOPS, INT4 410, 160 W, 320 GB/s): https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9060xt.html
  - 9070 XT ≈ 5070 Ti: https://www.tomshardware.com/pc-components/gpus/amd-radeon-rx-9070-xt-review
- Radeon 8060S:
  - 40 CU, 2.9 GHz, 80 W GPU TDP: https://www.notebookcheck.net/AMD-Radeon-8060S-Benchmarks-and-Specs.942049.0.html
  - TechPowerUp lists 11.96 TFLOPS: https://techpowerup.com/gpu-specs/radeon-8060s.c4270
- Apple:
  - M5 family core counts and dates (Pro/Max March 2026, Ultra August 2026): https://en.wikipedia.org/wiki/Apple_M5
  - M5 Max ≈ RTX 5070 Laptop, M5 Max 72 W / M5 Pro 38 W GPU, Cyberpunk fps/W: https://www.notebookcheck.net/Apple-M5-Pro-M5-Max-GPU-Analysis-M5-Max-GPU-on-par-with-the-GeForce-RTX-5070-and-faster-than-Strix-Halo.1246060.0.html
  - FP32: M5 Max ~16.6 TFLOPS https://www.cpu-monkey.com/en/cpu-apple_m5_max_18_cpu_40_gpu ; M5 Pro ~8.3 https://www.cpu-monkey.com/en/cpu-apple_m5_pro_18_cpu_20_gpu ; M5 4.15 https://www.cpu-monkey.com/en/igpu-apple_m5_10_core
- Qualcomm:
  - Adreno X2-90 (2,048 ALUs, 1.85 GHz, 7.58 TFLOPS): https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_x2_90
  - Up to 25 W, ≈ M5 GPU: https://www.notebookcheck.net/Qualcomm-Snapdragon-X2-Elite-Extreme-Analysis-Benchmarks-Efficiency-Serious-rival-for-Apple-and-a-problem-for-AMD-Intel.1266974.0.html
