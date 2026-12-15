# Core 500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/Core500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · Essential / Mainstream
> Fanless by design.
> Nothing to spare.
> The entry point into Eventide — LP Island only, Arc Druid iGPU, and a die small enough to go fanless.
> 0
> Compute Tiles
> 2
> Cores present (UHE + LPE)
> 88T
> LPNPU AI
> Tile Composition
> No Compute Tile — LP Island only
> No high-performance iGPU (no Elementalist)
> Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)
> Arc® Druid low-power iGPU + 2DKanvas compositor
> LPNPU AI, 88 TOPS always-on
> HNPU present in a low-power configuration
> No BionzXR media cores
> Z-Angle Memory (ZAM), on-package, fanless
> Built From
> Lunar Eclipse (UHE)
> Darkmont (LPE)
> Arc Druid
> 2DKanvas
> ZAM
> Fanless ultra-thin designs, extreme battery life, everyday computing.

## Hub family card (verbatim)

> Core 500
> Essential / Mainstream
> No Compute Tile
> No High-Performance iGPU
> Low Power Island (UHE + LPE)
> LPiGPU (Arc Druid) only
> LPNPU AI (88 TOPS)
> 2DKR, MFX QuickSync
> HNPU (low config)
> No BionzXR cores
> Fanless designs; ultra-thin; extreme battery life.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 12 |
| Series | 3, 5, 7, 9 |
| Suffixes (count) | H (4), U (4), V (4) |
| MSRP (USD) | $197–$409 |
| UHE (Lunar Eclipse) cores | 2–4 (on 12 of 12 SKUs) |
| LPE (Darkmont) cores | 2–5 (on 12 of 12 SKUs) |
| Total CPU cores | 4–9 |
| `cache.l3MB` values | 8 |
| `cache.bllcGB` values | 0.5, 1, 2, 3 |
| Kache Kore present | 12 of 12 |
| ZAM in `ram` text | 12 of 12 |
| V8 HyperBOOST | 0 of 12 |
| GPU strings (count) | Intel® Arc® Druid D310 (3)<br>Intel® Arc® Druid D330 (3)<br>Intel® Arc® Druid D360 (3)<br>Intel® Arc® Druid D390 (3) |
| Memory strings (count) | Up to 32 GB on-package ZAM (no DDR6) (3)<br>Up to 40 GB on-package ZAM (no DDR6) (3)<br>Up to 56 GB on-package ZAM (no DDR6) (3)<br>Up to 72 GB on-package ZAM (no DDR6) (3) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Kache Kore size"**.
- NUMBERS-TABLE row **"Atom memory"**.
- FAMILY-MATRIX (Core 500 carries Kache + ZAM in the data); CATALOG-AUDIT
