# Second verbatim sweep: numbers not yet cross-checked (CPU, GPU, Family, TD pages)

Research only, not V2; numbers only.

**Method.** A script pulled every number-with-unit token (GHz, MB, W, TOPS, %, ×, pJ, Tbps …) from the line-numbered extracts in `verbatim/` and looked for each one in every research file here. A token that appears nowhere else counts as not yet cross-checked.

**Result.** The 5 CPU core pages, 6 family pages, 3 GPU pages and the TD page have **2 uncovered tokens in total**. Both are below. The Overview had 25. Most of those belong to tiles the hub thread owns (Killer S1 11.5 Gbps, TB6 160/240 Gbps, photonic 31×, Kache "over 4,000 MB", Sonoral 118 mW / 94%); the rest are chart ticks. They are listed at the end with a one-line note each.

## New checks in this lane

### SW-1. Elementalist L1 "192 KB/core (bumped from 128 KB)" (`GPU_Elementalist.txt` L517–L519)

- Real Intel L1/SLM per Xe core: **Alchemist 192 KB, Battlemage Xe2 256 KB** ([Chips and Cheese, "Intel's Battlemage Architecture"](https://chipsandcheese.com/p/intels-battlemage-architecture)). R24.
- So the "from 128 KB" baseline matches neither real generation, and V1's Xe5 192 KB is below Xe2's real 256 KB.
- Per shader: Xe2 has 256 KB / 128 = 2 KB; V1 Xe5 has 192 KB / 512 = 0.375 KB, which is 5.3× less local storage per lane.
- Mark: **Extend, settled in V2.** Real precedent supports at least 256 KB, and per-lane parity with Xe2 would be ~1 MB per Xe5 core. Francis already kept 1 MB L1/SLM per Xe5 core in the Elementalist V2 design (coordinator note, Dec 15), so this is closed there.

### SW-2. XMX5 per-unit chain (`GPU_Elementalist.txt` L197–L205, Overview L607–L611)

Real base: B580 has 8 XMX engines per Xe core and 4,096 INT8 ops/clk per core, so **512 INT8 ops/clk per XMX2**. The board totals are 160 engines and 233 INT8 TOPS at 2.85 GHz, i.e. 1.456 TOPS/unit ([Tom's Hardware B580 announcement](https://tomshardware.com/pc-components/gpus/intel-announces-the-arc-b580-and-arc-b570-gpus)). R24.

| Step | ops/clk/unit | Basis |
|---|---|---|
| XMX2 INT8 | 512 | Tom's Hardware |
| × 2 per clock ("2× TOPS/unit vs XMX2 per clock") | 1,024 | V1 badge |
| × 2 FP4/INT4 vs INT8 | 2,048 | V1 "native INT2/FP4" |
| × 1.8 sparse skipping ("up to 1.8×") | 3,686 | V1 text |
| at 2.5 GHz | **9.22 TOPS/unit** | vs the lineup's ~9.635 (4.5% gap) |

- Mark: **Backed with a reading.** V1's own multipliers rebuild the 9.635 TOPS/unit to within 5% when it is read as FP4 + sparsity, the same basis NVIDIA uses (`efficiency/gpu-backing-routes.md` §4).
- The text and badge name different baselines. The text says "2× the per-clock throughput of **XMX4E**"; the badge says "2× TOPS/unit vs **XMX2**". The SKU data backs the text: 9.635 / 4.94 (XMX4E) = **1.95×**. GD-8 (L).
- Overview "AI TOPS/unit +340% vs Xe2" (4.4×) sits between dense FP4 per clock (4.0×) and sparse FP4 per clock (7.5×), and below per-unit TOPS (6.6×). The basis isn't stated. GD-9 (L), OQ 51.

## Overview tokens outside this lane (for the hub thread; not analysed here)

- Photonic "31×" = 2.5 / 0.08 pJ/bit = 31.25 (arithmetic holds). "1310 nm" is the standard O-band for silicon photonics (general knowledge).
- Kache "over 4,000 MB" = 4 GB = 4,096 MB (holds for U9/I9/X9; X7 is 3 GB, CA-2). AMD's "192 MB" holds (9950X3D2). "64 MB or 96 MB stacked SRAM" matches real V-Cache (general knowledge).
- Killer S1 "11.5 Gbps combined"; TB6 "160 Gbps sym · 240 Gbps boost" is 2× TB5's 80/120 (DI-3 context); "Up to 4× TB6".
- Sonoral "118 mW vs 1.8 W" (15×) and "94% lower power".
- Chart ticks (LNEC SVG 0.2×/0.8×/4 W, "1% low", "0.0% frame cost").
