# Dossier: Arc 1000 Series lineup (GPU ladder), V1

Source: overview `Intel/Eventide/index.html`, sections "Arc GPU Family · Performance Tiers", "Arc 1000 Series · GPU Lineup", "Arc E-Series · Elementalist Xe5 · Extended Lineup", "Arc D-Series · Druid Xe4E · Eventide LP Mobile Lineup" (`../verbatim/Overview.txt`). There is no separate Arc page in V1; the lineup lives only on the overview. SKU generator: `scripts/eventide-sku-model.js` `GPU_CLASS` + TIER_TABLE.

## 1. Framing (verbatim)

- "The Arc 1000 Series. A new tier is born." "Intel Arc is structured around performance tiers from everyday to extreme. The 1000 Series is the first tier to leave dedicated desktop flagships behind — in every metric."
- Tiers: **300** Entry Level ("Everyday computing, streaming, and light gaming for thin-and-light platforms.") · **500** Midrange ("Capable 1440p gaming and strong AI assist for mainstream performance laptops.") · **700** High End ("4K gaming and ray tracing headroom. Near-dedicated GPU performance for premium content creation.") · **1000** Elementalist · Xe5 · Enthusiast ("The first Arc tier to decisively surpass dedicated desktop flagships … Up to ×4 FOveros tiles, unified as a single render device.")
- "Choose your performance tier. E-series carries Elementalist Xe5 from the flagship ×4-tile E1080 down to the budget E310. D-series carries Druid Xe4E for thermally-constrained LP mobile platforms."

## 2. E-series (Elementalist Xe5, Intel 04A), verbatim values + checks

| Model | Tier tag (verbatim) | Xe5-cores | Shaders | XMX5 · TOPS | RTU5 | ROPs | TMUs | Pixel fill | Texture fill | Boost |
|---|---|---|---|---|---|---|---|---|---|---|
| E1080 (per tile) | "Flagship" / ~5× RTX 5090 raster | 220 | 112,640 | 1,760 · ~16,958 | 880 | 320 | 880 | 800 GPix/s | 2,200 GT/s | 2.5 GHz |
| E1080 ×4 | ~20× RTX 5090 raster | 880 | 450,560 | 7,040 · ~67,830 | 3,520 | 1,280 | 3,520 | 3.2 TPix/s | 8.8 TT/s | 2.5 GHz |
| E770 | "rivals RTX 5090" | 48 | 24,576 | 384 · ~3,700 | 192 | 70 | 192 | 231 | 634 | 3.3 |
| E750 | "RTX 5080 tier" | 22 | 11,264 | 176 · ~1,696 | 88 | 32 | 88 | 102 | 282 | 3.2 |
| E580 | "RTX 5070Ti tier" | 18 | 9,216 | 144 · ~1,387 | 72 | 26 | 72 | 81 | 223 | 3.1 |
| E560 | "RTX 5070 tier" | 12 | 6,144 | 96 · ~925 | 48 | 18 | 48 | 54 | 144 | 3.0 |
| E390 | "RTX 5060Ti tier" | 10 | 5,120 | 80 · ~771 | 40 | 14 | 40 | 41 | 116 | 2.9 |
| E380 | "RTX 5060 tier" | 8 | 4,096 | 64 · ~617 | 32 | 12 | 32 | 34 | 90 | 2.8 |
| E310 | "RTX 5050 tier" | 6 | 3,072 | 48 · ~462 | 24 | 8 | 24 | 22 | 65 | 2.7 |

Arithmetic checks (all pass): 512 shaders/core; 8 XMX5/core; 4 RTU5/core; 4 TMU/core (E1080 says "4 per Xe5-core"); pixel fill = ROPs × clock; texture fill = TMUs × clock (all within rounding). ROPs ≈ 1.45 per core throughout. FP32 (2 × shaders × clock, not stated in V1): E1080 tile ~563 TFLOPS; E770 ~162; E750 ~72; E580 ~57; E560 ~37; E390 ~30; E380 ~23; E310 ~17.

**TOPS per XMX5 unit is a flat ~9.63 on every model regardless of clock** (2.5–3.3 GHz). Either TOPS was derived from units only, or each part's TOPS should be rescaled by clock.

All E-series list "Process Intel 04A". E1080: "Memory: Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)", "API DirectX 13, Vulkan 1.4, OpenCL 3.1", "VR support VRV1 / VRV2 · stereo BVH caching".

## 3. D-series (Druid Xe4E, Intel 06E)

| Model | Tag | Xe4E-cores | Shaders | XMX4E · TOPS | RTU4 | TDP | Boost |
|---|---|---|---|---|---|---|---|
| D390 | "Efficiency Flagship", "RTX 5060M-class raster at 22W peak" | 14 | 3,584 | 112 · ~553 | 56 | 3W–22W (adaptive) | 2.4 GHz |
| D380 | "RTX 5050M tier" | 10 | 2,560 | 80 · ~395 | 40 | 2W–15W | not given |
| D310 | "Budget Mobile" | 6 | 1,536 | 48 · ~237 | 24 | 1W–8W | not given |

Checks: 256 shaders/core, 8 XMX4E/core, 4 RTU4/core, ~4.94 TOPS/unit (= ~half of XMX5's 9.63, which supports the Elementalist prose "2× the per-clock throughput of XMX4E").
D390 extras: "Target performance RTX 5060M equivalent", "PPW vs B390 +58%", "Power states Standby · low-activity · full (no shutdown)", API DX13/Vulkan 1.4/OpenCL 3.1.
D390 bars (overview): Raster vs RTX 5060M: RTX 5060M 100%, B390 30%, D390 85%. Perf-per-watt: B390 39%, D390 100%.

## 4. SKU generator GPU classes (what the 107 SKU pages actually print)

`GPU_CLASS`: 1 E310 (64 Xe5), 2 E390 (88), 3 E560 (128), 4 E390 (96), 5 E580 (150), 6 E770 (176), 7 E980 (200), 8 E1080 (220). Only TIER_TABLE values are used by SKUs: U3 → "E580" with 150 Xe5-cores; U5 → "E770" 176; U7 → "E980" 200; U9 and X7/X9 → "E1080" 220.
Druid in SKUs: D310 (n=3), **D330** (n=5), **D360** (n=7), D390 (n=9); cores = round(4 + 1.1n) → 7 / 10 / 12 / 14; boost = 1.6 + 0.03n → 1.69 / 1.75 / 1.81 / 1.87 GHz. SKU GPU boost (Elementalist) = 1.9 + 0.045n (+0.15 unlocked) → 2.04–2.46 GHz.

## 5. Inconsistencies (lineup vs lineup vs SKUs)

1. **Same names, different silicon.** Overview E580 = 18 Xe5-cores; SKU U3-535HX prints "Elementalist E580 ×1" with **150** cores. Overview E770 = 48 cores; SKU U5-555HX "E770" = **176** cores. 8× and 3.7× mismatches.
2. **E980** appears on U7-575HX but is not in the overview lineup at all. **E750, E560, E390, E380, E310** exist in the overview but no SKU uses them (except GPU_CLASS entries that TIER_TABLE ignores). `GPU_CLASS` also lists E390 twice (88 and 96 cores).
3. **D330 and D360** are printed on dozens of SKUs (C5/C7, I5/I7, U5/U7, A5/A7, P3/P5) but don't exist in the overview D-series; **D380** exists in the overview but on no SKU.
4. **Druid core counts**: D310 overview 6 cores vs SKU 7; D390 14 ✓.
5. **Druid clocks**: D390 overview 2.4 GHz vs SKU 1.87 GHz. **E1080** overview 2.5 GHz vs SKU 2.46 (X9 HKX) / 2.31 (U9 HX).
6. **Druid floor**: Druid page "3W sustained active floor", "Min active 3W (single EU)" vs D380 "2W–15W" and D310 "1W–8W".
7. **Tier numbering**: Arc tiers 300/500/700/1000 vs model names E310/E380/E390 (300), E560/E580 (500), E750/E770 (700), E1080 (1000) ✓; D-series D310/D380/D390 all "300". E980 would be a "900" tier that doesn't exist.
8. **Raster tags vs core counts**: E770 (48 cores) "rivals RTX 5090", E1080 (220) "~5× RTX 5090". The raster compounding table (Elementalist §02) says 2.1× raw scale for E1080 tile vs 5090; E770 would then be ~0.6× raw. The "rivals" tag relies on Elementalist's IPC/efficiency multipliers applying to E770 too (not stated).
9. **AI chart scale** (×4 E1080 vs RTX 5090/PRO 6000) not proportional (see Elementalist dossier).
10. **D390 PPW bar**: B390 39% vs D390 100% = 2.56×, but the stated figure is +58% (B390 bar should be ~63%).

## 6. Real-world notes

- NVIDIA's laptop parts are named "GeForce RTX 5060 Laptop GPU" / "RTX 5050 Laptop GPU"; "RTX 5060M/5050M" is shorthand, not NVIDIA's name.
- Arc B390 (Panther Lake, 12 Xe3 cores) is real (Intel CES 2026 deck). V1 calls it "Panther Lake Arc B390" ✓.
- RTX 5090 AI TOPS ≈ 3,352 (FP4 sparse); RTX PRO 6000 Blackwell ≈ 4,000.

## 7. Open questions

- Which lineup is canon: the overview E/D-series tables, or the SKU generator's per-tier GPU classes? (They disagree on almost every model.)
- Add D330/D360/E980 to the lineup, or rename SKU GPUs to existing models?
- Should each tile model carry its own clock-scaled TOPS?
