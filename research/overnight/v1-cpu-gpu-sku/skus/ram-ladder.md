# RAM / ZAM / DDR6 ladder per tier and suffix (V1, main e240fba)

Research only, not V2; this file gives numbers only. Source: `buildModel()` over all 107 SKUs (fields `zamMaxCapacityGB` / `ddr6MaxGB` / `zamBandwidthGBs`). For Atom and Atom Ultra, the "ZAM" field holds LPDDR6X capacity, and their pages don't print the bandwidth (ME-2). Already logged and not repeated: H2 (2/3/4 TB X9 total), ME-1…ME-4, families (e) (Atom "8-24 GB" vs SKUs to 48).

| Tier | On-package capacity, GB (by suffix) | DDR6 max | Bandwidth GB/s (by suffix) |
|---|---|---|---|
| C3 / C5 / C7 / C9 | 32 / 40 / 56 / 72 (ZAM, all suffixes) | — | U 3,713 · H 4,125 · V 3,575 |
| I3–I9 | none (no ZAM) | 256 on every tier | — |
| U3 / U5 / U7 / U9 | 64 / 128 / 256 / 512 (ZAM) | 1,024 on every tier | U 3,713 · H 4,125 · HX 4,813 · HK 5,088 · V 3,575 |
| X7 / X9 | 1,024 / 2,048 (ZAM) | 1,024 | HX 4,813 · HK 5,088 · HKX 5,500 |
| A3 / A5 / A7 / A9 | base 8 / 12 / 16 / 24; L 1.5×, XL 2× (to 48) | — | (U 3,713 · V 3,575, not printed) |
| P3 / P5 / P7 / P9 | base 12 / 16 / 20 / 28; L 1.57–1.67×, XL 2× (to 56) | — | (not printed) |

## Findings

- **RM-1 (data).** Capacity scales with tier; bandwidth scales only with suffix. C3-533U (32 GB ZAM) and U9-593U (512 GB ZAM) both get 3,713 GB/s, and X9-597HX (2 TB) gets the same 4,813 GB/s as U3-535HX (64 GB). If ZAM bandwidth comes from stack count (real ZAM is per-stack), more capacity would normally mean more bandwidth. This extends ME-4 / GD-5 and is a data point for the coordinator.
- **RM-2 (Low).** DDR6 expansion is flat within each family: 256 GB on every Core i500 (I3-F to I9-HK) and 1 TB on every Core Ultra (U3-V to U9-HK). Core Ultra's 1 TB equals Xeon's 1 TB, so the Xeon ceiling comes from ZAM only.
- **RM-3 (Backed).** Core i500's 256 GB DDR6 matches what a 4-slot 2026 desktop board takes (4 × 64 GB). That's a "classic tier" number that holds up.
- **RM-4 (data).** Atom Ultra tops out at 56 GB of LPDDR6X (P9 HXL/DXXL). This feeds PR-7: the Atom Ultra price includes on-package RAM.
- **RM-5 (Low).** The Atom RAM-tier suffixes multiply a base (L ≈ 1.5×, XL = 2×). Atom Ultra's L factor varies by tier (P3 20/12 = 1.67×, P9 44/28 = 1.57×), so "L" isn't one fixed step across the phone line.
