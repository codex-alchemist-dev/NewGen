# V1 Eventide: die-area audit (stated areas vs `tile-sizes.js` render boxes)

Overnight research (not V2). `tile-sizes.js` draws every tile as a box, then multiplies **both edges** by a node factor (04A 1.0, 06E 1.15, 14A-E 1.4), so area grows by the factor squared (1.32× for 06E, 1.96× for 14A-E). Its header says "Only two die areas are stated in the deep dives … Everything else is an authored estimate".
Below, every render box is converted to mm² and set against every area V1 states in page text.

## 1. Render areas (X9-class configs)

| Tile | Box (mm) | Node factor | Render area | Stated in page text |
|---|---|---|---|---|
| E1080 (220 Xe5) | 15.5 × 14.5 | 04A ×1 | **224.8 mm²** | none |
| Compute Tile (86 cores) | 8.4 × 8.8 | ×1 | 73.9 | none |
| Kache Kore | 11.5 × 11.0 | ×1 | 126.5 | none |
| HNPU | 6.8 × 8.0 | ×1 | 54.4 | none |
| Thread Director | 4.4 × 5.0 | ×1 if 04A (catalog) / ×1.96 if 14A-E | 22.0 / 43.1 | none |
| LP Island (32 cores) | 6.6 × 8.0 | 06E ×1.32 | 69.8 | none |
| Druid D390 (14) | 5.0 × 4.6 | ×1.32 | 30.4 | none |
| BionzXR (8 cores) | 6.0 × 6.8 | ×1.32 | **54.0** | **"42 mm²"** (BionzXR tile) |
| LPNPU | — | 06E | **no box** | none |
| 2DKR | 5.6 × 6.6 | 14A-E ×1.96 | **72.4** | **"~4 mm²"** (hub 2DKR card; 2DKanvas page "Die area ~4 mm² (Intel 14A-E)") |
| MFX (6 cores) | 4.8 × 5.4 | ×1.96 | 50.8 | none |
| Klangkerne | 5.2 × 4.2 | ×1.96 | **42.8** | **"18 mm²"** (Klangkerne, catalog), "2.1B transistors" |
| SoRT | (drawn stacked) | 04A | — | "7.2 mm²" (Klangkerne, Sonoral, catalog) |
| I/O | 4.4 × 5.2 | ×1.96 | 44.8 | none |
| PSM | 4.2 × 5.0 | ×1.96 | 41.2 | none |
| Killer S1 (one) | 4.6 × 5.2 | ×1.96 | 46.9 | none |
| IPU | 4.4 × 5.0 | ×1.96 | 43.1 | none |
| GNA | 3.8 × 4.6 | ×1.96 | 34.3 | none |
| Display | 4.2 × 4.8 | ×1.96 | 39.5 | none |
| ZAM module (256 GB) | 9.21 × 6.5 | package ×1 | 59.9 each, 8 on X9 | none |

**X9 logic total (render boxes, 4 E1080 + 4 Compute + 1 each of the rest + 2 Killer S1 + TD at 04A): ≈ 2,015 mm². With 8 ZAM modules: ≈ 2,490 mm².**

## 2. Findings
1. **tile-sizes.js's own header is out of date.** It says only two areas are stated, but V1 page text states **four**: Klangkerne 18, SoRT 7.2, **BionzXR 42** and **2DKR ~4 mm²**.
2. **Each stated area disagrees with its render box:**
   - BionzXR is 42 stated vs 54 rendered (1.3×, which is the 06E factor squared; the raw box is 40.8 ≈ 42). So the density multiplier is applied on top of a box that already matched the stated area.
   - Klangkerne is 18 stated vs 42.8 rendered (2.4×). The code comment says "~18mm^2-ish, legible floor", but ×1.96 doubles it.
   - **2DKR is ~4 stated vs 72.4 rendered (18×).** This is the biggest mismatch on the package.
3. **The density factor is applied as an edge multiplier**, so a "1.4× less dense" node becomes 1.96× the area. If 1.4 was meant as an area factor, every 06E/14A-E tile is drawn about 1.18–1.4× too large in each dimension.
4. **"~3.2% of total AP die area"** (BionzXR): 42 / 0.032 = **~1,312 mm²** of total silicon. Render boxes give ~2,015 mm² (logic only). The two V1 sources imply different package totals.
5. **LPNPU has no box at all** in `tile-sizes.js` (it's mentioned only in a comment), even though it's in every SKU.
6. **TD node, again:** the tile-sizes header lists the Thread Director among the 14A-E tiles. The catalog node string says 04A, and the code reads the catalog, so it renders at 22 mm² (04A). That's three sources, two nodes (CROSS-CHECKS §9).
7. **Klangkerne "2.1B transistors" in 18 mm²** = ~117 MTr/mm² on 14A-E. That's plausible for a mature, leading-edge-minus-one node (real-world N3-class logic is ~2× that; this is a sanity check, not a claim about Intel 14A).
8. **Kache 4 GB in 126.5 mm²** (dossier 13) and **IPU 1.25 GB SRAM/eSRAM in 43 mm²** (dossier 05) remain the two physically impossible boxes for planar SRAM. Both need stacked or dense-memory stories. V2 has since adopted stacked Kache tiers (SRAM + IGZO gain cells), per project memory.

## 3. Relation to V2 floorplan work (context only)
The V2 floorplan replaced these render boxes with sized parts. For example, 2DKR is 9.6–10.8 mm² from V1 parts (V1 says ~4), the E1080 is 305–309 mm² on 2 tiers, and B6c is 58.4 × 71.3 mm. This audit only documents what V1 itself drew and said.
