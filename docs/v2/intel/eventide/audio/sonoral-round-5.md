# Sonoral™ V2 round 5: measured locality, Atom, the power table

**Status: Proposed, round 5 (Dec 17 2026).** Nothing here is Kept. Francis decides. R4 route and Atom A stay **favoured by Francis, proposed**. Figures from [`tools/sonoral_model.py`](tools/sonoral_model.py) (round 5 section of the `.out`).

> **Superseded figures (round 14 read-back):** The 76× / 33× measured-locality figures (467,000 / 405,500 paths, 6.0 mW, invariant 312,000) are superseded by SoRT rounds 4–5: ~121× / 32× worst of five with T7 + T8, 743k / 393k paths, 4.7 mW, invariant 303k (round 12). M3 is replaced by round 9 and then round 12. Latest values are in [FIGURES.md](FIGURES.md).

**Logged.** Round 4 D4 (Deterministic Race in Tier-Invariant mode, free Race elsewhere) was accepted by the coordinator on Dec 17 and sent to Klangkerne as the fixed IR-swap answer. The guard-band caveat stays in D4.

## M1. Measured locality replaces the 85× estimate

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

## M2. Atom: the tier without Kache Kore

- **The problem (V1).** "The acoustic BLAS lives in shared bLLC (Kache Kore)", but Atom has none. On V1's own design Atom's BLAS sits in LPDDR and reaches only ~0.8× V1's stated rate (SoRT round 2).
- **Pipeline answer (with SoRT's Atom A).** The 1 MB node store holds the listener's room and its neighbours. Ray coherence sorting is **always on** on Atom, because the gain without it falls from 33× to 6.4–8.5×. Misses go to LPDDR.
- **Figures.** Effective step energy on Atom is about **66 pJ** (LPDDR misses), so the V1 reference scene costs about **10.6 mW** on Atom against 6.0 mW on Core 500. An Atom package (2 dies) runs 405,500 ray-paths per block.
- **V1 check.** Same features on Atom (feature-uniform); fewer rays per die (quantity-scaled). The store is a second local cache on Atom too, so it carries the same "One cache. One exception." flag as S5.

## M3. Per-tier power table (SoRT only, mid values, measured locality)

Workloads per block. Klangkerne's figures are separate (its round 3: raw ≈31 mW, full ray-traced 42–57 mW plus drive; idle ≤1.8 mW for the tile).

| Tier | Idle | V1 reference (6,144 paths) | 256 sources × 32 × 3 (24,576) | 100,000 paths | SoRT peak |
|---|---|---|---|---|---|
| Core 500 (1 die) | leakage only, gated by HWTD | **6.0 mW** | 19 mW | 75 mW | 346 mW |
| Atom / Atom Ultra (2 dies) | gated | **10.6 mW** | 38 mW | 150 mW | 692 mW |
| Core i500 / Core Ultra (2 dies) | gated | 6.0 mW | 19 mW | 75 mW | 692 mW |
| Xeon / X9 (4 dies) | gated | 6.0 mW | 19 mW | 75 mW | 1,384 mW |

Reading: a workload costs the same on every Kache-equipped tier, because HWTD wakes only the cores it needs; extra dies raise the ceiling, not the bill. Atom pays about 1.8× per ray for its memory.

## M4. Tier-Invariant ceiling moves to Atom

Round 3 took Core 500 as the lowest tier. With measured locality, **Atom is lower**: 405,500 paths per package against Core 500's 467,000.

- Largest invariant budget: 77% of 405,500 = **312,000 ray-paths per block** (was 400,000).
- Deterministic Race K at that budget, computed on Atom: trace 2.05 ms → **K = 2** (5.7 ms fixed). Budgets up to about 200,000 paths on Atom keep K = 1 (4.4 ms).
- AcoustX's `ACX_BUDGET_TIER_C` becomes `ACX_BUDGET_TIER_LOWEST` (acoustx-round-5.md X27).

## Open questions (round 5)

- **Q11. Settled (coordinator, Dec 17).** Not a new Francis question: the SoRT thread already proposes it. Ray sorting is **always on for Atom, HWTD's choice elsewhere**.

## Sources

- SoRT V2 (PR 476): round-2-energy.md §7–9, locality-trace.md (measured hits, 76×, Atom A 33×).
- Klangkerne V2 (PR 475): round 3 power roll-up.
