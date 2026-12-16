# Round 278: freshness pass, top-10 item 9, A3+MF1 (lifecycle agents + idle-only in-field scan / NPU known-answer tests)

Research only. Newest source before this pass: Aug 2026 (r231). Reconciled in r258 as policy and idle-only tests on Francis's kept ageing monitors (30-year rule, no runtime cost).

## Search (Dec 16 2026)
- "silent data corruption in-field testing fleet 2026 Intel In-Field Scan AMD Meta Google paper" (standard).
- Nothing newer than Aug 2026. One source not cited before in this research: **Mitra, Banerjee, Dixon, Govindaraju, Hochschild, Liu, Parthasarathy, Ranganathan, "Silent Data Corruption by 10x Test Escapes Threatens Reliable Computing" (arXiv 2508.01786, Aug 2025; Stanford with Google authors)**. It states that defective compute chips escape manufacturing tests at "at least an order of magnitude more than industrial targets", and calls for in-field detection of defective chips. The abstract gives no rates.
- Other hits: Meta's 2022 SDC papers and a SemiEngineering overview, already in line with earlier rounds.

## Effect
- No re-score (already confidence 0.9, rank 9). The paper is added as a supporting "based on" line for MF1: manufacturing test alone misses ~10x more defective chips than targeted, which is why idle-only in-field tests are worth their HWTD scheduling.
- This fits the kept rule: tests run only when idle, so no runtime cost.

Sources: https://arxiv.org/abs/2508.01786v2 ; https://semiengineering.com/silent-data-errors-redefine-test-coverage-and-fleet-maintenance-strategies/
