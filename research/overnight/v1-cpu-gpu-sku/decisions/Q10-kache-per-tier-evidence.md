# TOP-10 #10 · Kache Kore per tier: fixed 4 GB everywhere, or 0.5–4 GB by tier? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: overview (Kache Kore sections, GPU cards, comparison lines), SKU model `kacheGB` per tier, SKU pages (capacity and latency rows). Related: Q22, M4, CA-2.

## 1. The short version

Every architecture-level mention in V1 says **4 GB, ~8 ns**. The SKU pages scale Kache from **0.5 GB to 4 GB by tier** and quote **9 ns typical** (12 ns on Core 500, which has no Compute Tile). Atom and Atom Ultra have none. The ladder is not monotonic: X7 (Xeon) gets 3 GB, less than U9 and I9 (4 GB).

## 2. What V1 says

**Overview / architecture (verbatim):** "KACHE KORE™ L4 4GB bLLC"; "4GB bLLC / L4 cache on Intel 04A"; "The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data"; "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared"; "4 GB bLLC — 40× AMD V-Cache size"; E1080 card "Memory: Kache Kore™ L4 (4 GB bLLC) + ZAM"; "the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency". SKU ZAM rows: "masked for hot data by Kache Kore™ (~8ns)".

**SKU pages:** "Kache Kore™ L4 / bLLC: N GB · shared cache interposer at the physical center of the package"; "Kache Kore™ Round-Trip Latency: 9 ns typical" (12 ns on Core 500). Atom: "Not present · phone-scale package has no room for the bLLC interposer".

| Tier | 3 | 5 | 7 | 9 |
|---|---|---|---|---|
| Core 500 (C) | 0.5 GB | 1 GB | 2 GB | 3 GB (12 ns) |
| Core i500 (I) | 1 GB | 2 GB | 3 GB | 4 GB |
| Core Ultra 500 (U) | 2 GB | 3 GB | 3 GB | 4 GB |
| Core Xeon 500 (X) | | | 3 GB | 4 GB |
| Atom / Atom Ultra | none | none | none | none |

## 3. Readings V1 supports

1. **4 GB is the full Kache tile; SKUs enable part of it** (Backed with a reading). The overview describes the architecture at full size (the flagship); the SKU pages sell harvested or fused-down capacities, as real L3 sizes vary by SKU on one die.
2. **8 ns vs 9 ns is "best case" vs "typical"** (Backed with a reading). "~8 ns" appears where Kache masks ZAM for hot data; "9 ns typical" is the SKU round-trip row. 12 ns on Core 500 fits a package with no Compute Tile next to Kache.
3. **Kache as a scalable stack** (Extend). In the coordinator's V2 notes Kache becomes stacked tiers (SRAM hot tier + gain-cell tiers) at the package centre; per-tier capacity could then be a tier count, not a fused-off die. That is Francis's V2 topic; noted here only because it changes what "per tier" means.

## 4. Points that need a call

- **One number or a ladder?** If a ladder, the "4 GB" architecture lines become "up to 4 GB".
- **X7 at 3 GB** below U9/I9 at 4 GB: intended (cost) or a slip? The Xeon tagline is "No compromise".
- **U5 = U7 = 3 GB**: two tiers with the same capacity.
- **Core i500 keeps Kache** (1–4 GB) while its family page says "The classic tier. No LP complexity." (see brief Q4).
- **Latency:** one figure (8 or 9 ns) plus the 12 ns Core 500 case.

## 5. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. 4 GB everywhere Kache exists** | SKU rows become 4 GB; Kache is a fixed tile. Simplest; removes the tier ladder. |
| **B. Ladder, "up to 4 GB"** | Keep 0.5–4 GB; fix the order (X7 ≥ U9/I9; U5 ≠ U7); architecture lines say "up to". |
| **C. Ladder by stack height** | Capacity set by the number of stacked tiers per SKU (ties into the V2 Kache design, Francis's call). |

## 6. Related

- INCONSISTENCIES.md M4, CA-2; cpu/08-cache-ladders.md, cpu/11-cache-vs-real.md; decisions/Q4 (i500).
