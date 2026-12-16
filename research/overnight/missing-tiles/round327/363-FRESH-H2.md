# r327 — Freshness pass, rank 49: H2 (LPDDR6-PIM command support in the MC)

**Status:** extension. V2 keeps a fixed third memory controller for external DDR6 / LPDDR6X on every SKU (Francis Dec 16 23:11-23:15; memory/NOTES.md l.94 still asks which speed grades and CAMM modes it supports). No v2-docs line mentions LPDDR6-PIM; NOTES.md l.71 lists only ZAM-side PIM (Z3, C5). So H2 is still the external-RAM counterpart of C5. Proposed, Francis decides. No re-score (value 0.47).

## Trade-off first
H2 only helps SKUs whose main memory is external LPDDR6X, which in V1 means Atom / Atom Ultra (no ZAM) and Core i500 (DDR6, no ZAM). It needs PIM-aware command scheduling in the third controller and PIM-capable LPDDR6 parts from the OEM. If the OEM fits plain LPDDR6, nothing is gained, so the feature must degrade to normal LPDDR6 with no cost. The r140 estimate (Atom 8B decode 17-20 -> 34-82 tok/s) depends on PIM parts being present.

## What is new (2026)
- **JEDEC LPDDR6 roadmap preview (Apr 22 2026):** LPDDR6 extends into data centres (SOCAMM2 modules up to 512 GB) and processing-in-memory; the LPDDR6-PIM standard is described as nearing completion.
- **EE Times Japan (Jun 5 2026):** same status, "LPDDR6-PIM standard nearly complete". I found no report of final publication by Dec 2026, so the r140 wording ("nearing completion") stays correct.
- Samsung and SK hynix are jointly standardising LPDDR6-PIM (earlier TweakTown report), so there will be more than one supplier.
- v2-docs watch: new commit 4317751 "Elementalist V2 LOCKED (Francis)" (PR 330). GPU only, no tile impact. New watch base = 4317751.

## Effect on H2
Unchanged score. If the JEDEC standard publishes, confidence could rise from 0.7 to 0.8 (value about 0.53, still rank 49).

Sources: https://www.businesswire.com/news/home/20260422533176/en/ ; https://www.techpowerup.com/348441/jedec-previews-lpddr6-roadmap-512-gb-densities-and-socamm2-standard-in-development ; https://eetimes.itmedia.co.jp/ee/articles/2606/05/news079.html ; https://www.tweaktown.com/news/101983/sk-hynix-and-samsung-team-up-to-standardize-lpddr6-processing-in-memory-pim-for-on-device-ai/index.html ; origin/v2-docs eventide/memory/NOTES.md l.71, l.94 ; FRANCIS-DECISIONS.md (Elementalist lock, Dec 17 02:27 PH).
