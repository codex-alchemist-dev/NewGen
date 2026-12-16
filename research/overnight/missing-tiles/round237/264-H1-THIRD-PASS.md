# Round 237: H1 third pass (ZAM row-grain activation)

Item: H1, rank 36, value 1.07, conf 0.8. Second pass: round185/193.

## Movable assumption
r185's HBM4 full-access ~2.1-3.2 pJ/bit (A, rule of thumb + vendor % gains). A published absolute figure would fix the ZAM-vs-HBM4 gap and the size of H1's array-side headroom.

## Fresh sources (G)
- Samsung Newsroom, "Samsung Ships Industry-First Commercial HBM4" (12 Feb 2026): 11.7 Gb/s (to 13), up to 3.3 TB/s per stack, 4 nm logic base die + 1c DRAM. "40% improvement in power efficiency" vs HBM3E via low-voltage TSVs and PDN optimisation, and "advanced low-power design solutions into the core die" because I/O doubled to 2,048. **No pJ/bit given.**
- Siemens EDA blog, HBM3E/HBM4 IC design guide (24 Apr 2026): efficiency only as ratios (HBM4 "60% improved efficiency over HBM2/2E"). **No pJ/bit.**

## What it changes
- Still no vendor absolute pJ/bit in late 2026, so the r185 range stays A. The gap stays "about 2-2.5x below HBM4" (A).
- Samsung's own wording puts its HBM4 power work in the **core (array) die** as well as TSVs, because array-side energy now matters once I/O doubles. That supports H1's premise that most remaining access energy is array-side. G (wording) / A (share).
- No re-rank. Conf stays 0.8; the deciding question (does the kept 1.2 pJ/bit already assume fine-grained rows?) is still Francis's.
