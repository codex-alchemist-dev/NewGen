# Sonoral™ V2 (SoRT pipeline spec · Intel · Eventide)

Working notes from the "Design Sonoral and AcoustX V2" thread (Dec 17 2026). Document only: pipeline, technologies, decisions, sources. No page plans.

**Status: Proposed, round 1.** Nothing here is Kept. Francis decides. Hardware numbers come from the SoRT thread (`audio/sort/`, PR 476) and are cited, not re-derived. The SoRT thread owns the silicon; this file owns the pipeline that runs on it.

> **Superseded figures (round 14 read-back):** Throughput figures here (85×, 522,000 paths, 139 mW bound, 5.6 mW) are round 1–2 history. Latest: ~121× worst of five scenes (743k paths per die), 4.7 mW reference scene, per [FIGURES.md](FIGURES.md) and [sonoral-v2-summary.md](sonoral-v2-summary.md).

**Figure sheet:** [FIGURES.md](FIGURES.md) (latest value per item). File format: [ablx-v2.md](ablx-v2.md). Companion file: [acoustx.md](acoustx.md) (the open API Sonoral implements). Round 2: [sonoral-round-2.md](sonoral-round-2.md) (whole pipeline priced: 5.6 mW reference scene). Round 3: [sonoral-round-3.md](sonoral-round-3.md) (itemised power, Timewarp waterfall ≈1.3 ms wired, bake measured). Round 4: [sonoral-round-4.md](sonoral-round-4.md) (dispatch, X9 merge, compat path, Deterministic Race). Round 5: [sonoral-round-5.md](sonoral-round-5.md) (measured 76×, Atom, per-tier power).

## 1. V1 framing (read Dec 17, full text of `Technology/Sonoral`)

Quoted verbatim from `Intel/Eventide/Technology/Sonoral/index.html`.

- Identity: "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- Relationship: "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine."
- Headline block: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "Foveros 2.0 on Klangkerne", "96M ray-steps/s", "Traversal Engine, per cluster", "2.67 ms", "Audio-block deadline · 128 smp @ 48 kHz", "1–4 clusters", "Feature-uniform · quantity-scaled", "118 mW".
- Microarchitecture: "Five blocks. One deadline." and "every block exists because a closed-form acoustic quantity wanted silicon."
- Block table: Traversal Engine TE (96M ray-steps/s @ 210 mW peak), Diffraction Unit DU (2.4M edge evaluations/s), Binaural Divergence Unit BDU (512 paths/frame forked · 1.08× ray overhead), IR Assembler IRA (8-frame history · 2,048-tap staging buffer), Material LUT (64 × 8 bands × 16-bit = 8 KB · 1-cycle).
- Tiers (V1 tier table, paraphrased; not a verbatim quote): Core 500 ×1, 6,144 ray-paths, 64 sources; Laptop-class ×2, 12,288, 128; Xeon 500 ×4, 24,576, 256.
- Tier rule: "Scaling is feature-uniform and quantity-scaled."
- Fixed resolvers: "Seven resolvers. Zero shaders." Distance Attenuation, Doppler, Material Coefficient Fetch, UTD Edge Diffraction, Woodworth ITD / Head-Shadow ILD, Source Directivity, Ambisonic / HOA Encode.
- Memory: "One cache. One exception." and "The design duplicates nothing — except one 8 KB table, on purpose."
- Scheduling: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- Benchmark (64 sources × 32 rays × 3 bounces, 48 kHz / 128-sample blocks): Power 1,840 / 1,120 / 640 / 118 mW (CPU / GPU compute / GPU RTU-shared / SoRT); motion-to-ear 62 / 41 / 18 / 6.4 ms; frame impact −4.1% / −7.8% / −11.2% / 0.0%; diffraction "none / faked", "none", "none", "full UTD".
- Counterargument kept on record: the dual-GPU RTU4 offload "works. It ships nowhere."
- Design debts (kept as V1 wrote them): "Geometric acoustics fails below ~200 Hz" (Tiefton owns below the 180 Hz crossover); "The acoustic BLAS is a bake-time cost" (about 4 s per reverb zone); "The HRTF individualization ceiling".

Surrounding V1 read for this page: `Technology/AcoustX`, `Tile/Klangkerne` (Sonica, 6.5 ms full-RT, 2.9 ms raw, 31 mW raw, 118 mW), hub `Intel/Eventide/index.html`, `GPU/Elementalist` (RTU5, Symbiotic BVH Pipeline), `GPU/Druid` (RTU4), `Technology/ThreadDirector`, `assets/tile-catalog.js`, the SKU generator.

## 2. V1 conflicts that touch the pipeline

Full list in `audio/sort/v1-conflicts.md`. The ones that change what this page says:

| # | V1 says | Problem | Proposed V2 handling |
|---|---|---|---|
| C1 | "Five blocks." Block table lists four (TE, DU, BDU, IRA); LUT is the fifth | Counting only | Keep "Five blocks. One deadline." and name the LUT as the fifth block explicitly |
| C2 | Material LUT "64 × 8 bands × 16-bit = 8 KB" | 64 × 8 × 16 bit = 1 KB | V1 arithmetic error. Logged; V2 uses 1 KB (P5) |
| C3 | "96M ray-steps/s @ 210 mW" and "9 ns bLLC round-trip would cost ~22 potential ray-steps" | Two rates, 2.2 nJ/step vs 86 pJ/step | Reconciled in SoRT round 2 §1: logic about 2.4 G steps/s, memory holds it to 0.1–0.2 G steps/s |
| C4 | "The acoustic BLAS lives in shared bLLC (Kache Kore)" | Atom has no Kache Kore | Atom BLAS in ZAM/DRAM, modelled in SoRT round 2 §8–9 |
| C5 | Motion-to-ear 6.4 ms (Sonoral) vs 6.5 ms (Klangkerne) | Rounding | Use 6.5 ms on both pages in V2 (Klangkerne owns the headline) |
| C6 | V1 tier table rows Core 500 ×1, Laptop-class ×2, Xeon 500 ×4 | Phone tier (Atom, Atom Ultra) is ×2 in the generator, not named here | Name the phone tier in the tier table; no new tier |
| C7 | "Zero watts" in AcoustX; "Unaddressed silicon draws nothing but leakage: 1.8 mW" in Klangkerne | Two different claims on one page family | Cross-referenced in acoustx.md, Q4 |

## 3. Pipeline spec (proposed)

Every stage below sits inside one audio block. The block is 2.67 ms (128 samples at 48 kHz). Stage budgets are estimates from this thread, not measurements.

```
host (CPU)  source register / move / commit       -> block N+1 snapshot
            |  (TLAS refit + acoustic BLAS refit; no re-decimation)
SoRT core   TE: BVH8 walk, 8-band payload, path length (delay tap)
            |  resolvers run in lockstep:
            |    distance · Doppler · material fetch (+ transmission, P4) · UTD · directivity · HOA
            |
            BDU: fork direct + first-order early reflections per ear (Woodworth ITD, head-shadow ILD)
            IRA: delay-tap + per-band gain collection, temporal accumulation (8 frames)
            |  --- hybrid bond handoff (copper Foveros) ---
Klangkerne  parametric IR -> FDN / convolution -> Hallraum -> transducer drive
```

The colour seam in V1 (cyan inside SoRT, amber after the handoff) stays.

### Stage budgets (proposed, estimate)

| Stage | Share of 2.67 ms | Notes |
|---|---|---|
| Host snapshot (register, move, commit) | off-block, must finish before block start | Commit lands within one audio block (V1: "IR lands within one audio block") |
| Traversal (TE on each sound core) | the bulk | Ray-steps per block set by the core count (SoRT S4) |
| Resolvers and material fetch | in lockstep with TE | No extra scheduling domain |
| BDU fork + IRA | last part of the block | IRA must finish before the handoff |
| Handoff to Klangkerne | fixed | Klangkerne consumes at its own clock; V1 "audio clock master" is Klangkerne's |

### Proposed items

Each item lists its V1 line and what must come true. Items marked "SoRT" depend on the SoRT thread decision.

**P1. Block-synchronous pipeline, deadline stated per stage.** Keep V1's one deadline. Add a per-stage budget table so the pipeline is checkable. V1 check: adds detail, keeps "Five blocks. One deadline." Must come true: budgets pass the SoRT round 2 model at the chosen core count.

**P2. Deadline clocking under HWTD (SoRT S1).** HWTD sets each sound core's clock and voltage per block so the IR update lands just before the deadline, with a guard band. Early blocks leave slack as lower voltage, not sleep. V1 check: V1 has the deadline and power domains; no clocking policy. Adds the policy, keeps the deadline. Must come true: per-block work prediction (source count, ray budget) is accurate enough for a small guard band. A predicted miss steps the clock up inside the block.

**P3. Gating by HWTD (SoRT S2).** No AcoustX caller means HWTD never wakes a core. With a caller, HWTD wakes only the cores the block needs (SoRT S4). V1 check: same result as "Absence of a caller is the power switch." Only the gate changes (HWTD rule, Francis Dec 17).

**P4. Wall transmission in the resolver set (SoRT S3).** Each material gains per-band transmission loss. Transmission folds into the Material Coefficient Fetch resolver, so the roster stays at **seven resolvers**. Sounds from the next room come through thin partitions. V1 check: V1 has absorption, scattering and a diffraction flag, no transmission. Adds one column; keeps "Seven resolvers. Zero shaders." Must come true: the bake marks thin partitions (V1's bake tool already flags edges). Precedent for the physics: standard sound-insulation transmission loss by band; Steam Audio and Wwise both expose a transmission term.

**P5. Material LUT: V1 arithmetic error, logged, 1 KB.** V1 writes "64 × 8 bands × 16-bit = 8 KB". The product is 8,192 bit = **1 KB**. Logged as V1's own arithmetic error (coordinator decision, Dec 17). The V2 page uses 1 KB for the absorption table. With transmission (P4) the table is about 2 KB. V1 check: the number is corrected, nothing else in V1's LUT design changes (64 entries, 8 bands, 16-bit, 1-cycle, local). Must come true: none beyond the bake keeping 64 entries.

**P6. Short block as an opt-in (SoRT S8).** The default stays 2.67 ms (128 samples). A 64-sample block (1.33 ms) is opt-in through `listener.h`. The deadline is still "never allowed to be late" per block. V1 check: keeps V1's default; adds the opt-in. Must come true: IRA and handoff fit the shorter slot.

**P7. Multi-listener inside the block (SoRT S10).** Several listeners per scene; queries run inside the block, so there is no second scheduling domain. V1 check: consistent with "SoRT never arbitrates". Hearing queries for game AI are flagged in SoRT round 1 as a question for Francis: output would go to gameplay, not to ears. Not proposed here.

**P8. Acoustic BLAS compressed for the core node store (SoRT round 2 §2). Treelet cache S5 favoured by Francis, proposed.** BVH8 with 8-bit quantized child boxes, about 80 B per node instead of about 256 B. Per-core L0 node store (about 32 KB) and the 4 MB die treelet cache (S5). V1 check: V1 says "One cache. One exception." S5 changes that line. Q2 for Francis. Without S5 the gain is about 3–7× (SoRT round 2 case B), with S5 + L0 + sorting + compressed nodes it is about 85× (case E). Must come true: a locality trace on real acoustic BLAS scenes (SoRT round 2 hit rates 80 / 19 / 1% are assumptions).

**P9. Ray coherence sorting (SoRT round 2 §2).** Rays binned by origin and direction before traversal, so neighbouring rays reuse treelets. V1 check: new, but inside the TE pipeline, not a new block. Must come true: sorting cost stays inside the block budget.

**P10. Baked edges and bake budget.** UTD edges are flagged at bake, evaluated only where flagged (V1 DU). Keep the bake cost stated as V1 states it: about 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine. V1 check: unchanged. V2 adds the proxy build time per scene class only if the bake thread supplies it. Not proposed yet.

**P11. Per-die sound-core array (SoRT S4).** The die fills with many small traversal cores, each a V1 pipeline in miniature, sharing one IRA slice. SoRT round 2 figures, per die: 522,000 ray-paths per 2.67 ms block (case E, about 85× V1's 6,144 at V1 power). Pipeline stays the same; only the count changes. V1 check: "Feature-uniform · quantity-scaled" is kept exactly: every tier runs the same resolvers, only quantity changes.

## 4. Tier table (proposed, SoRT round 2 §4, Q1 "one cluster = one die")

| Tier | SoRT dies | V1 ray-paths / block | V2 ray-paths / block (case E) | V1 sources | V2 sources (S6) | SoRT dies, peak power |
|---|---|---|---|---|---|---|
| Core 500 (C) | 1 | 6,144 | 522,000 | 64 | 1,024 | 1 × 346 mW · 412 mW combined (= V1) |
| Atom, Atom Ultra, Core i500, Core Ultra (A/P/I/U) | 2 | 12,288 | 1.04 M | 128 | 2,048 | 2 × 346 mW · 758 mW combined |
| Xeon / X9 (X) | 4 (two 2-high stacks) | 24,576 | 2.09 M | 256 | 4,096 | 4 × 346 mW · 1,450 mW combined |

Peak power excludes headphone drive, which is stated on the Klangkerne page (V1: "200mW @ 32Ω"). Klangkerne's full-RT base is 66 mW (digital + analog), per SoRT round 2 §5.

**Must come true:** the 85× figure assumes the hit rates above and 0.5 pJ/bit bLLC energy. Sensitivity from SoRT round 2: 76× at 1.0 pJ/bit, 95× at 0.1 pJ/bit.

## 5. Benchmark block (SoRT column filled, proposed; superseded by round 2 R11, 5.6 mW)

Reference scene: 64 sources × 32 rays × 3 bounces, 48 kHz, 128-sample blocks (V1). That is 6,144 ray-paths per block, about 42 steps per path (V1-derived), so about 258,000 ray-steps per 2.67 ms block.

| Row | V1 SoRT (Core 500, one cluster) | V2 SoRT (proposed, case E) |
|---|---|---|
| Ray-step energy (traversal + node fetch) | 210 mW TE peak at 96M steps/s (about 2.2 nJ/step) | 26 pJ/step (SoRT round 2 case E) |
| Traversal + fetch power for the reference scene | not separated in V1 | about 2.5 mW (258,000 × 26 pJ per 2.67 ms) |
| Blocks DU, BDU, IRA, clocking | 136 mW combined (V1 peak, round 2 §5) | held at the V1 allowance as an upper bound, not scaled by ray count |
| Whole-SoRT audio power, reference scene | 118 mW (V1, as printed) | **at most about 139 mW** (2.5 mW + 136 mW upper bound); the model does not yet cover DU, BDU, IRA or leakage, so this is a bound, not a measurement |
| Motion-to-ear latency | 6.4 ms | not re-derived. Block-bound (2.67 ms block) plus handoff; Klangkerne owns the headline |
| Frame impact | 0.0% | 0.0% (no shared scheduling domain, unchanged) |
| Diffraction fidelity | full UTD | full UTD, plus transmission (P4) |
| Max sources at deadline | 64 / 128 / 256 by tier | 1,024 / 2,048 / 4,096 by tier (S6, SoRT round 2 §4) |

Reading: at the same reference scene, the V2 step energy is far below V1's 118 mW figure, because V2 spends the saved energy on rays rather than on lower power. The honest upper bound is 139 mW, not 2.5 mW, until the model covers the non-traversal blocks. Open for the SoRT thread: extend `energy_model.py` to DU, BDU and IRA, then replace the bound with a figure. Q3 is answered as a bound.

## 6. Open questions (for the coordinator, then Francis)

- **Q1. Closed (Dec 17, coordinator).** LUT logged as V1 arithmetic error; page uses 1 KB (P5).
- **Q2.** S5 treelet cache (P8): V1's "One cache. One exception." sentence is the main V1 line this changes. Keep, or rewrite with the sorted-locality alternative (no S5, about 7× at mid values)?
- **Q3.** Benchmark SoRT column (§5): filled as a bound (about 139 mW). The SoRT thread should extend its model to DU, BDU and IRA to replace the bound.
- **Q4.** Sonica vs AcoustX (cross-ref to acoustx.md Q1): does `listener.h` reach SoRT through Sonica, or directly?

## 6b. Conflicts logged for Francis (not decided)

- Motion-to-ear: Sonoral 6.4 ms vs Klangkerne 6.5 ms (C5). Francis to pick one figure.
- "Five blocks" with four listed (C1). Francis to confirm the LUT is the fifth block.
- Atom's acoustic BLAS: V1 says bLLC (Kache Kore); Atom has none (C4). Modelled in SoRT round 2, Francis to choose the home.
- Tier naming: phone tier (Atom, Atom Ultra, ×2 in the generator) not named on Sonoral (C6).
- "Zero watts" (AcoustX) vs 1.8 mW leakage (Klangkerne) (see acoustx.md A1).
- Sonica vs AcoustX naming (acoustx.md A3, Q4).

## 7. Sources used

- V1: `Technology/Sonoral`, `Technology/AcoustX`, `Tile/Klangkerne`, hub, SKU generator (`scripts/eventide-sku-model.js`), tile catalog.
- SoRT V2 (PR 476, branch `claude/project-thread-ig95ld`): `audio/sort/round-1-proposals.md` (S1–S13), `round-2-energy.md`, `v1-conflicts.md`, `tools/energy_model.py`.
- Real-world checks: as listed in `audio/sort/v1-conflicts.md` §F (no shipping dedicated sound-ray-tracing hardware found; Sejong University Hot Chips 29 research design).
