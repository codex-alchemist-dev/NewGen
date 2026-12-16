# r330 — Freshness pass, rank 52: P4 (UCIe partner-chiplet port on the photonic base)

**Status:** extension of the approved 14A-E tech-roster UCIe 1.1 48G (Klangkerne/PSM to the photonic base). In v2-docs UCIe otherwise appears only as the electrical comparator for FOveros 2.0 (UCIe-A, about 0.25 pJ/bit, under 2 ns TX+RX; FOVEROS-2-V2.md l.19, l.71, l.79; ARCHITECTURE.md l.20, l.29). No v2-docs line opens a third-party chiplet port. Proposed, Francis decides. No re-score (value 0.23).

## Trade-off first
All tile-to-tile data is photonic (Francis rule), so a UCIe port is only for outside partner chiplets that cannot speak FOveros 2.0. It adds an electrical PHY and shoreline on the photonic base for a use that no V1 SKU has. Its main value is ecosystem (NewGen members' chiplets), not performance, which is why it ranks low.

## What is new (2026)
- **UCIe 4.0 released (Nov 12 2026):** moves from chiplet connectivity to system-level integration and brings memory into chiplets (TechPowerUp, HPCwire "tackles the memory wall", Jon Peddie). This is newer than r144's UCIe 3.0 note (Aug 2025: 48/64 GT/s, manageability).
- Effect: a UCIe 4.0-class port could also attach partner memory chiplets, which touches C4 (CXL dock memory) and the kept third memory controller. Still a port for outside parts, not a replacement for ZAM or FOveros 2.0.
- v2-docs watch: new commit feab9f1 (Lunar Eclipse V2 bolder pass P7-P10, PR 344): CPU-core proposals only. New watch base = feab9f1.

## Effect on P4
Unchanged score. Note for Francis: if he ever wants partner chiplets, aim the port at UCIe 4.0, not 1.1, while keeping the approved 1.1 48G link for Klangkerne/PSM.

Sources: https://www.techpowerup.com/354735/ucie-consortium-advances-from-chiplet-connectivity-to-system-level-integration-with-ucie-4-0-specification ; https://www.hpcwire.com/2026/11/12/ucie-consortium-tackles-the-memory-wall-with-new-4-0-chiplet-spec/ ; https://www.jonpeddie.com/news/ucie-4-0-brings-memory-into-chiplets/ ; https://www.techpowerup.com/339619/ucie-consortium-introduces-3-0-specification-with-64-gt-s-performance-and-enhanced-manageability ; origin/v2-docs foveros-2/FOVEROS-2-V2.md l.19, l.71, l.79 ; nodes/14A-E/tech-roster.md.
