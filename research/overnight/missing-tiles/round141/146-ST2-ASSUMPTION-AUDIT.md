# Round 141: assumption audit of ST2 (near-storage filter + NVMe Computational Programs)

Research only. Proposed; Francis decides. Not V2.

## What ST2 is (from r10)
Two parts:
1. An inline filter stage in the I/O tile's NVMe path. It applies a predicate (scan, select, project) to data as it streams in from storage, so only matching records are written to DDR6/ZAM.
2. Host support for the NVMe Computational Programs command set, so Eventide can push programs onto computational SSDs when one is attached.

## V1 check (grep of Intel/Eventide/**, style and script stripped)
- V1 has DirectStorage 2.0 (540 hits), NVMe (295) and PCIe 6.0 (298). The I/O tile page gives PCIe 6.0 x4 at "~24 GB/s" to NVMe. The ZAM tile page's data-flow diagram shows "NVME STORAGE PCIe 6.0 · SSD Assets ~32 GB/s". Both are V1 figures. This audit keeps r10's 24 GB/s (I/O tile page) and notes that the other figure exists.
- The I/O tile page gives storage I/O "Tier 3" QoS ("Scheduled reads/writes. Preemptable only by Tiers 1-2").
- X9-599HKX SKU page lists Intel IAA: "Hardware-accelerated analytics primitives — filtering, compression, decompression for in-memory databases." That is a filter on data already in memory, so it is not a near-storage filter. ST2 adds an extension: run IAA-class filter primitives inline in the storage path, before the DRAM write.
- V1 names no computational storage and no near-storage filter. This is a true gap.

## Arithmetic (unchanged from r10)
- A 10 %-selective scan at 24 GB/s writes 2.4 GB/s to memory instead of 24 GB/s, a 90 % cut in staging traffic. (A for the selectivity)
- At 32 GB/s (ZAM page figure) the same scan writes 3.2 GB/s instead of 32.

## Precedent and status (web-checked this round)
- NVM Express released the Computational Programs and Subsystem Local Memory command sets on 23 Jan 2024 (Computer Weekly). UNH-IOL publishes conformance suites for both (v24.0, Jul 2025). (G)
- The device market has stalled. TechRadar (Sep 2025) reports that:
  - Samsung's SmartSSD (FPGA) has nearly gone from its lineup;
  - ScaleFlux dropped "computational storage" from its own description;
  - SNIA's CS API has barely moved since Oct 2023.
  (G)
- New direction: Phison showed an SSD with its own NPU and 64 GB of memory, claiming 10-100x less data transfer (TechRadar; title only, A).

## What changes
Split the item, and rank it on the host part:
- **ST2a, inline I/O-tile filter (kept).** It needs no special SSD and works with any NVMe drive. On X9 it reuses V1's IAA filter primitives. Elsewhere it shares the ST1 decoder cores. ~0.2-0.5 mm2 (A).
- **ST2b, Computational Programs host support (optional).** It is mostly driver and firmware, with near-zero silicon. Its value depends on a device market that has stalled, so it should not drive the rank.
- Re-rank: confidence 0.7 -> 0.6, because the device half is weaker than r10 assumed. Value 0.23 -> 0.20, rank 55 (54 at writing; r144 moved P4 up). The reason comment is on the rank_all.py ST2 line.

## Trade-offs, stated up front
1. Value is mainly in workstation and Xeon data and analytics work. For consumers (games, DirectStorage assets), data is compressed, not filtered, so ST1 covers that path.
2. The filter must parse record formats (Parquet or Arrow pages, for example). A fixed-function filter is limited, and a programmable one costs area.
3. Inline filtering interacts with ST4 inline encryption: decrypt first, then filter. The order is fixed in the I/O tile.
4. QoS: the filter runs inside V1's Tier-3 storage class, so it must not add jitter to Tiers 1-2.

## Open question for Francis
Q: Should the I/O tile get an inline near-storage filter (IAA-class primitives in the NVMe path), with Computational Programs host support only as a driver-level option?

> **Update (round 200):** Phison (SC26, Nov 2026) previewed a computational SSD with an NPU and 64 GB at 130 GB/s (10-100x less transfer claimed; concept stage). The device side is showing signs of life, but the 0.6 confidence is held. The internal 130 GB/s vs the ~24-32 GB/s host link shows the gap near-storage filtering saves. No re-rank. See round200/213-ST2-SECOND-PASS.md.
