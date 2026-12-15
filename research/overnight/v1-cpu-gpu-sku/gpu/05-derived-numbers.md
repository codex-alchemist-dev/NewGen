# GPU derived numbers: the lineup and the SKUs (V1, main e240fba)

Research only, not V2. These are derived numbers only, with no physics rulings. Sources: the overview "Arc 1000 Series · GPU Lineup" (`verbatim/Overview.txt` L741–L1011), `GPU_Elementalist.txt` L697–L727, and `scripts/eventide-sku-model.js` L32–L45 and L307–L320. The script that produced them is `gpu-derived.js.txt` (run with node from /tmp/work).

## 1. The overview lineup is internally consistent

Every lineup card obeys the same unit rules:

| Rule | Check |
|---|---|
| Pixel fill = ROPs × boost | It holds on all 8 E-series cards. E1080 is 320 × 2.5 = 800; E770 is 70 × 3.3 = 231; E310 is 8 × 2.7 = 21.6 ≈ 22. |
| TMUs = 4 per Xe5-core; texture fill = TMUs × boost | It holds on all 8. E1080 is 880 × 2.5 = 2,200; E770 is 192 × 3.3 = 634. |
| XMX5 = 8 per core; RTU5 = 4 per core | It holds on all 8. |
| TOPS per XMX5 unit | It is a constant ~9.635 on every card (16,958/1,760, 3,700/384, 462/48). It does not scale with the 2.5–3.3 GHz boost clocks. |
| ROPs per Xe5-core | 1.33–1.5, about 1.45 on most cards. |
| Druid TOPS per XMX4E unit | It is a constant ~4.94 (553/112, 395/80, 237/48). |

## 2. Derived FP32 and fill vs the RTX 50 tier each card names

FP32 = shaders × 2 × boost. RTX figures for the 5070 Ti and 5070 come from [TechSpot](https://www.techspot.com/news/106565-nvidia-reveals-complete-geforce-rtx-5070-rtx-5070.html), for the 5060 Ti and 5060 from [NVIDIA](https://www.nvidia.com/en-us/geforce/news/ultimate-guide-to-5060/), and the 5090's ~105 TFLOPS is the Elementalist page's own figure. The 5080 (10,752 @ 2.62 GHz, 112 ROPs) and 5050 (2,560 @ 2.57 GHz) are standard published specs that were not re-fetched tonight.

| Card (tier claim) | FP32 TFLOPS | RTX FP32 | FP32 ratio | Pixel fill vs RTX |
|---|---|---|---|---|
| E1080 tile ("~5× RTX 5090 raster") | 563 | 104.8 (5090) | 5.4× | 800 vs ~424 GPix/s (176 ROPs × 2.41) = 1.9× |
| E770 ("rivals RTX 5090") | 162 | 104.8 | 1.55× | 231 vs ~424 = 0.55× |
| E750 ("RTX 5080 tier") | 72 | 56.3 | 1.28× | 102 vs ~293 = 0.35× |
| E580 ("5070 Ti tier") | 57.1 | 43.9 | 1.30× | 81 vs 235 = 0.34× |
| E560 ("5070 tier") | 36.9 | 30.9 | 1.19× | 54 vs 201 = 0.27× |
| E390 ("5060 Ti tier") | 29.7 | 23.7 | 1.25× | — |
| E380 ("5060 tier") | 22.9 | 19.2 | 1.19× | — |
| E310 ("5050 tier") | 16.6 | 13.2 | 1.26× | — |

**GD-1.** The tier names track FP32 throughput (about 1.2–1.3× the named RTX part, with the E1080 tile at 5.4×). Pixel fill runs at about a third of the named RTX part from the E750 down. The Elementalist page builds its own "~4.8–5×" another way. Its raster-compounding table starts from "Raw shader / ROP / clock scale 2.1×", which is close to the fill ratio (1.9×), not the FP32 ratio (5.4×). It then multiplies by 1.35 × 1.25 × 1.3 × 1.04 (= 2.28×) of efficiency terms (`verbatim/GPU_Elementalist.txt` L166–L186). So two different routes reach the same "5×": raw FP32 alone (5.4×), or fill-like raw (2.1×) × efficiency (2.28×). The E770 and smaller cards get their tier names on raw FP32 with no efficiency multipliers. This matches the open "ROP fill" gap already in the Elementalist V2 notes.

## 3. SKU generator vs lineup (10 SKUs carry Elementalist)

| SKU | Model | Tiles | Xe5/tile (SKU) | Xe5 (lineup) | Boost (SKU) | Boost (lineup) | FP32 TFLOPS | Tex GT/s | GPU TOPS | ZAM GB/s | ZAM B per kFLOP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| U3-535HX | E580 | 1 | 150 | 18 | 2.04 | 3.1 | 313 | 1,224 | 11,520 | 4,813 | 15.4 |
| U5-555HX | E770 | 1 | 176 | 48 | 2.13 | 3.3 | 384 | 1,500 | 13,517 | 4,813 | 12.5 |
| U7-575HX | E980 | 1 | 200 | — | 2.22 | — | 455 | 1,776 | 15,360 | 4,813 | 10.6 |
| U9-595HX | E1080 | 1 | 220 | 220 | 2.30 | 2.5 | 518 | 2,024 | 16,896 | 4,813 | 9.3 |
| X7-577HX | E1080 | 2 | 220 | 220 | 2.22 | 2.5 | 1,000 | 3,907 | 33,792 | 4,813 | 4.8 |
| X7-578HK | E1080 | 1 | 220 | 220 | 2.36 | 2.5 | 532 | 2,077 | 16,896 | 5,088 | 9.6 |
| X7-579HKX | E1080 | 2 | 220 | 220 | 2.36 | 2.5 | 1,063 | 4,154 | 33,792 | 5,500 | 5.2 |
| X9-597HX | E1080 | 4 | 220 | 220 | 2.30 | 2.5 | 2,073 | 8,096 | 67,584 | 4,813 | 2.3 |
| X9-598HK | E1080 | 2 | 220 | 220 | 2.45 | 2.5 | 1,104 | 4,312 | 33,792 | 5,088 | 4.6 |
| X9-599HKX | E1080 | 4 | 220 | 220 | 2.45 | 2.5 | 2,208 | 8,624 | 67,584 | 5,500 | 2.5 |

The ROP count isn't in the generator, so pixel fill isn't derivable per SKU. Tex = 4 TMU/core × boost, the lineup rule.

- **GD-2. Every SKU boost is below the lineup boost.** The generator is `1.9 + 0.045·n (+0.15 unlocked)`, which gives 2.04–2.45 GHz. The lineup is 2.5–3.3 GHz. No SKU, not even X9-599HKX, reaches the overview's E1080 "2.5 GHz", which the Elementalist V2 work later fixed as the all-4-tile *floor*. The E580 SKU runs 1.06 GHz under its lineup card.
- **GD-3. TOPS per unit: 9.6 (generator) vs ~9.635 (lineup).** X9-599HKX prints 67,584 GPU TOPS; the overview says ~67,830 for the same 7,040 units. That's a 0.36% gap from rounding the per-unit constant.
- **GD-4. The E580/E770 name clash grows.** The SKU "E580" (150 cores × 2.04 GHz = 313 TFLOPS) is 5.5× the lineup E580 (57 TFLOPS). This adds numbers to H1.
- **GD-5. Bytes per FLOP shrink 6× across the ladder.** ZAM bandwidth comes from the suffix (`5500 × (0.5 + 0.5·tdpMult)`), not from the GPU. So the 4-tile X9 gets ~2.5 bytes of ZAM per 1,000 FP32 FLOPs while the single-E580 U3 gets 15.4. The RTX 5090 is ~17 (1.79 TB/s / 104.8 TFLOPS). Kache Kore (4 GB) sits in between and isn't modelled here. This is a data point for the coordinator, not a ruling.

## 4. Druid: generator vs lineup

| Model | Lineup cores / boost | SKU cores / boost (generator) | Where |
|---|---|---|---|
| D310 | 6 / — (1–8 W) | 7 / 1.69 | A3 (18 SKUs) |
| D330 | not in lineup | 10 / 1.75 (A5) · 7 / 1.69 (P3) | A5, P3 |
| D360 | not in lineup | 12 / 1.81 (A7) · 10 / 1.75 (P5) | A7, P5 |
| D380 | 10 / — (2–15 W) | never used on a SKU | — |
| D390 | 14 / 2.4 GHz | 14 / 1.87 (A9, X9) · 12 / 1.81 (P7, X7 "D390 LP") | A9, P7, C/I/U, X |

- **GD-6.** The Druid SKU boost (`1.6 + 0.03·n`) tops out at 1.87 GHz, against the lineup D390's 2.4 GHz and the Druid page's "scales to 2.4 GHz". The same name carries two clocks.
- **GD-7.** D380 is in the lineup but never on a SKU, while D330/D360 are on SKUs but not in the lineup. That's the mirror of the E-series E750/E560/E390/E380/E310 (lineup-only) vs E980 (SKU-only). The model-name and core-count drift is DR-1.
