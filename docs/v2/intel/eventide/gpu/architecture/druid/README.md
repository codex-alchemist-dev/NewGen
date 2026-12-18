# Druid V2 (Xe4E · Intel 06E) — design notes

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md. **Current baseline: V1-BASELINE.md** (V1 restored wherever V2 was only a proposal; clashes with Francis's own picks listed there for him).


Working notes from the "Design Druid V2" thread (started Dec 17 2026). Document only: technologies, research, decisions, sources. No page plans.

## Brief (Francis, Dec 17, relayed via Lumen and the coordinator)
- Druid is Eventide's power-efficient GPU, with a different purpose from Elementalist.
- "Elementalist to druid is solar eclipse to lunar eclipse basically."
- Every Druid proposal is judged on performance per watt and on snappiness at low power, not on peak performance.
- By the Lunar Eclipse rule (Francis, Dec 17), nothing may slow work or snappiness: no efficiency trick that adds latency.
- Standing rule (Francis, Dec 17): "Just follow through with V1 basically. Remember that V2s job is to be more detailed, and if possible, improve. Never change the entire point of a tile."
- Standing rule (Francis, Dec 17): reading V1 and the surrounding V1 pages comes first, before any proposal. "Make sure V2 threads first thing to ever does is read V1 and surrounding V1."
- Druid is built on Xe4E with its own instruction set, not Xe5 (Francis, Dec 17).

Status tags: **Kept** (Francis decided) · **Proposed** (awaiting Francis) · **Open** (still being worked). As of Dec 17, nothing in this folder is Kept.

| File | Topic |
|---|---|
| [round-13-low-end.md](round-13-low-end.md) | Low end (8 W and below): D16 floor-then-cut curve, casual 3D at 0.1–2.4 W, Atom battery, D14 core counts for Q2 |
| [round13/](round13/) | round13.py and results.txt |
| [round-14-canvas.md](round-14-canvas.md) | WebGL canvas inside a 2DKR desktop: per-frame cut figures, D22 Vsync pre-wake, static canvases |
| [round14/](round14/) | round14.py and results.txt |
| [round-15-cold-wake.md](round-15-cold-wake.md) | Cold wake ladder, break-even gaps, hiding with V1 TD prediction, D23 hot-set snapshot, D24 instant-on clock, D25 Kache parking |
| [round15/](round15/) | round15.py and results.txt |
| [v2-summary.md](v2-summary.md) | One-page summary for review: spec sheet V1 vs V2, every proposal in one line, questions for Francis |
| [v1-framing.md](v1-framing.md) | V1 Druid page, hub, family and SKU text, quoted verbatim |
| [v1-conflicts.md](v1-conflicts.md) | V1-vs-V1 and V1-vs-real-world conflicts, web-checked |
| [inherited.md](inherited.md) | What Druid inherits from the locked nodes, Elementalist V2, CPU rounds and standing rules |
| [round-1-proposals.md](round-1-proposals.md) | Round 1 proposals D1–D9 with precedent, cost and what must come true |
| [round-2-figures.md](round-2-figures.md) | V2 spec sheet, named-title estimates, figures per item, D11–D13 |
| [ppw/](ppw/) | Perf-per-watt build-up (script, SVG, table) |
| [round-3-figures.md](round-3-figures.md) | Open items closed (static share, Inversa area, low-V regulators, ZAM bandwidth), wake energy and time under HWTD power-cut, D14–D16, round 3 PPW chain |
| [round3/](round3/) | Round 3 script and results |
| [shader-warm/](shader-warm/) | GPGPU-Sim/AccelWattch cold-vs-warm launch test (kernel, config, parser, results) |
| [round-5-figures.md](round-5-figures.md) | Page figures: 11-title fps sheet (1080p/1440p, 8/15/22 W), XeSS, frame-generation pacing, input-to-photon |
| [round5/](round5/) | Round 5 script and results |
| [round-4-technologies.md](round-4-technologies.md) | D17 register-file cache, D18 uniform detection, clock-mesh reserve, page figure sheet |
| [open-questions.md](open-questions.md) | Q1–Q10 (Q1 closed by Francis), challenge answers, Francis report items |
| [lane-trace/](lane-trace/) | D2 lane-idle trace: GPGPU-Sim patch, proxies, results |
| [round-16-review.md](round-16-review.md) | Answers to the coordinator review: cold-wake stages and inrush, wake energy vs idle, frame-gen latency, menu gain, path tracing floor, D21 source, PPW and battery itemised, low end |
| [round16/](round16/) | Round 16 script and results |
| [round-17-review.md](round-17-review.md) | D26 just-in-time frame generation (×4 at native latency), D27/D28 cold wake 0.4–2.6 µs, derived conservative PPW line and its lifts |
| [round17/](round17/) | Round 17 script and results |
| [round-18-family-audit.md](round-18-family-audit.md) | Family audit against the V1 SKU pages: Atom LPDDR6X (no ZAM, Kache or HNPU), i500 DDR6 (no NPU); corrected figures; D29 |
| [round18/](round18/) | Round 18 script and results |
| [round-19-family-pages.md](round-19-family-pages.md) | Family facts re-checked against the V1 family pages (family page wins over SKU pages): all confirmed except Atom Ultra's bigger Druid class, so Atom 500 tops out at D360 (proposed) |
| [round-20-atom-bandwidth.md](round-20-atom-bandwidth.md) | Atom at 3 W is memory-bound on LPDDR6X; D30 bandwidth-matched width (8 cores, 21.8–22.1 fps); D390 pays over D360 only above ~7.5 W; PPW lead unchanged |
| [round20/](round20/) | Round 20 script and results |
| [DRUID-V2-REPORT-R2.md](DRUID-V2-REPORT-R2.md) | **The current Druid V2 report** (after the family audit). Deck: https://claude.ai/artifact/1SGPEHrTosXqg4xceu4ZBF (source in deck-r2/) |
| [DRUID-V2-REPORT.md](DRUID-V2-REPORT.md) | REJECTED pitch (Francis, Dec 18), kept for the record. Old deck (marked rejected): https://claude.ai/artifact/LWT65Z95iqUv1uD9tTqjTr |

Order of work: V1 read → conflicts → round 1 (cache, gating, clocks, binning, RT, AI formats, hybrid GPU, Hush Frames) → polish loops on what Francis keeps → Druid as a whole (lineup, power, headline numbers).
