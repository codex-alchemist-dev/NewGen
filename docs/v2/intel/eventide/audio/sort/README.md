# SoRT V2 (Sound Ray Tracing die · Intel 04A) — design notes

Working notes from the "Design SoRT V2" thread (started Dec 17 2026). Document only: technologies, research, decisions, sources. No page plans.

V1 has no SoRT page of its own. SoRT is described on `Tile/Klangkerne`, `Technology/Sonoral`, `Technology/AcoustX`, `assets/tile-catalog.js`, and every SKU page (via `scripts/generate-eventide-skus.js`).

**Status (Dec 18 2026, 11:03 UTC): Francis rejected every V2 proposal.** Every round file, the report, the summary and both moved hardware files carry a REJECTED banner. No new rounds. Still standing: Francis's own picks (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target) and the V1 text itself. Start with [V1-AUDIT.md](V1-AUDIT.md).

| File | Topic |
|---|---|
| [V1-AUDIT.md](V1-AUDIT.md) | **V1 audit (Dec 18):** every V1 SoRT fact quoted and page-referenced, the V1 technology inventory, and 18 places V2 missed or contradicted V1 |
| [v1-framing.md](v1-framing.md) | V1 SoRT text, quoted verbatim |
| [v1-conflicts.md](v1-conflicts.md) | V1-vs-V1 and V1-vs-real-world conflicts (17) |
| [inherited.md](inherited.md) | What SoRT inherits from the locked nodes, FOveros 2.0 N2/N3, RTU5, Kache and standing rules |
| [round-1-proposals.md](round-1-proposals.md) | Round 1 proposals S1–S13 with precedent, cost and what must come true |
| [open-questions.md](open-questions.md) | Q1–Q7 for the coordinator, each with a recommendation |
| [round-2-energy.md](round-2-energy.md) | Round 2: energy per step, with and without S5, X9 tier, joint SoRT + Klangkerne power table |
| [locality-trace.md](locality-trace.md) | Measured cache hit rates (192-room scene) and re-run gains: R4 ~76×, Atom A ~33× |
| [round-3.md](round-3.md) | Round 3: Morton sort, wavefront, bounce LOD, coarse proxy; ~94× without new V1 changes, Atom ~43× |
| [round-4.md](round-4.md) | Round 4: 3 scenes (rooms, vaulted museum, urban). Worst scene ~59× with the round-3 tree, ~125× with an SAH tree (T7). T3 accuracy within one JND (LOD skin). S6 clustering, S7 late reverb |
| [round-5.md](round-5.md) | Round 5: S6 source tests measured (+18–34% at 256 voices), office clutter 160×, forest worst at 80× (121× with T8 foliage volumes), Horizon Tail shares for Sonoral |
| [round-6.md](round-6.md) | Round 6: T8 foliage accuracy (within forest-to-forest spread), Horizon Tail portal hardware answers for Sonoral |
| [round-7.md](round-7.md) | Round 7: dynamic scenes. Movers −14–17%, refit vs rebuild on SBP, stale destroyed wall −39 dB, doors and destruction as portal toggles, motion quantum, scoped dirty flag |
| [round-8.md](round-8.md) | Round 8: review answers. T9 compressed treelet nodes (worst of five 195×, Atom 60×), ≥139× at any source count, lanes 40/48, T8 without the bake, crowds only, carve boxes, openings, toggle latency, refit cost |
| [round-9.md](round-9.md) | Round 9 (rev 3): Atom on LPDDR6X without ZAM or Kache Kore. S5 as Atom's store, Neighbourhood-Bounded Traversal (A1) ~135× at 5 pJ/bit, latency hiding, Atom power, Tier-Invariant answer |
| [round-13.md](round-13.md) | Round 13 (rev 3.4): A7 probe-driven resident set implemented; probe averaging over 32 blocks; 25 / 25 listener positions inside JND at N = 15; costs |
| [round-12.md](round-12.md) | Round 12 (rev 3.3): five listener positions per scene (baked tail fails; A6 probe calibration 20/25 inside JND), A5 cost and 5× scale (~105× worst), A3 added to area and leakage |
| [round-11.md](round-11.md) | Round 11 (rev 3.2): A1 accuracy (inside JND at N = 15 with a baked Horizon Tail onset), S5 fit at 1× and 3× scenes, A5 Fit-to-S5 resident set, exact LPDDR lines, 4 rays in flight, custom materials past 32 |
| [round-10-lut.md](round-10-lut.md) | Round 10: the 8 KB Material LUT (Francis, Dec 18): 128 materials × 16 bands × 32 bits, area and energy |
| [pipeline-and-power.md](pipeline-and-power.md) | Moved from the Sonoral docs (Dec 18): pipeline spec, stage budgets, tiers, per-tier power, dispatch, X9 merge, itemised reference-scene power |
| [horizon-and-bake.md](horizon-and-bake.md) | Moved from the Sonoral docs (Dec 18): Horizon Tail hardware, leak shares, T7/T8 bake timings |
| [V2-REPORT.md](V2-REPORT.md) | **The complete V2 report, rev 3** (text form of the slide deck) |
| [V2-REPORT-rev2-rejected-2026-12-18.md](V2-REPORT-rev2-rejected-2026-12-18.md) | Rev 2, rejected by Francis on Dec 18 |
| [V2-REPORT-rejected-2026-12-18.md](V2-REPORT-rejected-2026-12-18.md) | Rev 1, rejected by Francis on Dec 18 |
| [v2-summary.md](v2-summary.md) | **Summary for Francis: spec sheet V1 vs V2, proposals, his open calls** |
| [tools/energy_model.py](tools/energy_model.py) | Energy-per-step model behind round 2 |
| [tools/pipeline_model.py](tools/pipeline_model.py) | Whole-pipeline energy, latency and memory model (moved from audio/tools/sonoral_model.py) |
| [tools/bake/](tools/bake/) | Bake benchmarks: decimation, edges, modal solve, T7/T8 builds (moved from audio/tools/) |
| [tools/atom/](tools/atom/) | Round 9 Atom sweeps (trace4.c runs) and pricing script |

## V1 pages read (Dec 17, re-read after Francis's "read V1 and surrounding V1" rule)

Full text: `Tile/Klangkerne`, `Technology/Sonoral`, `Technology/AcoustX`. Every SoRT and audio line in: `Intel/Eventide/index.html` (hub), `assets/tile-catalog.js`, `assets/tile-sizes.js`, `scripts/generate-eventide-skus.js`, `scripts/eventide-sku-model.js`, `scripts/eventide-glossary.js`, all 107 SKU pages (cluster counts checked on each). Surrounding pages, read for audio, BVH, cache and scheduling lines: `GPU/Elementalist` (RTU5, Symbiotic BVH Pipeline, KPA, PHR, fixed resolvers, Kache), `GPU/Druid` (RTU4, BVH2), `Technology/ThreadDirector` (MESH/BVH class, GNA telemetry), `Tile/GNA`, `Tile/ZAM`, `Tile/KillerS1`, `Tile/IO` (Klangkerne QoS), `Tile/Display`, `Tile/PSM`. Family pages: no SoRT lines.
