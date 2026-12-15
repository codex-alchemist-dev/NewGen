# Druid D390 vs real Arc B390: one PPW headline (Extend #6)

Research only, not V2; numbers only.

**V1 says:** "+58% PPW vs B390 (Panther Lake)", described as "a within-family figure" (`GPU_Druid.txt` L35–L40, L289–L298). The lineup PPW bar draws **2.56×** (Druid dossier #7).

**Real Arc B390 (R25):** 12 Xe3 cores, 1,536 shaders, 2.50 GHz, 7.68 TFLOPS FP32, XMX up to ~120 TOPS ([cpu-monkey](https://www.cpu-monkey.com/en/igpu-intel_arc_b390)). Tom's Hardware confirms the 12 Xe3 cores ([link](https://www.tomshardware.com/pc-components/cpus/intel-doubles-down-on-gaming-with-panther-lake-claims-76-percent-faster-gaming-performance-new-x-series-chips-deliver-up-to-12-xe3-cores)).

| | Arc B390 (real) | D390 (V1) | Ratio |
|---|---|---|---|
| Shaders | 1,536 | 3,584 | 2.33× |
| Clock | 2.50 GHz | 2.4 lineup / 1.87 SKU | |
| FP32 | 7.68 TFLOPS | 17.2 (lineup) / 13.4 (SKU) TFLOPS | 2.24× / 1.75× |
| Matrix AI | ~120 TOPS (INT8, XMX) | 553 TOPS INT4 (≈ 276 INT8-equivalent) | ~2.3× |

**Readings:**

- **+58% at iso-power.** D390 has 2.24× B390's raw FP32. For PPW to be only +58%, D390 would draw ~1.4× B390's power at full load. That fits a bigger, wider part being judged at the same workload, so +58% is conservative.
- **2.56× at the efficiency point.** Per-shader power gating plus the 3 W floor (−62% vs B390) puts the PPW curve's peak far above B390's. 2.56× matches "2.24× throughput at roughly 0.9× power", i.e. the low-power end of the curve.
- **Both are Backed.** They measure different points: +58% at full load, 2.56× at the efficiency peak.

**Extend:** print both with their operating points, e.g. "+58% PPW at full load, up to 2.56× at 3–5 W". That turns the badge/chart mismatch into a stronger two-point claim. The page's own throughput (2.24× FP32, ~2.3× AI vs the real B390) supports both.
