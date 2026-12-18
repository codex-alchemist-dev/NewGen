# SoRT V2: pipeline, throughput and power (moved from the Sonoral docs)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

**Status: Proposed. Francis decides.** Pipeline spec, stage budgets, tier tables, per-tier power, dispatch, X9 merge, Atom and benchmark rows. These sections were written by the Sonoral/AcoustX thread on Dec 17–18 and moved here on Dec 18, when Francis ruled that SoRT owns all hardware (Sonoral = the open-source model, AcoustX = the Intel driver). Wording now speaks for SoRT. Figures are kept as written for the record; **the current figures are in [V2-REPORT.md](V2-REPORT.md) (rev 3)**, which supersedes them where they differ. Any Atom line below that mentions ZAM is wrong: V1 Atom and Atom Ultra have LPDDR6X only (no ZAM, no Kache Kore); see V2-REPORT.md §0.

### 3. Pipeline spec (proposed) (from `audio/sonoral.md`)

Every stage below sits inside one audio block. The block is 2.67 ms (128 samples at 48 kHz). Stage budgets are estimates from the Sonoral/AcoustX thread (Dec 17), not measurements.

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

**P5. Material LUT** (superseded Dec 18: Francis chose **8 KB, as V1 states**; layout in [round-10-lut.md](round-10-lut.md)). Original text: V1 writes "64 × 8 bands × 16-bit = 8 KB". The product is 8,192 bit = **1 KB**. Logged as V1's own arithmetic error (coordinator decision, Dec 17). The V2 page uses 1 KB for the absorption table. With transmission (P4) the table is about 2 KB. V1 check: the number is corrected, nothing else in V1's LUT design changes (64 entries, 8 bands, 16-bit, 1-cycle, local). Must come true: none beyond the bake keeping 64 entries.

**P6. Short block as an opt-in (SoRT S8).** The default stays 2.67 ms (128 samples). A 64-sample block (1.33 ms) is opt-in through `listener.h`. The deadline is still "never allowed to be late" per block. V1 check: keeps V1's default; adds the opt-in. Must come true: IRA and handoff fit the shorter slot.

**P7. Multi-listener inside the block (SoRT S10).** Several listeners per scene; queries run inside the block, so there is no second scheduling domain. V1 check: consistent with "SoRT never arbitrates". Hearing queries for game AI are flagged in SoRT round 1 as a question for Francis: output would go to gameplay, not to ears. Not proposed here.

**P8. Acoustic BLAS compressed for the core node store (SoRT round 2 §2). Treelet cache S5 favoured by Francis, proposed.** BVH8 with 8-bit quantized child boxes, about 80 B per node instead of about 256 B. Per-core L0 node store (about 32 KB) and the 4 MB die treelet cache (S5). V1 check: V1 says "One cache. One exception." S5 changes that line. Q2 for Francis. Without S5 the gain is about 3–7× (SoRT round 2 case B), with S5 + L0 + sorting + compressed nodes it is about 85× (case E). Must come true: a locality trace on real acoustic BLAS scenes (SoRT round 2 hit rates 80 / 19 / 1% are assumptions).

**P9. Ray coherence sorting (SoRT round 2 §2).** Rays binned by origin and direction before traversal, so neighbouring rays reuse treelets. V1 check: new, but inside the TE pipeline, not a new block. Must come true: sorting cost stays inside the block budget.

**P10. Baked edges and bake budget.** UTD edges are flagged at bake, evaluated only where flagged (V1 DU). Keep the bake cost stated as V1 states it: about 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine. V1 check: unchanged. V2 adds the proxy build time per scene class only if the bake thread supplies it. Not proposed yet.

**P11. Per-die sound-core array (SoRT S4).** The die fills with many small traversal cores, each a V1 pipeline in miniature, sharing one IRA slice. SoRT round 2 figures, per die: 522,000 ray-paths per 2.67 ms block (case E, about 85× V1's 6,144 at V1 power). Pipeline stays the same; only the count changes. V1 check: "Feature-uniform · quantity-scaled" is kept exactly: every tier runs the same resolvers, only quantity changes.

### 4. Tier table (proposed, SoRT round 2 §4, Q1 "one cluster = one die") (from `audio/sonoral.md`)

| Tier | SoRT dies | V1 ray-paths / block | V2 ray-paths / block (case E) | V1 sources | V2 sources (S6) | SoRT dies, peak power |
|---|---|---|---|---|---|---|
| Core 500 (C) | 1 | 6,144 | 522,000 | 64 | 1,024 | 1 × 346 mW · 412 mW combined (= V1) |
| Atom, Atom Ultra, Core i500, Core Ultra (A/P/I/U) | 2 | 12,288 | 1.04 M | 128 | 2,048 | 2 × 346 mW · 758 mW combined |
| Xeon / X9 (X) | 4 (two 2-high stacks) | 24,576 | 2.09 M | 256 | 4,096 | 4 × 346 mW · 1,450 mW combined |

Peak power excludes headphone drive, which is stated on the Klangkerne page (V1: "200mW @ 32Ω"). Klangkerne's full-RT base is 66 mW (digital + analog), per SoRT round 2 §5.

**Must come true:** the 85× figure assumes the hit rates above and 0.5 pJ/bit bLLC energy. Sensitivity from SoRT round 2: 76× at 1.0 pJ/bit, 95× at 0.1 pJ/bit.

### 5. Benchmark block (SoRT column filled, proposed; superseded by round 2 R11, 5.6 mW) (from `audio/sonoral.md`)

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

### R1. The whole pipeline, priced (replaces round 1's 139 mW bound) (from `audio/sonoral-round-2.md`)

Round 1 held DU, BDU and IRA at V1's 136 mW as an upper bound. Round 2 prices every block per ray-path.

Per ray-path at mid values (pJ): traversal 1,092 (42 steps × 26 pJ, SoRT case E) + resolvers 52 (distance, material ×3 bounces, Doppler, 3rd-order directivity, HOA encode) + IRA 10 (one 20 B tap read-modify-write plus decay) = **1,155 pJ**. Per block for the reference scene: plus V1's DU rate (6,400 evaluations at 37 pJ) and 448 binaural forks at 10 pJ. Plus 30% for clock tree and control. Plus leakage for one awake sound core, the S5 banks that hold one room, and the shared IRA.

| Case | Dynamic | Leakage | Whole SoRT | vs V1 118 mW |
|---|---|---|---|---|
| Low | 2.9 mW | 1.4 mW | 4.3 mW | 28× lower |
| **Mid** | **3.6 mW** | **2.1 mW** | **5.6 mW** | **21× lower** |
| High | 5.0 mW | 3.4 mW | 8.4 mW | 14× lower |

Energy per ray-path on the same scene (V1 columns from V1's own power figures):

| Path | nJ per ray-path |
|---|---|
| CPU software | 799 |
| GPU compute | 486 |
| GPU RTU-shared | 278 |
| SoRT V1 | 51 |
| **SoRT V2** | **2.4** (1.8–3.7) |

The reference scene takes 1.0 ms of one sound core's 2.67 ms block, so the deadline has 2.7× headroom on a single core. HWTD's deadline clocking (round 1 P2) can spend that headroom as lower voltage. That saving is **not** counted above, so 5.6 mW is the figure before deadline clocking.

Must come true: SoRT case E (hit rates 80 / 19 / 1%, still owed a locality trace); leakage density 5–20 mW/mm² for awake 04A logic at 0.25–0.35 V (estimate).

### R2. Cross-check against SoRT (from `audio/sonoral-round-2.md`)

Same per-path energy, solved for the most ray-paths a die can run inside its 346 mW peak (32 cores awake, 46 mW leakage mid): **533,000 per block** (336,000 high, 701,000 low). SoRT's own model says 522,466. The two models agree within 2%, so the 85× route holds when the non-traversal blocks are included.

### R3. Ray-paths behind every impulse response (from `audio/sonoral-round-2.md`)

V1's IR Assembler keeps an "8-frame history" with exponential decay. Every IR therefore carries eight blocks of rays. V1: 6,144 × 8 = 49,152. V2 per tier:

| Tier | V1 | V2 |
|---|---|---|
| Core 500 (1 die) | 49,152 | 4.18 M |
| Atom, Atom Ultra, Core i500, Core Ultra (2 dies) | 98,304 | 8.36 M |
| Xeon / X9 (4 dies) | 196,608 | 16.7 M |

V1 check: no new mechanism. This is V1's own history depth applied to V2's ray count.

### R8. Diffraction at 256 M evaluations per second, up to 3rd order (from `audio/sonoral-round-2.md`)

- **What.** One Diffraction Unit per sound core, 8 M UTD evaluations/s each: **256 M/s per die** (V1: 2.4 M/s per cluster, 107×). Paths may bend round up to 3 edges.
- **Sizing.** 1,024 sources × 64 diffracted paths × 3 edges per 2.67 ms block = 73.7 M/s, so the spec has 3.5× margin. At full rate the DUs draw about 9.4 mW (mid).
- **V1 check.** V1's DU, flags and UTD math are unchanged. Edges are still flagged at bake and "evaluated only where flagged".
- **Precedent.** Schissler, Mehra and Manocha, high-order diffraction for interactive sound propagation (SIGGRAPH 2014).

### R10. V2 tier sheet (all features on every tier; quantities scale) (from `audio/sonoral-round-2.md`)

| | Core 500 | Atom, Atom Ultra, Core i500, Core Ultra | Xeon / X9 |
|---|---|---|---|
| SoRT dies | 1 | 2 | 4 |
| Ray-paths per block | 522,000 | 1.04 M | 2.09 M |
| Behind every IR | 4.2 M | 8.4 M | 16.7 M |
| Sources (SoRT S6) | 1,024 | 2,048 | 4,096 |
| Listener slots | 4 | 8 | 16 |
| UTD evaluations/s | 256 M | 512 M | 1.02 G |
| Diffraction order | 3 | 3 | 3 |
| HOA order | 7 | 7 | 7 |
| Early-IR reach | 171 ms | 171 ms | 171 ms |
| Delay-tap resolution | 1/64 sample | 1/64 sample | 1/64 sample |
| Head-turn latency | 2.3 ms | 2.3 ms | 2.3 ms |

### R11. Benchmark column, round 2 (proposed) (from `audio/sonoral-round-2.md`)

| Row | CPU software | GPU compute | GPU RTU-shared | SoRT V1 | **SoRT V2** |
|---|---|---|---|---|---|
| Power (audio workload) | 1,840 mW | 1,120 mW | 640 mW | 118 mW | **5.6 mW** |
| Motion-to-ear | 62 ms | 41 ms | 18 ms | 6.4 ms | **6.4 ms default · 4.4 ms Race · 2.3 ms head turn** |
| Frame impact | −4.1% | −7.8% | −11.2% | 0.0% | **0.0%** |
| Diffraction fidelity | none / faked | none | none | full UTD | **full UTD, 3rd order, plus transmission** |
| Max sources at deadline | 24 | 48 | 96 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096** |

The first three columns are V1's and stay as V1 measured them.

### C1. The 5.6 mW, itemised (V1 reference scene, Core 500, mid values) (from `audio/sonoral-round-3.md`)

### SoRT die

| Line | mW | V1 assumption it retires |
|---|---|---|
| Traversal + node fetch (case E: S5/L0 hits, sorting, compressed BVH8 inside the 26 pJ/step) | 2.52 | "The acoustic BLAS lives in shared bLLC" / "One cache. One exception." (S5, favoured); V1's unstated node format |
| Resolvers (distance, material ×3, Doppler, directivity, HOA 3rd order) | 0.12 | none: V1's seven resolvers, priced |
| IRA tap accumulate | 0.02 | none |
| DU at V1's rate (6,400 evaluations per block) | 0.09 | none |
| BDU forks (448) | 0.002 | none |
| Clock tree and control (30%) | 0.83 | none |
| Leakage: one awake sound core, the S5 banks for one room, shared IRA | 2.05 | "Absence of a caller is the power switch" as the only gate: HWTD per-core gating (round 1 P3) |
| **SoRT total** | **5.63** | |
| Source clustering (SoRT S6) | 0 at 64 sources | V1 tier-table column "Max concurrent sources" (64 on Core 500) per cluster: clustering pays off only above 64 |

**Counted once.** SoRT's "~85×" is 2,187 pJ/step (V1's stated 96M steps/s at 210 mW) ÷ 26 pJ/step (case E). It splits into **2.1×** (V1's stated step energy sits above SoRT's own model of V1's memory design, case A at 1,044 pJ/step) and **40×** (case A ÷ case E: treelet cache, L0, sorting, compression). The "94×" is the same ratio at 0.1 pJ/bit bLLC energy, a sensitivity, not an extra factor. In the 5.6 mW figure the saving appears **only** as lower energy per step at V1's ray count. In the 522,000-paths figure it appears **only** as more rays at V1's power. The two are never multiplied. Same scene at case A: 101 mW of traversal alone.

**MAC-energy sensitivity.** The model uses 0.1 pJ/MAC on 04A; Klangkerne uses 2 pJ/MAC on 14A-E. At 2 pJ/MAC the SoRT total becomes **7.4 mW**, because traversal dominates and does not depend on MAC energy.

### Whole audio chain (Klangkerne lines are Klangkerne's figures, cited)

| Line | mW | Owner, V1 assumption retired |
|---|---|---|
| SoRT (above) | 5.6 | Sonoral |
| Klang Cores and FDN | ~25 | Klangkerne |
| Convolution + HRTF, frequency-domain sum, HRTF folded into the IR (K4, round 3) | ~1.8 | Klangkerne; retires one inverse FFT per source and the separate HRTF stage |
| Hallraum digital | ~5 | Klangkerne |
| Tiefton | 0.9 | V1 |
| Late HOA rotation (K16) | 0.3 | Klangkerne |
| Doppler and stream ASRC (K15, 64 streams) | ~0.8 | Klangkerne |
| Analog output, normal listening | ~7 | Klangkerne (headphone drive stated separately) |
| **Chain total** | **≈46 mW** (Klangkerne's own range gives 47–63) | |

The ray tracer is now one of the smallest lines in the audio budget. The largest is the Klangkerne mixer.

### New V1 conflict found while itemising

- **C8.** The reference scene needs 6,144 × 42 ≈ 258,000 ray-steps per block = 96.7 M steps/s, which is V1's full TE rate ("96M ray-steps/s @ 210 mW peak"). Yet V1 prints 118 mW for the whole audio workload, below the TE's 210 mW peak. Either the 42 steps per path is high or the 118 mW is a time-average. Logged for Francis. V2's per-path figures use 42 steps as the upper bound, so the V2 total does not depend on how this is resolved.

### D1. Ray dispatch across the sound cores (from `audio/sonoral-round-4.md`)

- **What.** The dispatcher deals each block's ray-paths to the sound cores (SoRT S4) by a fixed hash of (source cluster, ray index). The same rays go to the same cores every block, so cores keep their treelets warm in L0 (SoRT round 2) and Tier-Invariant mode (AcoustX X11) needs no extra mechanism.
- **Figures.** At case E a die runs 522,466 ray-paths per block, **16,327 per core**. With independent path costs, a static partition leaves the slowest core about **0.8–3.1% behind** the mean (2σ, path-cost spread 0.5–2× the mean). Deadline clocking (round 1 P2) absorbs that as guard band.
- **Why not work stealing.** Stealing would move rays between cores at run time. That breaks treelet locality and makes the ray-to-core map vary per block. Under 3% imbalance is cheaper than either.
- **V1 check.** One deadline, one scheduling domain, fixed function. "SoRT never arbitrates" holds: the dispatcher deals rays inside the block.
- **Must come true.** Path costs inside one block are not strongly correlated by core. A hot spot (one source behind complex geometry) spreads, because the hash scatters that source's rays over every core.

### D2. X9: four dies, one impulse response (from `audio/sonoral-round-4.md`)

- **What.** On Xeon / X9 (4 SoRT dies in two 2-high stacks, Francis N2), each die traces its share of the sources and assembles a partial IR. Partial IRs merge by adding taps at the same delay before the handoff to Klangkerne. Taps are fixed point in Tier-Invariant mode, so the sum is the same in any order.
- **Figures** (8,192 taps × 20 B per listener, three dies sending to the merging die):

| Listeners | Data per block | Bandwidth | Bond energy at 0.05 pJ/bit |
|---|---|---|---|
| 1 | 480 KB | 0.18 GB/s | 0.07 mW |
| 4 | 1.9 MB | 0.74 GB/s | 0.29 mW |
| 16 (X9 listener slots) | 7.5 MB | **2.95 GB/s** | **1.2 mW** |

- **V1 check.** V1 shows 1–4 clusters scaling one IR budget. This states how four dies make one IR.
- **Must come true.** The bond carries ~3 GB/s between stacked SoRT dies or through the Klangkerne base. That is small for a hybrid bond (the copper Foveros pitch question belongs to the FOveros 2.0 log). The 0.05 pJ/bit figure is an estimate for hybrid bonding.

### M1. Measured locality replaces the 85× estimate (from `audio/sonoral-round-5.md`)

The SoRT thread traced acoustic BLAS locality (`audio/sort/locality-trace.md`): R4 hits 80.4 / 19.3 / 0.24% (better than the assumed 80 / 19 / 1%). Counting about 9.5 leaf fetches per path that round 2 left out, **R4 is ~76×, not ~85×**. Atom A (1 MB node store, ray sorting mandatory) is **~33×**.

Figures that change across these docs (the earlier rounds stay as written; these supersede them):

| Figure | Rounds 2–4 (85×) | Round 5 (76× measured) |
|---|---|---|
| Ray-paths per block per die, Core 500 | 522,000 | **467,000** |
| Ray-paths per block, Atom package (2 dies at 33×) | — | **405,500** |
| Xeon / X9 (4 dies) | 2.09 M | **1.87 M** |
| Behind every IR (8-frame history), Core 500 / X9 | 4.2 M / 16.7 M | **3.7 M / 14.9 M** |
| Effective traversal energy | 26 pJ/step | **29.1 pJ/step** |
| V1 reference scene, whole SoRT | 5.6 mW | **6.0 mW** (still ~20× under V1's 118 mW) |

### M2. Atom: the tier without Kache Kore (from `audio/sonoral-round-5.md`)

- **The problem (V1).** "The acoustic BLAS lives in shared bLLC (Kache Kore)", but Atom has none. On V1's own design Atom's BLAS sits in LPDDR and reaches only ~0.8× V1's stated rate (SoRT round 2).
- **Pipeline answer (with SoRT's Atom A).** The 1 MB node store holds the listener's room and its neighbours. Ray coherence sorting is **always on** on Atom, because the gain without it falls from 33× to 6.4–8.5×. Misses go to LPDDR.
- **Figures.** Effective step energy on Atom is about **66 pJ** (LPDDR misses), so the V1 reference scene costs about **10.6 mW** on Atom against 6.0 mW on Core 500. An Atom package (2 dies) runs 405,500 ray-paths per block.
- **V1 check.** Same features on Atom (feature-uniform); fewer rays per die (quantity-scaled). The store is a second local cache on Atom too, so it carries the same "One cache. One exception." flag as S5.

### M3. Per-tier power table (SoRT only, mid values, measured locality) (from `audio/sonoral-round-5.md`)

Workloads per block. Klangkerne's figures are separate (its round 3: raw ≈31 mW, full ray-traced 42–57 mW plus drive; idle ≤1.8 mW for the tile).

| Tier | Idle | V1 reference (6,144 paths) | 256 sources × 32 × 3 (24,576) | 100,000 paths | SoRT peak |
|---|---|---|---|---|---|
| Core 500 (1 die) | leakage only, gated by HWTD | **6.0 mW** | 19 mW | 75 mW | 346 mW |
| Atom / Atom Ultra (2 dies) | gated | **10.6 mW** | 38 mW | 150 mW | 692 mW |
| Core i500 / Core Ultra (2 dies) | gated | 6.0 mW | 19 mW | 75 mW | 692 mW |
| Xeon / X9 (4 dies) | gated | 6.0 mW | 19 mW | 75 mW | 1,384 mW |

Reading: a workload costs the same on every Kache-equipped tier, because HWTD wakes only the cores it needs; extra dies raise the ceiling, not the bill. Atom pays about 1.8× per ray for its memory.

### 1. Per-tier SoRT power by workload (replaces round 5 M3) (from `audio/round-9.md`)

> **Superseded in round 12:** SoRT round 5 adds two scenes. The worst of five is 121× (Atom 32×) with T7 + T8. The per-tier row is now 4.7 / 13.8 / 49.8 mW (Atom 10.9 / 41.4 / 167). See FIGURES.md. The table below is kept as the round 9 record.

| Tier (dies) | Path capacity per block | V1 reference 6,144 | 24,576 | 100,000 | 400,000 | 1,000,000 |
|---|---|---|---|---|---|---|
| Core 500 (×1) | 768,000 | **4.6 mW** | 13.5 | 48.6 | 188 | — |
| Atom / Atom Ultra (×2, no Kache Kore) | 442,000 | **9.9 mW** | 37.6 | 149 | 592 | — |
| Core i500 / Core Ultra (×2) | 1.54 M | 4.6 | 13.5 | 48.6 | 188 | 469 |
| Xeon / X9 (×4) | 3.07 M | 4.6 | 13.5 | 48.6 | 188 | 469 |

- HWTD wakes only the cores a workload needs. A small scene costs the same on every Kache tier, and the extra dies stay power-cut.
- Round 5 (76×) gave 6.0 / 19 / 75 mW. This round gives 4.6 / 13.5 / 48.6 mW.
- Without T7, the worst scene drops to ~59× and the V1 reference scene costs ~7.1 mW.
- SoRT S6 clustering 1,024 sources down to ~256 voices adds ~25% ray energy (SoRT's estimate, measured in their round 5).
- V1 check: the 2.67 ms block and the tiers ×1/×2/×4 are unchanged. Only the energy per path moves.

### SoRT: throughput and power (from `audio/FIGURES.md`)

| Item | V1 | V2 (latest) | Round |
|---|---|---|---|
| Ray-paths per block per die, Core 500 | 6,144 | **743,000** (~121×, worst of five scenes, SoRT round 5 with T7 SAH tree + T8 foliage volumes, both bake-time only); 80× (492k) without T8, 59× without T7; ~134× lane cap | 12 |
| Atom package (2 dies) | 12,288 | **393,000** (~32× per die, worst of five, T7 + T8 + wavefront); 11× without T8 | 12 |
| Xeon / X9 (4 dies) | 24,576 | **2.97 M** | 12 |
| Ray-paths behind every IR (8-frame history), Core 500 / X9 | 49,152 / 196,608 | **5.9 M / 23.8 M** | 12 |
| Sources (SoRT S6), Core 500 / 2-die / X9 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096**; clustering to 256 voices adds 18–34% ray energy (SoRT round 5, measured) | 2, 12 |
| Whole-SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Core 500); 10.9 mW (Atom); 5.8 / 27 mW without T8 | 12 |
| Energy per ray-path | 51 nJ | **~1.6 nJ** (scaled to 121×) | 12 |
| SoRT peak per die | 210 mW TE | **346 mW** (TE + DU + BDU + IRA) | SoRT r2 |
| Whole audio chain, reference scene | — | **≈46 mW** (SoRT + Klangkerne); Klangkerne joint table 42–48 mW, 49–55 with S7 late paths (+6.8) | 3, 8 |
| Per-tier SoRT power, 6,144 / 24,576 / 100k paths | — | **4.7 / 13.8 / 49.8 mW** (Kache tiers, 121×); Atom 10.9 / 41.4 / 167 mW | 12 |
| X9 inter-die IR merge, 16 listeners | — | **2.95 GB/s, 1.2 mW** | 4 |
| Dispatch imbalance (static hash) | — | **0.8–3.1%** (2σ) | 4 |
| Ray coherence sorting | — | **always on for Atom; HWTD's choice elsewhere** | 5 |

### 2. SoRT V2 at a glance (from `audio/REPORT.md`)

| | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Ray-paths per block, Core 500 die | 6,144 | **743,000 (~121×)** | worst of five scenes, SoRT measured locality + T7 + T8 |
| Atom package / Xeon X9 | 12,288 / 24,576 | **393,000 / 2.97 M** | Atom 32× per die (no Kache Kore) |
| Ray-paths behind every IR (8-frame history) | 49,152 | **5.9 M** (X9 23.8 M) | |
| Sources per die | 64 | **1,024**, clustered to 256 voices (+18–34% ray energy, measured) | SoRT S6 |
| SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Atom 10.9 mW) | itemised model, R12b |
| Energy per ray-path | 51 nJ | **~1.6 nJ** | |
| SoRT peak per die | 210 mW TE | 346 mW, all blocks at full rate (HWTD keeps the coincident sum under V1's 412 mW) | joint power table |
| Whole audio chain, reference scene | — | **≈46 mW** (42–48; 49–55 with S7 late paths) | Klangkerne joint table |
| Full-RT motion-to-ear | 6.4 ms (Klangkerne 6.5) | **6.5 ms default** · 5.1 ms short block · **4.4 ms Race** | |
| Head turn to ear, wired | 6.4 ms | **≈1.3 ms physical, ≈0 perceived** · **≈0.36 ms** Stream profile | Klangkerne K16/R6/R8 |
| Delay-tap resolution | — | **1/64 sample (0.11 mm)** | |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)**, halls to ~29,000 m³ | |
| UTD diffraction per die | 2.4 M/s | **256 M/s, up to 3rd order** | |
| Ambisonics | not stated | **7th order (64 ch)** on every tier | |
| Material LUT | "8 KB" | **1 KB** (2 KB with transmission); V1 arithmetic error logged | |
| Bit-exact across tiers | "behaves identically" | **Tier-Invariant: up to 303k paths, +23 µW** | |
| Scene file (.ablx) | 14–60 MB | **6.1–26 MB** (~33 B per triangle) | |
| Streamed scenes | whole scene in bLLC | **neighbourhood resident (15 rooms; 3.8 on Atom) + Horizon Tail** | §4 |
| Moving geometry | refit; destruction stale "until the next bake" | movers cost 14–17% of the gain; **doors and destruction become portal toggles**, landing next block | SoRT round 7 |

Without T8 (foliage as volumes) the worst scene (forest) gives 80× (Atom 11×). Without T7 (SAH tree) the worst scene gives 59×. Both are bake-time only, and their cost was measured in §5.

---

### Review answers (moved from `audio/REPORT.md` §9b)

> **Rejected premise.** The Atom paragraph below says Atom misses go to ZAM. V1 Atom has LPDDR6X only. The rev 3 Atom figures are in [V2-REPORT.md](V2-REPORT.md) §0 and §5.

**The reference-scene power, itemised** (Core 500 at 121×, mid values; `tools/pipeline_model.py`, REPORT section):

| Line | Core 500 | Atom |
|---|---|---|
| Traversal | 1.77 mW | 6.56 mW |
| Resolvers (distance, material, Doppler, directivity, HOA) | 0.12 | 0.12 |
| Diffraction (DU) + IR assembly + binaural fork | 0.11 | 0.11 |
| Clock and control overhead (30% of dynamic) | 0.60 | 2.04 |
| Leakage, one core awake | 1.35 | 1.35 |
| Always-on control + SRAM | 0.70 | 0.70 |
| **Total** | **4.65 mW** | **10.89 mW** |

The 5.4 mW figure doesn't appear in any current file. The chain went 5.6 mW (round 2, 85× estimate), then 6.0 mW (round 5, 76× measured), then 4.65 mW (round 12, 121×). Any value in between is from a superseded round.

**Why Atom draws ~11 mW against ~5–6 mW.** Every extra milliwatt is traversal. Atom has no Kache Kore, so node fetches that miss its 1 MB store go to ZAM. A step costs about 68 pJ there, against 18 pJ on a Kache tier (32× locality against 121×). Resolvers, DU, IRA, leakage and the always-on share are identical. Atom is still 11× under V1's 118 mW.

**Teleport worst case** (listener jumps to an unloaded zone, no warning):

| t | Event |
|---|---|
| 0 | Teleport. The previous IR keeps playing, so there is no gap. |
| 50 µs | The listener's own room (271 KB) is refilled from ZAM. |
| 0.76 ms | The whole 4 MB S5 store is refilled (Atom's 1 MB store: 0.19 ms). |
| 2.67 ms | The first new IR lands on time: **zero missed blocks**. |
| 21 ms | The 8-frame IR history is full again. In block 1 the energy noise is ×2.8 (1 of 8 frames). |

Far rooms sound right from the first block, because every zone's 64 B reverb prior stays resident. The title's best practice is to call `acxZonePin()` before a scripted teleport. Zones that are on SSD rather than in ZAM are the title's streaming job, as in V1.

**Bake +1.6%, shown.** Rooms scene: 12.28 s SAH ÷ 192 rooms = 64 ms per room. Against V1's ~4 s per zone, 64 ms ÷ 4,000 ms = **1.6%**. Measured against the median-split tree it replaces (30.5 ms per room), T7's extra is 33.5 ms, or **0.8%**. Full table in §5 and `tools/bake/t7t8.out`.
# SoRT V2: pipeline, throughput and power (moved from the Sonoral docs)

**Status: Proposed. Francis decides.** Pipeline spec, stage budgets, tier tables, per-tier power, dispatch, X9 merge, Atom and benchmark rows. These sections were written by the Sonoral/AcoustX thread on Dec 17–18 and moved here on Dec 18, when Francis ruled that SoRT owns all hardware (Sonoral = the open-source model, AcoustX = the Intel driver). Wording now speaks for SoRT. Figures are kept as written for the record; **the current figures are in [V2-REPORT.md](V2-REPORT.md) (rev 3)**, which supersedes them where they differ. Any Atom line below that mentions ZAM is wrong: V1 Atom and Atom Ultra have LPDDR6X only (no ZAM, no Kache Kore); see V2-REPORT.md §0.

### 3. Pipeline spec (proposed) (from `audio/sonoral.md`)

Every stage below sits inside one audio block. The block is 2.67 ms (128 samples at 48 kHz). Stage budgets are estimates from the Sonoral/AcoustX thread (Dec 17), not measurements.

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

**P5. Material LUT** (superseded Dec 18: Francis chose **8 KB, as V1 states**; layout in [round-10-lut.md](round-10-lut.md)). Original text: V1 writes "64 × 8 bands × 16-bit = 8 KB". The product is 8,192 bit = **1 KB**. Logged as V1's own arithmetic error (coordinator decision, Dec 17). The V2 page uses 1 KB for the absorption table. With transmission (P4) the table is about 2 KB. V1 check: the number is corrected, nothing else in V1's LUT design changes (64 entries, 8 bands, 16-bit, 1-cycle, local). Must come true: none beyond the bake keeping 64 entries.

**P6. Short block as an opt-in (SoRT S8).** The default stays 2.67 ms (128 samples). A 64-sample block (1.33 ms) is opt-in through `listener.h`. The deadline is still "never allowed to be late" per block. V1 check: keeps V1's default; adds the opt-in. Must come true: IRA and handoff fit the shorter slot.

**P7. Multi-listener inside the block (SoRT S10).** Several listeners per scene; queries run inside the block, so there is no second scheduling domain. V1 check: consistent with "SoRT never arbitrates". Hearing queries for game AI are flagged in SoRT round 1 as a question for Francis: output would go to gameplay, not to ears. Not proposed here.

**P8. Acoustic BLAS compressed for the core node store (SoRT round 2 §2). Treelet cache S5 favoured by Francis, proposed.** BVH8 with 8-bit quantized child boxes, about 80 B per node instead of about 256 B. Per-core L0 node store (about 32 KB) and the 4 MB die treelet cache (S5). V1 check: V1 says "One cache. One exception." S5 changes that line. Q2 for Francis. Without S5 the gain is about 3–7× (SoRT round 2 case B), with S5 + L0 + sorting + compressed nodes it is about 85× (case E). Must come true: a locality trace on real acoustic BLAS scenes (SoRT round 2 hit rates 80 / 19 / 1% are assumptions).

**P9. Ray coherence sorting (SoRT round 2 §2).** Rays binned by origin and direction before traversal, so neighbouring rays reuse treelets. V1 check: new, but inside the TE pipeline, not a new block. Must come true: sorting cost stays inside the block budget.

**P10. Baked edges and bake budget.** UTD edges are flagged at bake, evaluated only where flagged (V1 DU). Keep the bake cost stated as V1 states it: about 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine. V1 check: unchanged. V2 adds the proxy build time per scene class only if the bake thread supplies it. Not proposed yet.

**P11. Per-die sound-core array (SoRT S4).** The die fills with many small traversal cores, each a V1 pipeline in miniature, sharing one IRA slice. SoRT round 2 figures, per die: 522,000 ray-paths per 2.67 ms block (case E, about 85× V1's 6,144 at V1 power). Pipeline stays the same; only the count changes. V1 check: "Feature-uniform · quantity-scaled" is kept exactly: every tier runs the same resolvers, only quantity changes.

### 4. Tier table (proposed, SoRT round 2 §4, Q1 "one cluster = one die") (from `audio/sonoral.md`)

| Tier | SoRT dies | V1 ray-paths / block | V2 ray-paths / block (case E) | V1 sources | V2 sources (S6) | SoRT dies, peak power |
|---|---|---|---|---|---|---|
| Core 500 (C) | 1 | 6,144 | 522,000 | 64 | 1,024 | 1 × 346 mW · 412 mW combined (= V1) |
| Atom, Atom Ultra, Core i500, Core Ultra (A/P/I/U) | 2 | 12,288 | 1.04 M | 128 | 2,048 | 2 × 346 mW · 758 mW combined |
| Xeon / X9 (X) | 4 (two 2-high stacks) | 24,576 | 2.09 M | 256 | 4,096 | 4 × 346 mW · 1,450 mW combined |

Peak power excludes headphone drive, which is stated on the Klangkerne page (V1: "200mW @ 32Ω"). Klangkerne's full-RT base is 66 mW (digital + analog), per SoRT round 2 §5.

**Must come true:** the 85× figure assumes the hit rates above and 0.5 pJ/bit bLLC energy. Sensitivity from SoRT round 2: 76× at 1.0 pJ/bit, 95× at 0.1 pJ/bit.

### 5. Benchmark block (SoRT column filled, proposed; superseded by round 2 R11, 5.6 mW) (from `audio/sonoral.md`)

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

### R1. The whole pipeline, priced (replaces round 1's 139 mW bound) (from `audio/sonoral-round-2.md`)

Round 1 held DU, BDU and IRA at V1's 136 mW as an upper bound. Round 2 prices every block per ray-path.

Per ray-path at mid values (pJ): traversal 1,092 (42 steps × 26 pJ, SoRT case E) + resolvers 52 (distance, material ×3 bounces, Doppler, 3rd-order directivity, HOA encode) + IRA 10 (one 20 B tap read-modify-write plus decay) = **1,155 pJ**. Per block for the reference scene: plus V1's DU rate (6,400 evaluations at 37 pJ) and 448 binaural forks at 10 pJ. Plus 30% for clock tree and control. Plus leakage for one awake sound core, the S5 banks that hold one room, and the shared IRA.

| Case | Dynamic | Leakage | Whole SoRT | vs V1 118 mW |
|---|---|---|---|---|
| Low | 2.9 mW | 1.4 mW | 4.3 mW | 28× lower |
| **Mid** | **3.6 mW** | **2.1 mW** | **5.6 mW** | **21× lower** |
| High | 5.0 mW | 3.4 mW | 8.4 mW | 14× lower |

Energy per ray-path on the same scene (V1 columns from V1's own power figures):

| Path | nJ per ray-path |
|---|---|
| CPU software | 799 |
| GPU compute | 486 |
| GPU RTU-shared | 278 |
| SoRT V1 | 51 |
| **SoRT V2** | **2.4** (1.8–3.7) |

The reference scene takes 1.0 ms of one sound core's 2.67 ms block, so the deadline has 2.7× headroom on a single core. HWTD's deadline clocking (round 1 P2) can spend that headroom as lower voltage. That saving is **not** counted above, so 5.6 mW is the figure before deadline clocking.

Must come true: SoRT case E (hit rates 80 / 19 / 1%, still owed a locality trace); leakage density 5–20 mW/mm² for awake 04A logic at 0.25–0.35 V (estimate).

### R2. Cross-check against SoRT (from `audio/sonoral-round-2.md`)

Same per-path energy, solved for the most ray-paths a die can run inside its 346 mW peak (32 cores awake, 46 mW leakage mid): **533,000 per block** (336,000 high, 701,000 low). SoRT's own model says 522,466. The two models agree within 2%, so the 85× route holds when the non-traversal blocks are included.

### R3. Ray-paths behind every impulse response (from `audio/sonoral-round-2.md`)

V1's IR Assembler keeps an "8-frame history" with exponential decay. Every IR therefore carries eight blocks of rays. V1: 6,144 × 8 = 49,152. V2 per tier:

| Tier | V1 | V2 |
|---|---|---|
| Core 500 (1 die) | 49,152 | 4.18 M |
| Atom, Atom Ultra, Core i500, Core Ultra (2 dies) | 98,304 | 8.36 M |
| Xeon / X9 (4 dies) | 196,608 | 16.7 M |

V1 check: no new mechanism. This is V1's own history depth applied to V2's ray count.

### R8. Diffraction at 256 M evaluations per second, up to 3rd order (from `audio/sonoral-round-2.md`)

- **What.** One Diffraction Unit per sound core, 8 M UTD evaluations/s each: **256 M/s per die** (V1: 2.4 M/s per cluster, 107×). Paths may bend round up to 3 edges.
- **Sizing.** 1,024 sources × 64 diffracted paths × 3 edges per 2.67 ms block = 73.7 M/s, so the spec has 3.5× margin. At full rate the DUs draw about 9.4 mW (mid).
- **V1 check.** V1's DU, flags and UTD math are unchanged. Edges are still flagged at bake and "evaluated only where flagged".
- **Precedent.** Schissler, Mehra and Manocha, high-order diffraction for interactive sound propagation (SIGGRAPH 2014).

### R10. V2 tier sheet (all features on every tier; quantities scale) (from `audio/sonoral-round-2.md`)

| | Core 500 | Atom, Atom Ultra, Core i500, Core Ultra | Xeon / X9 |
|---|---|---|---|
| SoRT dies | 1 | 2 | 4 |
| Ray-paths per block | 522,000 | 1.04 M | 2.09 M |
| Behind every IR | 4.2 M | 8.4 M | 16.7 M |
| Sources (SoRT S6) | 1,024 | 2,048 | 4,096 |
| Listener slots | 4 | 8 | 16 |
| UTD evaluations/s | 256 M | 512 M | 1.02 G |
| Diffraction order | 3 | 3 | 3 |
| HOA order | 7 | 7 | 7 |
| Early-IR reach | 171 ms | 171 ms | 171 ms |
| Delay-tap resolution | 1/64 sample | 1/64 sample | 1/64 sample |
| Head-turn latency | 2.3 ms | 2.3 ms | 2.3 ms |

### R11. Benchmark column, round 2 (proposed) (from `audio/sonoral-round-2.md`)

| Row | CPU software | GPU compute | GPU RTU-shared | SoRT V1 | **SoRT V2** |
|---|---|---|---|---|---|
| Power (audio workload) | 1,840 mW | 1,120 mW | 640 mW | 118 mW | **5.6 mW** |
| Motion-to-ear | 62 ms | 41 ms | 18 ms | 6.4 ms | **6.4 ms default · 4.4 ms Race · 2.3 ms head turn** |
| Frame impact | −4.1% | −7.8% | −11.2% | 0.0% | **0.0%** |
| Diffraction fidelity | none / faked | none | none | full UTD | **full UTD, 3rd order, plus transmission** |
| Max sources at deadline | 24 | 48 | 96 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096** |

The first three columns are V1's and stay as V1 measured them.

### C1. The 5.6 mW, itemised (V1 reference scene, Core 500, mid values) (from `audio/sonoral-round-3.md`)

### SoRT die

| Line | mW | V1 assumption it retires |
|---|---|---|
| Traversal + node fetch (case E: S5/L0 hits, sorting, compressed BVH8 inside the 26 pJ/step) | 2.52 | "The acoustic BLAS lives in shared bLLC" / "One cache. One exception." (S5, favoured); V1's unstated node format |
| Resolvers (distance, material ×3, Doppler, directivity, HOA 3rd order) | 0.12 | none: V1's seven resolvers, priced |
| IRA tap accumulate | 0.02 | none |
| DU at V1's rate (6,400 evaluations per block) | 0.09 | none |
| BDU forks (448) | 0.002 | none |
| Clock tree and control (30%) | 0.83 | none |
| Leakage: one awake sound core, the S5 banks for one room, shared IRA | 2.05 | "Absence of a caller is the power switch" as the only gate: HWTD per-core gating (round 1 P3) |
| **SoRT total** | **5.63** | |
| Source clustering (SoRT S6) | 0 at 64 sources | V1 tier-table column "Max concurrent sources" (64 on Core 500) per cluster: clustering pays off only above 64 |

**Counted once.** SoRT's "~85×" is 2,187 pJ/step (V1's stated 96M steps/s at 210 mW) ÷ 26 pJ/step (case E). It splits into **2.1×** (V1's stated step energy sits above SoRT's own model of V1's memory design, case A at 1,044 pJ/step) and **40×** (case A ÷ case E: treelet cache, L0, sorting, compression). The "94×" is the same ratio at 0.1 pJ/bit bLLC energy, a sensitivity, not an extra factor. In the 5.6 mW figure the saving appears **only** as lower energy per step at V1's ray count. In the 522,000-paths figure it appears **only** as more rays at V1's power. The two are never multiplied. Same scene at case A: 101 mW of traversal alone.

**MAC-energy sensitivity.** The model uses 0.1 pJ/MAC on 04A; Klangkerne uses 2 pJ/MAC on 14A-E. At 2 pJ/MAC the SoRT total becomes **7.4 mW**, because traversal dominates and does not depend on MAC energy.

### Whole audio chain (Klangkerne lines are Klangkerne's figures, cited)

| Line | mW | Owner, V1 assumption retired |
|---|---|---|
| SoRT (above) | 5.6 | Sonoral |
| Klang Cores and FDN | ~25 | Klangkerne |
| Convolution + HRTF, frequency-domain sum, HRTF folded into the IR (K4, round 3) | ~1.8 | Klangkerne; retires one inverse FFT per source and the separate HRTF stage |
| Hallraum digital | ~5 | Klangkerne |
| Tiefton | 0.9 | V1 |
| Late HOA rotation (K16) | 0.3 | Klangkerne |
| Doppler and stream ASRC (K15, 64 streams) | ~0.8 | Klangkerne |
| Analog output, normal listening | ~7 | Klangkerne (headphone drive stated separately) |
| **Chain total** | **≈46 mW** (Klangkerne's own range gives 47–63) | |

The ray tracer is now one of the smallest lines in the audio budget. The largest is the Klangkerne mixer.

### New V1 conflict found while itemising

- **C8.** The reference scene needs 6,144 × 42 ≈ 258,000 ray-steps per block = 96.7 M steps/s, which is V1's full TE rate ("96M ray-steps/s @ 210 mW peak"). Yet V1 prints 118 mW for the whole audio workload, below the TE's 210 mW peak. Either the 42 steps per path is high or the 118 mW is a time-average. Logged for Francis. V2's per-path figures use 42 steps as the upper bound, so the V2 total does not depend on how this is resolved.

### D1. Ray dispatch across the sound cores (from `audio/sonoral-round-4.md`)

- **What.** The dispatcher deals each block's ray-paths to the sound cores (SoRT S4) by a fixed hash of (source cluster, ray index). The same rays go to the same cores every block, so cores keep their treelets warm in L0 (SoRT round 2) and Tier-Invariant mode (AcoustX X11) needs no extra mechanism.
- **Figures.** At case E a die runs 522,466 ray-paths per block, **16,327 per core**. With independent path costs, a static partition leaves the slowest core about **0.8–3.1% behind** the mean (2σ, path-cost spread 0.5–2× the mean). Deadline clocking (round 1 P2) absorbs that as guard band.
- **Why not work stealing.** Stealing would move rays between cores at run time. That breaks treelet locality and makes the ray-to-core map vary per block. Under 3% imbalance is cheaper than either.
- **V1 check.** One deadline, one scheduling domain, fixed function. "SoRT never arbitrates" holds: the dispatcher deals rays inside the block.
- **Must come true.** Path costs inside one block are not strongly correlated by core. A hot spot (one source behind complex geometry) spreads, because the hash scatters that source's rays over every core.

### D2. X9: four dies, one impulse response (from `audio/sonoral-round-4.md`)

- **What.** On Xeon / X9 (4 SoRT dies in two 2-high stacks, Francis N2), each die traces its share of the sources and assembles a partial IR. Partial IRs merge by adding taps at the same delay before the handoff to Klangkerne. Taps are fixed point in Tier-Invariant mode, so the sum is the same in any order.
- **Figures** (8,192 taps × 20 B per listener, three dies sending to the merging die):

| Listeners | Data per block | Bandwidth | Bond energy at 0.05 pJ/bit |
|---|---|---|---|
| 1 | 480 KB | 0.18 GB/s | 0.07 mW |
| 4 | 1.9 MB | 0.74 GB/s | 0.29 mW |
| 16 (X9 listener slots) | 7.5 MB | **2.95 GB/s** | **1.2 mW** |

- **V1 check.** V1 shows 1–4 clusters scaling one IR budget. This states how four dies make one IR.
- **Must come true.** The bond carries ~3 GB/s between stacked SoRT dies or through the Klangkerne base. That is small for a hybrid bond (the copper Foveros pitch question belongs to the FOveros 2.0 log). The 0.05 pJ/bit figure is an estimate for hybrid bonding.

### M1. Measured locality replaces the 85× estimate (from `audio/sonoral-round-5.md`)

The SoRT thread traced acoustic BLAS locality (`audio/sort/locality-trace.md`): R4 hits 80.4 / 19.3 / 0.24% (better than the assumed 80 / 19 / 1%). Counting about 9.5 leaf fetches per path that round 2 left out, **R4 is ~76×, not ~85×**. Atom A (1 MB node store, ray sorting mandatory) is **~33×**.

Figures that change across these docs (the earlier rounds stay as written; these supersede them):

| Figure | Rounds 2–4 (85×) | Round 5 (76× measured) |
|---|---|---|
| Ray-paths per block per die, Core 500 | 522,000 | **467,000** |
| Ray-paths per block, Atom package (2 dies at 33×) | — | **405,500** |
| Xeon / X9 (4 dies) | 2.09 M | **1.87 M** |
| Behind every IR (8-frame history), Core 500 / X9 | 4.2 M / 16.7 M | **3.7 M / 14.9 M** |
| Effective traversal energy | 26 pJ/step | **29.1 pJ/step** |
| V1 reference scene, whole SoRT | 5.6 mW | **6.0 mW** (still ~20× under V1's 118 mW) |

### M2. Atom: the tier without Kache Kore (from `audio/sonoral-round-5.md`)

- **The problem (V1).** "The acoustic BLAS lives in shared bLLC (Kache Kore)", but Atom has none. On V1's own design Atom's BLAS sits in LPDDR and reaches only ~0.8× V1's stated rate (SoRT round 2).
- **Pipeline answer (with SoRT's Atom A).** The 1 MB node store holds the listener's room and its neighbours. Ray coherence sorting is **always on** on Atom, because the gain without it falls from 33× to 6.4–8.5×. Misses go to LPDDR.
- **Figures.** Effective step energy on Atom is about **66 pJ** (LPDDR misses), so the V1 reference scene costs about **10.6 mW** on Atom against 6.0 mW on Core 500. An Atom package (2 dies) runs 405,500 ray-paths per block.
- **V1 check.** Same features on Atom (feature-uniform); fewer rays per die (quantity-scaled). The store is a second local cache on Atom too, so it carries the same "One cache. One exception." flag as S5.

### M3. Per-tier power table (SoRT only, mid values, measured locality) (from `audio/sonoral-round-5.md`)

Workloads per block. Klangkerne's figures are separate (its round 3: raw ≈31 mW, full ray-traced 42–57 mW plus drive; idle ≤1.8 mW for the tile).

| Tier | Idle | V1 reference (6,144 paths) | 256 sources × 32 × 3 (24,576) | 100,000 paths | SoRT peak |
|---|---|---|---|---|---|
| Core 500 (1 die) | leakage only, gated by HWTD | **6.0 mW** | 19 mW | 75 mW | 346 mW |
| Atom / Atom Ultra (2 dies) | gated | **10.6 mW** | 38 mW | 150 mW | 692 mW |
| Core i500 / Core Ultra (2 dies) | gated | 6.0 mW | 19 mW | 75 mW | 692 mW |
| Xeon / X9 (4 dies) | gated | 6.0 mW | 19 mW | 75 mW | 1,384 mW |

Reading: a workload costs the same on every Kache-equipped tier, because HWTD wakes only the cores it needs; extra dies raise the ceiling, not the bill. Atom pays about 1.8× per ray for its memory.

### 1. Per-tier SoRT power by workload (replaces round 5 M3) (from `audio/round-9.md`)

> **Superseded in round 12:** SoRT round 5 adds two scenes. The worst of five is 121× (Atom 32×) with T7 + T8. The per-tier row is now 4.7 / 13.8 / 49.8 mW (Atom 10.9 / 41.4 / 167). See FIGURES.md. The table below is kept as the round 9 record.

| Tier (dies) | Path capacity per block | V1 reference 6,144 | 24,576 | 100,000 | 400,000 | 1,000,000 |
|---|---|---|---|---|---|---|
| Core 500 (×1) | 768,000 | **4.6 mW** | 13.5 | 48.6 | 188 | — |
| Atom / Atom Ultra (×2, no Kache Kore) | 442,000 | **9.9 mW** | 37.6 | 149 | 592 | — |
| Core i500 / Core Ultra (×2) | 1.54 M | 4.6 | 13.5 | 48.6 | 188 | 469 |
| Xeon / X9 (×4) | 3.07 M | 4.6 | 13.5 | 48.6 | 188 | 469 |

- HWTD wakes only the cores a workload needs. A small scene costs the same on every Kache tier, and the extra dies stay power-cut.
- Round 5 (76×) gave 6.0 / 19 / 75 mW. This round gives 4.6 / 13.5 / 48.6 mW.
- Without T7, the worst scene drops to ~59× and the V1 reference scene costs ~7.1 mW.
- SoRT S6 clustering 1,024 sources down to ~256 voices adds ~25% ray energy (SoRT's estimate, measured in their round 5).
- V1 check: the 2.67 ms block and the tiers ×1/×2/×4 are unchanged. Only the energy per path moves.

### SoRT: throughput and power (from `audio/FIGURES.md`)

| Item | V1 | V2 (latest) | Round |
|---|---|---|---|
| Ray-paths per block per die, Core 500 | 6,144 | **743,000** (~121×, worst of five scenes, SoRT round 5 with T7 SAH tree + T8 foliage volumes, both bake-time only); 80× (492k) without T8, 59× without T7; ~134× lane cap | 12 |
| Atom package (2 dies) | 12,288 | **393,000** (~32× per die, worst of five, T7 + T8 + wavefront); 11× without T8 | 12 |
| Xeon / X9 (4 dies) | 24,576 | **2.97 M** | 12 |
| Ray-paths behind every IR (8-frame history), Core 500 / X9 | 49,152 / 196,608 | **5.9 M / 23.8 M** | 12 |
| Sources (SoRT S6), Core 500 / 2-die / X9 | 64 / 128 / 256 | **1,024 / 2,048 / 4,096**; clustering to 256 voices adds 18–34% ray energy (SoRT round 5, measured) | 2, 12 |
| Whole-SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Core 500); 10.9 mW (Atom); 5.8 / 27 mW without T8 | 12 |
| Energy per ray-path | 51 nJ | **~1.6 nJ** (scaled to 121×) | 12 |
| SoRT peak per die | 210 mW TE | **346 mW** (TE + DU + BDU + IRA) | SoRT r2 |
| Whole audio chain, reference scene | — | **≈46 mW** (SoRT + Klangkerne); Klangkerne joint table 42–48 mW, 49–55 with S7 late paths (+6.8) | 3, 8 |
| Per-tier SoRT power, 6,144 / 24,576 / 100k paths | — | **4.7 / 13.8 / 49.8 mW** (Kache tiers, 121×); Atom 10.9 / 41.4 / 167 mW | 12 |
| X9 inter-die IR merge, 16 listeners | — | **2.95 GB/s, 1.2 mW** | 4 |
| Dispatch imbalance (static hash) | — | **0.8–3.1%** (2σ) | 4 |
| Ray coherence sorting | — | **always on for Atom; HWTD's choice elsewhere** | 5 |

### 2. SoRT V2 at a glance (from `audio/REPORT.md`)

| | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Ray-paths per block, Core 500 die | 6,144 | **743,000 (~121×)** | worst of five scenes, SoRT measured locality + T7 + T8 |
| Atom package / Xeon X9 | 12,288 / 24,576 | **393,000 / 2.97 M** | Atom 32× per die (no Kache Kore) |
| Ray-paths behind every IR (8-frame history) | 49,152 | **5.9 M** (X9 23.8 M) | |
| Sources per die | 64 | **1,024**, clustered to 256 voices (+18–34% ray energy, measured) | SoRT S6 |
| SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Atom 10.9 mW) | itemised model, R12b |
| Energy per ray-path | 51 nJ | **~1.6 nJ** | |
| SoRT peak per die | 210 mW TE | 346 mW, all blocks at full rate (HWTD keeps the coincident sum under V1's 412 mW) | joint power table |
| Whole audio chain, reference scene | — | **≈46 mW** (42–48; 49–55 with S7 late paths) | Klangkerne joint table |
| Full-RT motion-to-ear | 6.4 ms (Klangkerne 6.5) | **6.5 ms default** · 5.1 ms short block · **4.4 ms Race** | |
| Head turn to ear, wired | 6.4 ms | **≈1.3 ms physical, ≈0 perceived** · **≈0.36 ms** Stream profile | Klangkerne K16/R6/R8 |
| Delay-tap resolution | — | **1/64 sample (0.11 mm)** | |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)**, halls to ~29,000 m³ | |
| UTD diffraction per die | 2.4 M/s | **256 M/s, up to 3rd order** | |
| Ambisonics | not stated | **7th order (64 ch)** on every tier | |
| Material LUT | "8 KB" | **1 KB** (2 KB with transmission); V1 arithmetic error logged | |
| Bit-exact across tiers | "behaves identically" | **Tier-Invariant: up to 303k paths, +23 µW** | |
| Scene file (.ablx) | 14–60 MB | **6.1–26 MB** (~33 B per triangle) | |
| Streamed scenes | whole scene in bLLC | **neighbourhood resident (15 rooms; 3.8 on Atom) + Horizon Tail** | §4 |
| Moving geometry | refit; destruction stale "until the next bake" | movers cost 14–17% of the gain; **doors and destruction become portal toggles**, landing next block | SoRT round 7 |

Without T8 (foliage as volumes) the worst scene (forest) gives 80× (Atom 11×). Without T7 (SAH tree) the worst scene gives 59×. Both are bake-time only, and their cost was measured in §5.

---

### Review answers (moved from `audio/REPORT.md` §9b)

> **Rejected premise.** The Atom paragraph below says Atom misses go to ZAM. V1 Atom has LPDDR6X only. The rev 3 Atom figures are in [V2-REPORT.md](V2-REPORT.md) §0 and §5.

**The reference-scene power, itemised** (Core 500 at 121×, mid values; `tools/pipeline_model.py`, REPORT section):

| Line | Core 500 | Atom |
|---|---|---|
| Traversal | 1.77 mW | 6.56 mW |
| Resolvers (distance, material, Doppler, directivity, HOA) | 0.12 | 0.12 |
| Diffraction (DU) + IR assembly + binaural fork | 0.11 | 0.11 |
| Clock and control overhead (30% of dynamic) | 0.60 | 2.04 |
| Leakage, one core awake | 1.35 | 1.35 |
| Always-on control + SRAM | 0.70 | 0.70 |
| **Total** | **4.65 mW** | **10.89 mW** |

The 5.4 mW figure doesn't appear in any current file. The chain went 5.6 mW (round 2, 85× estimate), then 6.0 mW (round 5, 76× measured), then 4.65 mW (round 12, 121×). Any value in between is from a superseded round.

**Why Atom draws ~11 mW against ~5–6 mW.** Every extra milliwatt is traversal. Atom has no Kache Kore, so node fetches that miss its 1 MB store go to ZAM. A step costs about 68 pJ there, against 18 pJ on a Kache tier (32× locality against 121×). Resolvers, DU, IRA, leakage and the always-on share are identical. Atom is still 11× under V1's 118 mW.

**Teleport worst case** (listener jumps to an unloaded zone, no warning):

| t | Event |
|---|---|
| 0 | Teleport. The previous IR keeps playing, so there is no gap. |
| 50 µs | The listener's own room (271 KB) is refilled from ZAM. |
| 0.76 ms | The whole 4 MB S5 store is refilled (Atom's 1 MB store: 0.19 ms). |
| 2.67 ms | The first new IR lands on time: **zero missed blocks**. |
| 21 ms | The 8-frame IR history is full again. In block 1 the energy noise is ×2.8 (1 of 8 frames). |

Far rooms sound right from the first block, because every zone's 64 B reverb prior stays resident. The title's best practice is to call `acxZonePin()` before a scripted teleport. Zones that are on SSD rather than in ZAM are the title's streaming job, as in V1.

**Bake +1.6%, shown.** Rooms scene: 12.28 s SAH ÷ 192 rooms = 64 ms per room. Against V1's ~4 s per zone, 64 ms ÷ 4,000 ms = **1.6%**. Measured against the median-split tree it replaces (30.5 ms per room), T7's extra is 33.5 ms, or **0.8%**. Full table in §5 and `tools/bake/t7t8.out`.

### Sonoral V2 in figures (moved from `audio/sonoral-v2-summary.md`; superseded by V2-REPORT.md)

| | V1 | V2 |
|---|---|---|
| Ray-paths per block, Core 500 die | 6,144 | **743,000 (~121×)** |
| Atom package / Xeon X9 | 12,288 / 24,576 | **393,000 / 2.97 M** |
| Sources per die | 64 | **1,024** (clustered to 256 voices) |
| SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Atom 10.9) |
| Energy per ray-path | 51 nJ | **~1.6 nJ** |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)** |
| Delay-tap resolution | — | **1/64 sample (0.11 mm)** |
| UTD evaluations per die | 2.4 M/s | **256 M/s, 3rd order** |
| HOA order | — | **7th** |
| Full-RT motion-to-ear | 6.4 ms | **6.4 ms default; 4.4 ms Race** |
| Head turn to ear, wired | 6.4 ms | **≈1.3 ms (≈0 perceived); ≈0.36 ms Stream profile** |
| Bit-exact on every tier | "behaves identically" | **Tier-Invariant: up to 303k paths, +23 µW** |
| Scene size (.ablx) | 14–60 MB | **6.1–26 MB** |

