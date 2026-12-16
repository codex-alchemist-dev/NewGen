# I/O tile: aggregate bandwidth and link efficiency (reference only)

This is overnight research, not V2. It extends [dossier 06](dossiers/06-IO.md) with arithmetic only; naming questions (TB6 vs TB5, PCIe 6 vs 7) stay in that dossier's open questions. Nothing here is a decision.

## V1's figures (I/O page and hub)
- "Thunderbolt 6 · 160 Gbps sym · 240 Gbps boost". Ports: "4 ×".
- "PCIe 6.0 · 64 GT/s per lane · ×4 (NVMe)". Two independent ports.
- NVMe "~24 GB/s sequential".
- USB4 Gen 5 at 80 Gbps (shared with TB6).
- Intel 2.5GbE.

## Arithmetic

| Item | Calculation | Result | Reading |
|---|---|---|---|
| TB6 vs real TB5 | TB5 is 80 Gbps symmetric / 120 Gbps boost (Intel spec, not fetched tonight) | **exactly 2×** | Consistent generational step |
| NVMe on PCIe 6.0 ×4 | 4 × 64 GT/s = 256 Gbps = 32 GB/s raw per direction | 24 GB/s = **75%** of raw | Realistic, even conservative. Real Gen5 ×4 SSDs reach about 14.5 of 16 GB/s (~90%, not fetched tonight) |
| All 4 TB6 ports at boost | 4 × 240 Gbps | 0.96 Tbps | — |
| Both PCIe 6.0 ×4 ports | 2 × 256 Gbps | 0.51 Tbps | — |
| **I/O tile peak aggregate** | + 2.5 GbE (USB4 is shared with TB6) | **≈1.47 Tbps** | **0.33% of the 448 Tbps fabric** |

## Findings (reference only)
1. **V1's I/O numbers close.** TB6 is a clean 2× of TB5, and NVMe at 24 GB/s leaves about 25% headroom on PCIe 6.0 ×4. If anything, the 24 GB/s figure is conservative.
2. **The I/O tile's aggregate is about 1.47 Tbps,** a little above the 0.5–1.2 Tbps used in FABRIC-LOAD. That file has been corrected to ≈1.5 Tbps. Its total moves to about 72–94 Tbps, still 16–21% of the fabric.
3. Nothing new for OPEN-QUESTIONS. Dossier 06's five naming and spec questions already cover the I/O tile.
