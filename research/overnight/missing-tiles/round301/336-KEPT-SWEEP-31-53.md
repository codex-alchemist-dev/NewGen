# 336 · Kept-decision sweep, value ranks 31-58 (round 301)

Why: r296 found C9 (Wi-Fi 8) already kept on the approved 14A-E roster, and r298 found the kept Heat-Aware Refresh Ladder. Most of this research predates Francis's Dec 16 post-lock decisions, so every lower-ranked item was grepped against the kept files in one pass (/tmp/sweep.py): FRANCIS-DECISIONS.md, nodes/*/DECISIONS*.md, tech-roster.md, 14A-E README.md, SECURITY.md, RELIABILITY.md, ELECTRICAL.md, LOW-VOLTAGE-0.2V.md, elementalist/*.md and foveros-2/DECISIONS.md, all on origin/v2-docs. Noisy terms (Thread, pose) were re-run whole-word (UWB, 802.15.4, NFC, IMU, VIO: 0 hits). Proposed only; Francis decides.

| Rank | Item | Key terms | Kept hits | Verdict |
|---|---|---|---|---|
| 31 | XB1=DS1+DS2 | skip-scan, Puretone | none | not covered |
| 32 | PW3+PW4 | bypass charging, charge-aware | none | not covered |
| 33 | B6=AUD3 | haptic | none | not covered |
| 34 | P3 | NPU partition | none | not covered |
| 35 | H1 | row-grain, subarray | none | not covered |
| 36 | PW1 | EPR, USB PD | 2 false hits | not covered |
| 37 | B4 | UWB, 802.15.4, NFC (whole word) | none | not covered |
| 38 | PH1 | Connected/Modern Standby | none | not covered |
| 39 | R2 | MLO, link parking | none | not covered |
| 40 | DSP3 | scaler, colour engine | xmx5.md l.26 temporal tile skipping (GPU, not display) | not covered |
| 41 | CAM1 | MIPI, C-PHY, D-PHY | tech-roster l.81 SoundWire only; P8 has no camera PHY | not covered (node-lock Q 4a stands) |
| 42 | C5=Z3 | GEMV, ZAM base-die logic | targets.md l.19 (already the basis); ai-pf-target.md l.13 SRAM CIM (GPU L1, different place) | already an extension; unchanged |
| 43 | A5 | DLB | none in kept files (V1 SKU pages only) | not covered |
| 44 | A7 | IMU, VIO (whole word) | none | not covered |
| 45 | CAM5 | denoise | GPU denoiser items only (XMX5, p-bits) | not covered |
| 46 | R1-R7 | poison, chipkill, lockstep, patrol scrub | none beyond r264's ECC/scrub/DICE | unchanged since r264 |
| 47 | C7 | MRAM, NV flops | 06E-only NV flops (04A RELIABILITY l.82) | unchanged; node-lock Q 4b |
| 48 | C4=IO3 | CXL | **tech-roster l.57/l.76: 64G PHY for PCIe 6.0 + CXL 3.0 on the I/O tile** | partly: PHY kept; CXL 3.2/4.0 dock pooling protocol remains. M row, no score change |
| 49 | H2 | PIM, LPDDR6 | none | not covered |
| 50 | A4+PW2 | 48 V, GaN | diamond carrier only (false hit) | not covered |
| 51 | XB2 | AV2 | none | not covered |
| 52 | P4 | UCIe | tech-roster l.80 UCIe 1.1 48G (already the basis) | unchanged |
| 53 | DSP1 | DSI, eDP | none | not covered |
| 54 | ST2 | NVMe, near-storage | game-compression.md P2P NVMe path (different job) | not covered |
| 55 | A1 | QAT, DSA, IAA | false hit (TPM ML-DSA) | not covered |
| 56 | C3 | Lightmatter, L200 | kept all-photonic on-package fabric (multi-tile.md l.6); external chiplet not kept | unchanged |
| 57 | D2 | 2DKR, compression | 06E DECISIONS l.31 (2DKR stays 14A-E); nothing on compressed surfaces | not covered |
| 58 | A8 | Ethernet, RDMA, 1588 | **tech-roster l.74/l.76: 224G SerDes for Ultra Ethernet + 64G PHY with 56G Ethernet on the I/O tile** | **partly: PHYs kept. Re-scored cost 4.0 -> 2.0**; remaining = MAC/RDMA transport + IEEE 1588 timestamp unit |

**Result:** no new drops. One re-score (A8 cost 4.0 -> 2.0; value roughly doubles but stays near the bottom). One partial note (C4: CXL 3.0 PHY kept). Top 10 unchanged.
