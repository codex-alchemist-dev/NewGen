# V1 AI TOPS: which precision each number is in, and where they get added up

Sources: overview (`../verbatim/Overview.txt`), Tile/HNPU (page text, quoted), GPU/Elementalist, GPU/Druid, family pages, X9-599HKX SKU sheet, `scripts/eventide-sku-model.js`. Numbers only.

## Every headline TOPS figure and its stated precision

| Block | V1 figure | Precision stated? | Where |
|---|---|---|---|
| HNPU | 256 TOPS | **INT2** ("256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16)"; INT8 120T) | Tile/HNPU; model comment L322 "INT2 TOPS rating" |
| LPNPU | 88 TOPS, "<1.4W at full TOPS" | not stated | overview L509, L552, L1057–L1059 |
| GNA | 4–8 TOPS (per tier) | not stated | SKU sheets (X9 "8 TOPS") |
| Druid D390 XMX4E | ~553 TOPS | **INT4** ("~553 TOPS (D390, INT4)") | Druid L119 |
| Elementalist E1080 XMX5 | ~16,958 TOPS/tile; ~67,830 ×4 (overview); 67,584 (SKU, at 2.45 GHz) | **not stated**; XMX5 supports INT2, FP4, INT4, INT8, FP8, BF16, TF32, FP16; "sparse-activation skipping … up to 1.8×" | overview L752–L758; Elementalist L198–L239 |
| Lower E-series and D-series | E770 ~3,700 … D310 ~237 | not stated (scale with units × clock) | overview L828–L1005 |

## Where TOPS of different precisions are added together

- "344 TOPS COMBINED" / "Combined system TOPS reach 344 across both NPUs" (overview L1055, L1067; Unleashed "Full 344 TOPS" L1621) = HNPU 256 (INT2) + LPNPU 88 (unstated).
- SKU X9 badge "352 TOPS AI (NPU)" = 256 (INT2) + 88 + GNA 8. Model: `totalSystemTOPS = hnpuTOPS + lpnpuTOPS + gnaTOPS`.
- Core Ultra family "HNPU up to 256 TOPS" is the INT2 figure; SKU HNPU values scale it by `0.5 + 0.5·tdpMult`.

## Cross-block comparisons that follow from the stated precisions

- At INT4 the HNPU is 180 TOPS. The always-on Druid D390 is ~553 INT4 TOPS (≈3.1× the HNPU at the same precision), while the overview calls the HNPU "the primary high-throughput AI inference tile" (SKU HNPU section) and gives it the 256 headline.
- Druid's own comparison chart (L249–L278) already says "These TOPS are not the same silicon category … The bars are not like-for-like", and lists Snapdragon X2 Elite Extreme 80 TOPS and Strix ~50 TOPS next to D390's ~553.
- E1080 per-unit throughput (~9.63 TOPS/XMX5 unit at 2.5 GHz, see `gpu/00-arc-lineup.md`) has no stated precision. If it is INT2 like the HNPU headline, the INT4 figure would be lower; if it is INT4 like Druid, Elementalist vs Druid compares like-for-like. V1 doesn't say which.
- HNPU page internal: INT2 "achieves 4× the effective throughput of INT4 at the same silicon area", but its own table gives 256 / 180 = 1.42× (HN-1).
- Real-world: the HNPU's "+112% vs Lunar Lake 120 TOPS" compares against Lunar Lake's platform total; Lunar Lake NPU is 48 TOPS (R18). Vendor NPU TOPS (Intel, AMD, Qualcomm) are normally quoted at INT8. Microsoft's own Copilot+ "40 TOPS" requirement text checked in this session names no precision (Qualcomm one-pager), so the INT8 reading is common practice, not a sourced rule.

## Open questions (via coordinator)

1. What precision are the E-series and D-series XMX TOPS (other than D390's INT4)?
2. Should system "TOPS AI (NPU)" totals add INT2 HNPU TOPS to LPNPU/GNA TOPS, or quote one precision?
3. Copilot+ comparison ("256 TOPS = 6.4× minimum 40 TOPS requirement", Tile/HNPU) uses the INT2 figure. Read at INT8, the usual NPU convention, the HNPU table gives 120 TOPS (3×).

## NPU ladder per tier (generator TIER_TABLE, flagship-suffix values; SKU = × (0.5 + 0.5·tdpMult))

| Tier | HNPU | LPNPU | GNA |
|---|---|---|---|
| C3 / C5 / C7 / C9 | 24 / 32 / 40 / 48 | 88 | 4–5 |
| I3–I9 | 0 | 0 | 4–5 |
| U3 / U5 / U7 / U9 | 96 / 160 / 208 / 256 | **20 / 24 / 28 / 32** | 5–7 |
| X7 / X9 | 256 | 88 | 8 |
| A3–A9, P3–P9 | 0 | 88 | 4–6 |

- **AI-5 (Low).** The overview's HNPU card is subtitled "Neural Processing Unit · Intel 04A · Compute Tile" (L1027). Core 500 has no Compute Tile but carries an HNPU (24–48 TOPS flagship-suffix; "HNPU present in a low-power configuration", Family_Core500 L20). Either the HNPU isn't part of the Compute Tile, or Core 500's HNPU has no home. Atom's family page uses the second reading for Atom: "No HNPU — the 04A-node NPU complex has no home on this die".
- **AI-6 (Low, extends H10).** LPNPU is a fixed 88 TOPS block everywhere except Core Ultra, where the generator gives 20–32. Core 500 (fanless) and every phone get the full 88, more than the Core Ultra flagship laptop.
