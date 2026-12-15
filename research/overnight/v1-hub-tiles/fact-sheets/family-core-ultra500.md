# Core Ultra 500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/CoreUltra500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · High to Enthusiast
> The everyday
> Eventide flagship.
> Everything, at once — Compute Tile, full LP Island, Elementalist GPU, BionzXR, and the complete AFFINITY™ system.
> 1
> Compute Tile + full LP Island
> 1×
> Arc E1080 (X-suffix)
> 256T
> HNPU AI
> Tile Composition
> Single Compute Tile with limited SPE cores
> Full Low Power Island — UHE + LPE
> Up to ×1 Arc® Elementalist E1080 (X-suffix only)
> Arc® Druid LP iGPU always present
> HNPU up to 256 TOPS + LPNPU always-on
> BionzXR media cores (up to 4)
> Full AFFINITY™ power system, Supersaver → Unleashed
> Z-Angle Memory + optional DDR6 expansion
> Built From
> Solar Eclipse (UHP)
> Venusmont (SPE)
> Elementalist GPU
> Arc Druid
> Thread Director
> The everyday Eventide experience. Flagship laptop tier.

## Hub family card (verbatim)

> Core Ultra 500
> High to Enthusiast / U500
> Single Compute Tile
> Limited SPE cores
> Full Low Power Island
> Up to ×1 Arc E1080
> LPiGPU (Arc Druid)
> HNPU 256 TOPS + LPNPU
> BionzXR (up to 4 cores)
> Full Affinity system
> The everyday Eventide experience. Flagship laptop tier.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 20 |
| Series | 3, 5, 7, 9 |
| Suffixes (count) | H (4), HK (4), HX (4), U (4), V (4) |
| MSRP (USD) | $271–$800 |
| UHP (Solar Eclipse) cores | 2–8 (on 20 of 20 SKUs) |
| DP (Sunset Cove) cores | 2–4 (on 20 of 20 SKUs) |
| SPE (Venusmont) cores | 9–36 (on 20 of 20 SKUs) |
| UHE (Lunar Eclipse) cores | 4 (on 20 of 20 SKUs) |
| LPE (Darkmont) cores | 4 (on 20 of 20 SKUs) |
| Total CPU cores | 21–56 |
| `cache.l3MB` values | 20 |
| `cache.bllcGB` values | 2, 3, 4 |
| Kache Kore present | 20 of 20 |
| ZAM in `ram` text | 20 of 20 |
| V8 HyperBOOST | 4 of 20 |
| GPU strings (count) | Intel® Arc® Druid D310 (4)<br>Intel® Arc® Druid D330 (4)<br>Intel® Arc® Druid D360 (4)<br>Intel® Arc® Druid D390 (4)<br>Intel® Arc® Elementalist E580 ×1 + Arc® Druid D310 (1)<br>Intel® Arc® Elementalist E770 ×1 + Arc® Druid D330 (1)<br>Intel® Arc® Elementalist E980 ×1 + Arc® Druid D360 (1)<br>Intel® Arc® Elementalist E1080 ×1 + Arc® Druid D390 (1) |
| Memory strings (count) | 64 GB on-package ZAM + up to 1 TB DDR6 (5)<br>128 GB on-package ZAM + up to 1 TB DDR6 (5)<br>256 GB on-package ZAM + up to 1 TB DDR6 (5)<br>512 GB on-package ZAM + up to 1 TB DDR6 (5) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"HNPU"**.
- NUMBERS-TABLE row **"NPU combined"**.
- NUMBERS-TABLE row **"Kache Kore size"**.
- FAMILY-MATRIX (Ultra HX carries E580/E770/E980/E1080 ×1; V8 on 4 HK SKUs); sibling PW-1, H10
