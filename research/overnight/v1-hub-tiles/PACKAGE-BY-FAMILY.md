# V1 tile sets per family vs real package and silicon classes (reference only)

This is overnight research, not V2. It sums V1's own `tile-sizes.js` render boxes ([AREA-AUDIT](AREA-AUDIT.md)) for each family's **largest** tile set ([FAMILY-TECH-MAP](FAMILY-TECH-MAP.md)), and sets the total against real silicon and package sizes of the same class. Nothing here is a decision.

## Method
- **Fixed tiles every family carries,** at their X9 render boxes: TD 22, Druid 30.4, 2DKR 72.4, MFX 50.8, Klangkerne 42.8, I/O 44.8, PSM 41.2, IPU 43.1, GNA 34.3, Display 39.5. Total **421 mm²**. (The LPNPU has no box, so it adds 0.)
- **Compute,** split by fp.py's N3B part shares of the 73.9 mm² box: UHP 2.43, DP 3.76 and SPE 0.44 mm² each. (DP's share is larger than UHP's in fp.py; it is kept as is.)
- **Other tiles:**
  - LP Island: 2.18 mm² per core.
  - Kache: 126.5 mm² × GB/4.
  - HNPU: 54.4 mm².
  - E1080: 224.8 mm² each.
  - BionzXR: 6.75 mm² per core.
  - Killer S1: 46.9 mm² each.
- **Upper-bound caveats:**
  - The boxes are X9-class, and smaller SKUs may draw smaller tiles.
  - AREA-AUDIT finding 3 applies: if 14A-E's 1.4 was meant as an area factor, the eight 14A-E fixed tiles shrink from 369 to 264 mm².
  - ZAM modules are package parts, not logic, and are left out (X9: 8 × 59.9 = 479 mm²).

| Family (class) | Largest V1 tile set | Logic silicon, V1 boxes | If 14A-E boxes ÷1.4 | Real class reference | Ratio |
|---|---|---|---|---|---|
| **Atom 500** (phone) | fixed + LP Island 9 + 1 Killer | **488** | 383 | Flagship phone SoC **≈110–130 mm²** (A18 Pro ~110; Snapdragon 8 Elite and Dimensity 9400 125–130; [r/hardware, rumored](https://libreddit.winscloud.net/r/hardware/comments/1g5qx4h/dimensity_9400_and_snapdragon_8_elite_die_areas)) | **3–4×** |
| **Atom Ultra 500** (phone) | + LP 12, 2 Killers, BionzXR 1 | **548** | 443 | same | **3.4–5×** |
| **Core 500** (thin laptop) | + LP 9, Kache 3 GB, HNPU | **637** | 532 | Lunar Lake: compute 140 + platform controller 46 = **186 mm²** of logic ([Lunar Lake summary](https://wikiwand.com/en/articles/Lunar_Lake)) | 2.9–3.4× |
| **Core i500** | 8 UHP + 8 DP, Kache 4 GB, 1 Killer | **644** | 539 | Same thin-laptop / mainstream class | 2.9–3.5× |
| **Core Ultra 500** (HX laptop) | 8/4/36 cores, LP 8, Kache 4, HNPU, 1 E1080, BionzXR 4 | **969** | 864 | Arrow Lake HX package **37.5 × 30.2 mm = 1,133 mm²** ([Intel ARK, 275HX](https://www.intel.com/content/www/us/en/products/sku/242293/intel-core-ultra-9-processor-275hx-36m-cache-up-to-5-40-ghz/specifications.html)) | **Silicon ≈ 0.76–0.86× the whole package** |
| **Core Xeon 500** (X9) | 32/24/288, LP 32, Kache 4, HNPU, 4 E1080, BionzXR 8 | **1,968** (+479 ZAM) | 1,863 | V2 B6c package 58.4 × 71.3 mm = 4,164 mm² (project notes) | fits; already engineered in V2 |

## Findings (reference only)
1. **The X9 total (1,968 mm²) matches AREA-AUDIT's 2,015 mm²,** which counted 2 Killers, so the method agrees with itself.
2. **Atom and Atom Ultra carry 3–5× a flagship phone SoC's silicon,** even before the 14A-E boxes are deflated. The cause is the fixed tile set: ten separate tiles drawn at X9 size, of which 2DKR (72) and MFX (51) are the largest. V1 says Atom carries the same blocks "rescaled for a phone chassis", so V1 implies smaller Atom tiles but never draws them. This is the biggest physical gap by family.
3. **Core Ultra's tile set alone would fill ~76–86% of a real HX package's whole footprint.** That leaves almost no room for spacing, power delivery or memory unless the boxes shrink.
4. **Core 500 and i500 are about 3× Lunar Lake's logic.** That is plausible for a higher class, but large for a thin-laptop package.
5. Each family's silicon is dominated by **fixed tiles every SKU carries**: 421 of the 488 mm² on Atom. So a "small-family tile size" decision would move every family below the X9 at once. That decision is Francis's.

Caveats: the boxes are V1 drawings, not engineered areas. The phone SoC areas are forum and rumor figures. The Lunar Lake package outline was not fetched; only its die areas were.
