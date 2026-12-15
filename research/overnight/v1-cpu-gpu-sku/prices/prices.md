# V1 SKU pricing model (MSRP, USD)

Source: `scripts/eventide-sku-model.js` L415–L436 (`phoneBase`, `priceUsd`); the overview SKU library reads `SKU/skus.json` (`msrp`) and sets its slider range from the data (the "$85 / $10,999" and "$85 / $500" in the static HTML are placeholders replaced at runtime). Numbers only.

## Formulas (verbatim logic)

- Core 500 / Core i500 / Core Ultra 500: `89 + 34·n + 55·computeTiles + 260·gpuTiles + 0.4·hnpuTOPS + (unlocked ? 60 : 0)`
- Core Xeon 500: `1200 + 120·n + 900·computeTiles + 700·gpuTiles + (unlocked ? 800 : 0)`
- Atom: `phoneBase`; Atom Ultra: `1.9 · phoneBase + 65`, where `phoneBase = 52 + 15·n + 16·UHE + 5·LPE + 1.15·RAM GB + 45·BionzXR + (dual Killer S1 ? 45 : 0) + (cellular ? 18 : 0) + (clockMult − 0.85)·210`

## Family ranges

| Family | Cheapest | Most expensive |
|---|---|---|
| Core 500 | $197 (C3-533U) | $409 (C9-594H) |
| Core i500 | $246 (I3-533H) | $510 (I9-595HK) |
| Core Ultra 500 | $271 (U3-537V) | $800 (U9-595HX) |
| Core Xeon 500 | $5,240 (X7-577HX) | $9,480 (X9-599HKX) |
| Atom 500 | $161 (A3-534V) | $348 (A9-596UXL) |
| Atom Ultra 500 | $543 (P3-533H) | $994 (P9-598DXXL) |

## Observations

- PR-1. **The same E1080 tile is priced at +$260 on Core Ultra and +$700 on Xeon.** U9-595HX ($800) carries one full 220-core E1080, the tile the GPU page calls "~5× RTX 5090 raster", plus 56 CPU cores. X7-578HK, with one E1080 and two Compute Tiles, is $5,340.
- PR-2. **A phone SoC costs more than the Core Ultra flagship laptop chip.** Atom Ultra spans $543–994; P9-598DXXL ($994, 10 cores, 12 W) is priced above U9-595HX ($800, 56 cores + E1080). The 1.9× Ultra multiplier does this.
- PR-3. **On Xeon, HK vs HX depends on tile count** (already L21). X9-598HK $8,080 (2 E1080) is cheaper than X9-597HX $8,680 (4 E1080), because HK's $800 unlock premium is less than the $1,400 for two more E1080 tiles. On X7 it flips by $100: X7-578HK $5,340 (1 E1080) vs X7-577HX $5,240 (2 E1080).
- PR-4. Core Ultra HK (U9-596HK $605) has no Elementalist tile; its HX sibling has one and costs $195 more, so "unlocked" is cheaper than "higher-end GPU" inside a tier.
- PR-5. Atom Ultra price inversions inside the family (6 pairs): P9-593H $820, P9-595HL $859 and P9-596HXL $889 are priced above P7 DX/DXL/DXXL parts ($809–861) that have the same or more cores and RAM tiers. The P7 DX parts carry dual Killer S1, so this is a radios-vs-cores weighting, not an error in the formula.

## Open questions

1. Should an E1080 tile carry one price wherever it appears?
2. Is a $543–994 phone SoC intended (the flagship phone SoC above the flagship laptop chip)?

## Against real 2025–2026 prices (web-checked Dec 15)

| V1 family | V1 MSRP | Real comparison | Real price | Source |
|---|---|---|---|---|
| Core 500 (entry, LP Island only, fanless) | $197–409 | Intel Wildcat Lake (2026 entry mobile) RCP | Core 3 305 $309 · Core 5 320 $320 · Core 7 350 $470 (Intel briefly listed, then removed from ARK) | [TweakTown](https://www.tweaktown.com/news/111407/wildcat-lake-spans-from-304-to-470-as-intel-scrubs-pricing-from-ark/index.html) |
| Core Ultra 500 (incl. U9-595HX with a full E1080) | $271–800 | Panther Lake (Core Ultra Series 3) | "$500–1,000+ per model" (TweakTown summary; no official RCP published); PTL laptops ~$1,400–2,400 | TweakTown above; [Notebookcheck](https://www.notebookcheck.net/Up-to-2-400-High-end-Intel-Panther-Lake-laptops-are-expensive-with-pricing-reportedly-comparable-to-AMD-Strix-Halo-laptops.1217820.0.html) |
| Core i500 (classic CPU) | $246–510 | Core Ultra 9 285K / Ryzen 9 9950X3D desktop flagships | $589 at launch (285K) · $699 (9950X3D) | [Notebookcheck 285K review](https://www.notebookcheck.net/Intel-Core-Ultra-9-285K-Arrow-Lake-S-Review-589-CPU-sacrifices-gaming-crown-to-match-AMD-Zen-5-Ryzen-9000-in-power-efficiency.901799.0.html), [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/amd-announces-usd699-ryzen-9-9950x3d-and-usd599-ryzen-9-9900x3d-arrives-march-12th) |
| Core Xeon 500 (X9: 376 cores, 4× E1080, 2 TB on-package ZAM) | $5,240–9,480 | Xeon 6980P (128 cores) | $17,800 at launch, cut to $12,460 | [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-quietly-slashes-prices-of-xeon-6-cpus-by-up-to-usd5-340) |
| Atom 500 (phone) | $161–348 | Snapdragon 8 Elite Gen 5 (per-unit estimate) | ~$240–280 (8 Elite ~$220) | [Notebookcheck](https://www.notebookcheck.net/Snapdragon-8-Elite-Gen-5-price-estimate-signals-bad-news-for-affordable-flagship-phones.1135980.0.html) |
| Atom Ultra 500 (phone flagship) | $543–994 | same | ~$240–280 | same |
| Apple (M5 / A19 Pro) | — | Apple doesn't sell chips; no per-unit price to compare | — | — |

Notes:
- PR-6. **V1 prices sit below the real chips they out-spec, at every tier except phones.** Core 500 entry ($197) is below Intel's own 2026 entry chip ($309). U9-595HX ($800, with an E1080) is inside Panther Lake's range. X9-599HKX ($9,480) is about 24% below a 128-core Xeon 6980P after its price cut, while carrying 376 cores, four GPU tiles and 2 TB of on-package memory.
- PR-7. **Atom Ultra is 2–4× the most expensive phone SoC today** ($543–994 vs ~$240–280). Part of the gap is that V1 puts LPDDR6X on the package and prices it into the chip at $1.15/GB (`phoneBase`); real SoC estimates exclude RAM. Even with RAM removed (56 GB × $1.15 × 1.9 ≈ $122 on P9-598DXXL), the top Atom Ultra is about $870.
- Intel removed RCPs from ARK for Wildcat Lake, and no official Panther Lake RCP was found, so the Core Ultra comparison rests on press summaries.
