# Round 232: C1(+H4) third pass (KV placement + opt-in eviction in Kache tiers)

Item: C1(+H4), rank 30, value 1.19, conf 0.7. Second pass: round180/187.

## Movable assumption
The quality cost of the opt-in lossy eviction half at a 20 % keep budget (r123). If 2026 eviction methods were near-lossless at 20 %, the lossy half could become a default. If they still lose badly, it stays opt-in.

## Fresh source (G, preprint)
Zeng et al., "What Matters for Aggressive Decoding-Time KV Eviction? Temporal Aggregation and Ranking Preservation" (arXiv 2609.03515, Sep 2026; Ant Group, Alibaba, Univ. Hamburg). Llama-3.1-8B, 20 % budget (80 % compression), InertiaKV:
- LongBench 44.92 vs 45.87 full cache (about -2 %).
- LongBench-v2 0.290 vs 0.288 (no loss).
- RULER 82.65 vs 94.59 (about -12.6 %).
Numbers read from Table 7 via a fetch tool; headers were hard to parse, so treat them as approximate.

## What it changes
- Summary/QA-style long context is near-lossless at 20 %. Needle and retrieval-style tasks (RULER) still lose about an eighth.
- V1's HNPU page promises "full context windows". The lossy half therefore stays opt-in, and is never the default. The lossless placement half (KVBM-style, r180) is unaffected.
- Proposed refinement: when HWTD sees a retrieval-heavy workload (tool use, document search), it turns eviction off for that context.
- No re-rank. Conf stays 0.7. The deciding input is still a Kache bandwidth figure from Francis.
