# Round 123: C1(+H4) assumption audit (KV eviction + bandwidth-balanced KV placement in Kache tiers)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: C1(+H4), rank 30 (rounds r1, r3, r18). It sits **on top of** the kept Elementalist V2 XMX5 paged FP4 KV engine and the kept Kache tier tech (SRAM hot tier + IGZO 2T0C gain-cell tiers). Model: round18/c1_rerun.py -> c1_rerun.out.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** (incl. 107 SKU pages) for KV cache, key-value, PagedAttention, eviction, context window, tok/s, Kache TB/s:
  - **No KV-cache mechanism in V1.** Only hit: Tile/HNPU "256 TOPS enables real-time token generation for 7B-13B parameter models with full context windows." G.
  - **No Kache bandwidth figure in V1.** G (repeats round 18).
- Kept decisions: XMX5 paged FP4 KV (Elementalist V2) and the Kache SRAM+IGZO tier tech. C1 adds only (a) eviction policy and (b) KV page placement across ZAM vs Kache tiers. Extension, not re-proposal. G.
- Note: V1's "full context windows" wording argues **against** lossy eviction as a default on HNPU-class SKUs (see 4).

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Paged KV is standard (vLLM PagedAttention); already kept in V2 as XMX5 paged FP4 KV | G | kept decision; round18 |
| Eviction at a 20 % cache budget is the common operating point in the literature | G | "Taming the Fragility of KV Cache Eviction" (arXiv 2510.13334), evaluated at 20 % |
| Eviction rests on a fragile "stability assumption"; mean-aggregation scoring fails in extreme cases; DefensiveKV cuts quality loss 2.3x (4.3x layer-wise) vs the strongest baseline, i.e. baselines **do** lose quality at 20 % | G | same, abstract |
| Eviction hurts reasoning/retrieval-style tasks more than summaries | A (titles only: "Hold Onto That Thought", "No Token Left Behind") | arXiv 2512.12008, 2402.18096 |
| Tiered KV offload (HBM -> host DRAM -> SSD) is shipping practice in serving stacks | A (not re-fetched) | e.g. LMCache, NVIDIA Dynamo KV block manager |

## 3. Assumptions re-checked (numbers from c1_rerun.out)
| Assumption | Label | Check |
|---|---|---|
| 8B GQA 128k: kept 732 -> C1 1,500 tok/s (2.05x), 84 -> 42.5 mJ/token | G (model arithmetic) on A inputs | Re-read; matches round 18 and the brief |
| 2.05x reached by **placement alone** (lossless) at Kache >=10 TB/s; at 4 TB/s placement alone is 1.30x | A | Kache BW is not in V1, so the lossless half depends on an A figure |
| 20 % keep is quality-neutral | **A, weakened** | Literature shows measurable loss at 20 % without defensive scoring |
| 70B: only 1.07-1.30x (weights dominate) | G (model) | Unchanged |
| X9 (42 TB/s ZAM): all-KV-in-Kache loses unless Kache >=~24 TB/s; eviction-only 1.69x | G (model) | Placement must be **bandwidth-balanced** (split pages), never "all in Kache" on X9 |
| IGZO room: Core 500 low 1.5 GB fits 20 %-keep 8B only; others fit 70B 20 % | A | From kept tier capacity (~3-4x SRAM, S) |

## 4. Trade-offs (up front)
- Split C1 into **C1-placement (lossless, default)** and **C1-eviction (opt-in, lossy)**. V1 promises "full context windows", so lossy eviction should not be silent. A.
- Placement-only needs a Kache bandwidth number Francis has not set; below ~10 TB/s the mainstream gain drops from 2.05x to 1.30x. A.
- On X9 the policy must split KV pages by bandwidth share, or it is slower than the kept engine (0.47x at 10 TB/s, all-in-Kache). G (model).
- IGZO gain-cell retention (seconds, kept) means cold KV pages need refresh or demotion to ZAM; refresh energy not yet modelled. S.

## 5. Ranking
Kept at **1.19** (rank 30). The eviction half weakens (quality loss at 20 %), but the lossless placement half alone still gives 2.05x on 8B@128k at >=10 TB/s, so value holds if Francis sets Kache BW >=10 TB/s. No change to rank_all.py.

## 6. What would have to come true
1. Francis sets a Kache bandwidth figure (>=10 TB/s mainstream; >=~24 TB/s for all-in-Kache on X9). Open.
2. Eviction ships opt-in with defensive scoring (DefensiveKV-class). A.
3. IGZO tier refresh/demotion energy for KV is small vs the 42 mJ/token saved. S.

> **Update (round 180):** NVIDIA Dynamo KVBM (write-through, multi-tier, GPU->host->RDMA->SSD->object) makes tiered KV placement G. No published multiplier exists, so 2.05x is still model-only. No re-rank. Proposed: write-through and reuse-gated, with retention-expired IGZO pages demoted rather than refreshed. See round180/187-C1-H4-SECOND-PASS.md.
