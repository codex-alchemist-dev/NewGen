# V1 Eventide hub and tiles: index

Overnight research (Dec 15–16 2026). **Not V2, not page planning:** a read-only analysis of V1 on `main` @ e240fba, about the *product*. Nothing in this folder is decided; Francis decides. Mirror: branch `claude/project-thread-fr5323`, folder `research/overnight/v1-hub-tiles/` (no PR).

## Start here (2 minutes)
1. **[MORNING-BRIEF.md](MORNING-BRIEF.md):** the findings that matter, one line each.
2. **[EVENTIDE-IN-ONE-PAGE.md](EVENTIDE-IN-ONE-PAGE.md):** the whole product as V1 describes it.
3. **[STRENGTHS.md](STRENGTHS.md):** the 24 things V1 does best, to keep in V2.

## Find it by question
| If you want to… | Open |
|---|---|
| check whether an idea is already in V1 (don't re-propose) | [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md) (196 technologies, verbatim) · [FIRSTS-CHECK](FIRSTS-CHECK.md) (which are true firsts, web-checked) |
| see which families carry a technology | [FAMILY-TECH-MAP](FAMILY-TECH-MAP.md) · [FAMILY-MATRIX](FAMILY-MATRIX.md) |
| bring a flagship-only technology to more families (proposed) | [REACH-DOWN](REACH-DOWN.md) |
| look up any V1 number | [TILE-NUMBERS](TILE-NUMBERS.md) (one table) · [fact-sheets/](fact-sheets/README.md) (per tile, with source) · [NUMBERS-TABLE](NUMBERS-TABLE.md) (where pages disagree, with a blank Pick column) |
| get a latency V1 never states | [TILE-LATENCY-REFERENCE](TILE-LATENCY-REFERENCE.md) |
| see where pages disagree | [CROSS-CHECKS](CROSS-CHECKS.md) · [CATALOG-AUDIT](CATALOG-AUDIT.md) · [AREA-AUDIT](AREA-AUDIT.md) · [POWER-BUDGET](POWER-BUDGET.md) · [OVERVIEW-TOKENS](OVERVIEW-TOKENS.md) |
| see the options for settling the top disagreements | [RESOLUTION-OPTIONS](RESOLUTION-OPTIONS.md) · [OPEN-QUESTIONS](OPEN-QUESTIONS.md) (45) |
| make V1's boldest claims physically true | [HEADLINE-ROUTES](HEADLINE-ROUTES.md) (28 claims, G/S) · [SPECULATION-LOOP-2](SPECULATION-LOOP-2.md) (2026 evidence) |
| compare against 2028 rivals | [COMPETITOR-2028](COMPETITOR-2028.md) · [COMPETITOR-CLAIMS](COMPETITOR-CLAIMS.md) · [SUPERLATIVES](SUPERLATIVES.md) |
| quote V1 exactly | [V1-FRAMING-QUOTES](V1-FRAMING-QUOTES.md) · [STORY-ARC](STORY-ARC.md) (the pitch in 11 acts) · `sources/` (page text) |
| check real-company names and marks | [PARTNER-CHECKS](PARTNER-CHECKS.md) · [TRADEMARK-STYLING](TRADEMARK-STYLING.md) · [UNITS-AND-MARKS](UNITS-AND-MARKS.md) |
| see how tiles connect | [TILE-CONNECTIONS](TILE-CONNECTIONS.md) · [IMPLIED-BLOCKS](IMPLIED-BLOCKS.md) · [GLOSSARY](GLOSSARY.md) |
| line this folder up with the sibling folders | [RECONCILIATION](RECONCILIATION.md) (`../v1-cpu-gpu-sku/`, `../missing-tiles/`, `../tile-tech/`) |

Out of scope here (sibling folders): the 5 CPU core pages, 3 GPU pages and 107 SKU pages (`../v1-cpu-gpu-sku/`), tile-tech sims (`../tile-tech/`), missing tiles (`../missing-tiles/`).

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


## Round log (newest last)
- Added files: [CROSS-CHECKS.md](CROSS-CHECKS.md) (numbers on several pages), [DERIVED-NUMBERS.md](DERIVED-NUMBERS.md) (GPU tables rebuilt from unit counts; family cards vs skus.json), [POWER-BUDGET.md](POWER-BUDGET.md) (does V1's 0.8 W Supersaver add up from its own tile figures), [COMPETITOR-CLAIMS.md](COMPETITOR-CLAIMS.md) (every hub/tile comparison to a real product, web-checked), [GLOSSARY.md](GLOSSARY.md) (every name, spelling and acronym expansion across pages), [TILE-CONNECTIONS.md](TILE-CONNECTIONS.md) (every tile-to-tile link V1 states, with type and source), [AREA-AUDIT.md](AREA-AUDIT.md) (stated die areas vs tile-sizes.js render boxes), [SUPERLATIVES.md](SUPERLATIVES.md) (every first/only/most claim, web-checked), [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) (all 45 designer questions, marked answered-by-data / V2-ruled / open), [V1-FRAMING-QUOTES.md](V1-FRAMING-QUOTES.md) (verbatim taglines, headlines, badges, partner lines per tile), [CATALOG-AUDIT.md](CATALOG-AUDIT.md) (tile-catalog.js bullet-by-bullet; its "every SKU" claims vs the data), [FAMILY-MATRIX.md](FAMILY-MATRIX.md) (tile × family from skus.json + family pages; E980/D330/D360 exist only in data), [IMPLIED-BLOCKS.md](IMPLIED-BLOCKS.md) (silicon V1 text requires but never gives a tile: MC tile, base tile, laser source, control copper, thermal mesh, PMIC, PUNIT, TDT NPU, LPNPU data entry).

- Round 6 / 7: [PARTNER-CHECKS.md](PARTNER-CHECKS.md) (real-world partner and product claims, web-checked), [STRENGTHS.md](STRENGTHS.md) (24 things V1 does best, to keep in V2), **[MORNING-BRIEF.md](MORNING-BRIEF.md) (start here: one-page summary)**.
- Round 8: [RECONCILIATION.md](RECONCILIATION.md) (findings lined up against the sibling v1-cpu-gpu-sku and missing-tiles folders; no contradictions found).
- Round 9: [NUMBERS-TABLE.md](NUMBERS-TABLE.md) (one row per V1 value, every page that states it, blank Pick column for Francis) and [RESOLUTION-OPTIONS.md](RESOLUTION-OPTIONS.md) (2–3 ways to settle each of the top 10 findings, and what each keeps from V1).
- Round 10: [fact-sheets/](fact-sheets/README.md) (20 per-tile V1 fact sheets: verbatim specs with source, pointers to NUMBERS-TABLE rows).
- Round 11: family and GPU-lineup fact sheets (8 more in [fact-sheets/](fact-sheets/README.md)) and [STORY-ARC.md](STORY-ARC.md) (V1's pitch end to end, verbatim, in 11 acts).
- Round 12: [UNITS-AND-MARKS.md](UNITS-AND-MARKS.md) (units, TOPS precision, power terms and ™/® consistency across pages, list only) and [TRADEMARK-STYLING.md](TRADEMARK-STYLING.md) (every real-company mark V1 uses vs the owner's published styling, web-checked).
- Round 13: TRADEMARK-STYLING closed out (no unverified rows left) and [HEADLINE-ROUTES.md](HEADLINE-ROUTES.md) (28 boldest V1 headlines, each with the most inventive grounded route that makes it true, labelled G/S, with what must come true).
- Round 14: [SPECULATION-LOOP-2.md](SPECULATION-LOOP-2.md) (2026 papers/products for the 8 most speculative headline routes: 5 moved toward grounded, 2 partly, 1 unchanged). HEADLINE-ROUTES §17 now gives 16K@1200 at 20/24/30 bpp.
- Round 15: [COMPETITOR-2028.md](COMPETITOR-2028.md) (V1 headline leads vs reported 2028 rivals, with source solidity A/B/C; 11 hold clearly, 5 thin = extend).
- Round 16: [TILE-NUMBERS.md](TILE-NUMBERS.md) (all 272 numeric V1 rows from the 20 tile sheets in one table, sorted by unit, plus a list of categories each tile never states).
- Round 17: [INNOVATION-INVENTORY.md](INNOVATION-INVENTORY.md) (196 named V1 technologies with verbatim claim, source page, real precedent and which overnight proposals extend each; 23 V1 firsts).
- Round 18: [TILE-LATENCY-REFERENCE.md](TILE-LATENCY-REFERENCE.md) (grounded reference latencies for the tiles without one, with a hop model and measured precedent; corrects the TILE-NUMBERS gap list) and [FIRSTS-CHECK.md](FIRSTS-CHECK.md) (web check of the 23 V1 firsts: 6 hold, 8 firsts in form, 4 have precedent, 5 names/terms).
- Round 19: FIRSTS-CHECK gains "How V1 goes further" for the 4 precedent items and closes the Silhouette Fixed Resolver (first in form). TILE-LATENCY-REFERENCE S rows web-checked (PCIe round trip promoted to G).
- Round 20: [FAMILY-TECH-MAP.md](FAMILY-TECH-MAP.md) (which of V1's tile technologies each of the 6 families carries, from the 107-SKU matrix; what each family lacks, so proposals don't assume tiles a family doesn't have).
- Round 21: FAMILY-TECH-MAP now maps all 196 inventory items × 6 families (Core Ultra 192, Xeon 195, Core 140, i500 131, Atom Ultra 130, Atom 124; 29 items reach at most two families).
- Round 22: [REACH-DOWN.md](REACH-DOWN.md) (10 proposed routes, G/S, that bring the 29 narrow-reach V1 technologies to more families; e.g. Kache Ray Mesh for Druid SKUs, Druid feature backport, family SPE cluster). FAMILY-TECH-MAP dual-S1 note corrected.
- Round 23: [OVERVIEW-TOKENS.md](OVERVIEW-TOKENS.md) (the 25 hub number tokens the CPU/GPU/SKU folder handed over: all hold or round; one wording note on "photons travel faster", whose −70% holds (consistent with the round-1 ruling)).
- Round 24: [AREA-BENCHMARK.md](AREA-BENCHMARK.md) (real die-shot blocks scaled to V1 nodes; reference only: big cores 0.25–0.63 mm² on 04A, fp.py UHP anchor 0.67 sits at the top; E1080 core anchor ≈1.8× an M4 GPU core; Kache 4 GB ≈481 mm² as pure 06E SRAM).
- Round 25: MORNING-BRIEF rewritten as a top-10 digest + file map; every number re-checked against its source file (no stale counts found; open-question tags clarified: 36 open, 9 V2 rulings, 3 V1-data, 2 canon/kept).
- Round 26: [AREA-CROSSCHECK.md](AREA-CROSSCHECK.md) (V1 stated/drawn areas vs real-silicon ranges: E1080 box in range; only Kache and IPU far too small (memory, already flagged); CPU-side boxes 2.5–4.5× pure core+cache; fp.py HNPU anchor looks low vs V1).
- Round 27: [POWER-DENSITY.md](POWER-DENSITY.md) (V1 W ÷ V1 mm²: only E1080 at V1 Unleashed 350 W (1.56 W/mm²) and Compute at the V2 2 kW split (1.61) exceed ~1.5; V2's 275 W 2-tier E1080 is 1.78 per 154.5 mm² heat-path footprint (0.89 per total logic; corrected after coordinator check); all always-on/media tiles <0.5).
- Round 28: POWER-DENSITY real-chip anchors web-checked (GB202 761.56 mm², B580 190 W TBP, X Elite 98.5 W package) and E1080 heat-path basis fixed (coordinator check).
- Round 29: [FABRIC-LOAD.md](FABRIC-LOAD.md) (448 Tbps × 0.08 pJ/bit = 35.8 W; V1's stated flows fill only 16–21% (≈72–94 Tbps); Kache bandwidth is the missing owner of the headroom; V2 inputs already exceed 448 → ~1 Pbps at 10 fJ/bit ≈ 10 W).
- Round 30: [KACHE-BANDWIDTH.md](KACHE-BANDWIDTH.md) (real LLC refs web-checked: V-Cache 2.5 TB/s per CCD, MI300 Infinity Cache 17 TB/s; V1-implied big cores + GPUs ≈270–295 Tbps fit the ~355 Tbps headroom; adding 320 small cores overflows 448 → fits V2's 1 Pbps).
- Round 31: [PACKAGE-BY-FAMILY.md](PACKAGE-BY-FAMILY.md) (V1 boxes per family vs real classes: Atom/Atom Ultra 3–5× a flagship phone SoC; Core Ultra silicon ≈0.76–0.86× a whole HX package (37.5×30.2 mm); fixed tiles (421 mm²) dominate small families).
- Round 32: [ATOM-POWER.md](ATOM-POWER.md) (V1 Atom perf 2–3 W / Atom Ultra 5–12 W fit real phones (SD 8 Elite Gen 5 peak 24.1 W with fan); but TD 2–3 W alone = Atom's whole envelope, Druid 3 W floor exceeds it, IPU 8.5 W is 3–4×; 0.3 W eff = LPNPU idle alone).
- Round 33: [MEMORY-POWER.md](MEMORY-POWER.md) (V1 ZAM −75% vs GDDR7 ≈1.1 pJ/bit = V2's 1.2; full-rate ZAM is 32–37 W vs Core 500's 5–15 W TDP (2–7×); X9 26–31% of 176 W; Atom LPDDR6X power unbudgeted, 50 GB/s ≈ 2–2.4 W vs 2–3 W envelope).
- Round 34: [POWER-ROLLUPS.md](POWER-ROLLUPS.md) (X9 176 W full load leaves 0.08–0.14 W/core (LNL 258V ≈2.1 W/core at 17 W base); X9 2 kW leaves 115–120 W per Compute Tile = V2's 119 W; per-family unbudgeted table).
- Round 35: OPEN-QUESTIONS refreshed to 51 (#46–51 from Rounds 24–34; #17 annotated with Kache bandwidth anchors). The POWER-ROLLUPS arbiter finding was corrected after a coordinator check: V1 names the TD as the arbiter ("thermal budget allocation — all in hardware") but gives no per-family numbers.
- Round 36: consistency sweep. No broken links; no stale 45/36 counts left; "fictional" appears only for V1's own footers, iDP and DirectX 13 (correct uses); the 5090-class wording appears only as the noted correction. OPEN-QUESTIONS totals made exclusive (37 open-only + 5 partly + 6 V2 ruling + 2 V1 data + 1 canon = 51; 56 tags), after a coordinator count check.
- Round 37: EVENTIDE-IN-ONE-PAGE gains an 8-line "Physical and power reality check" section summarising Rounds 24–35.
- Round 38: [DISPLAY-LINK.md](DISPLAY-LINK.md) (V1 basis = 16384×9600 × 1200 Hz × 96 bpp (6 primaries × 16 bit) = 18.1 Tbps; "4.7 Tbps" is a 3-primary TV-16K figure; one iDP (PCIe 6.0 ×16×3 = 3.07 Tbps) needs 5.9:1, two ports 2.95:1 (inside DSC 3:1); NEW: DP 2.1b row 16K480 32-bit over 2×80 Gbps needs ~15:1).
- Round 39: [NPU-EFFICIENCY.md](NPU-EFFICIENCY.md) (HNPU INT8 8.6–10 TOPS/W at turbo, believable; LPNPU ≥63 TOPS/W = 2026 macro frontier at whole-engine level, fair if the 88 is INT4, precision unlabelled; real NPU watts not public).
- Round 40: [IO-LINK.md](IO-LINK.md) (TB6 = exactly 2× TB5; NVMe 24 GB/s = 75% of PCIe 6.0 ×4 raw, conservative; I/O aggregate ≈1.47 Tbps (FABRIC-LOAD I/O row corrected to ~1.5, total 72–94 Tbps)).
- Round 41: [DRUID-SCALING.md](DRUID-SCALING.md) (D390 = 17.2 TFLOPS at 22 W = 0.78 TFLOPS/W, about 4× B390's 0.19–0.20 (7.7 TFLOPS at 38–40 W GT, measured); consistent with the 06E vs N3 energy factor (3.3×); V1's own +58% PPW is modest next to its numbers; 1.57 W/core is in the real range).
- Round 42: [LP-ISLAND-POWER.md](LP-ISLAND-POWER.md) (UHE "1.2–8 W" per core vs per island unstated; per core reads naturally for an ST-turbo core (strong 06E claim) but means 128 W all-UHE on X9 and 24 W on Atom; LPE 0.18 W already backed in the sibling folder; folded into #46/#49).
- Round 43: COMPETITOR-2028 lead #7 corrected (CPU/GPU/SKU research via coordinator): M5 Ultra shipped 25 Aug 2026 with up to 512 GB at 1.2 TB/s (Apple Newsroom), not the rumoured 768 GB, so the lead now reads V1 hub ZAM 1 TB = 2×, V1 unified 2 TB (ZAM+DDR6) = 4×, V2 2 TB ZAM = 4× (basis split after coordinator note).
- Round 44: [MEDIA-POWER.md](MEDIA-POWER.md) (MFX 0.6–1.2 W believable vs a whole Lunar Lake laptop at ~2.7–2.9 W in video playback (C-grade); 8K120 AV2 at 1.2 W = half of Atom's envelope; IPU 8.5 W camera-pro scale; BionzXR has no power figure).
- Round 45: [RADIO-AUDIO-POWER.md](RADIO-AUDIO-POWER.md) (Killer S1 idle <50 mW plausible, no active figure in V1 while radiated output alone is 100–200 mW per chain (BE200 guide); GNA 45 mW generous vs sub-mW KWS research; Klangkerne 31/412 mW plausible).
- Round 46: MORNING-BRIEF gains a one-line-each list of Rounds 37–45.
- Round 47: [PSM-REFERENCE.md](PSM-REFERENCE.md) (no real security block publishes mm² or W (Titan M2, Pluton, Secure Enclave); fp anchor ≈17.7 mm² on 14A-E vs 41.2 render box; PSM's "platform power management sequencing" makes it a candidate home for the undrawn PMIC/PUNIT; PSM power uncounted in POWER-BUDGET).
- Round 48: [ZAM-DENSITY.md](ZAM-DENSITY.md): V1 ZAM 4.27 GB/mm² (11× HBM4 16-Hi), V2 die 1.54; V2 5.25 TB/s per stack = real ZAM 0.25 Tb/s per mm²; V1 bandwidth conservative.
- Round 49: [KILLER-STANDARDS.md](KILLER-STANDARDS.md): V1 Wi-Fi 7 + BT 6.2 are a generation behind real 2026 parts (FastConnect 8800: Wi-Fi 8, 4×4, "Bluetooth 7"); Wi-Fi 8 cert Jan 2028, IEEE May 2028; 6G from 2029; 320 MHz is 6 GHz only; options A/B/C (none chosen). Also ZAM-DENSITY addendum: 32/48/64 layers need 0.385/0.257/0.193 Gb/mm² per layer (vs 1α die 0.315).
- Round 50: [IO-STANDARDS.md](IO-STANDARDS.md): PCIe 6.0 + 24 GB/s NVMe matches real 2028–29 client SSDs (25 GB/s); client PCIe 7.0 unlikely by 2028 (PCIe 8.0 spec 2028); TB6 160/240 needs a USB4 v3/optical base, not v2; "USB4 Gen 5" not a real name; 10GbE ~$10/~2 W by 2026; options (none chosen).
- Round 51: [CODEC-STANDARDS.md](CODEC-STANDARDS.md): AV2 spec released 9 Jun 2026; only AV2 decoder IP exists (Chips&Media, VeriSilicon), so "World-First AV2 Encode" still holds; YouTube AV2 early 2027; Intel first with VVC decode (Lunar Lake); options for #33/#34 (none chosen).
- Round 52: [PSM-CERTS.md](PSM-CERTS.md): no "TPM 2.1" (real: TPM 2.0 library rev 1.85 with ML-KEM/ML-DSA); FIPS 140-3 = unclassified, the classified hook is CNSA 2.0 (NSS acquisitions from 1 Jan 2027); FIPS 140-2 sunset Sep 2026; Caliptra as a real EGP peer; options (none chosen).
- Round 53: [DISPLAY-STANDARDS.md](DISPLAY-STANDARDS.md): HDMI 2.2 final (Jun 2025), devices 2027, 16K/12K need subsampling; DP 2.1b still latest (no 2.2/3.0 as of Nov 2025); "eDP 2.0" is a real VESA version ("eDP 1.6" not found), so iDP 1.0 avoids a name clash; options (none chosen).
- Round 54: [SONAR-REFERENCE.md](SONAR-REFERENCE.md): Intel already ships Wi-Fi Proximity Sensing (Walk Away Lock, Wake on Approach, Wi-Fi 6E, "in seconds"), so SONAR has a direct Intel lineage and its "WiFi 6/6E" row matches it; IEEE 802.11bf-2025 published; options (none chosen).
- Round 55: [WAKE-ON-VOICE.md](WAKE-ON-VOICE.md): the real pattern is two-stage (Apple Hey Siri: AOP small DNN → main SoC checker); a dedicated wake-word chip runs at 140–150 µW (Syntiant NDP100), so GNA <1 mW standby is realistic; GNA → LPNPU → LPE chain fits; options A/B/C (none chosen).
- Round 56: [SORT-REFERENCE.md](SORT-REFERENCE.md): real audio RT runs on shared GPU compute (AMD TrueAudio Next + Radeon Rays with CU Reservation; NVIDIA VRWorks Audio NVAR); PS5 Tempest is dedicated audio DSP, not RT, so "first consumer sound-RT silicon" holds; .ablx can be built from the GPU BVH; 4×7.2 mm² = 1.6× the 18 mm² base; options (none chosen).
- Round 57: [XESS-PLACEMENT.md](XESS-PLACEMENT.md): Microsoft Auto SR runs super resolution on the NPU in parallel with the GPU ("no frame time overhead … for a frame of latency"), shipping on ROG Xbox Ally X, an exact precedent for HNPU XeSS; real XeSS is XMX/DP4a; "HNPU XMX5" is a naming slip; options A/B/C (none chosen).
- Round 58: [CAMERA-INGEST.md](CAMERA-INGEST.md): real IPU8 (Linux 7.4, Nova Lake) makes "IPU 8.2" a natural point release; real split = ISP ingests, encoder compresses (matches IPU catalog); BionzXR "RAW ISP" duplicates; phones run a full ISP (Spectra 20-bit, APV); options (none chosen).
- Round 59: MORNING-BRIEF gains "Real-roadmap rounds (47–58)": strengths first (AV2 encode first, SoRT first, SONAR lineage, HNPU XeSS precedent, PCIe 6 NVMe on-roadmap, IPU 8.2, GNA standby), then real-world checks with options.

## Web checks done (real-world facts used in dossiers)
- Thunderbolt 5 = USB4 v2, DP 2.1, 80/120 Gbps, 2× TB4 PCIe — [Intel newsroom](https://www.intel.com/content/www/us/en/newsroom/news/intel-introduces-thunderbolt-5-standard.html)
- GNA 1.0 Ice Lake, 2.0 Tiger Lake, 3.0 Alder Lake, 3.1 Clover Falls (vision) — [TechInsights](https://www.techinsights.com/blog/intel-gna-engine-adds-vision)
- BIONZ 2007 (A700), BIONZ X 2013 (α7), BIONZ XR 2020 (α7S III) — [Wikipedia](https://en.wikipedia.org/wiki/Bionz)
- Ford V8 firing orders — [AA1Car](https://www.aa1car.com/library/ford_firing_orders.htm), [DieselHub 7.3](https://www.dieselhub.com/gas/ford-7.3-gas-v8.html), [rerev](https://www.rerev.com/firing-orders/ford/mustang/)
- Lunar Lake 120 TOPS is platform-combined, NPU 4 = 48 TOPS — [Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html) (title-level)
- Corrections applied after coordinator review: FOveros "photons faster" claim is physically sound (RC-limited copper ~50 ps/mm vs SiN ~7 ps/mm).
- Web checks, round 2 (Dec 15 night). Results per item:
  - **TPM 2.1: not a real version.** TCG publishes one "TPM 2.0 Library" spec with numbered revisions (v1.84 by March 2025; v1.85 adds post-quantum ML-KEM/ML-DSA). There is no "TPM 2.1" ([Wikipedia: TPM](https://en.wikipedia.org/wiki/Trusted_Platform_Module), [TCG TPM 2.0 Library](https://trustedcomputinggroup.org/?p=41996)). In a 2028 product this can be read as a future version name, so it is a choice for Francis, not an error.
  - **Wi-Fi 7 320 MHz is 6 GHz only.** Zebra: "Wi-Fi 7 extends channel width to 320 MHz in the 6 GHz frequency band" ([Zebra docs](https://docs.zebra.com/us/en/mobile-computers/software/wi-fi-7-android-devices-in-cisco-wlan-infrastructure/c-wifi7-wi-fi-7-devices-capabilities-and-features/c-wifi7-320-mhz-channels.html)). V1 Killer's 320 MHz on 5 GHz is not possible under the real standard (dossier 11).
  - **Bluetooth 6.2 was released in November 2025, not "approved 2024"** ([CNX Software, Nov 5 2025](https://www.cnx-software.com/2025/11/05/bluetooth-6-2-gets-more-responsive-improves-security-usb-communication-and-testing-capabilities)). 6.1 came out in May 2025. 6.2 features: shorter connection intervals (down to 375 µs), Channel Sounding attack resilience, USB bulk serialization for LE Audio, and over-the-air test mode. **LC3 dates from Bluetooth 5.2** and LE Audio (announced at CES 2020) ([Wikipedia: LC3](https://en.wikipedia.org/wiki/LC3_(codec))), so it is not new in 6.2. V2 could honestly use 6.2's 375 µs intervals for the low-latency audio story.
  - **Panther Lake is on Intel 18A** ([Intel newsroom](https://newsroom.intel.com/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a)). The Darkmont page's "Panther Lake's 14A node" is wrong in real-world terms. Note: the hub's "vs 14A" baselines are Eventide-internal and fine.
  - **GaN bulk thermal conductivity is about 130–230 W/m·K at 300 K** ([TU Wien thesis, Vitanov](https://www.iue.tuwien.ac.at/phd/vitanov/node55.html)). V1's GaNSi "3× Si" (~450) and "peak 850 W/m·K" are far above GaN itself. They are defensible only as a composite (e.g. GaN-on-diamond). Flag for Francis, don't call it wrong.
  - **ZAM is real.** "Z-Angle Memory" is an Intel + SAIMEMORY (SoftBank subsidiary) program, announced Feb 3, 2026. Prototypes are due by FY ending March 2028 and commercialization is targeted for FY2029 ([eWeek](https://www.eweek.com/news/intel-softbank-saimemory/), [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-is-co-developing-new-z-angle-memory-to-compete-with-hbm-used-in-ai-data-centers-vertically-stacked-memory-touts-2-to-3x-more-capacity-greater-bandwidth-and-half-the-power-consumption)). Tom's headline: vertically stacked, "2 to 3x more capacity, greater bandwidth and half the power consumption" vs HBM. So the **tile page and catalog name "Z-Angle Memory" is the real one**, and the hub's "Zettascale Attached Memory" is the outlier. V1's "−75% power vs GDDR7" is in the same spirit. A 2028 Eventide sits right at ZAM's prototype window.
  - **FIPS 140:** validated modules are required "for all unclassified uses of cryptography" ([Wikipedia](https://en.wikipedia.org/wiki/FIPS-140)). V1's "Level 2 … for classified" doesn't hold (dossier 08).
  - **B&O in Ford is Harman-licensed** ([What Hi-Fi](https://www.whathifi.com/news/ford-and-harman-team-bo-play-in-car-sound-systems)), and **"Beosonic" is a real Ford B&O feature** ([Ford](https://media.ford.com/content/fordmedia/feu/en/news/2021/04/07/ford-and-b-o-beosonic-put-perfect-sound-at-your-fingertips-.html)). V1 is backed; dossier 12 is corrected.
  - **Lunar Lake 120 TOPS = NPU 48 + XMX 67 + CPU ~5** ([Notebookcheck](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html)). Dossier 01 is confirmed.
  - Still unverified: GNA 3.5 on Meteor/Arrow Lake (sources fetched had no version table).
