# The V1 SKU naming story: how the 107 names are built and how well they carry the product

This is the companion to the core, GPU and TD story files, in the same Backed / Backed with a reading / Extend format. It is research only, not V2. Sources: `skus/skus.md` §1 and §3 (generator constants), overview suffix reference, family pages. Real-Intel references are general knowledge unless linked.

## The scheme

`<Line><Series>-5<Series><n><Suffix>`, e.g. **X9-599HKX** = Core Xeon 500, series 9, flagship slot, unlocked mobile with the high GPU count. There are six line letters (C, I, U, X, A, P) and the brand strings "Intel® Core™ 9", "Core™ i9", "Core™ Ultra 9", "Core™ Xeon® 9", "Atom™ 9" and "Atom™ Ultra 9".

| Pitch / rule | Numbers | Status |
|---|---|---|
| One pattern for all 107 SKUs | Every SKU code parses with the same rule, and the generator builds every field from (line, series, suffix) | **Backed** (byte-identical regeneration) |
| Suffix letters follow real Intel | H, HX, HK, U, V, F and T are all real Intel suffixes. HK was used on mobile i7/i9 (e.g. i9-8950HK), V on Lunar Lake (e.g. Core Ultra 7 258V), F/T on desktop | **Backed** (it reads as a real Intel lineup) |
| Suffix = power + clock bin | tdpMult 0.30 (V) → 1.00 (HKX); clockMult 0.86 (T) → 1.02 (DXXL) | **Backed**: one knob per suffix, applied the same way on every line |
| "X" = higher GPU count | HX/HKX carry Elementalist tiles; on X9, HX/HKX have 4 tiles and HK has 2 | **Backed with a reading**: the overview reads "HX Mobile with higher end GPU", the generator labels it "High-Performance Mobile". Both hold on X-line SKUs. |
| Phone suffixes DX / L / XL | DX = 2 Killer S1 ("Two radios. One phone."); L/XL = RAM ×1.5/×2 | **Backed**: a new axis (radio, RAM) that real Intel naming never had, and V1 uses it consistently |
| "Core Xeon" brand | Joins two real Intel brands into one product line | **Backed** as a V1 invention: Xeon-class core counts in a mobile package |
| Series digit 3/5/7/9 | Matches real Core 3/5/7/9 | **Backed** |

## Extend openings

1. **Standalone "X" suffix.** The overview lists "X Higher end GPU", but no SKU uses a bare X (skus.md §3). It could stay as a family-wide meaning of the letter, or name a SKU.
2. **Core Ultra HKX.** No U-line HKX exists, so the top Ultra name ("Unlocked mobile with higher end GPU") is never used on Ultra (PW-1). One U9 HKX would give the flagship laptop line its own halo name.
3. **Foldable naming.** The family pages say "P7 7-core foldable", but the model's foldable is P9-599HF (3+6) (H5). A single foldable story (HF suffix vs P7 tier) would make the name carry it.
4. **Locked SKUs that print V8.** 34 locked SKUs print a V8 HyperBOOST clock (DN-4). The suffix (K = unlocked) already says who gets V8, so the name could carry the rule.
