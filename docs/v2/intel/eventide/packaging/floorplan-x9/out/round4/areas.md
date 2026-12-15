| Tile | Node | Count | mm² each | Box (mm) | Total mm² | Parts (mm² at node) |
|---|---|---|---|---|---|---|
| Compute Tile | 04A | 4 | 42.7 | 7.9×5.4 | 171 | 8x UHP Solar Eclipse (8-wide 4x2, 6.0 GHz): 5.4; 6x DP Sunset Cove V2 (16-wide 4x4, SMT2): 6.2; 72x SPE Venusmont (8 clusters of 9, 4-wide): 8.8; L0+L1+L2 per core/cluster: 11.6; L3: 2.1 |
| Elementalist E1080 (Xe5 V2) | 04A | 4 | 359.1 | 19.0×19.0 | 1436 | 220 Xe5 cores logic (16 XVE SIMD32 = 512 lanes, 16 XMX5, 4 RTU5, 2x sampler): 198.0; Register pool 2 MB/core (V2): 77.3; L1/SLM 1 MB/core (V2 kept, API audit batch 4): 25.1; XMX5 accumulator SRAM 256 KB/core (V2 kept): 6.3; L2 (assumed): 5.6 |
| Kache Kore 4 GB bLLC | 04A | 1 | 413.6 | 20.3×20.3 | 414 | 4 GB SRAM: 359.6 |
| LP Island (16 UHE + 16 LPE) | 06E | 1 | 29.8 | 6.0×5.0 | 30 | 16x UHE Lunar Eclipse V2 (9-wide 3x3): 11.8; 16x LPE Darkmont (4 clusters): 3.8; UHE L0/L1/L2: 7.8; LPE L1/L2 + LP L3 8 MB: 1.5 |
| Arc Druid D390 LP (14 Xe4E) | 06E | 1 | 13.4 | 3.8×3.5 | 13 | 14 Xe4E cores (256 lanes): 7.4; RF/L1/L2: 4.2 |
| HNPU 256 TOPS | 04A | 1 | 7.1 | 2.9×2.4 | 7 | MAC arrays + vector DSP: 3.4; 32 MB scratchpad: 2.8 |
| LPNPU 88 TOPS | 06E | 1 | 4.0 | 2.2×1.8 | 4 | MAC arrays: 1.9; SRAM: 0.9 |
| Thread Director | 04A | 1 | 4.0 | 2.0×2.0 | 4 | scheduler logic: 0.9; SRAM: 0.2 |
| QuickSync BionzXR (8 cores) | 06E | 1 | 9.6 | 3.4×2.8 | 10 | 8 media cores: 6.5; line buffers: 1.9 |
| Klangkerne + SoRT (stacked) | 14A-E | 1 | 18.0 | 4.7×3.8 | 18 | fixed (stated): 18.0 |
| 2D Kanvas (2DKR) | 14A-E | 1 | 4.0 | 2.0×2.0 | 4 | fixed (stated): 4.0 |
| I/O (TB6, PCIe 6/7, USB4) | 14A-E | 1 | 51.2 | 9.0×5.7 | 51 | controllers: 32.5; SerDes PHYs (do not shrink): 14.0 |
| Display Engine (6 out) | 14A-E | 1 | 28.9 | 6.4×4.5 | 29 | pipes: 20.3; DP/HDMI/eDP PHYs: 6.0 |
| Killer S1 (Wi-Fi 7 / 5G / BT) | 14A-E | 2 | 33.4 | 6.6×5.1 | 67 | baseband: 24.4; RF/analog: 6.0 |
| PSM (CSME 2.0, Pluton, vPro) | 14A-E | 1 | 17.2 | 4.5×3.8 | 17 | security + PUNIT: 14.6; SRAM/ROM: 1.0 |
| IPU 8.2 (201 MP) | 14A-E | 1 | 30.1 | 6.0×5.0 | 30 | ISP: 24.4; line buffers: 2.9 |
| MFX QuickSync (LP) | 14A-E | 1 | 19.0 | 4.6×4.2 | 19 | decode: 16.2; SRAM: 1.0 |
| GNA 5.0 | 14A-E | 1 | 7.7 | 2.8×2.8 | 8 | accelerator: 6.5; SRAM: 0.5 |
| ZAM stack (Intel ZAM, 128 GB, ~5.3 TB/s peak) | DRAM | 8 | 132.0 | 11.0×12.0 | 1056 | stack footprint: 132.0 |
| Memory Controller (8x HBM4E-class ZAM + DDR6) | 14A-E | 1 | 140.2 | 11.8×11.8 | 140 | 8x HBM4E-class PHY (2048-bit each; analog, does not shrink): 96.0; 8x channel controllers + interleave/scheduler + ECC: 19.5; DDR6 dual-channel controller + PHY: 8.0; queues / reorder buffers: 3.9 |

Total die + stack footprint: **3528 mm²** (before gaps and the base-die margin).
