# TOP-10 #7 · Which Atom / Atom Ultra core counts are real? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `Family/Atom500/`, `Family/AtomUltra500/`, overview Atom suffix legend, SKU model (TIER_TABLE A/P rows, SUFFIX_TABLE HF), the 49 A/P SKU pages. Related: Q25, H5, M7.

## 1. The short version

The two family pages and the SKU model describe different phone chips. The family pages cap UHE at 2 and put the foldable on **P7 (7 cores, 2+5)**. The model gives A9 3 UHE, P9 4 UHE, and puts the foldable on **P9-599HF (9 cores, 3+6)**, which the overview's suffix legend also says. P7 in the model is a 10-core part.

## 2. Side by side

| Tier | Family page | SKU model (UHE + LPE) | Druid (model) | Match? |
|---|---|---|---|---|
| A3 | "LPE-only — no UHE cores at all" | 0 + 6 | D310 / 7 | Yes |
| A5 | 0–2 UHE + 6–8 LPE | 1 + 6 | D330 / 10 | Yes |
| A7 | 0–2 UHE + 6–8 LPE | 2 + 6 | D360 / 12 | Yes |
| A9 | 0–2 UHE + 6–8 LPE | **3 + 5** | D390 / 14 | No (3 UHE, 5 LPE both outside the stated ranges) |
| P3 | 2 UHE + 5–8 LPE | 2 + 5 (7 cores) | D330 / 7 | Yes, and this is the model's only 7-core P part |
| P5 | 2 UHE + 5–8 LPE | 2 + 6 | D360 / 10 | Yes |
| P7 | "dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables" | **2 + 8 (10 cores)**, no foldable suffix | D390 / 12 | No |
| P9 | 2 UHE + 5–8 LPE | **4 + 6** (10 cores) | D390 / 14 | No (4 UHE) |
| P9-599HF | (not on family page) | **3 + 6 (9 cores), foldable** | D390 / 14 | Overview legend agrees with model |

## 3. What V1 says (verbatim)

**Atom 500 family:** "0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)"; "A3 is LPE-only — no UHE cores at all, the floor of the whole Atom stack"; "2.6-4.0 GHz clock ladder (A3→A9)"; "BionzXR + QuickSync ISP camera pipeline".

**Atom Ultra 500 family:** "2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)"; "P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables"; hero stat "7 cores on P7 (foldable)"; "Bigger Arc® Druid class than Atom 500".

**Overview suffix legend:** "HF Foldable — 9-core 3+6 (Atom Ultra 9 only)".

**SKU model comment (HF):** "the foldable-tuned Atom Ultra 9. coreOverride drops one prime core (3 UHE + 6 LPE = 9 cores, vs the 10-core P9 flagship's 4+6), trading peak multi-core throughput for the thinner sustained thermal envelope a folding chassis needs".

## 4. Related side findings

- **"Bigger Druid class" holds by name, not by cores.** At each tier the P part's Druid has the same core count as the A part one tier up in name: A3 D310/7 vs P3 D330/7, A5 D330/10 vs P5 D360/10, A7 D360/12 vs P7 D390/12, and A9 = P9 = D390/14. (Same name-vs-cores split as in brief H1.)
- **BionzXR on Atom 500.** The family page lists "BionzXR + QuickSync ISP camera pipeline"; the A SKU pages say "QuickSync BionzXR Cores: Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only" and "Integrated Media Engine: QuickSync BionzXR, 0 cores".
- **A9 vs A7 total cores.** Both are 8 cores; A9 trades one LPE for a third UHE.

## 5. Readings V1 supports

1. **Family pages are the earlier draft, the model is the later one** (Backed with a reading). The overview legend (HF 3+6 on P9) and the model's detailed HF comment agree, and the model's P9 4+6 matches the "10-core P9 flagship" the comment names. The family pages' "P7 foldable" looks like the earlier plan.
2. **Two foldables** (Extend). P7 (7-core, family page) as a mid foldable and P9-599HF (9-core, model) as the flagship foldable. Real phone makers sell foldables at two price points.
3. **Ranges are "typical", not limits** (Backed with a reading). "0–2 UHE" could be read as the common range with A9 as the step-up; the same reading doesn't cover P9's 4 UHE against "2× Lunar Eclipse".

## 6. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. Model canon** | A9 3+5, P9 4+6, foldable = P9-599HF 3+6. Family pages' UHE ranges and the "P7 foldable" line change. |
| **B. Family-page canon** | UHE capped at 2 in both families; P7 becomes the 7-core foldable; HF moves to P7 or goes; A9 and P9 core counts change on 13 SKUs. |
| **C. Two foldables** | Keep P9-599HF and add a P7 foldable (2+5); widen the family-page ranges to match the model. |

Druid naming and BionzXR-on-Atom need a matching call either way.

## 7. Related

- families/ (family matrix), INCONSISTENCIES.md H5, M7; brief H1 (Druid name vs core count).
