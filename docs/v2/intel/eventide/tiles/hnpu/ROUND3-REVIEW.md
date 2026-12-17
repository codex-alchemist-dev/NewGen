# HNPU — round 3 review answers (coordinator challenges, Dec 17)

Status: PROPOSED, docs only. Answers five review challenges and the memory-energy question. Corrections are written back into ROUND2.md where they change a figure.

## 1. Kache-resident models: what it costs the other tiles

The check: 2,000 tok/s on 8B needs 4 TB/s out of Kache at INT2 (2 GB per token), or 8 TB/s at INT4 (4 GB, all of V1's "over 4,000 MB" Kache). Kache bandwidth is still unset in V1 and V2. The only merged figure is about 10 TB/s of total fabric demand on Kache (floorplan analysis). A 4 TB/s HNPU stream is about 40% of that, so it would squeeze the GPU, 2D Kanvas and Display.

Proposal, replacing the unconditional round-2 claim:
- **Default: an HWTD-pinned 1.6 GB slice** for a 3B model. Llama 3.2 3B at INT4 (3.2B parameters, about 1.6 GB) at a 4 TB/s Kache read gives **about 2,500 tok/s**, and leaves about 2.4 GB of Kache for everyone else.
- **8B INT2 (2 GB) in Kache only when the GPU is asleep.** HWTD grants it when Druid and the E-series GPU are off and the display is idle (refresh-on-demand). At 4 TB/s that is **about 2,000 tok/s**.
- **8B INT4 never lives in Kache.** It would take the whole cache. It decodes from ZAM at about 250 tok/s (1 TB/s port).
- **Eviction policy.** HWTD owns the pin. The pinned slice is the first thing evicted when the GPU, 2D Kanvas or Display asks for capacity, and the HNPU falls back to its ZAM port with no stall (the weights are still in ZAM). The HNPU read rate from Kache is capped at 4 TB/s whatever the slice size.

## 2. Sparsity: what backs the numbers

- **2:4 structured weight sparsity gives exactly 2×.** That is the only compute-TOPS multiplier: **256 dense → 512 effective TOPS**.
- **Round 2's "about 850 effective TOPS" is withdrawn.** It multiplied in a 1.67× activation-skip factor as if it added compute. It does not. In prefill (matrix-matrix), each token zeroes different activations, so whole MACs rarely drop out.
- **The activation-sparsity mechanism is TEAL** (Training-free Activation Sparsity in LLMs, ICLR 2025, [arXiv 2408.14690](https://arxiv.org/abs/2408.14690)). It thresholds hidden-state magnitudes at decode time. In the matrix-vector decode step, a zero activation means a whole weight column is never read, so it **cuts bytes, not MACs**.
- **Measured figures, from the TEAL abstract:** "40-50% model-wide sparsity with minimal performance degradation" across Llama-2, Llama-3 and Mistral, 7B to 70B; decode speed-ups "up to 1.53× and 1.8× at 40% and 50%". **The abstract gives no separate Llama 3.1 8B sparsity figure.** The per-model table in the paper body was not read for this round, so the 8B number is open.
- Result kept: Llama 3.1 8B INT4 decode at the 1 TB/s ZAM port, **about 250 → about 380 tok/s at 40%** (1.53×), about 450 at 50% (1.8×), if Llama 3.1 8B matches the family figures.

## 3. GNA at 8.7 mm² against the HNPU at 7.1 mm²

They are not swapped. `tiles_x9.json` gives:
- HNPU: 22 mm² of MAC logic at an N3B anchor, plus 32 MB SRAM, on **04A** (85× logic density vs 22 nm).
- GNA: 8 mm² of "accelerator" logic at an N3B anchor, plus 2 MB SRAM, on **14A-E** (14× logic density).
- The node explains the flip. 04A shrinks the HNPU's 22 mm² to about 3.4 mm²; 14A-E shrinks the GNA's 8 mm² only to about 7.4 mm².
- **The model does not include my proposed CIM.** It is a plain accelerator plus SRAM.
- The real question is the input: 8 mm² of N3B-equivalent logic is over a third of the HNPU's logic budget, for a 45 mW engine. Proposed to the coordinator: cut the GNA input to about 1–2 mm² N3B-equivalent (GNA tile about 1.5–2.7 mm² on 14A-E), or keep 8.7 mm² and fill it with the CIM macros. The floorplan is on hold, so this is noted, not re-run.

## 4. Clocks and TOPS on each node's own V/f curve (corrected)

The first version of this section anchored both tiles at "0.6 GHz at 0.2 V". That was a rough review challenge, not a model output, and it put the HNPU on 06E's curve. Both are fixed here. Model: f ∝ (V − Vt)^α ÷ V, α = 1.3; energy per op ∝ V².

**HNPU on 04A** (04A ELECTRICAL.md: Vt 0.15 V, α 1.3, anchored at 6 GHz at 0.5 V). The GHz column is the 04A node's logic clock at that rail. The HNPU array clock is set by its own pipeline and is not stated in V1, so only the ratio is used. TOPS are anchored at V1's 256 at 0.45 V and about 7 W.

| Rail | 04A node clock | HNPU TOPS (INT2) | HNPU power | TOPS/W |
|---|---|---|---|---|
| 0.50 V (04A top of normal range) | 6.00 GHz | **282** | 9.5 W | 30 |
| 0.45 V | 5.46 GHz | **256 (V1)** | 7.0 W | 37 |
| 0.35 V | 4.14 GHz | 194 | 3.2 W | 60 |
| 0.30 V | 3.32 GHz | 156 | 1.9 W | 82 |
| 0.25 V (04A floor) | 2.35 GHz | **110** | 0.93 W | **118** |

- 282 TOPS at 0.5 V and about 9.5 W sits inside V1's "~12–14 W turbo". The coordinator accepts it as an improvement over V1's 256 peak if it holds.

**LPNPU on 06E** (coordinator's 06E model: Vt 0.12 V, α 1.3, anchored at 2 GHz at 0.30 V). TOPS anchored at V1's 88 at 0.45 V and 1.4 W.

| Rail | 06E node clock | LPNPU TOPS | LPNPU power | TOPS/W |
|---|---|---|---|---|
| 0.45 V | 2.93 GHz | **88 (V1)** | 1.4 W | 63 |
| 0.30 V | 2.00 GHz | 60 | 0.42 W | 141 |
| 0.25 V | **1.57 GHz** | 47 | 0.23 W | 204 |
| 0.20 V (06E floor) | **1.05 GHz** | **31** | **0.10 W** | **318** |

- The 06E ratios are the same as in the first version (same Vt and α); only the absolute clocks change. The HNPU ratios change because 04A's Vt is 0.15 V: at 0.25 V the HNPU gives 110 TOPS, not 137.
- TOPS/W at each rail is unchanged, since energy per op depends only on V².

## 5. Speculative decode: LPNPU drafts, HNPU verifies (over-engineered, PROPOSED)

- **Draft:** a 160M-parameter draft model at INT4 (80 MB) on the LPNPU, read from an HWTD-pinned Kache slice at 0.5 TB/s: about 6,250 draft tokens/s. Compute is about 2 TOPS of the LPNPU's 88.
- **Verify:** the HNPU checks k drafted tokens in one 8B INT4 weight pass (4 GB at 1 TB/s = 4 ms).
- Tokens per pass = (1 − a^(k+1)) ÷ (1 − a), where a is the draft acceptance rate.

| Acceptance a | k | Tokens per pass | Sequential | Pipelined (LPNPU drafts during verify) |
|---|---|---|---|---|
| 0.6 | 5 | 2.38 | 497 tok/s | 596 tok/s |
| 0.7 | 5 | 2.94 | 613 tok/s | **735 tok/s** |
| 0.8 | 6 | 3.95 | 797 tok/s | 988 tok/s |

- Baseline 250 tok/s, so about **2.4–4×**. Source for a = 0.6–0.8 (added in round 4): Leviathan et al., "Fast Inference from Transformers via Speculative Decoding" (ICML 2023, [arXiv 2211.17192](https://arxiv.org/abs/2211.17192)), Table 2, measured on T5-XXL (11B) English-to-German: T5-small (60M) draft a = 0.75 at temperature 0 and 0.62 at temperature 1; T5-base a = 0.80; T5-large a = 0.82. These are T5 translation pairs, not Llama 3.1 8B. No measured a for a 160M draft against Llama 3.1 8B was found, so this table stays an estimate. The Llama-measured path is in ROUND4-SPECULATION.md.
- **Flag:** this gives the LPNPU a fourth job beside V1's three. It does not remove the always-on role (HWTD only lends LPNPU cores while the system is awake and a model is running), but it is a role addition for Francis to judge. Round 2's self-speculative option (HNPU alone, about 750 tok/s) needs no LPNPU and gives a similar result.

## 6. Is ZAM power inside the HNPU energy figure? (coordinator, 21:37 UTC)

**No.** V1's "~6–8 W sustained" and the ~35 TOPS/W are the HNPU tile alone. ZAM's per-bit energy is ZAM's own budget, and it already includes the controller, base die and FOveros link.

System energy at 250 tok/s, Llama 3.1 8B INT4, 1 TB/s from ZAM:

| Part | At 0.57 pJ/bit (ZAM rated) | At 1.2 pJ/bit (decided) |
|---|---|---|
| ZAM read (32 Gbit per token) | 4.6 W | 9.6 W |
| Scratchpad staging (write + read, 0.1 pJ/bit assumed) | 0.8 W | 0.8 W |
| HNPU compute (about 4 of 256 TOPS) | 0.1 W | 0.1 W |
| HNPU static (assumed) | 0.3 W | 0.3 W |
| **Total** | **5.8 W** | **10.8 W** |
| **System tokens per joule** | **about 43 tok/J** | **about 23 tok/J** |

Memory is about 80–90% of decode energy. The levers that matter are fewer bytes per token (INT2, TEAL, speculation) and in-stack decode (ZAM Z4), not more HNPU TOPS.
