# What the SKU model's own comments say V1 intended

`scripts/eventide-sku-model.js` holds 28 comment blocks (~12.5 KB) written when the SKU system was built. They record design intent, and several of them explain conflicts logged elsewhere. Quotes are verbatim, with line numbers.

## Intent statements

| Line | Topic | Verbatim |
|---|---|---|
| L2–L11 | Fixed core clocks | "Core clocks and cache sizes below are FIXED architectural constants … every SKU containing a given core type runs that core at the same base/turbo clock and cache size; what varies per SKU is core COUNT (tier table) and power envelope" |
| L164–L175 | …but turbo is binned | "clockMult bins the TURBO clock per suffix (base clocks stay fixed architectural constants). Silicon is binned by achievable frequency…" |
| L47–L61 | Family tile presence | Core i500: "Compute Tile (UHP + DP only, NO SPE); NO LP Island; Arc Druid only … NO NPU … NO ZAM (classic DDR memory) … A conventional CPU, not a full NoC." |
| L63–L67 | "X" suffix | "'X' means 'higher end GPU' per the SKU Suffix Reference — that is the ONLY thing that changes the Elementalist tile count (HK has fewer than HKX, by design)." |
| L69–L75 | SPE clusters | "cpt.spe must always be a whole multiple of 9 … Any other value would describe a partial cluster, which cannot be built." |
| L23–L30 | Kache per tier | "restored from the original hand-authored SKU pages … Core Ultra 500's U9 was corrected from its original 2GB (a dip below U7's 4GB) up to 4GB" |
| L164–L168 | Reference SKU | "the flagship Core™ Xeon® 9 599HKX is the reference SKU throughout the Eventide deep dives (55W Balanced / 175W Performance on-adapter / 2,000W Unleashed-docked; 256 TOPS HNPU)" |
| L322–L325 | HNPU precision | "tier.hnpu is each tier's flagship-suffix (tdpMult=1.0) INT2 TOPS rating — X9/HKX resolves to exactly 256 TOPS" |
| L331–L347 | Atom memory | "no Kache Kore means ZAM's latency profile isn't worth it at any scale" |
| L374–L377 | Killer S1 | "X-line's dual-chip claim stays text-only" |
| L381–L383 | Cellular | "ships on every line except Core i- (the traditional-PC line, no cellular modem by design)" |
| L387–L389 | SoRT | "Core 500 tiers run 1 cluster, 'Laptop-class' (Core i-/Ultra-) run 2, 'Xeon 500' runs 4" |
| L401–L405 | AFFINITY calibration | "On Battery 0.5–45W … On Adapter 15–175W … Docked up to 2,000W … Balanced 55W, Performance 175W, Unleashed 2,000W." |

## What these explain or add

- **TD-6 (176 W vs 175 W) is rounding.** Intent is 175 W (L166, L404). The formula gives 55 × (1.7 + 0.1·4) + 15·4 = 175.5 W, which rounds to 176.
- **Header vs clockMult.** L2–L11 says every SKU runs a core at the same turbo; L170–L175 bins turbo per suffix (U parts 0.90×, HK 0.99×). The binning came later; the header wasn't updated. This is the source of HK "9.9 GHz" V8 (H4).
- **The overview AFFINITY bands are X9-referenced by design** (L401–L405), which explains TD-12. The overview text itself doesn't say so.
- **X9 draws one Killer S1 but says two chips** (L374–L377, deliberate): `wifiChips` prints "2× X1 chips (8 bands total)" on X-line while the die-map renders a single Killer S1 tile (DM-11, Low).
- **HNPU TOPS are INT2.** All HNPU and "System TOPS" figures on SKU pages (e.g. X9 "352 TOPS AI (NPU)") add INT2 HNPU TOPS to LPNPU and GNA TOPS, whose precision isn't stated. Tile/HNPU page: "256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16)". The same page also says INT2 "achieves 4× the effective throughput of INT4 at the same silicon area", but 256 / 180 = 1.42× (HN-1, for the tiles analysis).
- **Core i500 intent is clear** ("a conventional CPU, not a full NoC"), which sharpens H9/TD-2/TD-5: Druid, Kache Kore, Thread Director's LP-Island-first battery mode and the MESH/BVH fallbacks all assume parts this family was meant not to have.

## Real-world note found here

- R18 (verified Dec 15): Tile/HNPU compares the HNPU against "Lunar Lake 120 TOPS" (+112%). Intel's 120 TOPS is the whole Lunar Lake platform (NPU 48 + Xe2 GPU XMX 67 + CPU ~5); the Lunar Lake NPU alone is 48 TOPS ([Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html)). NPU-to-NPU, 256 vs 48 would be 5.3×.
