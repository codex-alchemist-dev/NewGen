# Round 184: P3 second pass (HNPU spatial partitions as HWTD-schedulable cores)

> **Update (round 236):** Third pass: Linux 7.4-rc5 amdxdna docs confirm column-boundary spatial partitions plus time sharing (Strix 16 contexts on 4x8). HWTD quota = whole columns, time sharing inside. No re-rank. See round236/263-P3-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 35, value 1.07, conf 0.8. Status N.

## V1 re-check
- Grepped the Intel/Eventide HNPU and Thread Director pages (style and script stripped) for partition, multi-tenant, concurrent model, isolat*, context switch and preempt.
  - The only hit is ThreadDirector: "<100ns Decision Overhead 500× faster than OS scheduler context switches" (the HWTD's own decision speed, not NPU partitioning).
  - r128 stands: V1 schedules the HNPU via the HWTD alongside the LPNPU/XMX5, but never partitions it. G.

## New evidence
- **Intel's own NPU driver (ivpu)** is multi-context today. Phoronix (Mar 5 2026, drm-misc-next for Linux 7.1) reports a new per-user cap: non-root programs get **64 contexts and 127 doorbells**, root keeps the full **128 contexts and 255 doorbells**. The stated reason is to prevent "NPU denial of service" by one program. G.
- The article does not say whether those contexts are time-sliced or spatially isolated. Given XDNA's documented model (r128) and no spatial wording for ivpu, I read Intel's as **temporal multiplexing via doorbells**. A.

## What it changes
- P3's "OS NPU stacks accept multiple concurrent contexts" (r128 item 3) is now G for Intel's own stack as well as AMD's. The Eventide software side needs no new concept.
- The new failure mode Intel had to patch (one program hogging the NPU) is exactly what spatial partitions solve in hardware: a context bound to its columns cannot starve another. That is a cleaner argument for P3 than throughput alone. A.
- **No re-rank.** The mechanism was already counted at conf 0.8, and the HWTD-binding part is still S.

## Rule (proposed)
The HWTD gives each OS NPU context (doorbell) a column-partition quota. It merges all columns for a single large job only when no other context is resident, so a heavy LLM cannot starve Copilot or XeSS. The per-user context caps stay in the driver as a second line.

## Still open
- HNPU column structure (needs an HNPU V2 thread, Francis's call).
- Whether ivpu's newest firmware already does any spatial split.
