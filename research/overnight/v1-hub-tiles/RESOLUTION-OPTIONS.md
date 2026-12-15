# Speculation loop: ways to settle the top 10 V1 findings

Overnight research (not V2). For each of the ten biggest findings, this lists 2–3 ways it could be settled and what each way keeps from V1. Every route keeps V1's intent; they differ only in which page's telling becomes the one story.

Nothing here is chosen, and the routes are not ranked: Francis decides. Where the V2 work already holds a Francis ruling, it is named so the question isn't re-asked. Numbers and page lists are in [NUMBERS-TABLE.md](NUMBERS-TABLE.md).

---

## 1. Which file tells the story when pages differ
The catalog (`tile-catalog.js`) often tells a different version from the pages and data. For example, it has HNPU, ZAM, LP Island and Druid "on every SKU", a 24 MB L3, TB5, PCIe 7.0 and "two X1 chips".
- **a. Pages lead, then data, then catalog.** Keeps every headline and tagline exactly as written. The catalog becomes a summary that follows the pages.
- **b. Data leads (`skus.json`).** Keeps the most internally consistent layer: the caches rebuild exactly, and the clocks match the hub. Page copy then scales per tier (for example, "up to 4 GB").
- **c. Catalog lines are the forward-looking spec.** Keeps its newer-generation items (24 MB L3, PCIe 7.0), which V2 partly adopted already (24 MB L3).

## 2. Memory maximum (2 / 3 / 4 TB) and ZAM 1 TB vs 2 TB
*V2 ruling: 2 TB ZAM (256 GB/stack ×8).*
- **a. 2 TB ZAM + 1 TB DDR6 = 3 TB unified.** Keeps the SKU data and the "2 TB ZAM" lines on Elementalist and tile-sizes.
- **b. 2 TB ZAM + 2 TB DDR6 = 4 TB unified.** Keeps Elementalist's "up to 4 TB" and its lead over Zeus's 2.25 TB.
- **c. "2 TB Max Unified" as the standard-tier figure, with X9 given its own higher line.** Keeps the hub banner and the ZAM tile's "1 TB ZAM + 1 TB DDR6" word for word, and keeps the X9 data as the flagship step.

## 3. AI TOPS precision
The headlines mix FP4-sparse, INT8 and INT2. HNPU 256 is INT2; the Copilot+ 6.4× compares against an INT8 bar.
- **a. Label each headline with its precision.** Keeps every number as it is (256, 88, ~67,830) and adds a short precision tag.
- **b. Re-base all headlines to one precision (INT8).** Keeps the like-for-like competitor lines (Copilot+, RTX 5090, Lunar Lake). The headline numbers become smaller.
- **c. Keep the headlines and add an INT8 column in the spec tables.** Keeps the V1 hero numbers on top, with a like-for-like row underneath.

## 4. Supersaver "0.8 W reading on the train"
V1's always-on parts add up to ≈0.84 W before the Thread Director's own ~2–3 W.
- **a. Thread Director drops to a parked state in Supersaver.** Keeps 0.8 W. This fits the V2 "director cores" ruling, where one root director core can stay awake. The other parts trim to fit.
- **b. 0.8 W counts the SoC only, not the display.** Keeps the figure and the scene "Screen at 0Hz between page turns".
- **c. Restate it as "under 1 W".** Keeps the scene and the whole 0.5–5 W band. Only the single figure loosens.

## 5. GPU models found only in the data
E980, D330 and D360 exist only in `skus.json`; D380 is on the hub lineup but in no SKU.
- **a. Add E980, D330 and D360 to the lineup tables.** Keeps every SKU as shipped and widens the lineup with them.
- **b. Map the data names onto the lineup names** (for example, the SKU "E770" config becomes a lineup tier). Keeps the hub's clean lineup.
- **c. Treat the data-only names as binned variants.** Keeps both: the lineup lists the main parts, and the SKU pages carry bins.

## 6. Silicon the text needs but never draws
MC tile, FOveros base tile, laser source, PMIC/PUNIT, thermal mesh, TDT NPU, and the LPNPU's own catalog entry.
- **a. Give each one a tile.** Keeps V1's "Every function. Its own silicon." to the letter. `missing-tiles/` has candidates.
- **b. Fold them into existing tiles** (MC into ZAM or Kache, laser into I/O, PMIC into PSM). Keeps the V1 tile count and layout.
- **c. Draw them as base-die blocks under the tiles.** Keeps the top-view tile map as V1 drew it, with the plumbing one layer down. This fits V2's stacking rules.

## 7. Kache Kore: fixed 4 GB or scaling by tier; 8 or 9 ns
- **a. 4 GB on every Kache SKU.** Keeps the hub's single headline and "40× V-Cache" everywhere.
- **b. Scale 0.5–4 GB by tier, as in the data.** Keeps the SKU ladder and Sonoral's "up to 4 GB on top-spec". The "40×" headline stays for the top tier.
- **c. Latency: ~8 ns to the cache, 9 ns from SoRT.** Keeps both numbers, each with its own start point.

*V2 context: Kache tiers are SRAM + IGZO and the cache sits in the centre, so capacity per tier is a new lever.*

## 8. X9 core count: 376 or 372
- **a. 376.** Keeps the SKU data and tile-sizes geometry (86 per tile ×4 + 32 LP).
- **b. 372, read as "cores the TD schedules"** (376 minus 4 cores reserved). Keeps the TD page's "372 CPU Cores Orchestrated". This fits V2's director cores, where some cores act as roots.

## 9. What FOveros 2.0 covers, and the latency baseline
The hub says every tile-to-tile data path is photonic. Elementalist says "Compatible tiles: Xe5 GPU only". Two copper bonds carry the FOveros name (Druid 06E↔04A, SoRT 0.4 µm).
- **a. All data paths are photonic; bonds inside a stack are a separate named technology.** Keeps the hub's "every path is light" story. V2's all-photonic rule already matches this.
- **b. FOveros 2.0 is the family name for both** (photonic links + hybrid bonds). Keeps every page's wording as is.
- **c. Baselines: "−70% vs Foveros 1.0 copper" and "−65% vs EMIB".** Keeps both figures, each with its own baseline named.

## 10. Names that vary across pages
ZAM, DP, SPE, LPE, PSM and the OS name each appear in more than one form.
- **a. Use the form most sources share.** Keeps:
  - Z-Angle Memory (ZAM tile, catalog, Elementalist, SKUs; also the real Intel name)
  - "Data Path" for DP (TD, LPNPU)
  - Alloy OS (PSM, Klangkerne)
- **b. Hub forms everywhere.** Keeps the hub as the front door: Zettascale Attached Memory, Eventide OS and Platform Security & Management.
- **c. Keep both, assigned to roles.** For example, "Eventide OS" as the platform and "Alloy OS" as its kernel. Keeps every page's wording.

---

Each finding has at least one route that keeps the wording on its main V1 pages: 1a, 2c, 3c, 4b, 5c, 6c, 7c, 8b, 9b, 10c.
