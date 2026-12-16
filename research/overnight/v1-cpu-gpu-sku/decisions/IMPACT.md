# What each option touches: SKU counts (research only, no rulings)

Counted from the SKU model (`buildModel` on all 107 codes) and the SKU page rows. "Touches" = the SKU's spec rows would change under that option. Overview/family/architecture page text is listed separately. Counting script: `IMPACT.js.txt` (read-only `require` of the model; it never runs the generator).

| Brief | Option | SKUs touched | Other V1 text touched |
|---|---|---|---|
| H1 GPU lineup | A. Overview canon | 3 Elementalist (U3-535HX, U5-555HX, U7-575HX) + Druid renames/recounts on up to 78 (D330/D360 on 50, D310 on 19, 12-core D390 on 9) | none |
| | B. SKU canon | 0 | 9 overview GPU cards (E/D), tier tags |
| | C/D. Two families / renumber | 3 (names only) | overview naming note |
| #2 Docked vs undocked | A. Per-context sheets | all 107 get context rows; 10 Elementalist SKUs carry the big differences; 12 have a dock column | AFFINITY already matches |
| | B. Docked-peak | 107 get a one-line "peak needs dock" note | none |
| | C. Undocked-sustained | 10 Elementalist SKUs' totals change | E1080 card, Elementalist page headlines |
| | DK-1 fix | 2 (X7-577HX, X9-597HX: multi-tile, no dock) | none |
| #3 Xeon | A. Mobile only | 6 (socket, UPI, scalability, thermal rows) | none |
| | B/C. Add socketed | +6 new codes (B) or 6 changed (C) | family page |
| | D. Workstation only | 6 | family tagline, AFFINITY battery line |
| #4 i500 | A. CPU-less always-on block | 20 (TD classes, wake, HDR rows) | family page wording |
| | B. Truly classic | 20 (+ Druid row on 16 non-F) | family page, Druid lithography row |
| | C. Small LP Island | 20 gain a tile; 12 laptop SKUs gain a battery mode | family page |
| #5 Unleashed + GPU | A. Core Ultra HKX | +4 new codes (or +2 for U7/U9 only) | suffix legend already fits |
| | B. Explain | 0 | one line on the Core Ultra family page |
| | C. Unlock HX GPU parts | 4 (U3–U9 HX) | none |
| | D. Dock-rated Unleashed | 12 dock rows reworded | AFFINITY Docked line |
| #6 ST lead | A. Name both | 0 | Solar Eclipse + Sunset Cove pages |
| | B. Raise UHP clock | 46 (every SKU with UHP; turbo row) | Solar Eclipse page |
| | C. Raise UHP IPC | 0 SKU rows (IPC isn't a SKU row) | Solar Eclipse page, overview chart |
| | D. DP as ST lead | 0 | Sunset Cove + overview |
| #7 Atom counts | A. Model canon | 0 | 2 family pages |
| | B. Family canon | 13 (A9 ×6, P9 ×7 incl. HF) + 6 P7 | legend HF line |
| | C. Two foldables | +1 new code (P7 foldable) | family pages' ranges |
| #8 V8 scope | A. K-only, 8 UHP only | 39 rows drop V8 (46 − 7 kept) | Solar Eclipse page |
| | B. K-only, scaled | 34 locked rows drop V8; 5 unlocked <8-UHP rows reworded (V4/V6/twin) | Solar Eclipse page |
| | C. Every Compute-Tile part, dock-gated | 46 reworded ("Unleashed only" → dock) | Solar Eclipse V8 section |
| #9 Wi-Fi | A. Wi-Fi 8 + BT 6.3 | 99 (every Killer S1 SKU) | Killer S1 tile page |
| | B. Keep Wi-Fi 7 | 0 | none |
| | C. Split by tier | Xeon 6 + Core Ultra 20 + Atom Ultra DX family (12) ≈ 38 | Killer S1 tile page |
| #10 Kache | A. 4 GB everywhere | 45 (of the 58 with Kache, those below 4 GB) | none |
| | B. Ladder, "up to 4 GB" | 8 (X7 ×3 raised to 4 GB; one of U5/U7 ×5 moved off 3 GB) | ~6 overview "4 GB" lines → "up to" |
| R1 NPU | A. 344 everywhere | hero "NPU AI TOPS" stat on every SKU that adds GNA into it (the X9-599HKX 352 is the headline case) | none |
| | D. Core Ultra LPNPU 88 | 20 | none |

Notes
- Counts are of SKU pages that would need a different row, not effort.
- Druid counts in H1 include the 4 F SKUs that name a Druid with 0 cores.
- Bluetooth version rows were not counted separately; the BT figure is on the Killer S1 tile, not as a numbered SKU row.
