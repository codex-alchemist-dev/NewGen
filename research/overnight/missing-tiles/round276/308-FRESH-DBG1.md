# Round 276: freshness pass, top-10 item 7, DBG1 (cross-tile trace hub, global FOveros timestamp)

Research only. Newest source before this pass: Aug 2025 (r228).

## Search (Dec 16 2026)
- "chiplet debug trace standard UCIe DFx manageability CoreSight multi-die timestamp 2026" (standard).
- New to this research: **MIPI Debug Over UCIe**. The MIPI page says it is still in development, with v1.0 "expected for adoption in 2026". It carries basic debug control (e.g. halt-mode run control) and trace streams over the UCIe mainband and/or sideband, extends the UCIe Manageability Baseline and DFx architectures, and lets debug and functional traffic share the link. The page does not mention timestamps and names no adopters.
- Also hit: UCIe 2.0 manageability/DFx coverage (Tom's Hardware, Intel Foundry blog, SemiEngineering) and Siemens on UCIe 3.0 manageability verification (Sep 2025). Already in line with r144/r228.

## Effect
- No re-score. DBG1 stays confidence 0.9, rank 7.
- Proposed extension (wording only): DBG1 frames its trace in the MIPI Debug Over UCIe format where a tile speaks UCIe (Klangkerne and PSM on the approved 14A-E UCIe 1.1 48G, and P4 partner chiplets), so standard debug tools can read it. Inside the package the trace still rides FOveros 2.0, since all tile-to-tile data is photonic. The global FOveros timestamp stays DBG1's own addition, because the MIPI spec page does not cover time alignment.
- Watch item: if MIPI Debug Over UCIe v1.0 is published, check whether it defines a cross-die timestamp.

Sources: https://www.mipi.org/specifications/debug-over-ucie ; https://www.tomshardware.com/tech-industry/ucie-20-specifications-standardize-management-architecture-and-3d-packaging-across-different-chiplets
