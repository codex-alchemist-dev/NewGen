# HNPU — round 7: 70B-class decode, 4k time to first token, and an activation-precision correction

Status: PROPOSED, docs only. Accepted from round 6: stretch "about 2,000 tok/s" on Llama 3.1 8B with matched heads and the adaptive tree.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §1 Z4 at about 2,500 tok/s → about 2,100 rated and about 3,540 stretch with TME-MK on (`ROUND8-Z4-RECONCILE.md` §1).

## 0. Correction: the INT4 and INT2 rates need low-bit activations

Rounds 4–6 used the HNPU's INT4 (180 TOPS) and INT2 (256 TOPS) rates for the verify pass. Those rates only apply if the activations are also low-bit. With 16-bit activations (W4A16, the format 2505.22179 measured as "nearly no degradation"), the MACs run on the FP16 path, which V1 lists at 48 TOPS (table) or 64 TOPS (headline).
- At W4A16, the 60-token verify on 8B takes 28.6 ms, so speculation runs at about **215 tok/s**, below the 250 tok/s baseline. Speculation only pays on the FP16 path with a very small tree (8 tokens: 3.8 ms compute, 4.35 ms pass; no measured τ for so small a tree).
- **Proposal:** define V1's "INT4" and "INT2" rates as **W4A8 and W2A8**: 4-bit or 2-bit weights multiplied by 8-bit activations, in a mixed-precision MAC. A narrow-weight multiplier is cheaper than INT8 × INT8, so W4A8 at 180 and W2A8 at 256 TOPS is consistent with V1's INT8 rate of 120. V1 does not state activation width, so this reads V1, it does not change it. Flagged for Francis.
- **Effect on the accepted lines:** the compute side of rounds 4–6 holds under W4A8/W2A8. The acceptance side moves: 2505.22179 says W4A8 degrades τ more than W4A16, with no number read. Proposed band for W4A8: **5–15% loss** (assumed). The grounded INT4 line becomes **about 665–745 tok/s** at τ 5.3–5.9 (it was 740–780 on the W4A16 band). The stretch assumed matched heads, which train on the shipped W2A8 model, so it is unchanged at about 2,000 tok/s; it remains the least certain figure.

## 1. 70B-class at INT2 + 2:4 from ZAM on X9

Llama 3.1 70B, W2A8 + 2:4: 17.65 GB of weights. Verify compute is 2 × 70.6B × tree size, at 70% of 512 TOPS. EAGLE head estimated at about 1.1B parameters (one 70B layer plus a reduced vocabulary head), 8 steps from Kache at 4 TB/s: about 1.1 ms of drafting.

Acceptance: EAGLE-2 on W4A16 Llama-3-70B is measured at τ 3.25 / 3.57 / 3.81 for trees of 24 / 32 / 48 (2505.22179, Table 2; tree 40 interpolated at 3.69). For matched EAGLE-3 heads the 8B ratio (6.23 ÷ 4.11 = 1.52) and round 6's 5–17% INT2 + 2:4 loss are applied. Both are estimates.

| HNPU ZAM port | No speculation | Tree | Bound | EAGLE-2 (measured τ) | Matched EAGLE-3 (estimate) |
|---|---|---|---|---|---|
| 1 TB/s (laptop port, round 2) | 57 tok/s | 40 | memory (17.6 ms read, 15.8 ms verify) | 197 tok/s | **about 250–285 tok/s** |
| 4 TB/s (proposed X9 port) | 227 tok/s | 24 | **compute** (4.4 ms read, 9.5 ms verify) | 308 tok/s | **about 390–445 tok/s** |

- **Answer: on X9, 70B is compute-bound on the HNPU.** With a 4 TB/s port the weights arrive in 4.4 ms, but verifying even a 24-token tree takes 9.5 ms. Speculation adds only about 1.4–2× over the 227 tok/s baseline, and the best tree is the smallest.
- At 1 TB/s it is memory-bound up to a tree of about 45 tokens, and speculation gives about 4–5×.
- Recommendation for 70B on X9: decode with ZAM's **Z4 In-Stack Decode** (about 2,500 tok/s rated, ROUND3 §2), and use the HNPU for prefill. The HNPU's 256–512 TOPS is the wrong size for a 70B verify.
- An X9 port of 4 TB/s is 6% of ZAM's rated 64 TB/s. Proposed, for the ZAM thread to confirm.

## 2. Time to first token, Llama 3.1 8B, 4,096-token prompt

Prefill is compute-bound. Linear layers: 2 × 8B × 4,096 = 65.5 TOP. Attention (causal): about 4.4 TOP, run at INT8 (120 TOPS). Both at 70% utilisation.

| Weight/activation format | TTFT |
|---|---|
| W4A16 (FP16 path, 48 TOPS) | about 2.0 s |
| **W4A8 (180 TOPS)** | **about 0.57 s** |
| W4A8 + 2:4 (360 TOPS effective) | about 0.31 s |
| W2A8 + 2:4 (512 TOPS effective) | **about 0.24 s** |
| W2A8 + 2:4 at the 0.5 V turbo (282 / 564 TOPS) | about 0.22 s |

This supersedes round 2's 0.71 s for 4k, which used the INT4 rate at 50% utilisation and left out attention.

## 3. GNA area: closed

Answered in ROUND3-REVIEW §3: the 8.7 mm² is not swapped with the HNPU. It is 8 mm² of N3B-equivalent logic on 14A-E, which barely shrinks (14× vs 22 nm, against 04A's 85×). Recommendation now made concrete: **cut the GNA input to 2 mm² N3B-equivalent logic plus the 2 MB SRAM, giving about 2.6 mm² on 14A-E** and freeing about 6 mm². The charge-domain CIM macros (GNA ROUND2 §1) are not sized; if Francis keeps them, they come out of that freed space. The floorplan is on hold, so nothing is re-run.

## 4. For Francis, through the coordinator
- V1's INT4 and INT2 rates read as W4A8 and W2A8 (§0).
- 70B decode on X9 through ZAM Z4, with the HNPU doing prefill (§1).
- GNA input cut to about 2.6 mm² (§3).

## 5. LLM engine area on the HNPU (for the accelerator pitch)

The X9 floorplan model gives the whole HNPU as 7.1 mm² on 04A: about 3.4 mm² of MAC and vector logic, 2.8 mm² for the 32 MB scratchpad, ×1.15 overhead. The LLM features from rounds 2–7 mostly reuse that silicon. What they add (ESTIMATES, as a share of the tile):

| Addition | What it is | Estimate |
|---|---|---|
| W4A8 / W2A8 mixed MACs | replace the INT4/INT2 datapath in place; narrow-weight multipliers are smaller than INT8 × INT8 | about 0 (in place) |
| 2:4 sparsity | index decode and operand muxes in front of the MAC rows | 5–10% of logic, about 0.2–0.35 mm² |
| ZAM and Kache read ports | two DMA engines, double-buffer control, HWTD pin handshake | about 0.1–0.15 mm² |
| Draft and tree control | tree mask builder, accept/reject compare, KV rollback | about 0.05–0.1 mm² |
| **Total LLM engine additions** | | **about 0.35–0.6 mm², 5–8% of the tile** |

So the LLM-capable HNPU is about **7.5–7.7 mm² on 04A**. Pitch line: about **33–34 dense TOPS per mm²**, or 67–68 effective with 2:4. EAGLE heads, TEAL, matched training and HWTD tree control are software and policy, with no area.

## 6. Vision and XR area: not an NPU block in V1

- V1 gives camera vision to the **LPNPU as a service for the IPU**: "LPNPU Scene Classification & Adaptive ISP", "LPNPU real-time scene classification, <40 ms inference" (V1 IPU page). It runs on the LPNPU's existing cores, inside the 4.0 mm² tile. At 88 TOPS, a scene classifier finishes far inside 40 ms, so no added area is proposed.
- XR video belongs to **BionzXR** (V1 media page: "VR content creation pipelines depend on sub-10ms encode latency ... Day-one hardware support in BionzXR"). No NPU ownership.
- V1 wording conflict, logged: the IPU page also says the AI models are "burned into the IPU's on-die neural compute fabric", which reads as a separate NPU inside the IPU, while the same page says "All LPNPU inference is local". For the IPU and LPNPU threads to settle.
- So: **no separate Vision or XR area in the NPU tiles.** If a later V2 page wants an XR perception engine (tracking, depth, hand pose), that is a new block for Francis, not an NPU addition.
