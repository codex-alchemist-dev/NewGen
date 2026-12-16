| Tile | Node | Count | mm² each | Box (mm) | Total mm² | Parts (mm² at node) |
|---|---|---|---|---|---|---|
| Compute Tile | 04A | 4 | 42.7 | 7.9×5.4 | 171 | 8x UHP Solar Eclipse (8-wide 4x2, 6.0 GHz): 5.4; 6x DP Sunset Cove V2 (16-wide 4x4, SMT2): 6.2; 72x SPE Venusmont (8 clusters of 9, 4-wide): 8.8; L0+L1+L2 per core/cluster: 11.6; L3: 2.1 |
| Elementalist E1080 (Xe5 V2) | 04A | 4 | 309.0 | 17.6×17.6 | 1236 | 220 Xe5 cores logic (16 XVE SIMD32 = 512 lanes, 16 XMX5, 4 RTU5, 2x sampler): 198.0; Register pool 2 MB/core (V2): 77.3; L1/SLM 1 MB/core (V2 kept, API audit batch 4): 25.1; XMX5 accumulator SRAM 256 KB/core (V2 kept): 6.3; L2 12 MB per tile (V1, Elementalist re-read PR 195): 1.1; V2 kept additions (2x XMX5 depth, 8 tri/clk, ray sorting, DGF, decompression, confidential computing, partitioning): 3.0; STACK FOOTPRINT (logic die; parts above total 357 mm2 across both dies): 309.0 |
| Kache Kore 4 GB bLLC | 06E | 1 | 553.0 | 23.5×23.5 | 553 | 4 GB SRAM: 480.8 |
| LP Island (16 UHE + 16 LPE) | 06E | 1 | 29.8 | 6.0×5.0 | 30 | 16x UHE Lunar Eclipse V2 (9-wide 3x3): 11.8; 16x LPE Darkmont (4 clusters): 3.8; UHE L0/L1/L2: 7.8; LPE L1/L2 + LP L3 8 MB: 1.5 |
| Arc Druid D390 LP (14 Xe4E) | 06E | 1 | 13.4 | 3.8×3.5 | 13 | 14 Xe4E cores (256 lanes): 7.4; RF/L1/L2: 4.2 |
| HNPU 256 TOPS | 04A | 1 | 7.1 | 2.9×2.4 | 7 | MAC arrays + vector DSP: 3.4; 32 MB scratchpad: 2.8 |
| LPNPU 88 TOPS | 06E | 1 | 4.0 | 2.2×1.8 | 4 | MAC arrays: 1.9; SRAM: 0.9 |
| Thread Director | 06E | 1 | 6.8 | 2.6×2.6 | 7 | 8 director cores (scheduler logic; 4x the V1-era tile, which is ASSUMED ~2-core equivalent): 5.2; SRAM (state tables, 4x): 0.9 |
| QuickSync BionzXR (8 cores) | 06E | 1 | 35.1 | 6.5×5.4 | 35 | 8x RAW ISP pipeline (per core 4.0): 6.9; 8x multi-codec encode+decode engines (AV2/AV1/VVC/HEVC/ProRes...; per core 6.0): 10.4; 8x image engines: NR, demosaic, AI subject recognition (per core 3.0): 5.2; shared transcode scheduler + DMA + camera RAW ingest: 0.4; line buffers 8 MB/core: 7.5 |
| Klangkerne + SoRT (stacked) | 14A-E | 1 | 18.0 | 4.7×3.8 | 18 | fixed (stated): 18.0 |
| 2D Kanvas (2DKR) | 14A-E | 1 | 10.8 | 3.3×3.3 | 11 | command ring fetch + rect dispatch + DMA/MMU: 0.9; scanline rasteriser + modernised blitter: 1.1; 8 alpha-blend units (FP16 RGBA, gamma-correct): 0.9; 16 overlay layer pipes (fetch, decompress, scaler, HDR): 4.5; glyph / subpixel-AA text unit: 0.6; framebuffer compression enc/dec: 0.6; line buffers 16 layers x 2 lines x 8K FP16: 0.6; glyph/tile cache: 0.2 |
| I/O (TB6, PCIe 6/7, USB4) | 14A-E | 1 | 56.3 | 9.5×5.9 | 56 | controllers: 37.1; SerDes PHYs (do not shrink): 14.0 |
| Display Engine (6 out) | 14A-E | 1 | 32.1 | 6.7×4.8 | 32 | pipes: 23.2; DP/HDMI/eDP PHYs: 6.0 |
| Killer S1 (Wi-Fi 7 / 5G / BT) | 14A-E | 2 | 37.2 | 7.0×5.4 | 74 | baseband: 27.9; RF/analog: 6.0 |
| PSM (CSME 2.0, Pluton 2.1 + EGP, vPro) | 14A-E | 1 | 19.5 | 4.8×4.0 | 19 | security (dual root of trust: Pluton 2.1 + Eventide Guardian Protocol) + PUNIT: 16.7; SRAM/ROM: 1.0 |
| IPU 8.2 (201 MP) | 06E | 1 | 8.7 | 3.2×2.7 | 9 | ISP: 6.5; line buffers: 1.4 |
| MFX QuickSync (LP) | 14A-E | 1 | 21.5 | 4.9×4.4 | 22 | decode: 18.6; SRAM: 1.0 |
| GNA 5.0 | 14A-E | 1 | 8.7 | 3.0×3.0 | 9 | accelerator: 7.4; SRAM: 0.5 |
| ZAM stack (Intel ZAM, 256 GB, ~5.3 TB/s peak) | DRAM | 8 | 166.1 | 13.8×12.0 | 1328 | stack footprint: 166.1 |
| Memory Controller (2x ZAM ctrl, 8 ZAM PHYs + DDR6) | 14A-E | 1 | 143.2 | 12.0×12.0 | 143 | 8x ZAM PHY (Intel ZAM, 2048-bit each, sized like an HBM4-width PHY; analog, does not shrink): 96.0; 8x channel controllers + interleave/scheduler + ECC: 22.3; DDR6 dual-channel controller + PHY: 8.0; queues / reorder buffers: 3.9 |

Total die + stack footprint: **3778 mm²** (before gaps and the base-die margin).
