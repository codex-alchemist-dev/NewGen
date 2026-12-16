# Round 172: PH2 second pass (instant verified cold/update boot)

> **Update (round 226):** Third pass: training-cache mechanism grounded (AMD Memory Context Restore, patents 11,176,986 / 11,682,445) but no public ms figure; ~200 ms / ~59 ms stay A. Rank 23 unchanged (round226/249).

Research only; everything here is proposed. Francis decides. PH2 is rank 22 (value 1.60, confidence 0.8, status E). It extends V1's PSM Secure Boot Chain, Boot Guard, measured boot and SP800-193 anti-rollback.
- First audit: r115 (round115/120). It grounded hash-on-read on dm-verity and the training cache on coreboot's MRC cache, and removed the C7 MRAM dependency.
- It left #7 open: "what UFS 5.0 inline hashing actually does".
- Numbers re-checked across r7, r10, r16, r19 and r115.

## V1 check (first)
- r115's grep stands. The PSM Secure Boot Chain says "each … component is cryptographically measured on first execution. Deviations halt the system". It also lists Boot Guard, measured boot and SP800-193. Darkmont lists Connected Standby "zero boot delay". Atom uses UFS 5.0 (eventide-v1-sku-tech).
- **V1 states no cold or update boot time.** PH2 stays an extension.

## A/S numbers still open
| # | Number | Label after r115 | Status |
|---|---|---|---|
| 3 | SW SHA-384 ~48 ms | A | Superseded if #7 holds (see below) |
| 4 | LPDDR training ~200 ms dominates | A / G pattern | Kept |
| 6 | PSM MAC on the training cache | A (requirement) | Kept |
| 7 | **UFS 5.0 inline hashing semantics** | A (unknown) | **Weakest: checked this round** |
| 8 | ~59 ms to verified kernel | A | Kept |

## Weakest item: where UFS 5.0 inline hashing lives
- JEDEC's March 2026 publication (via StorageNewsletter, 30 Mar 2026):
  - JESD220H is UFS 5.0. It offers "Advanced data protection with inline hashing", "performing data integrity checks directly within the storage path".
  - JESD223G is **UFSHCI 5.0**.
  - Sequential RW is up to 10.8 GB/s over 2 M-PHY 6.0 HS-G6 lanes at 46.6 Gb/s per lane.
- Embedded Computing Design (26 Jun 2026) puts it more precisely: **"inline hashing support in the host controller interface"**, so that "cryptographic operations [are] offloaded from the CPU to the memory system".
- **Result:** #7 moves from A (unknown) to **G (host-side, in the UFSHCI path)**, with the **algorithm and granularity still unpublished (A)**.
  - Host side is the better case for PH2. The hash engine sits in Eventide's own UFS host controller on the I/O tile, inside the trust boundary, not in the third-party device.
  - The hash happens as the data streams in. That is exactly dm-verity's hash-on-read, done in hardware at line rate.
  - So #3 (software SHA-384 ~48 ms) drops out of the critical path. Verification time becomes ≈ read time: 96 MB at 10.8 GB/s ≈ **9 ms** (r115 arithmetic).
- **Proposed rules:**
  - The UFSHCI hash results feed a dm-verity-style tree whose **root hash is signed and anchored in the PSM** (the V1 Secure Boot Chain). The host controller is an accelerator, not the trust root.
  - If the JEDEC algorithm turns out weaker than PH2's PQ-chain choice (e.g. SHA-256 vs SHA-384), use the inline hash for the leaf blocks only. The PSM then verifies the upper tree with its own algorithm.
- **Trade-off up front:** the leaf hash algorithm is fixed by JEDEC, not by NewGen. Overriding it means an extra NewGen-specific engine in the I/O-tile path (~0.01 mm², cf. r164's CAST figures).

## Verdict
- Confidence stays 0.8. #7 is now G for placement, but the algorithm is still unknown, and ~59 ms still rests on the A training-cache model (#4, #8).
- Value 1.60, rank 22. The model gains a ~9 ms hardware verify.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- StorageNewsletter, "Updated JEDEC UFS and Memory Interface Standards" (30 Mar 2026): https://www.storagenewsletter.com/2026/03/30/updated-jedec-universal-flash-storage-ufs-and-memory-interface-standards/ (fetched; JESD220H, JESD223G UFSHCI 5.0, inline hashing, 10.8 GB/s).
- Embedded Computing Design (26 Jun 2026): https://embeddedcomputing.com/technology/storage/advancing-flash-memory-performance-for-the-edge-ai-era (fetched; "inline hashing support in the host controller interface").
- JEDEC press release URL from search (fetch failed: server error).
- dm-verity and coreboot (via r115).
