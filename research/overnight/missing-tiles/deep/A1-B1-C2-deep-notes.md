# Deep notes: A1 data engine, B1 memory tagging, C2 post-quantum engine

## A1. Home tile for V1's Xeon accelerators (QAT/DSA/IAA/DLB)

**Correction:** V1 X7/X9 SKU pages already list QAT, DSA, IAA and DLB as technologies. They have no tile, node or size in V1. The notes below are about giving them a home and sizing it, not about adding them.

**How V1 already points at it.** ENQCMD/ENQCMDS (listed on Solar Eclipse and Sunset Cove) write a 64-byte work descriptor to a device's shared work queue portal; Intel built them for DSA and IAA. With a home tile present on every family (not only Xeon), any process on any core can submit copies, fills, CRC or compression jobs with no syscall and no lock, which is "scalability through cores" applied to data movement.

**What it serves on Eventide (all named in V1):**
| Flow | V1 source | A1 job |
|---|---|---|
| NVMe → DDR6 staging | ZAM page, DirectStorage 2.0 tier 1 | decompress (Zstd/GDeflate/LZ4) + verify CRC on the way in |
| DDR6 → ZAM prefetch | "memory scheduler pre-fetches" | bulk copy, scheduled by HWTD prediction |
| cold pages | (new) | compress to DDR6 (zswap-style), 1.5-3× effective capacity on cold data |
| TB6 / 2.5GbE / Wi-Fi | I/O, Killer S1 | AES-GCM + PQ handshakes (C2 lane) |
| BionzXR / IPU capture to NVMe | BionzXR "stream or encode RAW frames" | copy + encrypt + checksum RAW streams |

**Sizing logic.** The DDR6 ↔ ZAM path is the widest software-visible copy path off Kache. A dual-channel DDR6-9600 controller is on the order of 150 GB/s if a DDR6 channel is 64-bit-class (DDR6 channel width not final publicly, S). One complex should sustain that path plus NVMe ×2 (~48 GB/s), so ~200 GB/s copy and ~50-100 GB/s compression per complex. Two complexes on X9 (one per ZAM controller pair), one on Core Ultra, a cut-down one (crypto + small copy) on Atom/Core 500.

**Shared formats with Elementalist V2's GPU decompressor (KEPT):** GDeflate 1.0, Zstd, LZ4. A page A1 compressed in DDR6 can be filled straight into the GPU path. One format table, two engines.

## B1. Hardware memory tagging

**Tag cost.** 4-bit tag per 16-byte granule = 3.125% of memory.
- 2 TB X9 max: 62.5 GB of tags. 4 GB Kache Kore: 128 MB of tags.
- Route 1, carve-out: reserve 3.125% of ZAM/DDR6 as tag space; the controller fetches tags alongside data (Arm MTE on most SoCs, AmpereOne optimisations per arXiv 2511.17773).
- Route 2, ECC side-band (**grounded, shipping on AmpereOne**, arXiv 2511.17773): tags live in spare ECC bits, 4 bits per 16 B. Two layouts: SECDED-128+4+9 keeps full reliability; SymbolECC-64-14+2 borrows 2 parity bits and still reports 100% detection, 100% correction of bounded faults and 99.98% of unbounded. Zero capacity cost. V1 already has inline ECC on Xeon 500, and Atom has in-band ECC on LPDDR6X.
- Measured cost on AmpereOne (sync mode): mid-single-digit slowdown on most cloud workloads (MySQL −3.6%, vbench −5%, nginx +2%); SPEC CPU 2017 rate geomean −7.6%, mostly from allocator/kernel behaviour rather than the tag check itself (with a tag-aware allocator route the paper even shows gains). Hardware tricks that hide it: tags travel with the line through caches, early line fetch for tagged stores, tag-aware store-to-load forwarding.
- Route 3, tag cache in Kache Kore SRAM hot tier: tags for hot lines live on-package; misses go to the carve-out. This keeps tag checks off the ZAM latency path, which matters because ZAM is +40% latency vs GDDR7 by V1's own figure.
**Cores.** Tag check in the load/store pipeline of all five classes; Apple and Arm show it is cheap in "async/asymmetric" modes and costs low single-digit % in synchronous mode. Atom (LPE-only A3) gets it too, which matters most on phones where exploit chains target browsers and messaging.
**Interaction.** Pairs with V1 CET (control flow) and SGX-NG; ChkTag is the x86 name Intel and AMD announced, so Eventide shipping it in 2028 is on-roadmap behaviour, not invention.

## C2. Post-quantum engine

**Algorithm set (CNSA 2.0 alignment):** ML-KEM-1024 (key exchange), ML-DSA-87 (signatures/attestation), LMS or XMSS (stateful hash signatures for firmware, which CNSA 2.0 names for firmware signing), AES-256, SHA-384/512, SHA-3/SHAKE.
**Placement.**
- PSM: small NTT + Keccak core for EGP secure boot (verify each tile's signed firmware with LMS/ML-DSA-87), attestation tokens (ML-DSA-87), anti-rollback counters unchanged. Hybrid mode (P-384 + ML-DSA-87) during the transition so Pluton/Windows and EGP/Alloy OS both verify.
- A1 crypto lane: bulk ML-KEM for TLS/VPN handshakes (Chrome and Cloudflare already default to hybrid ML-KEM).
**Size cost to flag up front:** ML-DSA-87 signatures are ~4.6 KB and public keys ~2.6 KB, versus ~100 bytes for ECDSA-P384. EGP's "measurement cache" and attestation tokens grow ~40×; boot ROM and key vault need room for it.
**Why now:** CNSA 2.0 wants quantum-resistant firmware signing preferred from 2025 and exclusive by 2030. Eventide ships 2028 and V1 sells Xeon 500 as "Government deployable", so its firmware chain should be PQ from day one.

**Boot-time check (C2):** a deployed FPGA PQC accelerator (arXiv 2609.04058; Kintex-7 at 100 MHz, measured end-to-end over PCIe) verifies ML-DSA-65 in ~1.3 ms and does ML-KEM-768 decaps in ~0.7 ms. Even at that slow FPGA speed, verifying ~20 tile firmware images at secure boot costs ~25 ms. A hardened PSM engine at hundreds of MHz-GHz would be far faster, so PQ secure boot costs Eventide no visible boot time. The real costs are signature/key storage (above), not speed.
