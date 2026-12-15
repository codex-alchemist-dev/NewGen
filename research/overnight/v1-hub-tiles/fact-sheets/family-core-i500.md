# Core i500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/CoreI500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · Mid to Enthusiast
> The classic tier.
> No LP complexity.
> A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM. Gaming and workstation performance without the efficiency architecture.
> 1
> Compute Tile
> UHP+DP
> Core mix, no SPE
> DDR6
> Conventional memory
> Tile Composition
> Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only
> No SPE (Venusmont) cores in the Compute Tile
> No Low Power Island — classic always-on design
> Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)
> No NPU — HNPU and LPNPU both disabled
> 2DKanvas, MFX QuickSync, IPU camera pipeline
> No BionzXR
> Conventional DDR6 — no Z-Angle Memory
> Built From
> Solar Eclipse (UHP)
> Sunset Cove (DP)
> Arc Druid
> MFX Tile
> IPU Tile
> Classic Intel performance tier — gaming and workstation without LP Island complexity.

## Hub family card (verbatim)

> Core
> i
> 500
> Mid to Enthusiast
> Compute Tile (UHP + DP only)
> No SPE cores
> No Low Power Island
> LPiGPU only (no E1080)
> No NPU (AI disabled)
> 2DKR, MFX QuickSync, IPU
> No BionzXR
> F-suffix: no GPU at all
> Classic Intel performance tier; gaming + workstation without LP complexity.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 20 |
| Series | 3, 5, 7, 9 |
| Suffixes (count) | F (4), H (4), HK (4), HX (4), T (4) |
| MSRP (USD) | $246–$510 |
| UHP (Solar Eclipse) cores | 4–8 (on 20 of 20 SKUs) |
| DP (Sunset Cove) cores | 2–8 (on 20 of 20 SKUs) |
| Total CPU cores | 6–16 |
| `cache.l3MB` values | 12 |
| `cache.bllcGB` values | 1, 2, 3, 4 |
| Kache Kore present | 20 of 20 |
| ZAM in `ram` text | 0 of 20 |
| V8 HyperBOOST | 4 of 20 |
| GPU strings (count) | No iGPU (4)<br>Intel® Arc® Druid D310 (4)<br>Intel® Arc® Druid D330 (4)<br>Intel® Arc® Druid D360 (4)<br>Intel® Arc® Druid D390 (4) |
| Memory strings (count) | Up to 256 GB DDR6 (conventional — no ZAM) (20) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Kache Kore size"**.
- FAMILY-MATRIX (i500 top part 8 DP vs 6 per Compute Tile; HX suffix carries only Druid; V8 on 4 HK SKUs); sibling H9 (no LP Island yet Druid present)
