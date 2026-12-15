# Reading the SKU GPU clocks so they agree with the lineup (GD-2, GD-6)

This answers the coordinator's request to list the readings under which the V1 SKU GPU clocks (2.04–2.45 GHz Elementalist, 1.69–1.87 GHz Druid) agree with the lineup cards (2.5–3.3 GHz, D390 2.4 GHz). Everything below comes from V1 text and the generator. It is research only, not V2, and makes no rulings.

## What V1 itself says about clocks

- The generator's suffix comment (`scripts/eventide-sku-model.js` L169–L175): "Silicon is binned by achievable frequency, so two parts of the same tier with different power/cooling envelopes do not boost alike: a 0.35x-TDP U part gives up turbo headroom, while an unlocked HKX part is the top bin."
- The SKU Performance-profile copy (`generate-eventide-skus.js` L595): "Sustained Max Turbo across all active tiles — Compute, GPU and HNPU boosted, thermally gated by Thread Director."
- The SKU Unleashed copy (L597): "Dock-fed ceiling … Scales with Compute Tile and Elementalist GPU tile count."
- The SKU Efficiency copy (L589): "Compute Tiles and GPU tiles stay parked unless woken by Thread Director."
- Every Elementalist SKU is a mobile suffix (HX, HK, HKX); the vertical field reads "Mobile (HX — High Performance)" and so on.
- The lineup card is a per-GPU product card ("Arc 1000 Series · GPU Lineup", "Choose your performance tier"). It quotes the tile's own "GPU boost clock".

## Readings, strongest first

| # | Reading | What the two numbers mean | How well it fits |
|---|---|---|---|
| 1 | **Sustained in-package clock vs rated tile boost** | The lineup clock is the GPU tile's rated boost as a standalone product, the ceiling it reaches docked under Unleashed. The SKU "GPU Boost Clock" is the all-tile sustained clock the package holds inside its own AFFINITY envelope, which V1 describes as "Sustained Max Turbo across all active tiles … thermally gated by Thread Director". | Strong. It explains why every SKU sits below the lineup and why the gap grows as package power shrinks. U3-535HX (Performance 35 W) runs its tile at 0.66× the card clock, X9-599HKX (176 W / 2,000 W) at 0.98×. It also fits the power formulas: the Performance term gives 15 W per tile (PW-2), and the Unleashed term gives 350 W per tile, which is where the card clock lives. |
| 2 | **Mobile-binned clock vs reference bin** | The generator says SKUs are "binned by achievable frequency" per power/cooling envelope. The lineup card quotes the reference bin, and each SKU quotes its own mobile bin. | Strong, and it combines with reading 1. The generator's GPU clock rises with tier and with unlock (+0.15 GHz on HK/HKX), the same shape as the CPU turbo bins (HX 0.98, HK 0.99, HKX 1.0). On E1080 SKUs the ratio is 0.92–0.98, close to the CPU clockMult band. |
| 3 | **Small tiles clock higher alone, lower in a shared package** | On the lineup the smaller tiles clock higher (E310 2.7 → E770 3.3 GHz, E1080 2.5 GHz), as standalone GPUs with their own power. On SKUs the smaller tiers have the smallest package budgets (U3 HX Balanced 11 W vs X9 HKX 55 W), so the SKU clock rises with tier instead. | Fits, as a consequence of reading 1. The two ladders run in opposite directions for the reason V1's own envelopes give. |
| 4 | **Battery clock** | The SKU clock as the on-battery figure. | Weak. V1's Efficiency copy says GPU tiles "stay parked" on battery, so a GPU boost figure wouldn't be quoted for that state. |

## Druid (GD-6) under the same readings

The SKU Druid clock (1.69–1.87 GHz, `1.6 + 0.03·n`) vs the D390 card's 2.4 GHz and the Druid page's "scales to 2.4 GHz" (`GPU_Druid.txt` L30–L33: "the same core at 95% occupancy scales to 2.4 GHz"). Reading 1 fits here too. The SKU Druid card describes the LP role ("Always-on low-power 3D + desktop composition fallback", "max ~3W active"), while the lineup D390 is quoted at its 22 W peak ("RTX 5060M-class raster at 22W peak"). So the SKU figure is the always-on sustained clock, and 2.4 GHz is the 22 W peak.

## What would make it explicit (product data, not page work)

V1 already has both numbers. What it doesn't have is a label saying which state each one describes. The V2 Elementalist clock work (repo clocks.md: base / all-core turbo / max turbo / TVB / burst rows) gives a place for both kinds of number. Mapping V1's SKU clock and lineup clock onto those rows is a call for Francis and the coordinator.

## Addendum (Druid page sweep)

The Druid page backs the sustained reading directly. Each Xe4E core "independently selects from a 32-step frequency ladder … A core running at 15% occupancy drops to 800 MHz; the same core at 95% occupancy scales to 2.4 GHz" (`GPU_Druid.txt` L28–L30). So 2.4 GHz is the top rung of a per-core ladder that starts at 0.8 GHz, and the SKU's 1.69–1.87 GHz sits inside that ladder. It reads naturally as the typical sustained rung for the always-on role.
