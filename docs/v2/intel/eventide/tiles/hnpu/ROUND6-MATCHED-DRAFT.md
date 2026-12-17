# HNPU — round 6: target-matched draft heads and HWTD-adaptive trees

Status: PROPOSED, docs only. Accepted lines from round 5: grounded INT4 at about 780 tok/s; stretch "up to about 1,700 tok/s" (INT2 + 2:4). This round tries to make the stretch hold by (1) training the EAGLE heads on the INT2 + 2:4 model itself and (2) letting HWTD pick the tree size per prompt type.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- Grounded INT4 of about 780 tok/s → about 665–745 tok/s as W4A8 (`ROUND7-70B-TTFT.md` §0).

## 1. Target-matched draft training (PROPOSED)

The EAGLE head reads the target's own hidden features and predicts its next tokens. Round 5's τ loss for INT2 + 2:4 assumed heads trained on the FP16 model and then run against a quantised, pruned one. Proposal: **train the heads on the shipped INT2 + 2:4 model**, on its own features and its own output distribution, with EAGLE-3's training-time test (the head is trained on its own multi-step rollouts, as it runs at inference).

Precedents:
| Precedent | What it does | Measured |
|---|---|---|
| EAGLE-3, training-time test ([arXiv 2503.01840](https://arxiv.org/abs/2503.01840)) | Head trained on the target's features and on its own drafted steps, so training matches inference | Llama 3.1 8B τ 4.11 (EAGLE-2) → **6.23** (EAGLE-3), same tree settings, depth 6 → 8 |
| DistillSpec ([arXiv 2310.08461](https://arxiv.org/abs/2310.08461)) | Draft distilled from the target's own outputs, on-policy | **10–45% faster** than standard speculative decoding across benchmarks, greedy and sampled |
| Medusa-2 ([arXiv 2401.10774](https://arxiv.org/abs/2401.10774)) | Heads fine-tuned jointly with the backbone | **2.3–3.6×**, against Medusa-1's "over 2.2×" with heads trained on a frozen backbone |

All three say the same thing: a draft trained on the exact model it serves accepts more.

## 2. How much of the τ loss comes back (estimate)

The INT2 + 2:4 loss has two parts:
- **Mismatch:** the heads learned the FP16 model, the HNPU runs a different one. Matched training removes this.
- **Intrinsic:** the INT2 + 2:4 model is itself less certain, so any draft agrees with it less often. Matched training cannot remove this.

No measurement splits the two. Assumption: mismatch is half to two-thirds of the loss. The DistillSpec gain (10–45% end to end from alignment alone) is consistent with a large mismatch share.

| | Round 5 band | Matched heads (estimate) |
|---|---|---|
| τ loss vs FP16 6.23 | 15–35% | **5–17%** (50–67% of the loss recovered) |
| τ | 4.0–5.3 | **5.1–5.9** |

## 3. HWTD-adaptive tree size

On the HNPU the verify is compute-bound (round 4), so a smaller tree can win even though it accepts fewer tokens.
- Shape of τ against tree size, from measured data: EAGLE-2 on W4A16 Llama-3-70B ([arXiv 2505.22179](https://arxiv.org/abs/2505.22179), Table 2) gives τ 3.81 at depth 6 (tree 48), 3.57 at depth 4 (tree 32), 3.25 at depth 3 (tree 24). Dropping from 48 to 32 tokens keeps 94% of τ for two-thirds of the verify compute. This shape is borrowed from a 70B EAGLE-2 run, not measured on Llama 3.1 8B EAGLE-3.
- On INT2 + 2:4 with ZAM at 1 TB/s, the weight read is 2.0 ms. A 40-token tree verifies in 1.8 ms, under the read, so the pass becomes memory-bound again at 2.35 ms (with 0.35 ms of drafting). That is the best point on this model.
- HWTD sets the tree per prompt type from its telemetry and the measured acceptance of recent passes. Code and chat, which accept well (EAGLE-3: HumanEval 6.74, MT-bench 6.13), get deeper trees. Summarisation, which accepts least (CNN/DM 5.34), gets a shallower one. This uses HWTD's existing per-workload control; no new hardware.

## 4. INT2 + 2:4, restated

Llama 3.1 8B, ZAM 1 TB/s, energy as in round 5:

| Draft heads | Tree | τ | tok/s | tok/J |
|---|---|---|---|---|
| FP16-trained (round 5 band) | 60 | 4.0–5.3 | 1,320–1,750 | 120–158 |
| Matched | 60 | 5.1–5.9 | 1,680–1,950 | 152–176 |
| **Matched + HWTD tree (40 tokens)** | 40 | 4.8–5.5 | **about 2,040–2,360** | **177–205** |

- Proposed stretch: **"about 2,000 tok/s"** on Llama 3.1 8B, which needs both matched heads and the adaptive tree. The lower end of the band (2,040) still clears 2,000.
- The grounded INT4 line (about 780 tok/s) also gains from both levers. Not restated here.
- Risk: the 50–67% recovery is an assumption, and the tree shape is borrowed from another model. A measured τ for matched EAGLE-3 heads on an INT2 + 2:4 Llama 3.1 8B would settle it.

## 5. Cost
- Matched heads: one EAGLE-3 training run per shipped model and precision, done once. About 0.35B parameters per head (estimate, round 4). No silicon change.
- Adaptive tree: HWTD policy only.
