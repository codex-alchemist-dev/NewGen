# Atom 500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/Atom500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · Phone · Mainstream
> Eventide,
> rescaled for your pocket.
> The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore.
> 2.6-4.0
> GHz clock ladder (A3→A9)
> 0.05W
> Idle floor
> 88T
> LPNPU AI
> Tile Composition
> No Compute Tile, no Elementalist GPU, no Kache Kore
> 0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)
> A3 is LPE-only — no UHE cores at all, the floor of the whole Atom stack
> Arc® Druid LP iGPU + 2DKanvas frame-level routing
> LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU
> No HNPU — the 04A-node NPU complex has no home on this die
> LPDDR6X primary memory — no ZAM, no DDR6
> BionzXR + QuickSync ISP camera pipeline
> Single Killer S1 tile — quad-band WiFi 7
> Built From
> Lunar Eclipse (UHE)
> Darkmont (LPE)
> Arc Druid
> 2DKanvas
> Thread Director
> Everyday mainstream phones — extreme battery life, from the LPE-only budget floor up to A9.

## Hub family card (verbatim)

> Atom 500
> Mainstream Phone
> No Compute Tile, no Elementalist GPU
> 0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE)
> A3: LPE-only floor SKU — no UHE cores at all
> Compact LPiGPU (Arc Druid) + 2DKR compositor
> LPNPU AI (88 TOPS, always-on)
> No HNPU, no Kache Kore, no BionzXR
> LPDDR6X primary memory (8-24 GB)
> QuickSync MFX camera pipeline (2 cores, compact)
> Single, compact Killer S1 (4 bands)
> Everyday mainstream phones; extreme battery life.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 24 |
| Series | 3, 5, 7, 9 |
| Suffixes (count) | U (4), UL (4), UXL (4), V (4), VL (4), VXL (4) |
| MSRP (USD) | $161–$348 |
| LPE (Darkmont) cores | 5–6 (on 24 of 24 SKUs) |
| UHE (Lunar Eclipse) cores | 1–3 (on 18 of 24 SKUs) |
| Total CPU cores | 6–8 |
| `cache.l3MB` values | 8 |
| `cache.bllcGB` values | 0 |
| Kache Kore present | 0 of 24 |
| ZAM in `ram` text | 0 of 24 |
| V8 HyperBOOST | 0 of 24 |
| GPU strings (count) | Intel® Arc® Druid D310 (6)<br>Intel® Arc® Druid D330 (6)<br>Intel® Arc® Druid D360 (6)<br>Intel® Arc® Druid D390 (6) |
| Memory strings (count) | Up to 24 GB on-package LPDDR6X (no ZAM, no DDR6) (6)<br>Up to 12 GB on-package LPDDR6X (no ZAM, no DDR6) (4)<br>Up to 16 GB on-package LPDDR6X (no ZAM, no DDR6) (4)<br>Up to 8 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 20 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 32 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 36 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 48 GB on-package LPDDR6X (no ZAM, no DDR6) (2) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Atom memory"**.
- FAMILY-MATRIX (Atom 500 page lists BionzXR, hub says none); sibling M6, M7
