# V1 tile power density vs real chips (reference only)

This is overnight research, not V2. It divides V1's own tile power figures by V1's own tile areas. Areas come from [AREA-AUDIT](AREA-AUDIT.md): the stated area where V1 gives one, otherwise the render box. Powers come from the [fact sheets](fact-sheets/README.md), [POWER-BUDGET](POWER-BUDGET.md) and the sibling CPU/GPU/SKU folder. Nothing here is a decision.

## V1 tiles

| Tile | V1 power (source) | Area used | W/mm² | Reading |
|---|---|---|---|---|
| **E1080**, Unleashed | 350 W per tile (V1 SKU generator term; sibling `power/power-per-tier.md` PW-1) | 224.8 render | **1.56** | Above every real GPU average (RTX 5090 ≈0.76, B580 ≈0.70). This is the only V1 GPU figure in hotspot territory. |
| E1080, V2 2 kW split (context) | 275 W per tile (Francis, V2 floorplan) | Two bases. fp.py `tiles_x9.json` sets footprint_mm2 = 309, which is the total 04A logic before the split. In B6c (`gpu_tiers=2`) fp.py halves it to a 154.5 mm² heat-path footprint (note_v1_reconcile: "2 x 154.5 mm2 footprint"; tier-2 heat fraction 0.4) | **1.78 per heat-path footprint** (0.89 per total logic area) | **The heat-path number is the one that matters for cooling.** At 1.78 it sits above the Compute Tile, not at 5090 class |
| E1080, Performance | 15 W per tile (V1 generator) | 224.8 | 0.07 | Very low |
| **Compute Tile**, 2 kW (V2 input; V1 gives no per-tile watts) | 119 W (Francis, V2 floorplan) | 73.9 render | **1.61** | Above the GPU averages. It is similar to a real desktop CPU die under all-core load, so it is the hottest tile class |
| Druid D390, max | 22 W (Druid page) | 30.4 render | 0.72 | Real-GPU average |
| HNPU, turbo / sustained | 12–14 W / 6–8 W (HNPU page) | 54.4 render | 0.26 / 0.15 | Modest |
| IPU, active | 8.5 W (IPU page) | 43.1 render | 0.20 | Modest |
| LPNPU, peak | <1.4 W (LPNPU page) | no V1 box; fp anchor scaled to 06E ≈ 2.9 | ≈0.48 | Mid. It depends on an area V1 never gives |
| LP Island, max | 8 W (Lunar Eclipse range 1.2–8 W) | 69.8 render | 0.11 | Low |
| Thread Director | 2–3 W typical (TD page) | 22.0 render (04A) | 0.09–0.14 | Low |
| 2DKR, full desktop | <1 W (2DKR page) | ~4 stated / 72.4 render | <0.25 / <0.014 | Low either way |
| MFX, streaming | 0.8–1.2 W (MFX page) | 50.8 render | ≈0.02 | Very low |

## Real-chip reference points (web-checked 00:00Z unless marked)
- **RTX 5090:** 575 W TGP (NVIDIA spec; not re-fetched) ÷ GB202 **761.56 mm²** measured from the die shot ([Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/gb202-die-shot-beautifully-showcases-blackwell-in-all-its-glory-gb202-is-24-percent-larger-than-ad102); pre-launch reports said 744 mm²) ≈ **0.76 W/mm²** average.
- **Arc B580:** **190 W TBP** ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/241598/specifications.html)) ÷ 272 mm² ≈ **0.70 W/mm²**. Board power includes the memory and VRM, so the die figure is lower.
- **Snapdragon X Elite X1E-84-100:** package power reaches **98.50 W** on 95% of units (82.33 W on 50%), per [Wccftech citing Android Authority](https://wccftech.com/snapdragon-x-elite-package-power-can-reach-almost-100w/). Divided by the 169.6 mm² die, that is ≈ **0.58 W/mm²** whole die (0.49 at the median).
- **Single big core at max turbo:** several W/mm² locally. This is qualitative and *not web-checked*; no per-core mm²-and-watt pair was sourced. It is why CPU tiles, not GPUs, usually set package hotspots.
- **Rule of thumb** (engineering practice, not sourced): a vapor chamber or LM-TIM cold plate handles about 1–1.5 W/mm² averaged over a die.

## Findings (reference only)
1. **Only two V1-basis numbers sit above about 1.5 W/mm² averaged:** the E1080 at its V1 Unleashed term (1.56 on the V1 box) and the Compute Tile at the V2 2 kW split (1.61 on the V1 box). These are the two tiles the V2 floorplan already treats as the thermal limiters: the CPU block sets the Unleashed limit, and E1080 runs on 2 tiers.
2. **V2's E1080 is the hottest tile per heat-path footprint.** 275 W over 154.5 mm² (2 tiers) is 1.78 W/mm², above V1's own 1.56. The 0.89 figure (275 ÷ 309 total logic) is per-silicon, not per-heat-path, and an earlier version of this file wrongly called it RTX-5090 class. For context, project notes give B6c at about 94.6 C on the 2 kW VC-fin dock (not re-run here).
3. **Every always-on and media tile is far below 0.5 W/mm².** Power density is not their constraint; the [POWER-BUDGET](POWER-BUDGET.md) absolute-watts issue is.
4. **The LPNPU's density can't be stated from V1 alone,** because V1 gives no box. This is the same gap as AREA-AUDIT finding 5.

Caveats: the render boxes are V1 drawings, not engineered areas. Average W/mm² hides hotspots, which run 2–5× the average in real chips. The real reference points were web-checked except where marked.
