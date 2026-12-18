# Kache Kore round 5: KV cache in Kache, speed and energy together (PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 17 2026. Docs only, product voice, no page plan. `kache_round5.py` prints every number here (output in `kache_round5.out`). This reconciles round 4 §3 (energy) with the overnight missing-tiles round 18 C1 re-run (speed, `research-overnight/missing-tiles/round18/c1_rerun.py`). Tags: `F` Francis / kept, `C` coordinator, `D` derived (ACTIVE.md), `A` assumption.

## 1. One model for both metrics

- Decode at batch 1 on an 8B-class model (Llama-3-8B shape `A`), with a 128,000-token context.
- Weights are INT4 at 4.0 GB, and they always stream from ZAM. The kept XMX5 weight-stream engine bypasses the caches (`F`).
- KV uses the kept XMX5 paged FP4 format: 32 KB per token, or 4.19 GB at 128k (`F`). Round 4's FP8 case is shown in §4 for reference only.
- Streams run in parallel. ZAM carries the weights plus any KV left in ZAM, and Kache carries the KV placed in it. Token time = max(ZAM time, Kache time).
- ZAM pool on X9: 42 TB/s (floorplan-x9, the same input round 18 used, `C`). V1's "5–6 TB/s effective" is shown as a second case.
- Kache: 10 TB/s (today's floorplan demand, round 18's input) and 48 TB/s (the proposed peak, ACTIVE.md, `C`).
- Energy:
  - ZAM: 1.2 pJ/bit decided, and 0.57 pJ/bit rated (ZAM round 2, proposed). The fabric adds 0.01 pJ/bit (`F`).
  - Kache IGZO tier: 0.13–0.36 pJ/bit (`D`).

This model reproduces round 18 exactly: 5,126 tok/s at the kept baseline, 2,384 tok/s (0.47×) with all KV in Kache at 10 TB/s, and 732 → 1,500 tok/s on V1's 6 TB/s ZAM. It also reproduces round 4's energy saving: 36–46% with this baseline, against the 35–45% that round 4 gave. **The two results do not conflict. They measure different things at different Kache bandwidths.**

## 2. X9, FP4 KV, ZAM 42 TB/s

Baseline with all KV in ZAM: 5,126 tok/s, at 79 mJ per token (1.2 pJ/bit) or 38 mJ (0.57).

| Kache | Placement | KV share in Kache | Speed | vs baseline | Memory energy per token @1.2 | @0.57 |
|---|---|---|---|---|---|---|
| 10 TB/s | all KV in Kache | 100% | 2,384 tok/s | **0.47×** | 43–51 mJ (36–46% lower) | 23–31 mJ (19–40% lower) |
| 10 TB/s | balanced split | 38% | 6,346 tok/s | **1.24×** | 66–69 mJ (14–17% lower) | 32–35 mJ (7–15% lower) |
| 24 TB/s | all KV in Kache | 100% | 5,722 tok/s | 1.12× | 43–51 mJ (36–46% lower) | 23–31 mJ (19–40% lower) |
| 24 TB/s | balanced split | 71% | 8,054 tok/s | 1.57× | 54–59 mJ (26–32% lower) | 27–33 mJ (14–28% lower) |
| 48 TB/s | all KV in Kache (= balanced) | 100% | 10,500 tok/s | **2.05×** | 43–51 mJ (36–46% lower) | 23–31 mJ (19–40% lower) |

At 48 TB/s, the weight stream from ZAM (4.0 GB at 42 TB/s) sets the 10,500 tok/s ceiling. The KV stream is no longer the limit.

## 3. When KV in Kache wins

- **Energy: it always wins.** Every bit moved from ZAM to the IGZO tier costs 0.13–0.36 pJ/bit instead of 1.2 (or 0.57). Any share of KV in Kache lowers energy per token.
- **Speed with all KV in Kache: it wins only above the break-even Kache bandwidth.** The break-even is ZAM BW × KV / (weights + KV):
  - X9 with FP4 KV: **21.5 TB/s.** That is the "~24 TB/s KV threshold" already in the memory notes and ACTIVE.md §3.
  - X9 with FP8 KV: 28.4 TB/s.
  - On V1's 6 TB/s ZAM: 3.1 TB/s. That is why round 18's V1-based case shows 2.05× even at 10 TB/s.
  - Below the break-even (X9 at 10 TB/s), moving all KV loses speed: 0.47×. That is round 18's result.
- **The balanced split never loses speed.** HWTD puts a share f of KV pages in Kache, where f = min(1, (weights + KV) × K / (KV × (K + Z))). K is Kache bandwidth and Z is ZAM bandwidth. That share makes both streams finish together.
  - X9 at 10 TB/s: 1.24× speed and 14–17% lower energy.
  - At 48 TB/s: f = 1, which gives both 2.05× speed and 36–46% lower energy.

## 4. Round 4's FP8 rows on the same model (reference)

Round 4 used FP8 KV (8.39 GB at 128k). The kept engine is FP4, so §2 is the baseline from now on. On FP8 at X9:
- All KV in Kache: 0.35× at 10 TB/s and 1.69× at 48 TB/s.
- Balanced split: 1.24× and 2.14×.
- Energy is 48–60% lower with all KV in Kache.

The old "KV-bound ceiling 5,600 tok/s at 48 TB/s" left out the parallel weight stream. Read §2 in its place.

## 5. Proposed rule for HWTD

1. **Default to the balanced split.** HWTD computes f from live bandwidth telemetry: the Kache bandwidth left after GPU, glyph-tier and CPU tenants, and the ZAM pool load. It re-places KV pages through the kept XMX5 page tables.
2. **Energy bias when speed is not the limit.** For interactive use, the token rate needed sits far below every ceiling above, even the 0.47× case at 2,384 tok/s. Here HWTD may place all KV in Kache for the full 36–46% saving. It switches back to the split when the decode queue backs up (agents, batch, speculative decode).
3. **The proposed 48 TB/s peak makes the two goals agree on X9.** Above 21.5 TB/s of Kache bandwidth for KV, the fastest placement is also the lowest-energy one.

## 6. Open

1. Concurrent tenants: a game holding Kache bandwidth lowers the effective K. In that case HWTD's split leans back toward ZAM.
2. ZAM energy: 1.2 decided against 0.57 rated. This is Francis's open ZAM question (ZAM round 2, Q1). It changes the size of the saving, not its direction.
3. Capacity on smaller families: 4.19 GB of FP4 KV fits every 12 GB Kache with room left. On families with smaller Kache, f is also capped by capacity (missing-tiles r18 capacity check).
4. HNPU's own path is in the NPU thread's `tiles/hnpu/ROUND8-Z4-RECONCILE.md` §3, where it is marked as a proposal. The HNPU keeps its hot layers and hot KV in V1's 32 MB scratchpad (the 8 MB SRAM is the LPNPU's), and long-context KV spills to Kache. Its weights come over a 1 TB/s ZAM port, and its Kache reads are capped at 4 TB/s. On that path an 8B model at 128k runs at about 250 tok/s (about 990 at τ 4), against about 120 from ZAM alone. Memory energy is 22–30 mJ per token, against 37 mJ at ZAM rated. §2 above is the whole-package (XMX5) path.
