# 342 · Freshness pass, rank 34: P3 (HNPU partitions as HWTD-schedulable cores)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** split the HNPU into partitions that the hardware Thread Director schedules like cores, applying Francis's kept "scalability through cores" principle to the NPU. Extends the kept MIG-style GPU partitioning (elementalist/final-sweep.md l.13, l.32). Proposed only; Francis decides.

**Kept-decision check (first):** the kept partitioning covers the GPU only (tile and Xe5-cluster granularity). Nothing on HNPU partitions in origin/v2-docs docs. Not covered; still an extension.

**Freshness:** AMD's XDNA NPU (Linux amdxdna docs, kernel v7.3-rc7) already splits its array at column boundaries into spatially isolated partitions, each tied to a PASID, bound to one context or shared by several. A host-side "Resource Solver" in the driver chooses partitions and spatial versus temporal sharing; NPU firmware enforces it. Phoenix and Hawk Point support 6 concurrent contexts (4x5 array), Strix Point 16 (4x8). Research on hardware-assisted NPU virtualisation also exists (arXiv 2408.04104).

**What it changes:** spatial NPU partitioning is shipping, which raises confidence that partitions are practical. P3's new part narrows to **who decides**: AMD's decisions are made in the host driver, while P3 puts them in HWTD hardware next to CPU and GPU scheduling, at hardware-scheduler latency.

**Verdict:** no re-score. Confidence gain and narrower novelty cancel. P3 stays rank 34.

Sources: https://www.kernel.org/doc/html/v7.3-rc7/accel/amdxdna/amdnpu.html ; https://arxiv.org/html/2408.04104v3 ; origin/v2-docs elementalist/final-sweep.md l.13, l.32
