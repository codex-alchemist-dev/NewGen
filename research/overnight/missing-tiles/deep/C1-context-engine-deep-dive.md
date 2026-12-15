# Deep dive C1: LLM Context Engine (hardware KV-cache manager)

Model: `context_model.py` → `context_model.out`. Inputs: V1 ZAM 6 TB/s effective; ZAM 1.2 pJ/bit (kept V2 input per floorplan memory note) + FOveros 2.0 0.08 pJ/bit (V1). Batch-1 decode, INT4 weights, GQA models (8B: 32 layers; 70B: 80 layers; 8 KV heads, head dim 128). "Keep 20%" = importance eviction (H2O/SnapKV-style; papers report near-lossless at 10-20% budgets for many tasks, task-dependent).

## Result
| Model, context | No engine (FP16 KV) | 4-bit KV | 4-bit + 20% keep | Gain |
|---|---|---|---|---|
| 8B, 32k | 732 tok/s, 84 mJ/tok | 1,188 | 1,425 tok/s, 43 mJ/tok | 1.9× speed, 2× energy |
| 8B, 128k | 289 tok/s, 213 mJ/tok | 732 | 1,240 tok/s, 50 mJ/tok | **4.3× speed, 4.3× energy** |
| 70B, 128k | 78 tok/s, 788 mJ/tok | 132 | 162 tok/s, 380 mJ/tok | 2.1× (weights now dominate) |

Upper-bound numbers: they assume decode is purely memory-bound at the full 6 TB/s, which is the right regime for batch-1 on an APU.

## What this says
1. For an 8B-class assistant at long context, the KV cache, not the model, is the bottleneck: at 128k FP16 the KV is 16.8 GB, four times the weights. The engine cuts it to 0.84 GB, which fits Kache Kore's hot tier with room to spare. Then the only ZAM traffic is weights.
2. With both the 4 GB INT4 8B model and its compressed KV in Kache Kore, ZAM traffic for decode drops to ~0 and speed is set by Kache bandwidth (V1 gives Kache latency ~8 ns but no bandwidth figure, open item).
3. For 70B the weights (35 GB INT4) dominate, so the next lever is C5 (ZAM logic-layer PIM) or weight sparsity, not the context engine. C1 and C5 are a pair: C1 for long context, C5 for big models.

## Hardware sketch
- **Paged KV allocator:** page tables per model/session; pages migrate Kache SRAM tier (hot window) ↔ Kache IGZO gain-cell tier (warm) ↔ ZAM (cold, compressed).
- **Quantiser/dequantiser lanes:** per-channel K / per-token V 2-4-bit (KIVI-style), inline on writeback and fill.
- **Importance tracker + evictor:** accumulates attention scores per token (fed by HNPU/XMX5 softmax outputs), keeps sink + recent + heavy hitters. Kelle's systolic evictor is ~0.06 mm² / 28 mW in its process; budget 0.5-1 mm² on 04A for multi-engine use.
- **Refresh governor for the gain-cell tier (the NewGen twist):** importance- and bit-significance-aware refresh, after Kelle's 2DRP. High-importance tokens and MSBs refresh on schedule; low-importance LSBs refresh rarely or are allowed to decay toward zero. That makes Francis's IGZO 2T0C tier cheaper to run for exactly this workload.
- **Clients:** HNPU, LPNPU (small always-on models), Elementalist XMX5, Druid XMX4E. Arbitration by HWTD (which session owns which pages, priority under AFFINITY).

## What would have to come true
- IGZO 2T0C retention long enough that importance-aware refresh saves real power (IGZO gain cells report long retention, seconds-plus in literature; S for production).
- Eviction quality acceptable for the assistant's tasks at 10-20% keep (task-dependent; long-document QA is the hard case, so the engine should allow per-session budgets).
- Kache Kore bandwidth figure (needed to finish the model; V1 has none).

## Pairing with C5 (ZAM logic-layer PIM), from pim_model.out
For 70B at 128k (with C1 already applied), decode reads ~37 GB per token, ~162 tok/s at ZAM's 6 TB/s. If the ZAM logic layer runs the GEMV at internal bank bandwidth of 2-8× the external figure (the range HBM-PIM/AiM-style bank parallelism targets; S for ZAM), the same decode reaches ~320-1,290 tok/s. C1 fixes long context, C5 fixes big models; together they cover both axes of on-device LLMs.
