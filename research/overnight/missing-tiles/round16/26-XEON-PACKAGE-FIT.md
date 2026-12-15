# Round 16: Xeon 500 package fit (X7 on V1's package, X9 on locked B6c)

This is research only, not V2. B6c and the tile-node table were read from v2-docs and not changed. Nothing here is decided. The numbers are in `xeon_fit.py` and `xeon_fit.out`; the method is the same as round 15.

## Inputs
- **V1.** X7 and X9 are on "58.5mm × 51mm" with 19–20 (X7) and 22–24 (X9) tiles. X7's config comes from V1's SKU model:
  - 2 compute tiles at 8/6/72
  - LP Island with 16 UHE + 16 LPE
  - Druid D390
  - E1080 ×1 (×2 on X-suffix parts)
  - HNPU 256 and LPNPU 88
  - BionzXR with 8 cores
  - Kache Kore 3 GB
  - 1 TB of ZAM
- **X9.** The locked B6c layout is 58.4 × 71.3 mm. Footprints come from the floorplan thread's tile-node table: 4 E1080 at 154.5 each, Kache 276.5 (2 tiers), 8 ZAM stacks, and a 143 mm² memory controller.
- **Xeon-only proposals.**
  - A1 accelerator home tile: 9.1 mm², ×2 on X9.
  - C3 photonic external I/O chiplet: 66 mm².
  - C4 CXL home agent: 1.3 mm².
  - C8 CGRA/eFPGA fabric: 27.5 mm².
  - A8 Ethernet/RDMA NIC: 12.2 mm².

  Together with A1 counted once, that is ~116 mm². I also add ~15 mm² for the common proposals.

## Result
| Case | Base footprint | Fill | + all adds | Without C3 |
|---|---|---|---|---|
| X7, 1 E1080, Kache 2 tiers, 4 ZAM stacks | 1,488 mm² | 53 % | 58 % | 56 % |
| X7, 2 E1080, Kache 2 tiers, 4 ZAM stacks (worst) | 1,642 mm² | 59 % | 63 % | 61 % |
| X7, 2 E1080, 1 TB as 2 taller ZAM stacks | 1,281 mm² | 46 % | 50 % | 48 % |
| X9 tile set on B6c (58.4 × 71.3) | 2,884 mm² | 73 % | 77 % | 75 % |
| X9 tile set on V1's 58.5 × 51 | 2,884 mm² | 103 % | 108 % | 106 % |

- **X7 fits easily on V1's package**, with every Xeon-only proposal included: at most 63 % fill.
- **The adds don't decide anything on Xeon either.** All of them come to +4–5 points of fill. C3 (66 mm²) is the only large item, and dropping it saves ~2 points.
- **X9 on B6c is 77 % with everything.** That is consistent with round 2, which placed the new tiles in B6c's existing slack. This area sum is a cross-check, not a placement.
- **The X9 tile set does not fit V1's 58.5 × 51 mm.** It comes to 103 % before any additions, and the 8-die ZAM bank (1,329 mm²) is the reason. This is not a new finding: the floorplan thread already flagged it ("V1 package is 58.5x51 mm … open for Francis"), and Francis chose B6c at 58.4 × 71.3. Nothing new to ask.
- **Biggest blocks.** On X7 they are ZAM (664 mm² for 4 stacks), E1080 (154.5 each), Kache (207 mm² at 2 tiers) and the compute tiles. ZAM stack height (Francis's capacity-by-height rule) is the strongest lever on every Core Ultra and Xeon package.

## Across all families (rounds 15 and 16)
| Package | Fill with all adds | Constraint |
|---|---|---|
| Atom 12 × 10 | needs a 3-level stack (~63 %) | V1's own 14A-E tiles |
| Core i500 35 × 30 | ≤58 % | none |
| Core Ultra 35 × 30 | U9 HX 82 % only with 1 ZAM stack + 4-tier Kache | ZAM + Kache + E1080 |
| Xeon X7 58.5 × 51 | ≤63 % | none |
| Xeon X9 B6c 58.4 × 71.3 | 77 % | none (already locked) |

**Conclusion.** None of tonight's proposals changes a package. The two real package questions are about V1's own tile sets: Atom (Q12) and U9 HX (Q13).
