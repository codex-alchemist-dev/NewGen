# 333 · Freshness pass, rank 29: C1(+H4) (KV eviction + bandwidth-balanced placement in Kache tiers)

**Item:** on top of the kept XMX5 paged FP4 KV engine, add KV eviction and bandwidth-balanced KV page placement across the Kache SRAM hot tier and IGZO gain-cell tiers (2.05x vs kept, 8B @128k 732 -> 1,500 tok/s, r18). Caveat from r18: on X9's ~42 TB/s ZAM pool, all-KV-in-Kache loses unless Kache gives about 24 TB/s or more, so placement must be balanced, not "all in Kache". Proposed only; Francis decides.

**Kept-decision check (first):** origin/v2-docs has the kept "hardware-paged KV cache (PagedAttention-style page walker) + FP8/FP4 KV quantization" (Elementalist xmx5.md l.19) and a driver-notes proposal to expose the paged KV cache to runtimes (graphics-driver/notes.md l.49). Neither covers eviction or tier placement. Kept Kache IGZO tiers and the Heat-Aware Refresh Ladder are the hosts. Not covered; still an extension.

**Freshness:** multi-tier KV management is now standard in serving software. NVIDIA Dynamo's KV block manager offloads KV from GPU memory to CPU memory and storage tiers (Dynamo docs, KV cache offloading), and LMCache (arXiv 2510.09665) does cross-tier KV caching and reuse for vLLM. Both are software, across PCIe/host tiers. Nothing found that puts eviction and placement in hardware inside an on-package cache hierarchy, which is C1's new part.

**Trade-off (up front):** software tiering shows the policy works but also means a driver-level policy could do part of C1 without hardware. C1's hardware case rests on page-walker latency and on the Heat-Aware Refresh Ladder already dropping clean lines when hot, which a placement engine must know about (dirty KV pages need the shorter refresh).

**Verdict:** no re-score. C1 stays rank 29. Software precedent raises confidence in the policy and lowers the hardware increment by about the same amount.

Sources: origin/v2-docs elementalist/xmx5.md l.19; graphics-driver/notes.md l.49; https://docs.nvidia.com/dynamo/dev/backends/v-llm/kv-cache-offloading ; https://developer.nvidia.com/blog/how-to-reduce-kv-cache-bottlenecks-with-nvidia-dynamo ; https://arxiv.org/html/2510.09665v1
