# Xe5 core vs a real Xe2 core and a Blackwell SM (per-core resources)

Research only, not V2; numbers only. V1 E1080 per tile: 220 Xe5-cores, 112,640 shaders, 1,760 XMX5, 880 RTU5, 880 TMUs, 320 ROPs, L1 192 KB/core, L0d 16 KB/core (`gpu/01` L70; `GPU_Elementalist.txt` L512–L517).

Real references:
- **Arc B580 (Xe2):** 20 Xe cores, 2,560 shaders, 160 TMUs, 80 ROPs, 20 RT units ([TechSpot](https://www.techspot.com/specs/gpu/302088-intel-arc-b580.html)); 8 XVEs and 256 KB L1 per Xe core, 18 MB L2 ([TechPowerUp](https://techpowerup.com/review/intel-arc-b580-battlemage-unboxing-preview/2.html)); 160 XMX engines (R24). R28.
- **RTX 5090 (Blackwell):** 170 SMs, 21,760 FP32 lanes, 680 tensor cores, 170 RT cores, 680 TMUs, 176 ROPs, 128 KB L1/SM (general knowledge, not fetched).

| Per core | V1 Xe5 | Real Xe2 core | Blackwell SM | Xe5 ÷ Xe2 |
|---|---|---|---|---|
| FP32 lanes | 512 | 128 | 128 | **4×** |
| Matrix units | 8 XMX5 | 8 XMX2 | 4 tensor | 1× (2× per clock each, SW-2) |
| RT units | 4 RTU5 | 1 | 1 | **4×** |
| TMUs | 4 | 8 | 4 | **0.5×** |
| ROPs | ~1.45 | 4 | ~1.04 | **0.36×** |
| L1 | 192 KB | 256 KB | 128 KB | 0.75× |

| Per 128 lanes (balance) | V1 Xe5 | Xe2 | Blackwell |
|---|---|---|---|
| TMUs | **1** | 8 | 4 |
| ROPs | **0.36** | 4 | 1.04 |
| RT units | 1 | 1 | 1 |
| L1 KB | **48** | 256 | 128 |

## Readings

- **Compute and RT scale 4× per core; texture, fill and L1 don't.** Per 128 lanes, Xe5 has 1/8 of Xe2's TMUs, ~1/11 of its ROPs and ~1/5 of its L1. This per-core imbalance is the root of GD-1 (fill ~0.3× of the tier part) and the 2,200 GT/s per tile (~1.3× a 5090 despite ~5× the FP32).
- **The front end holds:** RT units per lane match both Xe2 and Blackwell. That backs the 4.2× raw RT per tile (`efficiency/gpu-backing-routes.md` §2).
- **V2 status (from project memory notes; v2-docs not read):** the Elementalist V2 design already closed these feed gaps: 16 TMUs/core at 2×, 8 px/clk/core, 1 MB L1/SLM. They are **settled in V2**, and this file only records the V1 per-core basis for them.

Mismatches only:
- **XC-1 (M):** TMUs per lane 1/8 of Xe2. V1 claims "~5× raster" per tile while texture is ~1.3× a 5090.
- **XC-2 (M):** ROPs per lane ~1/11 of Xe2; fill ~1.9× a 5090 per tile vs ~5.4× FP32.
- **XC-3 (L):** L1 per lane 1/5 of Xe2 (= GD-10).
All three are settled in V2.
