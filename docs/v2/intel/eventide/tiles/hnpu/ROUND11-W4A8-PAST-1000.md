# HNPU round 11: 8B past 1,000 tok/s at W4A8, without INT2

Status: PROPOSED, docs only. Requested by the coordinator: take the grounded Llama 3.1 8B line (about 665–745 tok/s at W4A8, `ROUND7-70B-TTFT.md` §0) past 1,000 tok/s without INT2. Five candidates are sized below, each with what has to come true.

## 0. Model (the same as rounds 4–7, with one change)

- Pass time = max(weight read, verify compute) + draft time. tok/s = τ ÷ pass time.
- Weights: 8B W4A8, 4.04 GB, read from ZAM over the 1 TB/s HNPU port, so 4.04 ms per pass.
- Verify compute: 2 × 8.03B × tree tokens, at 70% of 180 TOPS (W4A8).
- Draft: EAGLE-3 head, about 0.35 ms per pass (`ROUND4-SPECULATION.md` §2).
- τ: EAGLE-3 mean 6.23 at a 60-token tree, times (1 − W4A8 loss). The loss is 5–15% (`ROUND7` §0, assumed).
- **New: τ depends on tree size.** I took the shape from the measured EAGLE-2 70B figures (τ 3.25 / 3.57 / 3.81 at trees 24 / 32 / 48, arXiv 2505.22179) and fitted τ(T) = τ(60) × (1 + 0.213 ln(T/60)). On that fit, a 30-token tree keeps 85% of τ and a 20-token tree keeps 77%. **Assumed: this shape is from 70B EAGLE-2, not measured on 8B EAGLE-3.**
- Script: inline (`r11.py`). Two figures are given for each case: 15% W4A8 loss, then 5% loss.

## 1. The finding: round 4's 60-token tree was the bottleneck

At 60 tokens the verify takes 7.65 ms, almost twice the 4.04 ms weight read. The HNPU waits on its own MACs while ZAM sits idle. With a 30-token tree, verify drops to 3.82 ms and fits under the read time, and τ drops by only 15%.

| Case | Tree | Read | Verify | **tok/s** |
|---|---|---|---|---|
| Round 7 grounded line | 60 | 4.04 ms | 7.65 ms | 662–740 |
| **A. HWTD picks the tree to match the read (HNPU alone, V1 power)** | 30 | 4.04 ms | 3.82 ms | **1,028–1,149** |

This is round 6's HWTD-adaptive tree, now used at W4A8. HWTD sets the tree from the memory-bound stall counter: when verify outruns the read, it grows the tree, and when the read outruns verify, it shrinks it.
- **Must come true:** at W4A8, τ at a 30-token tree is at least 4.4. That is 83% of the 60-token τ after a 15% loss. The fit gives 4.5–5.0. If the real 8B curve is steeper, A lands at about 900–1,000 and needs D or C below.
- Energy (rated ZAM 0.57 pJ/bit): per pass, 18.4 mJ of ZAM reads plus 30.7 mJ of HNPU at 7 W, over τ 4.5–5.0. That is **about 10–11 mJ per token, about 90–100 tok/J**. At the decided 1.2 pJ/bit it is about 15 mJ, about 65 tok/J.

## 2. Each candidate, sized

| # | Candidate | tok/s (15% / 5% loss) | Gain over A | What has to come true |
|---|---|---|---|---|
| A | Adaptive tree, HNPU alone | **1,028 / 1,149** | — | τ(30) ≥ 4.4 at W4A8 (above) |
| B1 | HNPU turbo 0.5 V (198 TOPS W4A8, 9.5 W) | 1,028 / 1,149 | **none** | — Memory-bound at 1 TB/s, so extra MACs sit idle |
| B2 | HNPU turbo 0.565 V (219 TOPS, ~13.4 W, inside V1's 12–14 W turbo) | 1,064 / 1,189 | +3.5% | 04A run above its 0.25–0.5 V normal range (0.565 V). Clock about 7.3 GHz on the 04A model. Costs about 2× the power for 3.5% |
| D | **LPNPU drafts in parallel** (the draft leaves the critical path) | 1,117 / 1,249 | +9% | (1) An LPNPU Kache port of about 0.5 TB/s. Round 8 assumed 0.1 TB/s; at that rate the 175 MB head takes 14 ms per draft and fails. (2) Parallel drafting: the LPNPU drafts from the likeliest acceptance points while the HNPU verifies (PEARL-style pre-verify, Liu et al. 2024). (3) Target features (8 KB per token) are streamed HNPU → LPNPU over the fabric |
| C | **Druid XMX4E as a second verify engine** (the tree is split by TOPS; weights are read once from ZAM and multicast to both) | 1,190 / 1,330 | +16% | (1) Druid awake: HWTD wakes it in about 104 ns warm (Druid round 3), so only when no game is running. (2) XMX4E runs W4A8 at its INT8 rate, about 276 TOPS (half of V1's 553 INT4); assumed. (3) Druid accepts the 1 TB/s weight multicast over the fabric. Its own ZAM path is 0.256–0.4 TB/s, so it cannot read the weights itself. (4) A sync of about 60 µs per pass between the two engines |
| C+D | Druid + LPNPU | **1,292 / 1,444** | +26% | All of C and D |
| B2+C+D | add turbo | 1,292 / 1,444 | none over C+D | Still memory-bound |
| F | **2:4 sparse W4A8** (no INT2) | 1,375 / 1,549 | +34% | A 2:4 model with distillation. Precedent: Red Hat / Neural Magic **Sparse-Llama-3.1-8B-2of4** recovers 98.4% of dense accuracy on OpenLLM v1 and 97.3% on the Mosaic Gauntlet, after 13B tokens of distillation ([model card](https://huggingface.co/RedHatAI/Sparse-Llama-3.1-8B-2of4)). The extra τ loss of 6% is assumed (round 5's 5–20% band, after round 6's matched-head recovery) |
| F+D | 2:4 + LPNPU drafts | **1,532 / 1,726** | +49% | F and D |
| G | X9 4 TB/s HNPU port + C + D (proposed in round 7) | 3,791 / 4,237 | 3.7× | (1) The 4 TB/s port: the ZAM thread puts it at 6% of 64 TB/s rated. (2) Druid takes a 4 TB/s multicast. (3) τ at a 20-token tree (77% of τ(60), fit) |

### KV in Kache (E): matters only at long context

At a 2–4k context, FP4 KV is about 128 MB per pass, 3% of the weights, so Kache changes nothing in the short-context line. At 32k it carries the line:

| 8B W4A8, 32k context, FP4 KV (1.05 GB) | tok/s |
|---|---|
| KV from ZAM, serial with weights (A) | 886 / 990 |
| **KV from Kache at 4 TB/s, parallel to the weight read** | **1,028 / 1,149** (the short-context figure, kept) |
| Kache KV + C + D | 1,292 / 1,444 |

The Kache round 5 figure of 2.05× at 48 TB/s is a whole-package XMX5 result. On the HNPU's own path the cap is the 4 TB/s Kache read (`ROUND3-REVIEW.md` §1), and the gain is that 32k decodes as fast as 2k. **Must come true:** the Kache spill (Kache thread, PR 632) and HWTD page placement.

## 3. Recommendation

1. **New grounded line: about 1,000–1,150 tok/s at W4A8, from the HNPU alone at V1 power (A).** It needs no new hardware, only the tree size that HWTD already picks (round 6). The one condition is the τ(30) check above.
2. **With LPNPU drafting (D): about 1,100–1,250 tok/s.** It also needs a 0.5 TB/s LPNPU Kache port. That port helps the round-8 assistant too, which assumed 0.1 TB/s.
3. **Druid as a second verify engine (C, C+D): about 1,200–1,450 tok/s, plugged in or idle only.** About 12 W more for 16–26% more speed. The tok/J falls (assumed Druid ~12 W: about 54 tok/J against about 90 for A), so HWTD uses it only when the energy budget allows.
4. **Turbo (B) is not worth it on a 1 TB/s port.** Decode is memory-bound once the tree is matched.
5. **2:4 without INT2 (F, F+D): about 1,375–1,725 tok/s.** This has the strongest real precedent (Sparse-Llama-3.1-8B-2of4) and is the best stretch at W4A8.
6. Long context: the Kache KV spill holds the 1,000+ line out to 32k.

## 4. Questions for the coordinator

1. May the grounded 8B line move to about 1,000–1,150 tok/s (W4A8, adaptive tree), subject to the τ(30) check?
2. Should the LPNPU Kache port be sized at 0.5 TB/s? It serves both D and the round-8 assistant.
3. Should Druid as a second verify engine go to the Druid thread? It needs a fabric multicast input of 1 TB/s and W4A8 at the XMX4E INT8 rate.
4. Should W4A8 2:4 (F) replace INT2 + 2:4 as the stretch line? Its accuracy precedent is stronger, at about 1,400–1,700 tok/s against about 2,000.

## 5. 70B note: the ZAM round 11 ceiling (received Dec 17)

The ZAM thread's round 11 (`memory/ZAM-V2-ROUND11.md` §3, merged) proposes a new top end for In-Stack Decode:
- **Llama 3.1 70B INT4 on X9 at about 11,400 tok/s, with TME-MK on.**
- In-stack energy is 0.09 pJ/bit: activation 0.020, Z-Path at 0.1 V 0.03, hybrid-bond I/O 0.005, XTS on the 0.30 V rung 0.035.
- Checked: 290 W ÷ (0.09 pJ/bit × 8) ≈ 403 TB/s, and 403 TB/s ÷ 35.3 GB ≈ 11,400 tok/s. That rate needs 2 × 70.6B × 11,400 ≈ 1.6 POPS of W4A8 lanes. It stays under round 2's 512 TB/s in-stack peak, so decode is still limited by power.
- **What has to come true (the ZAM thread's own list):**
  - AES runs at about 0.5 GHz on 06E at 0.30 V.
  - A 100 mV eye survives 9–12 layers.
  - The round-3 activation conditions hold.
  - About 1.3% of the base die is given to extra XTS engines.
- It is the stretch of the stretch. The 70B lines below it stay at about 2,100 tok/s rated and about 3,540 tok/s stretch.

## 6. Druid thread's corrections to case C (Dec 17)

From the Druid V2 thread. Sources: `gpu/architecture/druid/round-5-figures.md` §G and `round-3-figures.md` §4–5.

1. **Rate confirmed.**
   - XMX4E has no mixed W4A8 path. W4A8 runs at the INT8 rate: about 276 TOPS on D390 V2 (20 cores at 1.68 GHz).
   - At the 0.20 V floor it is about 172 TOPS.
   - A W4A8 path at the INT4 rate would need new XMX4E silicon. That is not proposed.
2. **Bandwidth.**
   - Druid's 256–400 GB/s is its HWTD ZAM allocation for gaming, not a port cap.
   - A 1 TB/s FOveros 2.0 receive costs about 0.08 W (at about 10 fJ/bit).
   - Must come true: Druid's fabric port receives at least 1 TB/s, and the weights stream through a small L2 ring rather than staying resident.
3. **Power is about 3 W, not 12 W.**
   - V1 gives XMX4E "3-5W during inference". At V2's 262 mV that becomes 1.6–2.7 W.
   - Adding uncore, fabric receive and L2 ring traffic gives about 2.2–3.7 W in total.
   - Recomputed for case C (HNPU 7 W + Druid 3 W over a 4.45 ms pass, plus 18.4 mJ of ZAM per pass at τ 5.3–5.9): **about 10.6–11.9 mJ per token, about 84–94 tok/J**. Case A is about 92–103 tok/J.
   - **C now costs almost no efficiency.** It no longer needs an energy-permitting mode. The no-3D rule still applies.
   - Efficiency option: Druid at the 0.20 V floor runs at about 172 TOPS for about 1.0–1.7 W, about 0.65× the energy per op. Verify then takes about 3.9 ms, still under the 4.04 ms weight read, so C keeps the same **1,190–1,330 tok/s** at less power, about 90–100 tok/J. **Recommended: Druid's share runs at the 0.20 V floor by default.**
4. **Sync.**
   - Druid's side is about 104 ns warm wake, or about 1.6 µs from a deep cut, plus sub-µs fabric hops.
   - The 60 µs was my inter-engine protocol. With in-fabric multicast and reduce, it is expected to fall to a few µs. That would add about 1% to C.
5. **Lunar rule (nothing adds latency to Druid's 3D).**
   - When 3D work arrives, HWTD stops Druid's verify share at the next sub-pass boundary, and the HNPU finishes it.
   - Sub-pass size proposed: **one GEMM of one layer, about 15–25 µs** (a 3 ms verify spans 32 layers × 4–7 GEMMs).
   - If Druid drops out mid-pass, that pass runs at the HNPU-alone rate (case A). A game frame never waits on a verify.
