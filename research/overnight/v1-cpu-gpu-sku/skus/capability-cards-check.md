# SKU capability cards: which card appears where (Dec 16, research only, not V2)

Every SKU page ends with a grid of capability cards (`capCard()` in the generator). Parsed from all 107 committed pages: **51 distinct cards**. 38 appear on all 107 SKUs with one fixed text; 12 appear on Xeon only; 3 have per-family text (vPro, SGX EPC size, V8). This pass checks each fixed text against what the family actually has. Severity L unless noted; product questions flagged.

## Cards whose fixed text names hardware a family doesn't have

| ID | Card (on all 107) | Text names | Families without it |
|---|---|---|---|
| CC-1 | AES-NI / SHA-NI | "on UHP and DP cores" | Atom, Atom Ultra, Core 500 (no UHP/DP): 61 SKUs |
| CC-1 | Intel® Deep Learning Boost | "AMX-INT8 / AMX-BF16 … on UHP/DP cores, complementing HNPU and XMX5" | no UHP/DP: 61; no HNPU: i500 + Atom (69); no XMX5: 97 |
| CC-2 | Idle States | "across all five core classes" | every family except Core Ultra and Xeon (i500 has 2 classes, Core 500 2, Atom 1–2) |
| CC-2 | Intel® VT-x / VT-d / EPT | "exposed across all active Compute Tiles" | Atom, Atom Ultra, Core 500 (0 Compute Tiles) |
| CC-3 | Intel® Total Memory Encryption — Multi-Key | "across ZAM and DDR6 paths" | Atom (LPDDR6X, no ZAM), i500 (no ZAM) |
| CC-3 | Intel DirectStorage 2.0 | "from DDR6 through ZAM to the Kache Kore bLLC" | Atom (no ZAM, no Kache), i500 (no ZAM). Row values per family are right (TT-4) |
| CC-4 | AFFINITY™ Power System | "hardware-enforced by Thread Director and the LPNPU co-pilot" | i500 (no LPNPU, see decisions/Q4) |
| CC-4 | Intel® Threat Detection Technology | "NPU + hardware performance-monitor anomaly detection" | i500 (no NPU) |

These are one generator pattern (fixed text on every family). They are page copy, listed so nothing is missed; they also show the same i500 gaps as decisions/Q4.

## Product points

- **CC-5 (M, product): enterprise manageability on phones.** vPro Eligibility ("business-class systems"), AMT ("out-of-band remote management via CSME 2.0 … even when … powered off"), SIPP ("15-month image-stability window for enterprise deployment") and VMD ("NVMe RAID … via the I/O tile") appear on all 49 Atom / Atom Ultra phone SKUs, which store on UFS 5.0. Real vPro, AMT and VMD are PC/workstation features. Question for Francis (Q69): do phones get Eventide's manageability stack (a fleet-managed enterprise phone is a real niche), or is it PC-only?
- **CC-6 (L): where AMX lives.** Xeon's AMX card says "Tile-based matrix multiply units on DP cores"; Deep Learning Boost (all SKUs) says "AMX … on UHP/DP cores"; the Solar Eclipse page lists AMX as a present ISA pill on UHP. Two of three say UHP has AMX.
- **CC-7 (L): TSX only on Xeon.** The Transactional Synchronization Extensions card appears only on the 6 X SKUs, while the Solar Eclipse page lists TSX-NI as present on the UHP core, which Core Ultra and i500 also carry.
- **CC-8 (Backed): Xeon-only datacenter set.** QAT, DLB, DSA, IAA, RDT, TDX, SGX (512 GB / 1 TB EPC by tier), Run Sure, UPI and four SST cards appear only on X. This matches the coordinator note on Xeon-only SKU tech and fits either reading of decisions/Q3 (mobile workstation or server).
- **CC-9 (Backed): security stack is uniform.** Pluton 2.1 + EGP dual root, Boot Guard, TXT, CET, Key Locker, Secure Key, MBEC, VT-rp, OS Guard, XD on every SKU: one security story from phone to Xeon.

Related: TT-1..7 (skus/tooltip-check.md), decisions/Q3, decisions/Q4, cpu/01 (Solar Eclipse ISA pills).
