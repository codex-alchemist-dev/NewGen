# "Every SKU tells one story": headline vs own spec table, all 107 SKUs

Research only, not V2; numbers only. Script: `skus/sku-story-check.py.txt`, run over the committed pages `Intel/Eventide/SKU/*/index.html` (main e240fba).

**Headline** = the subtitle ("…NN MB Cache, up to X GHz (Y GHz HyperBOOST)"), the suffix and TOPS badges, and the four hero stats (Max Turbo, Physical Cores, NPU AI TOPS, Total Cache). Each was compared with the same page's spec table.

## Checks that pass on all 107 (no mismatches)

- Hero Max Turbo = the highest "Base / Max Turbo" row = the subtitle's "up to" clock.
- Subtitle HyperBOOST = the "UHP V8 HyperBOOST (peak)" row, wherever both appear.
- Hero Physical Cores = Total Physical Cores = the sum of the class rows.
- The TOPS badge = the hero NPU AI TOPS.
- Subtitle cache = the page's L3 row (compute-tile L3 if present, else LP Island L3).

## Mismatches only

| # | Mismatch | SKUs | Already logged? |
|---|---|---|---|
| SS-1 | **"Total Cache" hero counts L3 only.** The hero "~N MB" and the "Total SRAM Cache (approx.)" row are the L3 sum (model `totalSRAM = l3Total + l3LPIsland`). They leave out the L0/L1/L2 that the same page totals in "Total L0 / L1 / L2 (approx.)". Examples: X9-599HKX hero ~56 MB vs L0–L3 ~472 MB; I9 ~12 vs ~98 MB; U9 ~20 vs ~103 MB; X7 ~32 vs ~268 MB; A3 ~8 vs ~10 MB. | **all 107** | New |
| SS-2 | **Subtitle cache ≠ hero cache.** The subtitle prints compute-tile L3 only; the hero adds LP Island L3: U-line 12 vs 20 MB, X7 24 vs 32, X9 48 vs 56. | 26 (20 U + 6 X) | L13 logged for X9 only; this extends it to 26 |
| SS-3 | **HyperBOOST in the headline of a locked part.** The subtitle prints "(N GHz HyperBOOST)" while the table says "Overclocking: No — locked multiplier". Affected: 16 i500 (H/HX/F/T), 16 Ultra (U/H/HX/V), X7-577HX, X9-597HX. | 34 | DN-4 (adds: it's in the headline, not just the table) |
| SS-4 | **"NPU" TOPS on parts with no NPU.** Core i500 badges "4/5 TOPS AI (NPU)" and hero "NPU AI TOPS 4–5", but the table has no NPU (HNPU 0, LPNPU 0). The number is the GNA alone. | 20 (all i500) | AI-5 context; the headline wording is new |

## Readings (nothing decided)

- **SS-1:** the label could say "L3 + L4" (what the number counts). Or the hero could count all SRAM, which makes it 2–8× bigger, an Extend in V1's favour (X9: ~472 MB + 4 GB).
- **SS-2:** one cache definition for both headline places.
- **SS-3:** V8 is TD-scheduled, so a locked part might still burst. The headline and the Overclocking row would then need one sentence saying V8 isn't overclocking (DN-4 reading).
- **SS-4:** "GNA" or "AI accelerator" instead of "NPU" on i500.

Net: every headline number is generated from the same model as its table, so the 5 core checks pass on all 107 pages. The 4 mismatches are all definitions (what "Total Cache", "Cache" and "NPU" count, and whether a locked part shows V8), not arithmetic.
