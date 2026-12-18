# SoRT V2 round 3: past 87×, and closing the Atom shortfall

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **Proposed, awaiting Francis.** Measured with `tools/locality/trace3.c` on the same 192-room scene as the locality trace (2.22 M triangles, BVH8 15.5 MB), plus a coarse proxy of the same scene (4× fewer triangles, 0.55 M, BVH8 3.8 MB). 198,000 paths per block, 3 bounces, first block is warm-up. Raw output: `tools/locality/round3.out`. Energy: compressed 40 B leaf blocks (R4+), L0 0.02 / S5 0.05 / bLLC 0.4 / DRAM 4 pJ/bit, 6 pJ logic per node visit, 210 mW TE per die. All gains are × V1's stated 6,144 ray-paths per block per die.

## New techniques measured

| # | Technique | V1 check | Precedent |
|---|---|---|---|
| T1 | **Morton + direction-bin sort.** Rays sorted by a Morton code of their origin (0.5 m grid) and 64 octahedral direction bins, instead of round 2's room + octant + 16 azimuth bins. | New. V1 has no ray sorting. | Garanzha & Loop, "Fast Ray Sorting and Breadth-First Packet Traversal" (2010); Pharr et al., "Rendering Complex Scenes with Memory-Coherent Ray Tracing" (SIGGRAPH 1997); RTU5 V2 ray/hit sorting unit (kept) |
| T2 | **Wavefront tracing.** All rays of bounce 1 are traced, then all of bounce 2, and so on, with a fresh sort before each bounce. Secondary rays are then sorted by where they start, not by which path they belong to. | New. V1 says nothing about trace order. | Laine, Karras, Aila, "Megakernels Considered Harmful: Wavefront Path Tracing on GPUs" (HPG 2013) |
| T3 | **Bounce LOD.** Direct and first-order paths trace the V1 proxy (250:1). Bounces 2 and later trace a 4× coarser proxy of the same scene. | **Keeps V1's 250:1 for everything the listener hears in detail.** V1's BDU "forks direct + first-order early reflections only", so higher orders never reach the binaural stage. Adds a second, coarser proxy, which the bake tool emits alongside `.ablx`. | Schissler, Mehra, Manocha (SIGGRAPH 2014): simplified geometry for high-order and diffuse paths |
| T4 | **All-coarse proxy** (Atom B, 1,000:1-class) | **Changes V1's "decimates the graphics mesh 250:1". Francis's call.** | — |
| T5 | 8-triangle leaves | New. Neutral to V1. | Common in GPU BVHs |
| T6 | 64 KB L0 per lane | Extends R4+. | — |

## Results

| Config | R4 hits L0 / S5 / bLLC | R4 gain | Steps/s needed (R4) | Atom hits L0 / store / DRAM | Atom gain |
|---|---|---|---|---|---|
| Unsorted (reference) | 66.3 / 33.5 / 0.27 | 71× | 7.5 G | 59.6 / 33.8 / 6.57 | 9× |
| A. Round-2 sort, path at a time | 80.6 / 18.9 / 0.45 | 79× | 8.2 G | 80.6 / 18.3 / 1.05 | 37× |
| B. **T1** Morton + 64 direction bins | 86.7 / 12.9 / 0.43 | 83× | 8.7 G | 86.7 / 12.2 / 1.08 | 38× |
| C. **T2** wavefront, round-2 sort | 89.0 / 10.7 / 0.34 | 86× | 9.0 G | 89.0 / 9.4 / 1.54 | 31× |
| D. T1 + T2 | 91.0 / 8.6 / 0.33 | 87× | 9.1 G | 91.1 / 7.3 / 1.60 | 30× |
| E. D + **T3** bounce LOD | 94.8 / 4.6 / 0.54 | **92×** | 9.1 G | 94.9 / 4.3 / 0.79 | 48× |
| G. D + T5 8-tri leaves | 93.1 / 6.9 / 0.06 | 89× | 8.7 G | 93.1 / 5.8 / 1.08 | 37× |
| H. D + T6 64 KB L0 | 93.4 / 6.3 / 0.33 | 89× | 9.3 G | 93.4 / 5.0 / 1.60 | 30× |
| **I. E + 64 KB L0** | 96.6 / 2.9 / 0.54 | **94×** | 9.3 G | 96.7 / 2.5 / 0.79 | 48× |
| F. D + T4 all coarse | 95.5 / 4.5 / 0.03 | 100× | 9.7 G | 95.5 / 4.1 / 0.46 | 62× |
| J. F + 64 KB L0 | 97.2 / 2.8 / 0.03 | **102×** | 9.8 G | 97.2 / 2.3 / 0.46 | 63× |
| **K. T1 + T3, path at a time** (Atom best without T4) | 90.0 / 9.6 / 0.45 | 89× | — | 89.9 / 9.1 / 0.92 | **43×** (4.3 G steps/s) |
| L. T1 + T4, path at a time | 93.1 / 6.8 / 0.03 | 98× | — | 93.1 / 6.6 / 0.24 | **75×** (7.2 G steps/s) |

## What this says

1. **Past 87× without breaking any further V1 rule: ~94× (config I).** T1 + T2 + T3 + 64 KB L0 on top of R4+. It needs 9.3 G steps/s, which is **36 slow lanes** (36 × 0.26 G). Past this point the logic, not memory, is the largest energy term (~270 pJ of ~1,000 pJ per path).
2. **~100× needs T4** (an all-coarse proxy, config F/J). That changes V1's 250:1, so it is Francis's call.
3. **Wavefront (T2) helps R4 but hurts Atom.** Per-bounce sorting spreads secondary rays across the level, and Atom's 1 MB store thrashes (DRAM share 1.05% → 1.60%). So the trace order is a per-tier mode: **wavefront on Kache tiers, path at a time on Atom.** It is the same hardware either way; HWTD and the driver pick the mode.
4. **Atom shortfall closed.** V1's own design on Atom gives ~0.8× (v1-conflicts #10). V2 Atom with the 1 MB store, Morton sort and bounce LOD (config K) gives **~43×**, keeping V1's 250:1 for direct and first-order paths. It needs ~17 lanes. With T4 (Atom B), **~75×** at ~28 lanes.
5. **Phone power, the other way round.** At 43× efficiency, V1's own Atom ray budget (6,144 paths per cluster) costs about 210 / 43 ≈ **5 mW** of traversal per die instead of 210 mW (estimate). HWTD can give an Atom phone V1's acoustics at a few milliwatts, or more rays at V1's power.

## Recommended per tier (proposed)

| Tier | Config | Gain × V1 per die | Lanes | V1 rule changes |
|---|---|---|---|---|
| Core 500, Core i500, Core Ultra, Xeon (Kache Kore) | I: R4+ with T1, T2 (wavefront), T3 (bounce LOD), 64 KB L0 | ~94× | 36 | "One cache. One exception." (already favoured by Francis) |
| Atom 500, Atom Ultra 500 (no Kache Kore) | K: 1 MB store, T1, T3, path at a time | ~43× | ~17 (or 36 gated) | Same rule (Atom store, already favoured) |
| Option, any tier | add T4 all-coarse | ~100× (R4) / ~75× (Atom) | 38 / 28 | V1's 250:1. Francis's call |

Lane count stays feature-uniform: every die can carry 36 lanes, and HWTD wakes as many as the tier's memory can feed. That keeps V1's "same features, quantity-scaled" rule.

## Limits (flagged)

- **The coarse proxy here loses no shape:** the synthetic walls are flat, so coarser tessellation changes memory, not acoustics. A real coarse proxy loses shape, and T3/T4 accuracy needs a listening test or a reference comparison (e.g. against a high-order image-source or wave reference). T3 is the safer one, since only bounces 2 and later use the coarse proxy.
- The coarse proxy adds ~25% to BLAS memory (3.8 MB on 15.5 MB).
- Synthetic box rooms; clock replacement; energy per bit and 6 pJ logic remain estimates.
