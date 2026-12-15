# Core Xeon 500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/CoreXeon500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · X500 · Ultimate
> No compromise.
> Mobile supercomputer.
> Up to 4× Compute Tiles, 4× Arc E1080, 288+ SPE cores. The top of the Eventide stack — vPro, Pluton, full AFFINITY™.
> 4×
> Compute Tiles (max)
> 4×
> Arc E1080 (max)
> 2000W
> Unleashed, docked
> Tile Composition
> Up to 4× Compute Tiles
> 288+ SPE (Venusmont) cores
> Full Low Power Island
> Up to 4× Arc® Elementalist E1080
> Arc® Druid LP iGPU always present
> HNPU 256 TOPS + LPNPU 88 TOPS
> 8× BionzXR media cores
> Full AFFINITY™ + vPro + Pluton, up to 2,000W docked
> Built From
> Solar Eclipse (UHP)
> Venusmont (SPE)
> Elementalist GPU
> Kache Kore
> Killer S1
> No-compromise. Mobile supercomputer, OEM/SI workstation channel.

## Hub family card (verbatim)

> Core Xeon 500
> X500 · Ultimate
> Up to 4× Compute Tiles
> 288+ SPE cores
> Full Low Power Island
> Up to 4× Arc E1080
> LPiGPU (Arc Druid)
> HNPU 256 T + LPNPU 88T
> 8× BionzXR cores
> Full Affinity + vPro + Pluton
> No-compromise. Mobile supercomputer.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 6 |
| Series | 7, 9 |
| Suffixes (count) | HK (2), HKX (2), HX (2) |
| MSRP (USD) | $5,240–$9,480 |
| UHP (Solar Eclipse) cores | 16–32 (on 6 of 6 SKUs) |
| DP (Sunset Cove) cores | 12–24 (on 6 of 6 SKUs) |
| SPE (Venusmont) cores | 144–288 (on 6 of 6 SKUs) |
| UHE (Lunar Eclipse) cores | 16 (on 6 of 6 SKUs) |
| LPE (Darkmont) cores | 16 (on 6 of 6 SKUs) |
| Total CPU cores | 204–376 |
| `cache.l3MB` values | 32, 56 |
| `cache.bllcGB` values | 3, 4 |
| Kache Kore present | 6 of 6 |
| ZAM in `ram` text | 6 of 6 |
| V8 HyperBOOST | 4 of 6 |
| GPU strings (count) | Intel® Arc® Elementalist E1080 ×2 + Arc® Druid D390 LP (3)<br>Intel® Arc® Elementalist E1080 ×4 + Arc® Druid D390 LP (2)<br>Intel® Arc® Elementalist E1080 ×1 + Arc® Druid D390 LP (1) |
| Memory strings (count) | 1 TB on-package ZAM + up to 1 TB DDR6 (3)<br>2 TB on-package ZAM + up to 1 TB DDR6 (3) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Total CPU cores"**.
- NUMBERS-TABLE row **"Max unified memory"**.
- NUMBERS-TABLE row **"Top envelope"**.
- FAMILY-MATRIX (X7 = 2 tiles, 144 SPE vs "288+"); sibling M18 (mobile vs FCLGA socket)
