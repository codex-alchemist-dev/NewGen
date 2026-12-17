# HNPU — round 5: speculative-decoding acceptance on quantised targets

Status: PROPOSED, docs only. Coordinator (round 4 accepted): grounded line INT4 at 782 tok/s; stretch INT2 + 2:4 at about 2,000 tok/s. This round looks for measured acceptance on quantised targets, sets a τ-degradation band, and restates tok/s and tok/J at τ = 4, 5 and 6.23.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- Stretch "up to about 1,700 tok/s" → about 2,000 tok/s (`ROUND6-MATCHED-DRAFT.md`).
- INT4 rows are valid as W4A8; W4A16 runs at the FP16 rate (`ROUND7-70B-TTFT.md` §0).

## 1. What was found

**"Speculative Decoding Meets Quantization: Compatibility Evaluation and Hierarchical Framework Design"** ([arXiv 2505.22179](https://arxiv.org/abs/2505.22179)):
- Evaluates EAGLE-2 on FP16, W8A8, W4A16 (4-bit weights, 16-bit activations) and W4A8 targets, including Llama-3-8B and Llama-3-70B.
- Text: τ falls only slightly under quantisation, with "W4A16 and W8A8 exhibiting nearly no degradation". The per-precision values are in its Figures 2 and 3, which the fetched page did not give as numbers. W4A8 degrades more; no number read.
- Measured τ for EAGLE-2 on W4A16 Llama-3-70B (Table 2), by draft depth d, averaged over six tasks: d=3: 3.25; d=4: 3.57; d=5: 3.73; d=6: **3.81** (trees of 24–48 tokens). No FP16 row in that table.
- Its main finding matches round 4: on 4-bit targets, verifying a tree costs much more time than one token, so "the memory benefits from 4-bit weight quantization are diminished by the computational load from speculative decoding". Their fix is a small intermediate model that turns tree drafts into sequence drafts: **2.78×** on 4-bit Llama-3-70B (A100), 1.31× over EAGLE-2.

**"Outlier-Preserved Quantization for Speculative Decoding"** ([arXiv 2612.16478](https://arxiv.org/abs/2612.16478)): about quantised **drafts**, not targets. It reports that draft quantisation can lower acceptance; mean accepted tokens 5.76 → 6.48 with its method on a 7B→70B pair. Not usable for target-side degradation.

**Not found:** any measured τ for INT2 targets, or for 2:4-pruned targets, under speculative decoding.

## 2. τ-degradation band (from FP16 EAGLE-3 τ = 6.23 on Llama 3.1 8B)

| Target precision | Band | Basis |
|---|---|---|
| INT4 weights, 16-bit activations (W4A16) | **0–5% loss**, τ about 5.9–6.2 | measured as "nearly no degradation" (2505.22179). The 5% is my reading of "nearly", not a number from the paper |
| INT4 + 2:4 | 5–20%, τ about 5.0–5.9 | assumed: pruning error adds to quantisation. No measurement found |
| INT2, with or without 2:4 | 15–35%, τ about 4.0–5.3 | assumed. No measurement found. INT2 itself costs model quality, which lowers agreement with the draft |

These bands set the rows below: τ = 6.23 is FP16-measured; τ = 5 and τ = 4 cover the quantised bands.

## 3. Restated, Llama 3.1 8B, ZAM 1 TB/s, EAGLE-3 tree (60 tokens, depth 8)

Energy now includes the draft: the EAGLE head's 8 steps read about 1.4 GB from Kache per pass (0.2 pJ/bit assumed) with the HNPU busy during drafting. ZAM at the rated 0.57 pJ/bit; HNPU at about 7 W while computing plus 0.3 W static.

| Setup | Pass | τ = 4 | τ = 5 | τ = 6.23 | System power |
|---|---|---|---|---|---|
| **INT4 dense (grounded line)** | 8.0 ms | 502 tok/s, 51 tok/J | 627 tok/s, 64 tok/J | **782 tok/s, 79 tok/J** | 9.9 W |
| INT4 + 2:4 | 4.2 ms | 962, 86 | 1,202, 108 | 1,498, 135 | 11.1 W |
| INT2 dense | 5.7 ms | 701, 75 | 876, 94 | 1,092, 117 | 9.3 W |
| **INT2 + 2:4 (stretch)** | 3.0 ms | 1,321, 120 | 1,651, 149 | **2,057, 186** | 11.1 W |

Reading with the bands:
- **Grounded line, INT4 dense:** τ 5.9–6.2 → **about 740–780 tok/s, 75–79 tok/J.**
- **Stretch, INT2 + 2:4:** τ 4.0–5.3 → **about 1,320–1,750 tok/s, 120–160 tok/J.** The "about 2,000" stretch holds only if INT2 + 2:4 keeps FP16 acceptance, which nothing measured supports. Proposed stretch wording: **"up to about 1,700 tok/s"**.
- Baseline without speculation: 250 tok/s, about 43 tok/J.

Correction: round 4 gave about 220 tok/J for INT2 + 2:4. Adding the draft's Kache reads and HNPU draft time gives **186 tok/J** at τ 6.23.

System power of 9–11 W is HNPU plus ZAM plus Kache. The HNPU alone runs about 7–7.5 W, inside V1's "~6–8 W sustained".

## 4. Next lever (from the same paper)
The hierarchical draft (tree → sequence through a small intermediate model) is aimed exactly at the compute-bound verify on 4-bit targets. On the HNPU it would cut the 60-token verify to a short sequence and could lift the INT4 dense line toward the INT4 + 2:4 figures. Not modelled; no τ for it on Llama 3.1 8B was read.
