# V1 Eventide — hub & tile analysis: master index

Overnight research thread (Dec 15–16 2026). **Not V2 work, not page planning.** Read-only analysis of `main` @ e240fba (`sources/MAIN_COMMIT.txt`). Mirror: branch `claude/project-thread-fr5323`, folder `research/overnight/v1-hub-tiles/` (no PR).

## How to use
- `EVENTIDE-IN-ONE-PAGE.md` — the whole product on one page, as V1 describes it.
- `dossiers/NN-*.md` — one per tile/system. Each has: 1 What it is · 2 V1 framing (verbatim, with location) · 3 Specs · 4 Connections · 5 Lineage · 6 Inconsistencies & errors · 7 Derived numbers · 8 Open questions.
- `CROSS-CHECKS.md` — every number that appears on more than one page, side by side (in progress).
- `sources/` — plain-text extracts of every non-SKU Eventide page (verbatim, line-numbered by `Read`), plus `tile-catalog.js` and `tile-sizes.js`. Dossier locations like `HUB.txt:1027` point here.
- Out of scope here (covered by sibling research threads): the 5 CPU core pages, the 3 GPU pages and the 107 SKU pages (`../v1-cpu-gpu-sku/`), tile-tech sims (`../tile-tech/`), missing tiles (`../missing-tiles/`).

## Dossiers
| # | Dossier | V1 page(s) | Node (V1) | Partner (V1) | Top issue |
|---|---|---|---|---|---|
| 01 | [HNPU](dossiers/01-HNPU.md) | Tile/HNPU, hub | 04A | Intel (sole) | INT2 "4× INT4" vs chart 1.42×; FP16 64T vs 48T; Copilot+ maths at INT2 |
| 02 | [LPNPU](dossiers/02-LPNPU.md) | Tile/LPNPU, hub | 06E | — | Wake-on-voice + SONAR ownership; "DP = Data Path (UHP Solar Eclipse)" |
| 03 | [GNA 5.0](dossiers/03-GNA.md) | Tile/GNA, hub | 14A-E | Intel (sole) | Tile or Klangkerne block? power µW/mW drift; year 2026 |
| 04 | [MFX QuickSync](dossiers/04-MFX.md) | Tile/MFX, hub | 14A-E | Intel (sole) | BionzXR decode (1.15 W) beats MFX (1.2 W) on MFX's own page |
| 05 | [IPU 8.2](dossiers/05-IPU.md) | Tile/IPU, hub | 14A-E | Intel × Sony | 201 MP over 20 Gbps ≈ 6 fps; 1 GB eSRAM ≈ 215 mm² |
| 06 | [I/O](dossiers/06-IO.md) | Tile/IO, hub | 14A-E | Intel | Catalog TB5/PCIe 7 vs page TB6/PCIe 6; TB5 column wrong (web-verified) |
| 07 | [Display Engine](dossiers/07-Display.md) | Tile/Display, hub | 14A-E | Intel | 16K math 18.1 Tbps not 4.7; 96-bit lacks Magenta vs Puretone |
| 08 | [PSM](dossiers/08-PSM.md) | Tile/PSM, hub | 14A-E | Intel, Microsoft | OS named 3 ways; power role missing on page; hidden TDT NPU |
| 09 | [BionzXR](dossiers/09-BionzXR.md) | Tile/BionzXR, hub | 06E | Intel × Sony | AV1 8K240 encode vs decode; BIONZ dates off (web-verified) |
| 10 | [ZAM + memory controller + DDR6](dossiers/10-ZAM.md) | Tile/ZAM, hub, skus.json | 14A-E ctrl | Intel × Lightmatter (hub) | Z-Angle vs Zettascale; X9 = 3 TB vs 2 TB cap; 1.5 TB/s per E1080 |
| 11 | [Killer S1](dossiers/11-KillerS1.md) | Tile/KillerS1, hub | 14A-E | Intel × OPPO/BBK | 8×8 MIMO vs 5.8 Gbps/chip; 320 MHz on 5 GHz; S1 vs X1 |
| 12 | [Klangkerne + SoRT](dossiers/12-Klangkerne-SoRT.md) | Tile/Klangkerne, hub | 14A-E + 04A | Intel × B&O | API name (Sonica vs Intel × B&O Sound API); GNA absent; "Foveros" spelling |
| 13 | [Kache Kore](dossiers/13-KacheKore.md) | hub, catalog, skus.json | 04A (04A/06E interposer) | Intel | Flat 4 GB on pages vs 0.5–4 GB in data; 4 GB SRAM area |
| 14 | [Thread Director](dossiers/14-ThreadDirector.md) | Technology/ThreadDirector, hub | 04A vs 14A-E | Intel | 372 vs 376 cores; node; 2–3 W vs Supersaver |
| 15 | [AFFINITY + dock](dossiers/15-AFFINITY.md) | hub, TD page | — | — | EFFICIENCY vs CASUAL; Performance 95 vs 175 W; Performance+ only on TD page |
| 16 | [LP Island](dossiers/16-LPIsland.md) | hub, catalog, skus.json | 06E | — | "Full" LP Island = 4+4 (Ultra) vs 16+16 (Xeon); Atom counts |
| 17 | [FOveros 2.0 + nodes](dossiers/17-FOveros2-and-Process-Nodes.md) | hub, Elementalist, Druid | — | Lightmatter | 448 Tbps vs 3.2 TB/s; "Xe5 only"; bonds labelled FOveros |
| 18 | [Hub, section by section](dossiers/18-Hub-Remaining-Sections.md) | hub | — | — | 12 domains vs 19 tile types; "four tiers" vs 6 families; suffix T; V8 order matches no Ford V8 (web-verified) |
| 19 | [Sonoral + AcoustX](dossiers/19-Sonoral-AcoustX.md) | Technology/Sonoral, AcoustX | 04A (SoRT) | Intel × B&O | 6.4 vs 6.5 ms; 9 vs 8 ns bLLC; "Laptop-class" tier name |

## Cross-cutting themes (detail in CROSS-CHECKS.md)
1. **Three sources disagree**: hub text, tile pages, and `tile-catalog.js` were written at different times (I/O, Display, ZAM name, Thread Director node, Kache node).
2. **Naming drift**: FOveros/Foveros; DP/SPE/LPE expansions (3 versions each); OS (Alloy / Eventide / NewGen); audio API (Sonica / Intel × B&O Sound API); profile EFFICIENCY/CASUAL; PSM "Platform" vs "Power"; S1 vs X1; XCDLED/XCD-LED/XCD-DIAC.
3. **Ownership overlaps**: wake-on-voice (LPNPU, GNA, Klangkerne), SONAR (LPNPU, Killer), camera RAW ISP (IPU, BionzXR), power sequencing (TD, PSM), VRV codecs (BionzXR, every Elementalist tile).
4. **Bandwidth gaps**: E1080 ×4 vs ZAM 6 TB/s; IPU 20 Gbps vs 201 MP; iDP 3.07 Tbps vs 18.1 Tbps; TB6 160 on a USB4 v2 base.
5. **Year**: 2028 (hub) vs 2026 (GNA, Klangkerne, Sonoral, AcoustX footers, which also say "Not a real product").
6. **skus.json is the most specific source** and often contradicts the prose (Kache size, ZAM capacity, Core i500 memory, Atom memory/cores, X9 376 cores).

## Web checks done (real-world facts used in dossiers)
- Thunderbolt 5 = USB4 v2, DP 2.1, 80/120 Gbps, 2× TB4 PCIe — [Intel newsroom](https://www.intel.com/content/www/us/en/newsroom/news/intel-introduces-thunderbolt-5-standard.html)
- GNA 1.0 Ice Lake, 2.0 Tiger Lake, 3.0 Alder Lake, 3.1 Clover Falls (vision) — [TechInsights](https://www.techinsights.com/blog/intel-gna-engine-adds-vision)
- BIONZ 2007 (A700), BIONZ X 2013 (α7), BIONZ XR 2020 (α7S III) — [Wikipedia](https://en.wikipedia.org/wiki/Bionz)
- Ford V8 firing orders — [AA1Car](https://www.aa1car.com/library/ford_firing_orders.htm), [DieselHub 7.3](https://www.dieselhub.com/gas/ford-7.3-gas-v8.html), [rerev](https://www.rerev.com/firing-orders/ford/mustang/)
- Lunar Lake 120 TOPS is platform-combined, NPU 4 = 48 TOPS — [Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html) (title-level)
- Corrections applied after coordinator review: FOveros "photons faster" claim is physically sound (RC-limited copper ~50 ps/mm vs SiN ~7 ps/mm).
- Still unverified (flagged in dossiers): "TPM 2.1", FIPS 140-3 L2 scope, Bluetooth 6.x dates/LC3, Wi-Fi 7 320 MHz band rule, GaN thermal conductivity, Panther Lake node (18A), B&O-in-Ford licensing, real "ZAM" (Intel/SoftBank).
