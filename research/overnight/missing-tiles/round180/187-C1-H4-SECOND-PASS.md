# Round 180: C1(+H4) second pass (KV eviction + bandwidth-balanced KV placement in Kache tiers)

> **Update (round 232):** Third pass: arXiv 2609.03515 (Sep 2026), Llama-3.1-8B at a 20% keep budget: LongBench -2%, RULER -12.6%. Eviction stays opt-in (V1 "full context windows"), and it switches off for retrieval-heavy contexts. No re-rank. See round232/257-C1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 30, value 1.19, conf 0.7. Status E (extends the kept Elementalist XMX5 paged FP4 KV engine and the kept Kache SRAM+IGZO tier tech).

## Earlier rounds re-read
r18 model (2.05x on 8B@128k at Kache >=10 TB/s; 1.30x at 4 TB/s; on X9, all-in-Kache loses below ~24 TB/s) and the r123 audit (split into a lossless placement half and an opt-in lossy eviction half, because V1's HNPU page promises "full context windows"). Nothing has changed in V1 since: there is still no KV mechanism and no Kache bandwidth figure.

## New evidence
- NVIDIA Dynamo KVBM (docs v1.4.0; NVIDIA blog Sep 18 2025, updated Oct 2 2025). The KV block manager is a **write-through, multi-tier KV cache** spanning GPU memory, pinned host memory, remote RDMA memory, local or distributed SSD, and remote/object storage. It integrates with TensorRT-LLM and vLLM, and LMCache backends cover CPU RAM, local storage, GDS and Mooncake. G.
- Partner storage figures: 35 GB/s to one H100 over GDS (Vast) and up to 270 GB/s across 8 H100s (WEKA). Reduced TTFT is reported without a numeric multiplier. G (vendor-reported).
- NVIDIA's own condition: offload pays "when KV cache exceeds GPU memory and cache reuse outweighs transfer overhead". This matches r18's bandwidth-balanced rule (never all-in-Kache on X9). G.

## What it changes
- r123 row "tiered KV offload is shipping practice" moves from **A to G**. The lossless placement half of C1 is now production-precedented, and C1 is a hardware-tier version of KVBM (Kache SRAM -> IGZO tiers -> ZAM -> UFS 5.0).
- No published speed-up multiplier exists to check r18's 2.05x against. That figure is still model arithmetic on an A input (Kache bandwidth).
- **No re-rank.** Confidence is held at 0.7. The precedent raises it, but the eviction half's 20 %-keep quality loss (r123) lowers it, and the deciding input, a Kache bandwidth figure, is still unset.

## Rule (proposed)
The C1 placement engine behaves like KVBM in hardware. It is write-through (a page leaving Kache is already in ZAM, so demotion costs no write burst) and reuse-gated (pages are promoted only when their predicted reuse beats the transfer cost). IGZO-tier pages past their retention window are demoted, not refreshed, so the r123 refresh-energy question (S) is avoided.

## Still open
Francis sets a Kache bandwidth figure (>=10 TB/s mainstream, >=~24 TB/s for all-in-Kache on X9).
