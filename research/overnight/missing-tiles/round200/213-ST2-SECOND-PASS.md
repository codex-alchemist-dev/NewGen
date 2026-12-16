# Round 200: ST2 second pass (inline near-storage filter + optional NVMe Computational Programs host support)

> **Update (round 254):** Third pass: Linux NVMe policy (kernel 7.3) requires "wide consensus" for new features, which Computational Programs lacks while devices are concept-stage. ST2b becomes an Intel/Windows driver option, not a mainline-Linux assumption; ST2a is unaffected. No re-rank. See round254/287-ST2-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 55, value 0.20, conf 0.6 (cut from 0.7 in r141 because the device-side market had stalled). Status N. r141 split it into ST2a (host inline filter, kept) and ST2b (Computational Programs host support, optional).

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for computational storage/SSD and near-storage: **zero hits**. DirectStorage still appears widely (counts printed in this round's run). r141 stands: V1 has DirectStorage 2.0, PCIe 6.0 x4 NVMe (~24 GB/s on the I/O tile page, ~32 GB/s in the ZAM diagram), and Xeon IAA filtering on in-memory data, but no near-storage filter. G.

## New evidence
- **Phison computational SSD** (HWBusters, Nov 21 2026, after SC26):
  - an NPU (rated at 36,800 DMIPS) plus **64 GB of memory at 130 GB/s** next to the NAND;
  - runs PyTorch, vLLM, OpenVINO and llama.cpp on the drive;
  - scan/filter-style processing, claiming **10-100x less data transfer** "for applicable workloads".
  - Status: **concept stage**, with no sampling or ship date. The host interface is not disclosed.
  - G (report) / A (claims).

## What it changes
- **ST2b (device side) shows signs of life again.** r141 cited the 2025 stall (SmartSSD shelved, ScaleFlux and SNIA flat). In Nov 2026 a major controller vendor is back with an NPU-plus-DRAM design aimed at AI frameworks, not FPGAs. It is still only a concept, so it does not justify raising confidence. It does keep ST2b's "driver-level option" worth holding.
- **The bandwidth gap that motivates near-storage work is concrete:** the Phison drive's internal memory runs at 130 GB/s, versus V1's ~24-32 GB/s PCIe 6.0 x4 host link (4-5x). Any selective scan done inside the drive or at the I/O tile saves that link. The 10 %-selective example in r141 (24 -> 2.4 GB/s written) is the host-side version of the same effect. G (arithmetic) / A (selectivity).
- **No re-rank.** ST2a's value doesn't depend on the device market, and ST2b is still concept-only.

## Rule (proposed, unchanged in substance)
- ST2a: inline IAA-class filter in the I/O-tile NVMe path, after ST4 inline decrypt, inside V1's Tier-3 storage QoS.
- ST2b: host driver support for the NVMe Computational Programs command set (ratified Jan 2024), so Phison-class AI SSDs can be used when they ship. Near-zero silicon.

## Still open
Francis Q (r141): add the inline filter?
