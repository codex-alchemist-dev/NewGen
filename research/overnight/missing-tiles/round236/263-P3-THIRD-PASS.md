# Round 236: P3 third pass (HNPU spatial partitions as HWTD-schedulable cores)

Item: P3, rank 35, value 1.07, conf 0.8. Second pass: round184/192.

## Movable assumption
That column-boundary spatial partitioning plus time sharing is still current shipping practice in late 2026 (r128 relied on an older XDNA doc). If AMD had dropped it, P3 would lose its main precedent.

## Fresh source (G)
Linux kernel docs 7.4.0-rc5, accel/amdxdna/amdnpu.html (fetched):
- The array "can be partitioned at a column boundary creating a spatially isolated partition".
- "AMD XDNA architecture supports mixed spatial and temporal (time sharing) scheduling of 2D array."
- Phoenix/Hawk Point: 6 concurrent workload contexts, 4x5 topology. Strix Point: 16 contexts, 4x8 topology.
- Partitions are whole columns (4 compute rows + 1 memory-tile row each).

## What it changes
- The precedent is current (kernel 7.4 docs, late 2026). Mixed spatial + temporal scheduling is exactly P3's rule: column quotas per context, time sharing inside a quota.
- The ratio is instructive: 16 contexts on 8 columns means AMD already oversubscribes columns 2:1 with time sharing. Proposed: HWTD quota = whole columns, with time sharing inside a partition, and a full-array merge only when one context is resident.
- Intel ivpu side: still no spatial wording (r184 A stands).
- No re-rank. Conf stays 0.8; the HWTD-binding part is still S and the HNPU column structure is Francis's call.
