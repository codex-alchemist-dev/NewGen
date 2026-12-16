# Round 185: H1 second pass (ZAM row-grain activation)

> **Update (round 237):** Third pass: Samsung HBM4 (Feb 2026) and Siemens (Apr 2026) give only % gains, no pJ/bit; the HBM4 range stays A. Samsung puts low-power work in the core (array) die, which supports H1. No re-rank. See round237/264-H1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 36, value 1.07, conf 0.8. Status N. Estimate (r3/r129): ~36 W at 20 TB/s docked (~19 % of the kept 192 W), ~1.5 W undocked.

## V1 re-check
Grepped Intel/Eventide/** (style and script stripped) for row buffer, row activation, sub-array, page size, and ZAM...pJ. **Zero hits.** r129 stands: V1 gives no ZAM row, bank or activation detail. G.

## New evidence
- **HBM interface energy:** Samsung HBM3 interface 0.29 pJ/bit (Chae et al., ISSCC 2023) and Intel HBM3 host PHY 0.5 pJ/bit (Mehta et al., VLSID 2025), both via BEP Research "The Bandwidth Tax". The article stresses these are interface/PHY only, not full stack access. G.
- **HBM4 efficiency:** SK hynix HBM4 mass production (The Register, Sep 12 2025): 2,048 I/O, 10 Gb/s, "more than 40 percent" better power efficiency. Micron HBM4 "over 20%" and Samsung "40%" vs HBM3E; Samsung HBM4E a further 16 %. G. No vendor publishes an absolute HBM4 pJ/bit.

## What it changes
- **The r129 "~3x below HBM" framing is softened.** With HBM3E at roughly 3.5-4 pJ/bit full access (A, common rule of thumb, not re-sourced) and HBM4 at 20-40 % better, HBM4 lands at ~2.1-3.2 pJ/bit (A). The kept ZAM 1.2 pJ/bit is about **2-2.5x** below that, not 3x.
- **The I/O share in ZAM's 1.2 pJ/bit is small.** ZAM tile links are photonic at ~0.08 pJ/bit (V1). Even an electrical HBM-class interface costs only 0.29-0.5 pJ/bit (G). So most of the 1.2 pJ/bit is array-side (activation + column + TSV/bond). r129's 40 % activation share is therefore plausible, if anything conservative (A). That **supports** H1's headroom.
- The double-count risk is unchanged: if Francis's 1.2 pJ/bit already assumes small rows, H1's increment shrinks. It is still open.
- **No re-rank.** The new numbers move both ways (smaller gap to HBM4, bigger array share), and the deciding question is still Francis's.

## Rule (proposed)
Unchanged from r129. The ZAM base die picks the grain per access: open-page for streams, a 64 B grain for random (RT/BVH, KV gather). Grain-select routing is ~1 % of the logic die (AMD patent precedent).

## Still open
Does the kept ZAM 1.2 pJ/bit assume full-row or fine-grained activation? (Francis.)
