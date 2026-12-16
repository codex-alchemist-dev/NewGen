# Price per capability, within each family (all 107 SKUs)

Research only, not V2; numbers only. Source: `skus/sku-matrix.csv`. GPU TFLOPS = Elementalist shaders × 2 × SKU boost, plus Druid cores × 256 × 2 × Druid boost. Sys TOPS = HNPU + LPNPU + GNA.

## Dominance check (the strongest result)

For every pair of SKUs in a family, I checked whether a pricier SKU is equal or worse on **all 21 capability columns** (cores, threads, shaders, GPU boost, GPU TOPS, Druid cores, Sys TOPS, ZAM/LPDDR GB, DDR6 GB, ZAM GB/s, Performance W, Unleashed W, UHP/UHE/LPE turbo, V8, Kache, IPU MP, BionzXR, displays, Killer S1).

- **0 dominated SKUs.** Every pricier part beats each cheaper sibling on at least one column.
- **0 SKUs with identical capability.** No two SKUs are the same part under two names.

This holds even for PR-5, the Atom Ultra price inversions, where the pricier P9 H/HL/HXL parts beat the cheaper P7 DX parts on UHE count and clocks. That is a **strength**: the 107-SKU stack has no redundant SKUs.

## Price per unit, by family

| Family | $ / core | $ / GPU FP32 TFLOP | $ / Sys TOPS |
|---|---|---|---|
| Core 500 | 42–50 | 29.8–32.7 (Druid only) | 1.8–3.3 |
| Core i500 | 28–51 | 33.6–50.5 (Druid only) | 61.5–102 (GNA only, SS-4) |
| Core Ultra 500 | 9–26 | **1.5**–56.5 | 2.2–5.0 |
| Core Xeon 500 | 21–30 | 4.2–9.8 | 16.0–27.1 |
| Atom 500 | 27–44 | 23.3–29.4 | 1.8–3.7 |
| Atom Ultra 500 | **70–99** | 59.2–112.8 | 5.8–10.6 |

## Readings (nothing decided)

- **Core Ultra HX is the cheapest GPU compute in the stack.** U9-595HX costs ~$1.5 per FP32 TFLOP, against $4.2–9.8 on Xeon for the same E1080 tile (PR-1 seen per TFLOP). An RTX 5090 at its $1,999 launch price is ~$19 per TFLOP (general knowledge, not fetched).
- **Atom Ultra is the most expensive per core in the stack** ($70–99 vs $9–51 elsewhere). This is the per-core view of PR-2 and PR-7: the on-package LPDDR6X and the 1.9× Ultra multiplier.
- **Core i500 pays the most per TOPS** because its "NPU" TOPS are the GNA alone (SS-4). That is a reading of the AI story, not a pricing error.

Mismatches only: none new. PR-1, PR-2 and PR-7 are confirmed on a per-unit basis.
