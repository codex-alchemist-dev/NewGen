# Per-core cache vs real cores (all 5 V1 classes)

Research only, not V2; numbers only. V1 sizes are from `cpu/08-cache-ladders.md` §1 (generator = CPU pages).

Real references:
- Lion Cove: L0 data 48 KB, a new 192 KB L1, L2 up to 3 MB per core ([Chips and Cheese, Lion Cove preview](https://chipsandcheese.com/2024/06/03/intels-lion-cove-architecture-preview)). R26.
- PTL Darkmont LP-E: 4 MB L2 per 4-core cluster (R20).
- Zen 5: 48 KB L1D, 1 MB L2 per core (general knowledge, not fetched).

## Per core (cluster caches divided by cores in the cluster)

| Class | V1 L0 | V1 L1 | V1 L2 per core | Real anchor | V1 ÷ real (L2) |
|---|---|---|---|---|---|
| UHP Solar Eclipse | 96 KB | 256 KB | 4 MB | Lion Cove 48 / 192 KB / 3 MB | **1.33×** (L0 2×, L1 1.33×) |
| DP Sunset Cove | 128 KB | 256 KB | 6 MB | Lion Cove | **2.0×** (L0 2.7×, L1 1.33×) |
| UHE Lunar Eclipse | 48 KB | 128 KB | 3 MB | Lion Cove | **1.0×** (L0 1×, L1 0.67×) |
| SPE Venusmont | 24 KB (cluster) | 128 KB / 9 = ~14 KB | 2 MB / 9 = **0.22 MB** | Darkmont 4 MB / 4 = 1 MB | **0.22×** |
| LPE Darkmont | — | 128 KB / 4 = 32 KB | 1 MB / 4 = **0.25 MB** | PTL LP-E 4 MB / 4 = 1 MB | **0.25×** |

## Readings (Backed / Extend; nothing decided)

- **UHP and DP: Backed.** Both are above Lion Cove at every level, and DP's 6 MB L2 is 2× real ("largest on-chip" holds). UHE at parity with Lion Cove matches its "PTL P-core parity" pitch.
- **SPE: Extend (density trade).** 0.22 MB of L2 per core is ~4.5× less than a real Darkmont E-core's share. V1's "Nine cores fit where one used to stand" pitch explains the trade, but the "full-width AVX-512" workloads (`cpu/10`) are the ones that want L2. Real precedent supports ≥1 MB per core, i.e. ~9 MB per 9-core cluster, or 4× the cluster L2.
- **LPE: Extend.** V1 Darkmont LPE has 1 MB per 4-core cluster. That is the figure V1 *believes* PTL LP-E has; it shows "1 MB / 4-core" in its comparison column, and the real figure is 4 MB (CA-4, R20). So V1's LPE is 4× below the very part it claims to beat. Matching real PTL (4 MB per cluster) makes "same class as the PTL E-core" hold on cache too.
- **L3 context:** CA-1 already logs that the 12 MB Compute Tile L3 is below the summed L2; the 4 GB Kache Kore is V1's capacity tier.

Mismatches only: SPE L2 per core 0.22× real (CC-1, Extend); LPE L2 0.25× real PTL LP-E (CC-2, Extend; ties to CA-4/R20).
