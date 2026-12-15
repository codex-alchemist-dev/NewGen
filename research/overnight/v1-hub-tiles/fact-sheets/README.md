# V1 fact sheets (one per tile)

Overnight research (not V2). Each sheet gives a tile's V1 specs exactly as V1 states them: the tile page's own label/value rows and tables, the hub's cards for that tile, and the tile-catalog.js entry. Every row names its source. Where pages differ, the sheet points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row. Nothing is chosen.

The sheets were extracted mechanically from the HTML (label/value pairs, tables and the catalog object). Long pages are capped at 30 rows per source, and the dossiers hold the rest. The core pages (Compute Tile, LP Island) are summarised from the hub and catalog only; the sibling folder `v1-cpu-gpu-sku/cpu/` covers the five cores in depth.

| Tile | Sheet |
|---|---|
| Compute Tile | [compute.md](compute.md) |
| LP Island | [lp-island.md](lp-island.md) |
| Kache Kore | [kache-kore.md](kache-kore.md) |
| Thread Director | [thread-director.md](thread-director.md) |
| Elementalist E1080 | [elementalist.md](elementalist.md) |
| Druid | [druid.md](druid.md) |
| 2DKR | [2dkr.md](2dkr.md) |
| HNPU | [hnpu.md](hnpu.md) |
| LPNPU | [lpnpu.md](lpnpu.md) |
| GNA 5.0 | [gna.md](gna.md) |
| ZAM + MC | [zam.md](zam.md) |
| BionzXR | [bionzxr.md](bionzxr.md) |
| MFX | [mfx.md](mfx.md) |
| IPU 8.2 | [ipu.md](ipu.md) |
| Display | [display.md](display.md) |
| I/O | [io.md](io.md) |
| Killer S1 | [killer-s1.md](killer-s1.md) |
| PSM | [psm.md](psm.md) |
| Klangkerne + SoRT | [klangkerne.md](klangkerne.md) |
| FOveros 2.0 | [foveros2.md](foveros2.md) |

## Families and GPU lineups

Each family sheet has the family page verbatim, the hub family card verbatim and a summary computed from `skus.json`. The lineup sheets have the hub lineup cards side by side, the GPU page tables and which model names the SKUs actually carry.

| Sheet | File |
|---|---|
| Core 500 | [family-core500.md](family-core500.md) |
| Core i500 | [family-core-i500.md](family-core-i500.md) |
| Core Ultra 500 | [family-core-ultra500.md](family-core-ultra500.md) |
| Core Xeon 500 | [family-core-xeon500.md](family-core-xeon500.md) |
| Atom 500 | [family-atom500.md](family-atom500.md) |
| Atom Ultra 500 | [family-atom-ultra500.md](family-atom-ultra500.md) |
| Elementalist E-series lineup | [lineup-elementalist.md](lineup-elementalist.md) |
| Druid D-series lineup | [lineup-druid.md](lineup-druid.md) |
