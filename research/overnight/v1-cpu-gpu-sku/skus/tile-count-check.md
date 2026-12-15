# "Total Tiles on Package" check, all 107 SKUs

Research only, not V2; numbers only. The SKU row "Total Tiles on Package" is the length of the generator's `buildTileConfig(m)` list, counting `count` for multi-tile entries (`scripts/generate-eventide-skus.js` L59, L645–L665). That same list feeds the die map, so the printed count and the drawn tiles always agree. I rebuilt the list from `eventide-sku-model.js` (the generator itself was not run, because it writes pages) and compared it with every committed page.

**Result: the rebuilt count matches the printed count on all 107 SKUs.**

| Line | Tiles on package | Distinct tile types | Absent types |
|---|---|---|---|
| Atom 500 (A3–A9) | 13 | 13 | Kache, Compute, BionzXR, HNPU, Elementalist |
| Atom Ultra (P3–P9, HF) | 14 | 14 | Kache, Compute, HNPU, Elementalist |
| Atom Ultra DX/DXL/DXXL | 15 | 14 | same; 2 Killer S1 tiles ("Two radios" holds) |
| Core 500 (C3–C9) | 14 | 14 | Compute, BionzXR, Elementalist, IPU |
| Core i500 H/HX/HK/T | 13 | 13 | LP Island, BionzXR, HNPU, Elementalist, ZAM |
| Core i500 F | 12 | 12 | same + Druid |
| Core Ultra U/H/HK/V | 17 | 17 | Elementalist |
| Core Ultra HX | 18 | 18 | none |
| X7 HK / HX, HKX | 19 / 20 | 18 | none (2 Compute + 1 or 2 E1080) |
| X9 HK / HX, HKX | 22 / 24 | 18 | none (4 Compute + 2 or 4 E1080) |

X9-599HKX 24 = 18 types + 3 extra Compute + 3 extra E1080 tiles.

## Mismatches and readings (mismatches only)

- **TC-1 (L) "12 Discrete Tile Domains"** (overview, `Overview.txt` L1022) vs 12–18 distinct tile types per SKU. Only Core i500 F has exactly 12; the full set is 18. Reading: "domains" groups related tiles (e.g. audio = Klangkerne + SoRT, media = MFX + BionzXR + IPU). **Extend:** "18 tile types, up to 24 tiles" is the bigger, true number.
- **TC-2 (L) SoRT isn't counted.** The tile spec labels it "SoRT (see separate tile)", but it isn't in the tile list. This is consistent with V1 stacking SoRT on Klangkerne (stacked dies aren't package tiles), but the label reads as a separate tile.
- **TC-3 (L) The Atom memory module counts as a package tile.** On Atom/Atom Ultra the "zam" entry is LPDDR6X (`model: "LPDDR6X"`, 7 GB modules), counted in Total Tiles. Reading: package-on-package LPDDR counted as a tile. Related to ME-2 (Atom "ZAM" fields).
- **TC-4 (context, H9 already logged):** Core i500 H/HX/HK/T carries the Druid tile with no LP Island tile. The count confirms Druid stands alone there.
- **No mismatch:** Atom Ultra DX parts count 2 Killer S1 tiles, matching "dual Killer S1"; every other SKU has 1.
