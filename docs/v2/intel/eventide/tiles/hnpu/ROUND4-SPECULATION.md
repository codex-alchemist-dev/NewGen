# HNPU — round 4: Llama 3.1 8B decode past 1,000 tok/s

Status: PROPOSED, docs only. Asked for by the coordinator: push 8B decode past 1,000 tok/s with tree speculation and draft heads, and source the acceptance rates.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- 220 tok/J → 186 tok/J once draft energy is counted (`ROUND5-QUANT-ACCEPTANCE.md`).
- INT4 782 tok/s → about 665–745 tok/s with the INT4 rate read as W4A8 (`ROUND7-70B-TTFT.md` §0).
- Stretch → about 2,000 tok/s with matched heads and the adaptive tree (`ROUND6-MATCHED-DRAFT.md`).

## 1. Sources for acceptance

| Source | Target | Draft | Measured | Setting |
|---|---|---|---|---|
| EAGLE-3 ([arXiv 2503.01840](https://arxiv.org/abs/2503.01840), Table 1) | **Llama 3.1 8B Instruct** | EAGLE-3 head (one decoder layer, trained with training-time test) | **τ = 6.23 tokens per pass (mean)**; MT-bench 6.13, HumanEval 6.74, GSM8K 6.23, Alpaca 6.70, CNN/DM 5.34. Speed-up 4.44× mean on GPU | temperature 0; tree depth 8, about 60 draft tokens, 10 nodes expanded per step (EAGLE-2 settings with depth raised) |
| EAGLE-2 (same table) | Llama 3.1 8B Instruct | EAGLE-2 head | τ = 4.11 mean, 3.23× | depth 6, 60 draft tokens |
| Leviathan et al. ([arXiv 2211.17192](https://arxiv.org/abs/2211.17192), Table 2) | T5-XXL 11B, En→De | T5-small 60M / base / large | a = 0.75 (temp 0), 0.62 (temp 1) / 0.80 / 0.82 | separate small model, chain drafting |

τ is the average number of tokens accepted per target pass, the bonus token included. It already folds in the tree, so no a-to-τ conversion is needed for EAGLE.
- The Llama-measured EAGLE figures are at FP16. Quantised (INT4, INT2) and 2:4-pruned targets may accept fewer tokens; compatibility studies exist (for example [arXiv 2505.22179](https://arxiv.org/abs/2505.22179)) but were not read for this round. That is the main risk to every figure below.

## 2. Model

Time per verify pass = max(weight read time, verify compute time) + draft time.
- Weight read: the target model's weight bytes ÷ port bandwidth.
- Verify compute: 2 × 8B × 60 tree tokens = 0.96 TOP per pass, at 70% of the HNPU's peak for that precision.
- Draft: the EAGLE-3 head is about 0.35B parameters (one layer plus a reduced draft vocabulary; an estimate), 175 MB at INT4. That is too big for the 32 MB scratchpad, so it is read from an HWTD-pinned Kache slice at 4 TB/s: 44 µs per step × 8 steps, **about 0.35 ms**.
- Tokens/s = τ ÷ time per pass.

**Key finding: tree speculation makes 8B decode compute-bound on the HNPU.** A 60-token tree verify needs 0.96 TOP, which takes longer than reading the weights. This is where the HNPU's TOPS start to matter for decode.

## 3. Results, Llama 3.1 8B, EAGLE-3 mean τ = 6.23

| HNPU setting | Weight read | Verify compute | Pass | **tok/s** |
|---|---|---|---|---|
| Baseline, no speculation (round 2) | 4.0 ms | — | 4.0 ms | 250 |
| INT4 dense, ZAM 1 TB/s | 4.0 ms | 7.6 ms | 8.0 ms | 782 |
| INT4 + 2:4, ZAM 1 TB/s | 3.0 ms | 3.8 ms | 4.2 ms | **1,498** |
| INT2 dense, ZAM 1 TB/s | 2.0 ms | 5.4 ms | 5.7 ms | **1,092** |
| INT2 + 2:4, ZAM 1 TB/s | 2.0 ms | 2.7 ms | 3.0 ms | **2,057** |
| INT2 + 2:4, 0.5 V turbo (282 TOPS dense) | 2.0 ms | 2.4 ms | 2.8 ms | **2,240** |
| INT2 + 2:4, weights in Kache at 4 TB/s | 0.5 ms | 2.7 ms | 3.0 ms | 2,057 (no gain: compute-bound) |

By task (INT2 + 2:4, ZAM 1 TB/s): MT-bench 2,024, HumanEval 2,225, CNN/DM 1,763 tok/s.
With EAGLE-2 (τ 4.11) instead: 1,357 tok/s on the same setting.
Cross-check from the paper's own GPU speed-up alone: 250 tok/s × 4.44 = **1,110 tok/s**, also past 1,000. The paper's GPU ratio of compute to bandwidth (H100) is higher than the HNPU's, so the HNPU needs 2:4 or INT2 to keep the verify cost down, as the table shows.

## 4. Energy

INT2 + 2:4 at 2,057 tok/s:
- HNPU at about 88% busy, about 6.2 W.
- ZAM: 2 GB per 3.0 ms is 0.66 TB/s, about 3.0 W at the rated 0.57 pJ/bit.
- Total about 9.2 W, so **about 220 tokens per joule** (revised to about 186 tok/J in ROUND5-QUANT-ACCEPTANCE.md, which adds the Kache reads for drafting and HNPU power during the draft), against about 43 tok/J without speculation (ROUND3-REVIEW §6). Speculation spends cheap compute to avoid expensive weight reads.

## 5. Larger separate draft from Kache: not recommended

A separate Llama 3.2 1B draft (same tokenizer) at INT4 is about 0.6 GB. Read from Kache at 4 TB/s it costs 0.15 ms per draft token, so a 5-token chain costs 0.75 ms before the verify, and a chain accepts fewer tokens than a tree. No measured acceptance for Llama 3.2 1B drafting Llama 3.1 8B was found. The EAGLE-3 head gives a measured τ of 6.23 for 0.35 ms of drafting. The LPNPU-draft scheme from ROUND3-REVIEW §5 stays as an option for Francis, but EAGLE-3 heads on the HNPU are the recommended route past 1,000 tok/s, and they need no fourth LPNPU role.

## 6. Open
- Acceptance on INT4 and INT2, 2:4-pruned targets (FP16 τ used).
- The EAGLE-3 head size on Llama 3.1 8B (0.35B estimated).
- A smaller tree (16–32 tokens) would cut verify compute but lower τ. No measured τ-versus-tree-size curve for EAGLE-3 on Llama 3.1 8B was read.
