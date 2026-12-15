# SKU die-map: which tiles each SKU carries and how big V1 draws them

Sources (main e240fba): `scripts/generate-eventide-skus.js` `buildTileConfig()` (L645–L665) and `sectionPackage()` (L490–L507); `Intel/Eventide/assets/tile-sizes.js` (all constants); `Intel/Eventide/assets/tile-catalog.js` (node strings, tile text); stated die areas on `Tile/Klangkerne`, `Tile/BionzXR`, `GPU/2DKanvas`.

Method: `/tmp/work/area.js` loads tile-sizes.js and tile-catalog.js in Node, evaluates `buildTileConfig()` on `buildModel(code)` for all 107 SKUs and calls the page's own `sizeOf()` (node-density multiplier included). Output: `die-map-areas-table.md` and `die-map-areas.csv` (every SKU, every tile, mm²). These are the areas the SKU die-map **renders**; tile-sizes.js says itself that only Klangkerne and SoRT areas are stated in the deep dives and "Everything else is an authored estimate". Research only, numbers only.

## 1. Tile list rule (buildTileConfig)

| Tile | Present when | Size rule (tile-sizes.js) | Node (catalog) | Density × (applied to each edge) |
|---|---|---|---|---|
| Kache Kore | `hasKacheKore` (not Atom) | fixed 11.5 × 11.0 mm, any capacity 0.5–4 GB | "Intel 04A / 06E hybrid interposer" | 1.0 (matches "04A" first) |
| Compute Tile ×CT | CT > 0 | 8.4 × 8.8 mm at 86 cores, × sqrt(cores/86), floor 0.5 | 04A | 1.0 |
| LP Island | `hasLpIsland` | 6.6 × 8.0 mm at 32 cores, × sqrt(cores/32), floor 0.4 | 06E | 1.15 |
| Arc Druid | `hasDruid` | 5.0 × 4.6 mm at 14 Xe4E cores, × sqrt | 06E | 1.15 |
| BionzXR | `hasBionz` | 6.0 × 6.8 mm (8 cores); Atom Ultra × sqrt(cores/8) | 06E | 1.15 |
| HNPU | `hasHnpu` | fixed (6.8 × 8.0 mm) whatever the TOPS (24–256) | 04A | 1.0 |
| Elementalist ×tiles | gpuTiles > 0 | 15.5 × 14.5 mm at 220 Xe5, × sqrt(xe5/220) | 04A | 1.0 |
| 2DKanvas | always | 5.6 × 6.6 mm | 14A-E | 1.4 |
| ZAM / LPDDR6X | `hasZam` | modules = capacity / 256 GB (Core) or / 7 GB (Atom); 9.21 × 6.5 mm (ZAM) or 5.3 × 5.2 mm (LPDDR6X) | "Foveros-mounted" | 1.0 |
| Klangkerne, IO, PSM, Killer S1 ×n, IPU, MFX, GNA, Display | always (IPU when `hasIpu`) | fixed boxes; IO + single Killer S1 compact on Atom; MFX × sqrt(cores/6) when given | 14A-E | 1.4 |
| Thread Director | always | 4.4 × 5.0 mm | **04A** | **1.0** |

The density factor multiplies width and height, so area grows by 1.32× on 06E and 1.96× on 14A-E.

## 2. Rendered areas, key SKUs (mm²)

| SKU | Logic tiles | Memory modules | Total silicon | Package (sectionPackage) | Silicon / package |
|---|---|---|---|---|---|
| C3-533U (entry, fanless) | 602 | 1 ZAM (60) | 662 | 35 × 30 = 1,050 | 0.63 |
| I9-595HK | 613 | none | 613 | 1,050 | 0.58 |
| U9-595HX | 987 | 2 ZAM (120) | 1,106 | 1,050 | **1.05** |
| X9-599HKX | 1,968 | 8 ZAM (479) | 2,447 | 58.5 × 51 = 2,983.5 | 0.82 |
| A3-533U | 371 | 1 LPDDR6X (28) | 404 | 12 × 10 = 120 | **3.36** |
| P9-599HF | 316 | 4 LPDDR6X (110) | 405+ | 120 | up to **5.83** in the family |

Family ranges of total silicon: Core 500 662–686; Core i500 583–613; Core Ultra 500 784–1,106; Core Xeon 500 1,381–2,447; Atom 500 404–589; Atom Ultra 500 440–700 mm².

X9-599HKX breakdown: 4 × E1080 899 · 4 × Compute 296 · Kache Kore 126.5 · ancillary 14A-E tiles + IPU 438 · LP Island 70 · HNPU 54 · BionzXR 54 · Druid 30 · Thread Director 22 · ZAM 479.

C3-533U breakdown: the nine always-present ancillary tiles (2DKanvas 72.4, MFX 50.8, Killer S1 46.9, IO 44.8, Klangkerne 42.8, PSM 41.2, Display 39.5, GNA 34.3, Thread Director 22) add up to 395 of its 602 mm² of logic. Kache Kore (126.5) is the second-largest block on the entry SKU even though it holds 0.5 GB.

## 3. Findings

| ID | Severity | Finding | Numbers |
|---|---|---|---|
| DM-1 | High | Phone package can't hold the die-map's silicon | Atom/Atom Ultra package "12mm × 10mm" = 120 mm²; rendered silicon 404–700 mm² (3.4–5.8×) |
| DM-2 | Medium | Three Core Ultra HX parts fill or exceed the 35 × 30 mm package | U5-555HX 972 (0.93), U7-575HX 1,010 (0.96), U9-595HX 1,106 (1.05) |
| DM-3 | High | Stated die areas vs rendered | Klangkerne stated "18 mm² Base die · Intel 14A-E" → rendered 42.8 (5.2 × 4.2 × 1.96); BionzXR stated "42 mm²" → rendered 54.0; 2DKanvas stated "Die area ~4 mm² (Intel 14A-E)" → rendered 72.4 (18×). tile-sizes.js comment claims Klangkerne's 18 mm² is honoured |
| DM-4 | Medium | Thread Director node, third source | tile-sizes.js comment lists Thread Director among the 14A-E ancillary tiles; tile-catalog node "Intel 04A" (so it renders at 1.0×); overview "Intel 14A-E (scheduler logic)"; TD page "Intel 04A" (see TD-4) |
| DM-5 | Medium | Kache Kore area independent of capacity | 126.5 mm² for 0.5 GB (C3) through 4 GB (X9); also present on Core i500 (1–4 GB) |
| DM-6 | Low | HNPU area independent of TOPS | 54.4 mm² for 24 TOPS (C3) and 256 TOPS (X9) |
| DM-7 | Medium | Compute Tile L3 per tile | model `COMPUTE_TILE_L3_MB = 12` ("12 MB / tile · 48 MB total (4 tiles)", from the CPU pages); tile-sizes.js comment "12MB L3 on the X-line"; tile-catalog Compute detail "a per-tile 24MB L3 slice" |
| DM-8 | Low | Core i500 compute tile drawn at the size floor | I9 (16 cores) → sqrt(16/86) = 0.43, floored to 0.5 → 18.5 mm²; I3 (6 cores) gets the same 18.5 mm² box |
| DM-9 | Medium | Class names differ by source | DP: "Dense Performance" (overview, Sunset Cove page, tile-catalog) vs "Data Path" (TD page L080). SPE: "Spatial Processing Engine" (TD page L085) vs "Scalar Parallel Engine" (tile-catalog) vs ladder dossier wording. Venusmont "9-core clusters" (TD page) vs "9-wide clusters sharing L1/L2" (tile-catalog) |
| DM-10 | Low | E1080 rendered 224.8 mm² (15.5 × 14.5 mm) | for comparison only: the V2 floorplan thread works with 305–309 mm² logic for the E1080 (memory note), so V1 die-map and V2 model differ by ~1.36× |

Real-world scale references for DM-1/DM-2 are left for the coordinator (phone SoC and laptop package sizes); this file gives V1's own numbers only.

## 4. Open questions (via coordinator)

1. Are the SKU package sizes (12 × 10, 35 × 30, 58.5 × 51 mm) meant to hold every tile the die-map draws, or are the die-map boxes illustrative?
2. Should the die-map honour the stated die areas (Klangkerne 18, BionzXR 42, 2DKanvas ~4 mm²)?
3. Should Kache Kore and HNPU scale with capacity / TOPS on the die-map like Compute, LP Island, Druid and Elementalist already do?
4. Compute Tile L3: 12 MB or 24 MB per tile?
