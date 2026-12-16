# r326 — Freshness pass, rank 48: C4 = tile-tech IO3 (CXL dock memory)

**Status:** merged into tile-tech IO3. The kept 14A-E tech-roster P8 gives the I/O tile a **64G multi-protocol PHY for PCIe 6.0, CXL 3.0 and 56G Ethernet** (tech-roster.md l.57, l.76). So the CXL link itself is kept; what C4/IO3 adds is the dock-side CXL Type-3 memory tier, managed by the memory controller's tier engine. No v2-docs line mentions dock memory or Type-3. Proposed, Francis decides. No re-score (value 0.50; two-machine pooling remains, r41).

## Trade-off first
CXL memory sits about 190-270 ns away versus about 100 ns for ZAM (tile-tech C49), and the X9 already has up to 2 TB of ZAM, so the dock tier is a capacity tier, useful mainly for very large model weights or KV caches while docked. Going to CXL 4.0 speeds would need a 128 GT/s PHY on the I/O tile; the kept PHY is 64G (CXL 3.0). Staying on the kept 64G PHY costs nothing new; asking for a 128G CXL 4.0 PHY would be a roster change for Francis.

## What is new
- **CXL 4.0 released (Nov 18 2025):** doubles bandwidth to 128 GT/s and extends memory pooling to multi-rack setups.
- **Synopsys CXL 4.0 IP (2026):** reaches 128 GT/s and claims about 3.6x faster KV-cache offload than SSDs. That is the same use case C4 targets in the dock.
- v2-docs watch: new commit be33821 (Elementalist V2 SKU pass draft, PR 328; Arc E lineup naming E1070/E1060, small-die clocks and stacks). Nothing on I/O, CXL or tiles. New watch base = be33821.

## Effect on C4
Unchanged score. Optional note for Francis: the kept CXL 3.0 PHY is enough for C4; CXL 4.0 is the upgrade path.

Sources: https://www.businesswire.com/news/home/20251118275848/en/CXL-Consortium-Releases-the-Compute-Express-Link-4.0-Specification-Increasing-Speed-and-Bandwidth ; https://www.blocksandfiles.com/ai-ml/2025/11/24/cxl-40-doubles-bandwidth-and-stretches-memory-pooling-to-multi-rack-setups/1709444 ; https://www.storagereview.com/news/synopsys-cxl-4-0-ip-hits-128-gt-s-claims-3-6x-kv-cache-offload-over-ssds?type=Enterprise ; origin/v2-docs nodes/14A-E/tech-roster.md l.57, l.76 ; tile-tech dossiers/15-16-display-io.md l.39, sims/CHECKS.md l.60.
