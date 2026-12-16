# Round 115: PH2 assumption audit (instant verified cold/update boot)

Research only; everything here is proposed. Sources: round7/16 (PH2 model, 262 → ~59 ms), round10/19 (UFS 5.0 inline hashing hook). Status **E** (extends V1 PSM Boot Guard + measured boot). Confidence 0.8, value 1.60 (rank_all.out).

## V1 check first (re-grepped every Intel/Eventide page)
- The PSM has "Secure Boot Chain: Each bootloader, kernel, and firmware component is cryptographically measured on first execution. Deviations halt the system", plus "Measured boot, Intel Boot Guard, anti-rollback counters NIST SP800-193 compliant". SKU pages list Boot Guard.
- Darkmont's Connected Standby gives "zero boot delay" for ordinary wakes.
- **V1 states no cold or update boot time.** PH2 is about speed on top of V1's chain, so it remains an extension and not a re-proposal.

## In short
- **Every part has a precedent:**
  - Android dm-verity checks blocks "only when each one is accessed… When read into memory, the block is hashed in parallel". It does this because hashing everything up front means "Devices would take long periods to boot".
  - coreboot "will write the RAM training results to flash for future use" because "RAM training is time intensive".
  - JEDEC UFS 5.0 lists "Inline Hashing for greater security".
- **Correction: PH2 does not need C7 MRAM.** Round 7 kept LPDDR6X training values in C7 MRAM, but standard practice stores them in boot flash (coreboot's MRC cache), which removes the dependency. The training cache must be MAC'd by the PSM, since it is attacker-reachable boot input. Invalidation on configuration change follows coreboot (a CRC check).
- **Still A:** what UFS 5.0 "inline hashing" actually does (host or device side, algorithm, granularity) is not public in the JEDEC release. If it is device-side, PH2 relies on the device's hash only as an accelerator and keeps the PSM-anchored root hash as the trust point, as dm-verity does.
- **Verdict:** holds. Confidence 0.8 and value 1.60 are kept; no re-rank. Removing the C7 dependency helps, but the UFS hashing semantics stay unknown.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Hash on read, overlapped with load | **G** | dm-verity: blocks hashed as read, verified up a tree to a signed root hash. |
| 2 | 96 MB at UFS 5.0 ~7 GB/s = 14 ms | **G (arithmetic)** | V1 "~7 GB/s sustained". UFS 5.0 peak "up to 10.8 GB/s" (JEDEC) gives 9 ms. |
| 3 | SHA-384 in software ~48 ms, crypto never the bottleneck | **A** | Unchanged. Hardware hash on the path removes it entirely. |
| 4 | LPDDR training ~200 ms dominates | **A / G pattern** | coreboot: "RAM training is time intensive". The saved-training cache is the standard fix. |
| 5 | Training values kept in C7 MRAM | **Replaced** | Boot flash (MRC-cache pattern) works without C7. MRAM is optional. |
| 6 | Training cache needs integrity | **A, new requirement** | A PSM MAC on the cache record, plus a CRC to detect configuration changes (coreboot pattern). |
| 7 | UFS 5.0 inline hashing semantics | **A (unknown)** | The JEDEC release says only "Inline Hashing for greater security". |
| 8 | ~59 ms to a verified kernel | **A** | Unchanged model; still dominated by restored training plus the PQ verify chain. |

## Changes (proposed)
- PH2: the training cache moves to boot flash, MAC'd by the PSM. The C7 dependency is removed, which also updates the dependency graph (round 42).

## Sources
- Android Open Source Project, "Implement dm-verity".
- coreboot docs, "Sandy Bridge Raminit" (training results saved to flash).
- JEDEC UFS 5.0 announcement (BusinessWire, Oct 2025).

> **Update (round 172):** #7 placement is resolved. UFS 5.0 inline hashing is "in the host controller interface" (UFSHCI 5.0, JESD223G, Mar 2026), so it runs host-side in Eventide's I/O tile, at line rate (96 MB ≈ 9 ms at 10.8 GB/s). The algorithm is still unpublished. The PSM-anchored root stays the trust point. See round172/177.
