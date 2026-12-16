# Round 128: P3 assumption audit (HNPU spatial partitions as HWTD-schedulable cores)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: P3 (round5, line 10), rank 36: split the HNPU tile array at column boundaries into isolated partitions (per-context PASID) that the Hardware Thread Director schedules like cores, so Copilot, XeSS 5 and a background LLM run side by side instead of time-sliced.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- V1 already has the HWTD scheduling the NPUs: "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines" (SKU/U7-576HK); HWTD "in co-pilot mode with the LPNPU" (hub). G.
- **No spatial partitioning or multi-tenancy of the HNPU anywhere in V1.** "partition" hits are only Darkmont's shared L2 ("4 LPE cores share one L2 partition") and MFX ("it's a partition: let each tile do what it was built for"). G.
- V1's spirit of concurrency is explicit for graphics: "Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention" (hub). P3 brings the same to the HNPU. G.
- Kept decisions: Elementalist V2 final-sweep keeps **MIG-style partitioning for the GPU**; the Eventide core principle is "scalability through cores" with HWTD director cores. P3 = the same pattern on the HNPU. Extension, not re-proposal. G.
- Reach: Core i500 has no NPU (HNPU+LPNPU disabled), so P3 covers every family **with** an HNPU. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| AMD XDNA: array "can be partitioned at a column boundary creating a spatially isolated partition which can be bound to a workload context"; microcontroller sets column isolation registers and a PASID per partition | G | Linux kernel docs, amdxdna/amdnpu |
| Phoenix/Hawk Point (4x5) 6 concurrent contexts; Strix Point (4x8) 16 | G | same |
| "Mixed spatial and temporal scheduling": a partition can be temporarily bound to more than one context; driver Resource Solver picks the mapping, firmware enforces it | G | same |
| NVIDIA MIG splits one GPU into up to seven isolated instances | G (product page title; widely documented) | nvidia.com MIG |

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| ~0 area (isolation registers + firmware) | G/A | XDNA does it with registers + a microcontroller; same order on HNPU |
| HNPU is a column/tile array that can be cut | A | V1 calls HNPU a tile array with a 32 MB scratchpad; column structure is not stated |
| HWTD can own the binding (instead of a driver solver) | S | V1 HWTD decides in <100 ns; XDNA binds in driver + firmware (ms class, A). Moving binding to the HWTD is the new part |
| Side-by-side beats time-slicing for mixed small models | A | True when each model fits a partition; a single large LLM wants the whole array |

## 4. Trade-offs (up front)
- A fixed partition caps peak TOPS for one big model; the HWTD must be able to merge all columns back for a single job (XDNA's temporal mode). A.
- The 32 MB scratchpad must be split per partition; small partitions may spill to Kache/ZAM. A.
- Per-context PASID isolation adds an IOMMU dependency on the HNPU path (security benefit, latency cost). A.

## 5. Ranking
Kept at **1.07** (rank 36). XDNA confirms both the mechanism and the near-zero area at 0.8 confidence; the HWTD-binding part stays S. No change to rank_all.py.

## 6. What would have to come true
1. An HNPU V2 thread (when Francis starts one) defines a column structure. Open.
2. The HWTD exposes partition bind/merge as a scheduling primitive. S.
3. OS NPU stacks accept multiple concurrent contexts (XDNA's driver already does). G.

> **Update (round 184):** Intel ivpu is already multi-context (128 contexts / 255 doorbells; Linux 7.1 caps non-root at 64/127 to stop "NPU denial of service", Phoronix Mar 2026). Item 3 is G for Intel too. Spatial partitions give hardware anti-starvation. No re-rank. See round184/192-P3-SECOND-PASS.md.
