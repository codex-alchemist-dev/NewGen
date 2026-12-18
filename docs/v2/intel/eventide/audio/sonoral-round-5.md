# Sonoral™ V2 round 5: measured locality, Atom, the power table

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 5 (Dec 17 2026).** Nothing here is Kept. Francis decides. R4 route and Atom A stay **favoured by Francis, proposed**. Figures from [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py) (round 5 section of the `.out`).

> **Superseded figures (round 14 read-back):** The 76× / 33× measured-locality figures (467,000 / 405,500 paths, 6.0 mW, invariant 312,000) are superseded by SoRT rounds 4–5: ~121× / 32× worst of five with T7 + T8, 743k / 393k paths, 4.7 mW, invariant 303k (round 12). M3 is replaced by round 9 and then round 12. Latest values are in [FIGURES.md](FIGURES.md).

**Logged.** Round 4 D4 (Deterministic Race in Tier-Invariant mode, free Race elsewhere) was accepted by the coordinator on Dec 17 and sent to Klangkerne as the fixed IR-swap answer. The guard-band caveat stays in D4.

## M1. Measured locality replaces the 85× estimate

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#m1-measured-locality-replaces-the-85-estimate-from-audiosonoral-round-5md). Sonoral cites it; it does not model hardware.

## M2. Atom: the tier without Kache Kore

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#m2-atom-the-tier-without-kache-kore-from-audiosonoral-round-5md). Sonoral cites it; it does not model hardware.

## M3. Per-tier power table (SoRT only, mid values, measured locality)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#m3-per-tier-power-table-sort-only-mid-values-measured-locality-from-audiosonoral-round-5md). Sonoral cites it; it does not model hardware.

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
