# Morning brief: V1 Eventide hub + tiles, in depth

This is overnight research for the product: not V2, and not pages. Nothing here is a decision, and every open item is Francis's call. The full index is [00-INDEX.md](00-INDEX.md). Every number below was re-checked against its source file on the 22:38Z digest pass.

## The 10 things to know

1. **V1 holds together, so keep it.** AFFINITY's 0.5 W → 2,000 W identity, "Every function. Its own silicon.", Kache Kore at the centre, light instead of wire, and a hardware scheduler that makes more cores never the problem. The craft checks out: the X9's L1 (20,992 KB) and L2 (388 MB) rebuild exactly from the five core pages, and every GPU table rebuilds from its unit counts. See [STRENGTHS](STRENGTHS.md) (24 items).
2. **One source of truth is needed.** `tile-catalog.js` is the main outlier. Its "on every SKU" lines for HNPU, ZAM, LP Island and Druid don't match `skus.json`; for example, 69 of 107 SKUs have no ZAM. See [CATALOG-AUDIT](CATALOG-AUDIT.md) and [CROSS-CHECKS](CROSS-CHECKS.md).
3. **AI numbers mix three precisions.** E1080 TOPS are exactly 5.06× the RTX 5090's 3,352 FP4-sparse TOPS, so they are FP4-sparse. HNPU's headline is INT2, and Copilot+ is INT8. A precision label per number settles several apparent conflicts. See [COMPETITOR-CLAIMS](COMPETITOR-CLAIMS.md).
4. **The 0.8 W Supersaver doesn't close yet.** V1's own always-on blocks add up to about 0.84 W before the Thread Director, memory refresh or the panel are counted. See [POWER-BUDGET](POWER-BUDGET.md).
5. **Don't re-propose V1.** [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md) lists 196 technologies V1 already names, in V1's own words.
   - 23 have no known real precedent. [FIRSTS-CHECK](FIRSTS-CHECK.md) web-checked them: 6 hold as firsts, 8 are firsts in form, 4 build on real precedent (e.g. Microsoft Auto SR already upscales on the NPU), and 5 are names or terms.
6. **V1 still leads in 2028.** 11 of 16 headline leads hold clearly against expected rivals, for example Kache at about 14× Nova Lake's 288 MB bLLC and the fabric at about 3.9× Passage M1000. Five thin leads are chances to extend: clock (V2's 6.5 GHz fixes it), NPU INT8, pixel fill, AV2 encode timing, and Wi-Fi 7 vs Wi-Fi 8. See [COMPETITOR-2028](COMPETITOR-2028.md).
7. **Family reach is uneven.** Atom and Atom Ultra have no Kache, ZAM or HNPU. Only the Xeon 500 carries 2–4 E1080s and the 2,000 W profile. SoRT reaches all 107 SKUs. [REACH-DOWN](REACH-DOWN.md) has 10 PROPOSED routes; the strongest, Kache Ray Mesh, takes ray pruning from 10 SKUs to 54 at about zero area. See [FAMILY-TECH-MAP](FAMILY-TECH-MAP.md).
8. **Data-only and undrawn blocks.** E980, D330 and D360 exist only in `skus.json`, and D380 is on the hub but in no SKU. The text needs blocks it never draws: the MC tile, the FOveros base tile, the laser source, PMIC/PUNIT, the thermal mesh, and the LPNPU (missing from both data files). See [IMPLIED-BLOCKS](IMPLIED-BLOCKS.md).
9. **Small real-world fixes, each web-sourced:**
   - ProRes RAW was first on the Nikon Z9 (2022).
   - Panther Lake is on 18A.
   - B&O acoustics work is in Struer.
   - OpenVINO is year-versioned (2026.0).
   - There is no TPM 2.1, and Pluton has no version numbers.
   - FIPS 140 covers unclassified uses only.
   - Wi-Fi 7's 320 MHz channels are 6 GHz only.
   - Names: FOveros 2.0 is canon, so V1's 14 "Foveros 2.0" spellings are drift. 2DKR has 3 spellings.
   - Memory max is given as 2, 3 and 4 TB on different pages. V2's 2 TB ZAM ruling covers the X9.
10. **52 open questions** are in [OPEN-QUESTIONS](OPEN-QUESTIONS.md).
    - 38 are open only, and are Francis's call. #46–52 are new tonight: power split, Core 500 ZAM peak, Atom memory, Atom tile rescaling, Atom tile areas, HNPU area, display link labels.
    - 5 are partly open and partly settled.
    - 6 already have a V2 ruling, so don't re-ask them.
    - 2 are answered by V1 data.
    - 1 is canon.
    - By tag, that is 57 tags on 52 questions, because five carry two.

## Late-night reference rounds (37–45), one line each
- [DISPLAY-LINK](DISPLAY-LINK.md): V1's 16K is 16384×9600 × 96-bit (6 primaries) = 18.1 Tbps. The "≈4.7 Tbps" label is a 3-primary TV-16K figure. Over two iDP ports, DSC-class 3:1 is enough. The DP 2.1b 16K480 row needs about 15:1 (question #52).
- [NPU-EFFICIENCY](NPU-EFFICIENCY.md): HNPU INT8 is 8.6–10 TOPS/W at turbo, which is believable. LPNPU at ≥63 TOPS/W is fair if the 88 TOPS is INT4, but its precision is unlabelled.
- [IO-LINK](IO-LINK.md): TB6 = 2× TB5, and NVMe 24 GB/s = 75% of PCIe 6.0 ×4, which is conservative.
- [DRUID-SCALING](DRUID-SCALING.md): D390 at 17.2 TFLOPS / 22 W is about 4× B390 per watt, matching the 06E node factor. V1's "+58% PPW" is modest by comparison.
- [LP-ISLAND-POWER](LP-ISLAND-POWER.md): UHE "1.2–8 W" doesn't say whether it is per core or per island.
- COMPETITOR-2028 lead #7: the M5 Ultra shipped with 512 GB, not 768. V1 ZAM 1 TB = 2×, V2 2 TB = 4×.
- [MEDIA-POWER](MEDIA-POWER.md): MFX at 0.6–1.2 W is believable next to a whole laptop at ~3 W in playback. BionzXR has no power figure.
- [RADIO-AUDIO-POWER](RADIO-AUDIO-POWER.md): Killer S1 has no active power figure. GNA and Klangkerne figures are plausible.

## Where to look
- **Whole chip:** [EVENTIDE-IN-ONE-PAGE](EVENTIDE-IN-ONE-PAGE.md) · [STORY-ARC](STORY-ARC.md) (V1's pitch, verbatim, in 11 acts) · [V1-FRAMING-QUOTES](V1-FRAMING-QUOTES.md)
- **Per tile:** 19 [dossiers](dossiers/) · 28 [fact sheets](fact-sheets/README.md) (20 tiles, 6 families, 2 GPU lineups) · [TILE-NUMBERS](TILE-NUMBERS.md) · [TILE-CONNECTIONS](TILE-CONNECTIONS.md)
- **Numbers:** [NUMBERS-TABLE](NUMBERS-TABLE.md) · [DERIVED-NUMBERS](DERIVED-NUMBERS.md) · [OVERVIEW-TOKENS](OVERVIEW-TOKENS.md) (every hub figure holds or rounds) · [AREA-AUDIT](AREA-AUDIT.md) · [FAMILY-MATRIX](FAMILY-MATRIX.md)
- **Real-world anchors (reference only):**
  - [TILE-LATENCY-REFERENCE](TILE-LATENCY-REFERENCE.md) covers V1's latency gaps: Display, Druid, GNA, MFX, PSM, Sunset Cove and the CPU caches.
  - [AREA-BENCHMARK](AREA-BENCHMARK.md): real big cores scale to 0.25–0.63 mm² on 04A, and fp.py's anchors sit at the top of that spread. [AREA-CROSSCHECK](AREA-CROSSCHECK.md) sets V1's own boxes against those ranges: E1080 sits in range, and only Kache and the IPU are far too small. [POWER-DENSITY](POWER-DENSITY.md): V2's 275 W 2-tier E1080 is the hottest tile at 1.78 W/mm² per heat-path footprint (RTX 5090 ≈0.76). [FABRIC-LOAD](FABRIC-LOAD.md): 448 Tbps at 0.08 pJ/bit = 35.8 W, and V1's stated flows use only 16–21% of it; Kache bandwidth is the missing number; [KACHE-BANDWIDTH](KACHE-BANDWIDTH.md) gives real anchors (V-Cache 2.5 TB/s, MI300 17 TB/s) for Francis to pick from. [PACKAGE-BY-FAMILY](PACKAGE-BY-FAMILY.md): at X9-size boxes, Atom's tile set is 3–5× a flagship phone SoC; V1 says "rescaled for a phone chassis" but never draws the smaller tiles. [ATOM-POWER](ATOM-POWER.md): the same holds for watts. TD's 2–3 W alone equals Atom's whole 2–3 W Performance envelope. [MEMORY-POWER](MEMORY-POWER.md): V1's ZAM (−75% vs GDDR7 ≈ 1.1 pJ/bit) matches V2's 1.2, but full-rate ZAM is 2–7× Core 500's whole TDP. [POWER-ROLLUPS](POWER-ROLLUPS.md): at 2 kW, V1's own numbers leave 115–120 W per Compute Tile, matching V2's 119 W; at 176 W full load only 0.08–0.14 W per core is left, so the budget must be shared. V1 names the arbiter (the TD does "thermal budget allocation") but gives no per-family numbers.
  - [PARTNER-CHECKS](PARTNER-CHECKS.md) · [SUPERLATIVES](SUPERLATIVES.md)
- **Routes and evidence:** [HEADLINE-ROUTES](HEADLINE-ROUTES.md) (28 headlines) · [SPECULATION-LOOP-2](SPECULATION-LOOP-2.md) (2026 evidence: IGZO eDRAM, ZAM 5.3 TB/s per stack, ISSCC 2026 CIM) · [RESOLUTION-OPTIONS](RESOLUTION-OPTIONS.md)
- **Names and marks:** [GLOSSARY](GLOSSARY.md) · [UNITS-AND-MARKS](UNITS-AND-MARKS.md) · [TRADEMARK-STYLING](TRADEMARK-STYLING.md)
- **Sibling folders:** [RECONCILIATION](RECONCILIATION.md) (no contradictions with the CPU/GPU/SKU or missing-tiles research)
