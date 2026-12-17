# HNPU round 8: 70B decode reconciled with ZAM Z4, and long-context KV in Kache

Status: PROPOSED, docs only. Round 8, requested by the coordinator. The ZAM figures come from the ZAM V2 thread's direct answer (Dec 17), on top of `memory/ZAM-V2-ROUND3.md` §2, `ROUND5.md` and `ROUND6.md`. I checked the arithmetic myself.

## 1. 70B decode on X9: one figure set

Model: Llama 3.1 70B, W4A8 weights, 35.3 GB. Batch 1, short context, In-Stack Decode in the ZAM base dies. The HNPU shards the model and keeps the hot layers and KV in its 32 MB scratchpad.

| Case | Energy | In-stack rate at 290 W | tok/s | W4A8 TOPS |
|---|---|---|---|---|
| Rated Z4, TME-MK off | 0.41 pJ/bit | ~88 TB/s | ~2,500 | ~351 |
| **Rated Z4, TME-MK on (headline)** | 0.49 pJ/bit | ~74 TB/s | **~2,100** | ~295 |
| Stretch Z4, TME-MK off | 0.21 pJ/bit | ~173 TB/s | ~4,890 | ~685 |
| **Stretch Z4, TME-MK on (headline stretch)** | 0.29 pJ/bit | ~125 TB/s | **~3,540** | ~495 |

Checks:
- 290 W ÷ (0.49 pJ/bit × 8) = 74 TB/s, and 74 TB/s ÷ 35.3 GB = 2,096 tok/s.
- Stretch: 290 W ÷ 0.29 pJ/bit ÷ 8 = 125 TB/s, giving 3,541 tok/s.
- The 290 W is the ZAM stack envelope: 64 TB/s × 0.57 pJ/bit ≈ 292 W.

What changes in my notes:
- V1 runs TME-MK (AES-XTS over ZAM and DDR6) on every family, and that includes weights at rest. ROUND6 decrypts inside the base die at about 0.08 pJ/bit, so the headline figures are the TME-MK-on rows.
- **The 70B line becomes ~2,100 tok/s rated and ~3,540 tok/s stretch.** It replaces the ~2,500 / ~4,890 quoted in `ROUND3.md` and `ROUND7-70B-TTFT.md` §1. Those older figures now read as "with memory encryption off".
- Activation precision is settled for Z4. The ZAM base-die lanes are proposed as **native W4A8** (INT4 × INT8 MACs with per-group scales). My round-7 finding, that W4A16 runs at the FP16 rate, applies to HNPU lanes only, not to Z4.
  - Precedent: QServe / QoQ (W4A8KV4) reports accuracy close to W4A16.
  - Full-rate W4A16 would need INT4 × FP16 multipliers, about 2× the lane area.
- The HNPU's own 70B path stays as round 7 gives it, for when In-Stack Decode is not used: about 250–285 tok/s on a 1 TB/s port and about 390–445 tok/s on a 4 TB/s port. That makes Z4 about 5–8× the HNPU's own path. The recommendation is unchanged: **Z4 for 70B decode, HNPU for prefill and orchestration.**

## 2. Busy-system figure (replaces my 70%-cap reading)

- ROUND5 caps In-Stack Decode at 70% of bank time while real-time or latency traffic is present. The cap does not bind:
  - Decode is limited by power, not bank time.
  - At 74–88 TB/s it uses about a quarter of internal bank time. This rests on the ZAM thread's model of internal peak at about 8× the 42 TB/s external rate (AiM precedent).
- Busy-system rule: tok/s = (290 W − other ZAM traffic watts) ÷ (0.49 pJ/bit × 8 × 35.3 GB).

| Other ZAM traffic | Its power at 0.57 pJ/bit | 70B tok/s (rated, TME-MK on) |
|---|---|---|
| none | 0 W | ~2,100 |
| 2DKR + display real-time reserve, 0.25 TB/s | ~1 W | ~2,090 |
| a game at 10 TB/s | ~46 W | **~1,770** |
| a heavy GPU load at 20 TB/s | ~91 W | ~1,440 |

## 3. Long context: KV in Kache (from the Kache Kore V2 thread, rounds 4–5, PRs 615 and 632, not merged)

- Kache round 5 replaces its round-4 FP8 figures. KV uses the kept XMX5 paged FP4 format, which is **4.19 GB at 128k** for Llama 3 8B. Weights are INT4 and stream from ZAM in parallel.
- Kache thread figures (X9, ZAM at 42 TB/s, whole-chip view):
  - Memory energy per token: 79 mJ with KV in ZAM, against 43–51 mJ with all KV in Kache.
  - Break-even Kache bandwidth: 21.5 TB/s.
  - An HWTD balanced split never loses speed: 1.24× at 10 TB/s of Kache bandwidth, with energy 14–17% lower.
- Correction for the round-4 note: the HNPU scratchpad is **32 MB** (V1). The 8 MB tile SRAM is the LPNPU's. The coordinator's ruling keeps the HNPU's hot layers and hot KV in its 32 MB. Long-context KV spills to Kache rather than ZAM.
- My figures for the HNPU's own path: 8B INT4 at 128k context, FP4 KV, batch 1, using the HNPU ports from `ROUND3-REVIEW.md` §1.

| Path | Bytes per verify step | Limit | tok/s, no speculation | tok/s, τ 4 (assumed for long context) |
|---|---|---|---|---|
| Weights and KV both from ZAM (1 TB/s port) | 4.04 + 4.19 GB | memory | ~120 | ~490 |
| **Weights from ZAM (1 TB/s), KV from Kache (4 TB/s cap), in parallel** | max(4.04 ms, 1.05 ms) | weight stream | **~250** | **~990** |

- Energy per token, memory only, no speculation:
  - Weights from ZAM at the rated 0.57 pJ/bit: about 18 mJ.
  - KV from Kache (0.13–0.36 pJ/bit): about 4–12 mJ, giving **about 22–30 mJ per token**.
  - KV from ZAM at 0.57 pJ/bit: about 19 mJ, giving about 37 mJ per token.
- With FP4 KV, the HNPU's 1 TB/s weight stream is the limit on both paths. Kache roughly doubles speed against ZAM-only (about 250 against about 120 tok/s) and cuts memory energy by 20–40%.
- Compute check for τ 4 with a 60-token verify tree: about 0.96 TOP per step, about 3.8 ms at 256 TOPS. That is roughly equal to the 4.04 ms weight stream, so about 990 tok/s is the ceiling on both counts.
- Status: I support the Kache spill and the HWTD balanced split. Both are Kache thread proposals waiting on Francis, and I have not adopted them in my numbers until they merge.

## 4. Questions for the coordinator

1. Should the 70B headline be ~2,100 tok/s rated and ~3,540 tok/s stretch, both with TME-MK on, with the older ~2,500 / ~4,890 kept only as "encryption off"?
2. Should the busy-system formula go on the hub as the honest figure, for example ~1,770 tok/s during a 10 TB/s game?
