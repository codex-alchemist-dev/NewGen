# SKU names, model numbers and suffix rules: a consistency check of all 107 SKUs

This is research only, not V2. It builds on `skus/naming-story.md`, which covers the scheme and its Extend openings, and checks the rules mechanically across every SKU (a scratch extract of the generator output for all 107 SKUs; the same data as `skus/sku-matrix.csv`). Real-Intel references are general knowledge unless marked.

## What holds on all 107 (Backed)

- **One pattern.** Every code parses as `<Line><Series>-5<Series><slot><Suffix>`. The second digit always repeats the series (X9-**59**9, A3-**53**3), and the generation digit is always 5. There are 0 exceptions.
- **Processor Number matches the code** on all 107 (e.g. "Intel® Atom™ 3 533U" ↔ A3-533U).
- **Codes are unique**: 107 codes, no duplicates.
- **One Vertical Segment string per suffix.** All 18 suffixes map to exactly one vertical string each, on every line where they appear.
- **One ladder rule per line.** Inside each line the slot digit follows a fixed suffix order (see below), and it is the same in all four series. For example, U9's order U/H/HX/HK/V is the same in U3, U5 and U7.

## The slot digit is a suffix slot, not a rank

| Line | Slot 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| Atom (A) | U | V | UL | UXL | VL | VXL | — |
| Atom Ultra (P) | H | DX | HL | HXL | DXL | DXXL | HF (P9 only) |
| Core (C) | U | H | V | — | — | — | — |
| Core i (I) | H | HX | HK | F | T | — | — |
| Core Ultra (U) | U | H | HX | HK | V | — | — |
| Core Xeon (X) | — | — | — | — | HX | HK | HKX |

In real Intel numbering, a higher last digit inside a series usually means a better bin (e.g. Core Ultra 7 258V above 256V, general knowledge). V1's last digit instead names the suffix slot. Price and power inside a series often run against the digit:

| Series | Higher digit, lower part | Numbers |
|---|---|---|
| U9 | 597V is the cheapest and lowest-power U9; 596HK is below 595HX | V $516 / 14 W; HK $605 / 43 W vs HX $800 / 53 W |
| X9 | 598HK is below 597HX | $8,080 / 129 W vs $8,680 / 146 W (L21, TS-1) |
| A9 | 594V is below 593U | $312 vs $316 |
| P9 | 599HF is the cheapest P9 | $793 vs $820–994 |
| I9 | 596F and 597T cost the same as 593H | all $450 (turbo 61–122 W) |

**Reading (Backed with a reading).** The rule is consistent: the digit is the suffix's position on that line, applied the same way in every series. It only reads oddly to someone who expects Intel's "higher = better" convention.

## Findings

- **NC-1 (L): the same processor number appears under different brands.** Twelve number+suffix strings are shared by 28 SKUs. 533U, 553U, 573U and 593U are each used by Atom, Core *and* Core Ultra. 534H/554H/574H/594H are used by Core and Core Ultra. 533H/553H/573H/593H are used by Core i and Atom Ultra. The codes stay unique because of the line letter, and the brand word sits in the printed name ("Atom™ 3 533U" vs "Core™ Ultra 3 533U"). Real Intel avoids this between Core and Core Ultra (Core 7 150U vs Core Ultra 7 155U; general knowledge).
- **NC-2 (L): a suffix takes a different slot on different lines.** U is slot 3 on A, C and U. H is slot 3 on I and P but slot 4 on C and U. HX is slot 4 (I), 5 (U) or 7 (X). HK is 5 (I), 6 (U) or 8 (X). V is 4 (A), 5 (C) or 7 (U). So "…4H" and "…4HX" don't name the same kind of part across lines. Each line is internally consistent; only cross-line reading is affected.
- **NC-3 (L): the letter X carries three meanings.** In HX it means "High Performance" (and the higher GPU count on X-line, naming-story). In HKX it means "Xtreme". In UXL, VXL, HXL and DXXL it means extra RAM (XL = RAM ×2). So P-line HXL ("Mobile (H — Standard Power)") reads like an HX part but is an H part with more RAM. The vertical string also drops the L/XL meaning: HL and HXL print the plain H vertical.
- **NC-4 (L): some suffixes don't change the price.** Inside each Core 500 series, U, H and V sit within $2 of each other (e.g. C9 $407–409) even though H has ~1.5–1.8× the turbo watts. Inside each Core i500 series, H, HX, F and T are priced identically ($246/$314/$382/$450), with turbo spanning 2× (I9 61–122 W). Only HK adds +$60. These are generator price formulas, and price-per-capability found 0 dominated SKUs, so this is a naming/positioning observation only.
- **NC-5 (pointer)**: the open items already logged. These are the bare "X" suffix with no SKU and the missing "T" in the overview suffix list (L10), plus the foldable named P7 vs model P9-599HF (H5) and the locked SKUs that print V8 (DN-4).

## Extend openings

- **E-NC-a.** Rank inside each slot family instead of across suffixes, e.g. put HX above HK on Ultra/Xeon by number, or accept "slot = suffix" and say so in the suffix reference. Either way one sentence settles NC-2 and the "higher = better" expectation.
- **E-NC-b.** Give XL its own letter so that X keeps one or two meanings.
