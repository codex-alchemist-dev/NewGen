# Round 90: hot-Kache IGZO refresh vs C1's KV bandwidth

Proposed research, not decided. Francis decides. A = assumption. Script: hot_refresh_c1.py/.out.

## Setup
- C1 (deep/C1-context-engine-deep-dive.md): placing KV in the Kache gain-cell tiers gives 2.05× (8B @128k), assuming Kache ≥10 TB/s. Kache bandwidth is on no V1 page; floorplan budgets ~10 TB/s. The evicted 8B context uses 0.84 GB of ~12 GB of IGZO.
- Refresh and scrub periods come from round 88's temperature bins. A: 10-30 ns per row refresh, 512-1,024 bits per row, 256 KB-1 MB subarrays.
- Unhidden worst case: every subarray-busy slot and every scrub byte blocks a KV read one for one.

## Results (12 GB)
| Case | Subarrays busy refreshing | Scrub traffic | C1 2.05×, unhidden worst |
|---|---|---|---|
| 85 °C bin (spec cell) | 0.06-1.4 % | 19 GB/s (0.19 %) | 2.02× |
| 95 °C bin (spec cell) | 0.1-2.5 % | 32 GB/s (0.32 %) | 1.99× |
| 95 °C, 100 s cell (Ea 0.55) | 1.1-27 % | 317 GB/s (3.2 %) | 1.43× |
| 95 °C, 100 s cell (Ea 0.7) | 3.6-85 % | 1.1 TB/s (11 %) | collapses |

## What it means
1. **With round 88's cell requirement (≥~1,000 s at 25 °C, Ea ≤~0.55 eV), C1 loses at most ~3 % (2.05× → ≥1.99×) even with no hiding.**
2. **A hiding rule takes that to ~0 (proposed).** C1's KV fills only ~7 % of the IGZO room, so ~93 % of subarrays can refresh whenever they like. For the KV subarrays, the refresh engine reads the C1 engine's page schedule and refreshes each one just after its per-token read. A decode reads every live KV page once per token, every ~0.1-0.7 ms (1,500-10,500 tok/s), which is well inside a 20-35 ms bin. This is the gain-cell version of DRAM refresh-access parallelisation. A read that lands on an open refresh also counts as that row's refresh, because a 2T0C read plus write-back is a refresh.
3. **Weak cells would break C1 under load**, down to 1.43× or worse at 95 °C. This is a second, independent reason for the round 88 cell requirement, alongside the 2-12 W of power.
4. The scrub also follows round 87's idle-slot rule, so it competes with nothing at the spec-cell periods.

## Edits
- None outside this round. Q17c already carries the cell requirement. This round adds a performance reason, noted in the appendix and the README. Ranking unchanged (C1's 2.05× holds).
