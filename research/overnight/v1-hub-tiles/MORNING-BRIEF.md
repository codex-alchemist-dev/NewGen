# Morning brief: V1 Eventide hub + tiles, in depth

Overnight research for the product (not V2, not pages). Nothing here is a decision; every open item is Francis's call. Full index: [00-INDEX.md](00-INDEX.md).

## What was produced
- **19 tile dossiers** (`dossiers/01..19`): every tile page read in full, with its specs, framing, links and open questions.
- **[EVENTIDE-IN-ONE-PAGE.md](EVENTIDE-IN-ONE-PAGE.md)**: the whole V1 chip on one page.
- **Consistency and numbers:** [CROSS-CHECKS](CROSS-CHECKS.md) · [DERIVED-NUMBERS](DERIVED-NUMBERS.md) · [POWER-BUDGET](POWER-BUDGET.md) · [AREA-AUDIT](AREA-AUDIT.md) · [FAMILY-MATRIX](FAMILY-MATRIX.md) · [CATALOG-AUDIT](CATALOG-AUDIT.md)
- **Real-world checks (web-sourced):** [COMPETITOR-CLAIMS](COMPETITOR-CLAIMS.md) · [SUPERLATIVES](SUPERLATIVES.md) · [PARTNER-CHECKS](PARTNER-CHECKS.md)
- **Reference:** [GLOSSARY](GLOSSARY.md) · [TILE-CONNECTIONS](TILE-CONNECTIONS.md) · [IMPLIED-BLOCKS](IMPLIED-BLOCKS.md) · [V1-FRAMING-QUOTES](V1-FRAMING-QUOTES.md)
- **[RECONCILIATION](RECONCILIATION.md)**: lines these findings up with the sibling CPU/GPU/SKU and missing-tiles folders (no contradictions).
- **[NUMBERS-TABLE](NUMBERS-TABLE.md)**: a pick sheet with every V1 value and the pages that state it.
- **[RESOLUTION-OPTIONS](RESOLUTION-OPTIONS.md)**: 2–3 ways to settle each top finding, and what each keeps from V1.
- **[fact-sheets/](fact-sheets/README.md)**: one sheet per tile (20), family (6) and GPU lineup (2) with V1 specs verbatim and the page each comes from.
- **[STORY-ARC](STORY-ARC.md)**: how V1 pitches Eventide end to end, verbatim, in 11 acts.
- **[UNITS-AND-MARKS](UNITS-AND-MARKS.md)** and **[TRADEMARK-STYLING](TRADEMARK-STYLING.md)**: units and ™/® consistency, plus owner-published styling for every real mark.
- **[HEADLINE-ROUTES](HEADLINE-ROUTES.md)**: how each of V1's 28 boldest headlines comes true (precedent, route, what must come true).
- **[SPECULATION-LOOP-2](SPECULATION-LOOP-2.md)**: 2026 evidence that moves the boldest routes toward grounded (IEDM 2026 IGZO eDRAM with AMD, ZAM 5.3 TB/s per stack, ISSCC 2026 CIM, 2028 M1000 timing).
- **2028 rivals:** [COMPETITOR-2028](COMPETITOR-2028.md): 11 of 16 V1 leads hold clearly (Kache ~14x Nova Lake's 288 MB bLLC, fabric ~3.9x Passage M1000, display ~32x HDMI 2.2). 5 thin leads are "extend" chances: clock (V2's 6.5 GHz fixes it), NPU INT8, pixel fill, AV2 encode timing, Wi-Fi 7 vs Wi-Fi 8. Sources rated A/B/C.
- **Quick lookup:** [TILE-NUMBERS](TILE-NUMBERS.md) puts every numeric V1 spec for all 20 tiles in one table. V1's true latency gaps are Display, Druid, GNA, MFX, PSM, Sunset Cove and the CPU caches; [TILE-LATENCY-REFERENCE](TILE-LATENCY-REFERENCE.md) gives grounded reference numbers for all of them.
- **Don't re-propose:** [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md) lists 196 technologies V1 already names, each with V1's own words and source page. 23 have no known real-world precedent (V1 firsts, e.g. Photonic Ray Mesh, Kache Prune Array, Binaural Divergence Unit). 92 are already extended by the overnight tile-tech or missing-tiles proposals.
- **V1 firsts, web-checked:** [FIRSTS-CHECK](FIRSTS-CHECK.md). 6 hold as firsts (Photonic Ray Mesh, Kache Prune Array, sixth TD dispatch class, V8 sequencer, 0.5–2,000 W envelope, latency-ranked placement). 8 are firsts in form. 4 build on real precedent: notably Microsoft Auto SR already upscales games on the NPU, so HNPU × XeSS 5.0 should read as "builds on".
- **Family reach:** [FAMILY-TECH-MAP](FAMILY-TECH-MAP.md). Atom and Atom Ultra have no Kache, ZAM or HNPU, so ideas built on those don't reach phones. Only Xeon 500 carries 2–4 E1080s and the 2,000 W profile. SoRT reaches all 107 SKUs.
- **Reach-down (proposed):** [REACH-DOWN](REACH-DOWN.md). 10 routes bring Xeon/HX-only tech to more families. The strongest is Kache Ray Mesh: Druid sends rays to the Prune Array already in Kache, taking it from 10 SKUs to 54 at about zero area.
- **Hub numbers all check out:** [OVERVIEW-TOKENS](OVERVIEW-TOKENS.md). Every handed-over hub figure holds or rounds correctly. 11.5 Gbps = exactly two real Wi-Fi 7 BE200 radios; ×31 = 2.5/0.08 pJ/bit; RT +200% rays/clock vs Xe2 is plausible.
- **Real-silicon area anchors** ([AREA-BENCHMARK](AREA-BENCHMARK.md), reference only): Oryon, M4, Lion Cove and Cougar Cove cores scale to 0.25–0.63 mm² on 04A. fp.py's anchors sit at the top of the real spread, consistent with wider V1 cores. NPU, media, display and I/O have no public mm², so they stay on hand-set anchors.
- **For the V2 talks:** [STRENGTHS](STRENGTHS.md) (24 things V1 does best) · [OPEN-QUESTIONS](OPEN-QUESTIONS.md) (45 questions)

## What V1 gets right (keep all of it)
- The big ideas hold together: AFFINITY's 0.5 W → 2,000 W identity, "Every function. Its own silicon.", Kache Kore at the centre, light instead of wire, and a hardware scheduler built so that more cores are never the problem.
- The craft is real. Every GPU table rebuilds exactly from its unit counts. The X9's L1 (20,992 KB) and L2 (388 MB) rebuild exactly from the five core pages. Klangkerne's 6.5 ms waterfall shows its work.
- The real-world anchors are strong. ZAM matches the real Intel + SAIMEMORY program (prototypes FY2028). Lightmatter's Passage M1000 already moves 114 Tbps. AV2 1.0 shipped in May 2026 with no hardware encoder yet. "Three in-house nodes" holds, since Panther Lake uses two. "40× V-Cache" and the 192 MB x3D figure are right. Beosonic is a real Ford × B&O feature.

## Top findings to settle in V2
1. **Which file is the source of truth.** `tile-catalog.js` is the main outlier. Its "on every SKU" lines for HNPU, ZAM, LP Island and Druid don't match `skus.json` (for example, 69 of 107 SKUs have no ZAM).
2. **Memory maximum** is given as 2, 3 and 4 TB on different pages. V2's 2 TB ZAM ruling already covers the X9.
3. **AI TOPS precision.** The headline numbers mix FP4-sparse, INT2 and INT8. E1080 TOPS = 5.06× the RTX 5090 on FP4-sparse. XMX TOPS don't scale with clock in the tables.
4. **The Supersaver 0.8 W budget.** V1's own always-on figures add up to ≈0.84 W before the Thread Director's 2–3 W. Druid's floor differs between the hub and the TD page.
5. **GPUs that exist only in the data.** E980, D330 and D360 appear in `skus.json` but on no page. D380 is on the hub but in no SKU.
6. **Blocks the text needs but never draws:** MC tile, FOveros base tile, laser source, PMIC/PUNIT, thermal mesh, and the LPNPU (missing from both data files).
7. **Names.** FOveros 2.0 is canon; 14 "Foveros 2.0" spellings are variants. 2DKR has 3 spellings, and bLLC has 2 expansions.
8. **Small real-world fixes** (each web-sourced in its file):
   - ProRes RAW was not first on a non-Apple device; the Nikon Z9 had it in 2022.
   - Panther Lake is on 18A, not 14A.
   - B&O's acoustics work is in Struer, not Copenhagen.
   - OpenVINO is year-versioned (2026.0), not "5.0".
   - There is no TPM 2.1, and Pluton has no version numbers.
   - FIPS 140 covers unclassified uses only.
   - Wi-Fi 7 320 MHz channels are 6 GHz only.
   - 6.0 GHz sits below the 14900KS's 6.2 GHz. V2's 6.5 GHz clears it.

## Open questions
There are 45 questions in [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md):
- 36 are open and are Francis's call.
- 9 already have a V2 ruling, so they are not to be re-asked.
- 3 are settled by the V1 data files.

Some questions carry more than one tag.
