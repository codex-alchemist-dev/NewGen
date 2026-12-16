# 343 · Freshness pass, rank 35: H1 (ZAM row-grain activation)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** activate only part of a ZAM row (fine-grained or sectored activation) so small, random accesses don't pay a full-row activation. Proposed only; Francis decides. Open since r237: does the kept 1.2 pJ/bit already assume fine-grained rows?

**Kept-decision check (first):** the new memory V2 notes (eventide/memory/NOTES.md) and other kept files have no row-granularity, activation or subarray text. The 1.2 pJ/bit figure is kept without a breakdown. Not covered.

**Freshness: a counter-direction paper.** RoMe (Seoul National University + Meta, arXiv 2512.01541, Dec 2025) argues the **opposite** for LLM decode: whole-row reads and writes with 4 KB effective rows, fewer activate commands, and the freed command/address pins spent on about 12.5% more HBM channels. It reports better decode throughput than HBM4, but energy only 0.7-1.9% lower; activation energy falls to 55-86% of baseline. The fine-grained line (NVIDIA/UT Austin Fine-Grained DRAM, MICRO 2017; ETH Sectored DRAM, arXiv 2207.13795) remains the precedent for H1.

**Trade-off (up front, new):** ZAM is marketed as "Vertical-Stack AI-Optimized" with "bandwidth is the bottleneck, not latency" (V1 ZAM page, quoted in NOTES.md l.126-127). LLM decode streams whole rows, where fine-grained activation saves nothing and RoMe-style coarse access wins on bandwidth. H1 pays off for CPU, graphics and other random small accesses. **Proposed refinement:** make row grain a per-request mode chosen by the MC (sectored for random traffic, full-row for streams), so H1 does not tax the AI path.

**Verdict:** no re-score. H1 stays rank 35; its reach was already set to the random-access share (reach 3).

Sources: https://arxiv.org/pdf/2512.01541v1 ; https://arxiv.org/abs/2207.13795 ; https://research.nvidia.com/sites/default/files/pubs/2017-10_Fine-Grained-DRAM%3A-Energy-Efficient/oconnor_and_chatterjee.micro2017.pdf ; origin/v2-docs eventide/memory/NOTES.md l.126-127
