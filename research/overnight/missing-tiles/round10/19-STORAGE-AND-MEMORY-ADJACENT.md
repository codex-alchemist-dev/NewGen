# Round 10: storage and memory-adjacent tiles (all proposed)

> **Merge note (consolidation pass):** ST4 extends round 1's **B3** (integrated storage controller with per-file encryption).

> **Re-scope (coordinator note, after reading v2-docs `docs/v2/intel/eventide/gpu/architecture/elementalist/game-compression.md`, read-only).** Francis has already approved, for Elementalist V2: hardware GDeflate/Zstd/LZ4 + GACL BCn un-shuffle decoders, compressed-resident assets decompressed on L3 fill, a ~100 GB/s storage-path + ~1 TB/s-per-tile engine, and DirectStorage 1.4 queues + VK_EXT_memory_decompression mapped onto one hardware queue. That doc also lists "P2P NVMe->GPU path (Eventide platform level)" as still needed. **ST1 is re-scoped so it does not duplicate that engine.** It is now only the storage-DMA side: (a) the P2P NVMe/UFS → GPU-queue path that feeds the Elementalist engine compressed, untouched; (b) a decode stage for non-GPU destinations (CPU/NPU data such as LZ4-packed model weights) and for families with no Elementalist tile. Per the SKU pages, 10 SKUs list an "Elementalist GPU Tile" section (6 Xeon 500 + 4 Core Ultra HX: E580/E770/E980/E1080); the other 97 list Arc Druid + 2DKanvas only. For (b) it reuses the Elementalist decoder-core design and format set, so it is one IP rather than two engines. Francis's call whether Druid lines get it.

This is research only, not V2. Francis decides every item. The numbers come from `storage_model.py` / `.out`, where **A** means my assumption and **G** means a public or V1 figure.

> **Correction (Dec 16, coordinator re-check):** 10 SKUs carry an Elementalist tile, not 6: the 6 Xeon 500 SKUs (E1080) plus the 4 Core Ultra 500 HX SKUs (U3-535HX E580, U5-555HX E770, U7-575HX E980, U9-595HX E1080). My first check sampled only U9-593U. So **97 SKUs** are Druid-only.

## V1 baseline (verbatim)

- **I/O tile (14A-E):** "NVMe 3.0 ~24 GB/s sequential PCIe 6.0 ×4 · 2 · M.2 2280 / U.2 Form-Factor". Need Technologies QoS puts "Storage (NVMe / PCIe SSDs)" in tier 3: "Scheduled reads/writes. Preemptable only by Tiers 1–2". It also has "VT-d & IOMMU".
- **All 107 SKUs:** "Intel® Volume Management Device (VMD) Hardware-level NVMe RAID and hot-plug management via the I/O tile."
- **Phones (49 Atom/Atom Ultra SKUs):** "UFS 5.0 · ~7 GB/s sustained · phone tiers use on-board UFS, not an NVMe slot". DirectStorage: "UFS 5.0 → LPDDR6X hot data · no Kache Kore staging tier on this line".
- **DirectStorage 2.0 (ZAM page):** "four tiers": "NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory … pre-fetches … into ZAM … pinned in the Kache Kore™ 4 GB bLLC". "Intel controls every layer: the NVMe controller, the PCIe 6.0 PHY, the DDR6 memory controller, the ZAM controllers, the Kache Kore bLLC". "Zero CPU staging. Zero driver copies." The diagram shows "NVME STORAGE PCIe 6.0 · SSD Assets ~32 GB/s". The Hardware Thread Director runs the predictive pre-fetch.
- **Security (PSM + SKUs):** Pluton 2.1 "BitLocker Key Isolation: Windows disk encryption keys are stored in Pluton". The PSM has "On-tile non-volatile memory, AES-256". All SKUs have TME-MK ("Full-memory AES-XTS encryption across ZAM and DDR6 paths") and Key Locker.
- **Xeon only:** QAT ("lossless compression") and IAA ("filtering, compression, decompression for in-memory databases").

**V1 grep (all page text + 107 SKUs) found zero hits for:** decompression on the DirectStorage path, computational/near-storage, persistent memory (apart from the PSM key store), Opal/SED/TCG, secure erase/sanitize/crypto-erase, an inline storage-encryption engine, ZNS/FDP.

## Reference points (checked live)

- **UFS 5.0** ([JEDEC via BusinessWire](https://www.businesswire.com/news/home/20251006092374/en/UFS-5.0-Is-Coming-JEDEC-Sets-the-Stage-for-the-Next-Leap-in-Flash-Storage)): "up to 10.8 GB/s", "inline hashing" for security, link equalization, an isolated PHY rail, MIPI M-PHY 6.0 HS-G6 at 46.6 Gb/s per lane, UniPro 3.0.
- **DirectStorage 1.4** ([Microsoft DirectX blog, Mar 2026](https://devblogs.microsoft.com/directx/directstorage-1-4-release-adds-support-for-zstandard/)): adds Zstd to "our multi-tier decompression framework with support for CPU and GPU decompression". It ships an open "Zstd GPU decompression compute shader". GACL gives "up to a 50% improvement in Zstd compression ratios". GPU partners are working toward "future hardware specific optimizations".
- **NVMe Computational Programs + Subsystem Local Memory command sets** ([NVM Express, Jan 17 2024](https://techpowerup.com/317928/nvm-express-announces-the-release-of-the-computational-storage-feature-specification)): "a host-driven, modular approach to computational programs".

## Coverage and proposals

| Item | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| **UFS 5.0 host controller** (phones) | "UFS 5.0 · ~7 GB/s sustained" | **Covered** | None. UFS 5.0's standard "inline hashing" is the hardware hook for round 7's **PH2** hash-on-read verified boot, so PH2 now uses it instead of inventing its own. |
| **NVMe controller** | NVMe 3.0 ×2 ports, ~24 GB/s each, VMD RAID, Need QoS tier 3 | **Covered** | Optional small add: host-side Flexible Data Placement hints from the HWTD's workload classes, to cut SSD write amplification. Firmware only. |
| **Decompression on the DirectStorage path** | V1: 4-tier walk, no decompression stage. **V2 (approved): Elementalist hardware decompression engine** on the 10 Elementalist SKUs (Xeon + Core Ultra HX) | **Covered on Elementalist SKUs by V2; storage-DMA side open** | **ST1 (re-scoped). Storage-DMA front-end:** (a) a P2P NVMe/UFS → Elementalist decompression-queue path (the platform item the V2 doc lists as needed), carrying compressed data untouched so the GPU engine does the decode. (b) The same decoder cores (one IP, same GDeflate/Zstd/LZ4/GACL set) in the I/O tile for non-GPU destinations and for the 97 Druid-only SKUs (Atom, Atom Ultra, Core, Core i500, non-HX Core Ultra). At 2:1, Atom UFS gives 14 GB/s out for ~0.1 W and Core Ultra NVMe 48 GB/s for ~0.4 W, versus ~1.1 / 3.8 W as Druid shaders (A: 8 vs 80 pJ/B). ~0.6–2 mm² (A). |
| **Computational / near-storage** | None | **Gap** (mainly workstation) | **ST2. NVMe Computational Programs host support + a near-storage filter stage** in the same I/O-tile path. A 10 %-selective scan at 24 GB/s writes 2.4 GB/s to DDR6 instead of 24 GB/s (90 % less staging traffic). On Xeon it reuses IAA-class filter primitives from V1; elsewhere it shares the ST1 cores. Xeon and Core Ultra first. |
| **Persistent memory** | None (PSM NV key store only) | **Gap** | **ST3. Battery-backed persistence domain** (eADR-class), *proposed*. A laptop or phone battery is itself a hold-up source, so a power-loss or 0 % event flushes a bounded dirty set to storage before shutdown. Atom: 48 GB in ~7 s, 21 J. X9: Kache 4 GB in 0.2 s, or a 64 GB dirty ZAM budget in 1.3 s, 80 J. Even the full 2 TB takes ~43 s and 0.71 Wh, but needs ≥2 TB free SSD. One ~1 Wh reserve below the user-visible 0 % covers all of them (A). Pairs with **C7** MRAM for LP Island state. |
| **Self-encrypting / inline storage crypto** | Pluton holds BitLocker keys; TME-MK covers memory only | **Partial.** Keys are covered; the storage data path isn't named | **ST4. Inline AES-XTS-256 storage engine** in the I/O tile's NVMe/UFS path, keyed from the PSM by Key Locker-style handles so the media key never reaches software. 1 engine for Atom, 2 for X9's 48 GB/s; ~0.06–0.4 W at 1 pJ/b (A). Plus TCG Opal pass-through for external SEDs. |
| **Secure erase / sanitize** | None | **Gap** | **ST5. One-command crypto-erase:** the PSM destroys the ST4 media key, making the drive unreadable in <1 ms (NIST SP 800-88 "Purge" by cryptographic erase). It also issues NVMe Sanitize / UFS purge so the flash itself gets cleared. Every family; Xeon/vPro fleets benefit most. |

## Short read

- **ST1 is now narrow.** Francis already approved the GPU-side decompression engine for Elementalist V2, so ST1 only adds the P2P storage → GPU-queue path it needs, plus the same decoder IP for the 97 SKUs with no Elementalist tile (Druid-only lines) and for CPU/NPU data.
- **Storage security is a natural PSM extension.** ST4 + ST5 reuse Pluton/Key Locker and add an inline engine and crypto-erase. That's small area and fits V1's isolated-PSM story.
- **ST3 is the most inventive.** It treats the battery as the persistence hold-up, which no datacenter part can do. The cost is a ~1 Wh hidden reserve. Francis's call.
- **Area:** ST1 ~0.6–2 mm² + ST4 ~0.3 mm² (A). ST2, ST3 and ST5 are mostly logic in the I/O tile and PSM. Everything is on the 14A-E I/O tile, except that the ST1 decoder cores fit 06E better under the node rule (mid-load logic). That placement is Francis's call.
