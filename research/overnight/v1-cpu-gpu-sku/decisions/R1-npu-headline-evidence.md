# Runner-up 1 · NPU headline (256 / 344 / 352 TOPS) and Core Ultra NPUs. Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: overview AI sections, `Tile/HNPU/`, `Tile/LPNPU/`, `Family/CoreUltra500/`, SKU model + all 107 SKU pages ("Peak Throughput", "Integrated NPU", hero stat "NPU AI TOPS"). Related: Q23, Q28, M20, H10, AI-6.

## 1. The short version

V1 uses three NPU totals: **256** (HNPU alone, hero "256 TOPS NPU"), **344** (HNPU 256 + LPNPU 88, "ALWAYS-ON 344 TOPS COMBINED") and **352** (the X9 SKU hero stat, which adds GNA's 8). Only the X7/X9 HKX parts reach the full 256-TOPS HNPU. Core Ultra, whose family page says "HNPU up to 256 TOPS", tops out at 237, and its LPNPU is 20–32 TOPS instead of 88.

## 2. What V1 says (verbatim)

- Overview: "256 TOPS NPU"; "HNPU + LPNPU 344 TOPS TOTAL"; "ALWAYS-ON 344 TOPS COMBINED"; "the HNPU delivers 256 TOPS with full INT2 through FP32 precision coverage and 32 MB of …"; "The LPNPU (88 TOPS, <1 …"; AFFINITY Unleashed "HNPU + LPNPU Full 344 TOPS", Performance "HNPU Full 256 TOPS".
- HNPU tile: "256 TOPS Peak Throughput"; "344 TOPS w/ LPNPU"; **"256 TOPS (INT2); 180 TOPS (INT4); 64 TOPS (FP16)"**.
- LPNPU tile: "88 TOPS Peak"; "344 TOPS Combined".
- Core Ultra family: "256T HNPU AI"; "HNPU up to 256 TOPS + LPNPU always-on".

## 3. What the SKUs print

| Family | HNPU "Peak Throughput" | LPNPU | Hero "NPU AI TOPS" (HNPU + LPNPU + GNA) |
|---|---|---|---|
| Core Xeon (X7, X9) | 224 / 237 / 256 (HX / HK / HKX) | 88 | 320 / 333 / **352** |
| Core Ultra U9 | 166–237 | **32** | 205–276 |
| Core Ultra U7 | 135–192 | 28 | 169–226 |
| Core Ultra U5 | 104–148 | 24 | 134–178 |
| Core Ultra U3 | 62–89 | 20 | 87–114 |
| Core 500 (C) | 16–36 | 88 | 108–129 |
| Core i500 (I) | none | none | 4–5 (GNA only, matches "No NPU") |
| Atom / Atom Ultra | (Peak row shows LPNPU 88) | 88 | 92–94 |

HNPU peak is binned by suffix clock (HKX 1.0 = 256).

## 4. Readings V1 supports

1. **Three numbers, three meanings** (Backed). 256 = HNPU; 344 = both NPUs; 352 = every AI block counted as NPU (adds GNA 8). They are consistent sums, not contradictions; the pages just never say which one is "the" headline.
2. **256 is the INT2 figure** (Backed with a reading). The HNPU tile gives 256 INT2 / 180 INT4 / 64 FP16. Real NPU TOPS (e.g. the 40-TOPS Copilot+ bar) are usually quoted at INT8, so a comparable INT8 figure would be lower than 180. Stating the precision next to the headline avoids the question.
3. **Core Ultra's LPNPU is a smaller LPNPU** (Backed with a reading). 20–32 TOPS on U vs 88 elsewhere reads as a cut-down LPNPU on a part that already has an HNPU; the family page's "LPNPU always-on" says nothing about size.
4. **Core Ultra at full HNPU** (Extend). A Core Ultra HKX (see brief Q5) would land on the HKX bin and reach 256, matching the family page's "up to 256".

## 5. Points that need a call

- Which number is the headline: 256, 344 or 352?
- State precision on the headline (INT2/INT4/INT8)?
- Core Ultra: should any U SKU reach 256 (only possible on an HKX bin), or does the family page say "up to 237"?
- LPNPU size on Core Ultra: 88 like every other family, or 20–32?

## 6. Options (not a ruling)

| Option | What it means |
|---|---|
| **A. 344 everywhere** | Headline = HNPU + LPNPU; GNA listed separately; X9 hero becomes 344. |
| **B. 352 "total AI"** | Keep the SKU sum; overview "344" lines become 352 or say "NPU-only". |
| **C. 256 with precision** | Headline is the HNPU alone, e.g. "256 TOPS INT2 / 180 INT4". |
| **D. Core Ultra fix** | Pick one: LPNPU 88 on U, or family page says LPNPU "up to 32"; HNPU "up to 237" or add a U HKX. |
