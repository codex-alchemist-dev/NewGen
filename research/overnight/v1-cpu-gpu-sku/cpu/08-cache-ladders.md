# Cache ladders per SKU tier (V1, main e240fba)

Research only, not V2; this file gives numbers only. Sources: `scripts/eventide-sku-model.js` L15–L31 (per-core caches, `COMPUTE_TILE_L3_MB = 12`, `LP_ISLAND_L3_MB = 8`, Kache comment) and L288–L292, the TIER_TABLE `kacheGB`, and the CPU pages (`verbatim/CPU_*.txt`).

## 1. Per-core caches (generator = CPU pages)

| Class | L0 | L1 | L2 | L3 |
|---|---|---|---|---|
| UHP Solar Eclipse | 96 KB / core | 256 KB / core | 4 MB / core | 12 MB / Compute Tile |
| DP Sunset Cove | 128 KB / core | 256 KB / core | 6 MB / core ("largest on-chip") | 12 MB / Compute Tile |
| SPE Venusmont | 24 KB / core (cluster-shared) | 128 KB / 9-core cluster | 2 MB / 9-core cluster | 12 MB / Compute Tile |
| UHE Lunar Eclipse | 48 KB / core | 128 KB / core | 3 MB / core | 8 MB / LP Island |
| LPE Darkmont | — | 128 KB / 4-core cluster | 1 MB / 4-core cluster | 8 MB / LP Island |

These agree between the generator and the CPU pages. DM-7 (the tile-catalog says 24 MB L3) is the only cache-size conflict already logged.

## 2. Per tier: L2 summed per tile vs the fixed L3, plus Kache Kore

| Tier | Compute Tiles | L2 per Compute Tile (MB) | L3 per tile (MB) | L2 ÷ L3 | LP Island L2 (MB) | LP L3 (MB) | Kache Kore (GB) |
|---|---|---|---|---|---|---|---|
| C3 / C5 / C7 / C9 | 0 | — | — | — | 6.5 / 9.75 / 13 / 13.25 | 8 | 0.5 / 1 / 2 / 3 |
| I3 / I5 / I7 / I9 | 1 | 28 / 48 / 56 / 80 | 12 | 2.3–6.7 | — (no LP Island) | — | 1 / 2 / 3 / 4 |
| U3 / U5 / U7 / U9 | 1 | 22 / 32 / 42 / 64 | 12 | 1.8–5.3 | 13 | 8 | 2 / 3 / 3 / 4 |
| X7 | 2 | 84 | 12 | 7.0 | 52 | 8 | 3 |
| X9 | 4 | 84 | 12 | 7.0 | 52 | 8 | 4 |
| A3 / A5 / A7 / A9 | 0 | — | — | — | 1.5 / 4.5 / 7.5 / 10.25 | 8 | none |
| P3 / P5 / P7 / P9 | 0 | — | — | — | 7.25 / 7.5 / 8 / 13.5 | 8 | none |

X9-599HKX totals: L2 = 84 × 4 + 52 = 388 MB, L3 = 48 + 8 = 56 MB, Kache Kore 4 GB.

## Findings

- **CA-1 (data).** The Compute Tile L3 is fixed at 12 MB, so it's smaller than the summed L2 on every tile that has one: 1.8× (U3) up to 7× (X7/X9). The LP Island L3 is fixed at 8 MB whether it serves 2 cores (A3: L2 1.5 MB) or 32 (X7/X9: L2 52 MB, 6.5× the L3). In real PTL the L3 (18 MB) is larger than the 4 P-core L2 (12 MB). In V1 the 4 GB Kache Kore is the capacity tier, so a small non-inclusive L3 is a design choice that V1 never states. This is a data point for the coordinator, not a ruling.
- **CA-2 (Low).** Kache Kore isn't monotone across families. X7 (Xeon) has 3 GB, below U9 (Ultra) and I9 (i500) at 4 GB. Within Ultra, U5 = U7 = 3 GB. The generator comment only promises monotone within Ultra ("so the line scales monotonically and tops out at the same ceiling as the Xeon flagship"), and it does that. Core 500 C9 has 3 GB.
- **CA-3 (Low).** Core i500 gets 1–4 GB of Kache Kore even though the generator gives it no ZAM (DDR6 only). The SKU pages' DirectStorage card describes a DDR6 → ZAM → Kache path (ME-1). This extends M4 and ME-1.
- **CA-4 (Low).** The Darkmont page's comparison column for real PTL LP-E says "L1 cache: None" and "L2 cache: 1 MB / 4-core" (`verbatim/CPU_Darkmont.txt` L185–L191). Real PTL LP-E has a 4 MB cluster L2 ("doubled now to 4 MB"), and every Darkmont core has its own L1. See R20.
