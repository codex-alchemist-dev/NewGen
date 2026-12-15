| Tile | Node now | Count | mm² each | 175 W game / CPU (W each) | 2 kW (W each) | logic/SRAM/fixed-PHY % of area | Always-on |
|---|---|---|---|---|---|---|---|
| Compute Tile | 04A | 4 | 42.7 | 12/5/2/2 / 28.5 | 119 | 60/40/0 | no |
| Elementalist E1080 (Xe5 V2) | 04A | 4 | 305.0 | 20.81 +1.69 base / 1.39 +0.11 base | 254.38 +20.62 base | 64/36/0 | no |
| Kache Kore 4 GB bLLC | 04A | 1 | 413.6 | 7 / 8 | 30 | 0/100/0 | no |
| LP Island (16 UHE + 16 LPE) | 06E | 1 | 29.8 | 1.5 / 6 | 8 | 63/37/0 | yes |
| Arc Druid D390 LP (14 Xe4E) | 06E | 1 | 13.4 | 0.2 / 1.0 | 2 | 64/36/0 | partly (LP iGPU) |
| HNPU 256 TOPS | 04A | 1 | 7.1 | 4 / 0.5 | 20 | 54/46/0 | no |
| LPNPU 88 TOPS | 06E | 1 | 4.0 | 0.5 / 0.5 | 1.4 | 67/33/0 | yes |
| Thread Director | 04A | 1 | 4.0 | 0.5 / 0.6 | 1 | 84/16/0 | yes |
| QuickSync BionzXR (8 cores) | 06E | 1 | 35.1 | 1.0 / 0.3 | 6 | 75/25/0 | no |
| Klangkerne + SoRT (stacked) | 14A-E | 1 | 18.0 | 0.6 / 0.3 | 0.7 | stated fixed | partly |
| 2D Kanvas (2DKR) | 14A-E | 1 | 9.6 | 0.3 / 0.4 | 0.5 | 89/11/0 | yes (desktop) |
| I/O (TB6, PCIe 6/7, USB4) | 14A-E | 1 | 51.2 | 3 / 3 | 8 | 70/0/30 | partly |
| Display Engine (6 out) | 14A-E | 1 | 28.9 | 2.5 / 2.5 | 4 | 77/0/23 | yes when screen on |
| Killer S1 (Wi-Fi 7 / 5G / BT) | 14A-E | 2 | 33.4 | 1.0 / 1.0 | 2 | 80/0/20 | partly (Wi-Fi standby) |
| PSM (CSME 2.0, Pluton, vPro) | 14A-E | 1 | 17.2 | 0.3 / 0.3 | 0.5 | 94/6/0 | yes |
| IPU 8.2 (201 MP) | 14A-E | 1 | 30.1 | 0.0 / 0.0 | 2 | 89/11/0 | no |
| MFX QuickSync (LP) | 14A-E | 1 | 19.0 | 0.2 / 0.2 | 1 | 94/6/0 | yes (LP media) |
| GNA 5.0 | 14A-E | 1 | 7.7 | 0.1 / 0.1 | 0.2 | 93/7/0 | yes |
| ZAM stack (Intel ZAM, ~161 GB, ~5.3 TB/s peak) | DRAM | 8 | 166.1 | from bandwidth / from bandwidth | from bandwidth | DRAM | self-refresh |
| Memory Controller (8x HBM4E-class ZAM + DDR6) | 14A-E | 1 | 140.2 | from bandwidth / from bandwidth | from bandwidth | 15/3/82 | partly (self-refresh) |

ZAM + MC power comes from bandwidth: DRAM 1.2 pJ/bit, MC 0.6 pJ/bit, stack idle 0.503 W, MC idle 0.8 W. ZAM TB/s: game 1.5, CPU 1.0, 2 kW 20.0 (ZAM ~196 W + MC ~97 W at 2 kW). Photonic base (fabric): game 6.0 W, CPU 5.0 W, 2 kW 10 W.

| Node | Logic density vs 22 nm | SRAM density vs 22 nm | Energy/op vs 22 nm | Status |
|---|---|---|---|---|
| 22nm | 1.0x | 1.0x | 1.0 | True |
| N4P | 8.5x | 4.4x | 0.4 | True |
| N3B | 13.0x | 4.6x | 0.33 | True |
| 14A-E | 16.0x | 4.4x | 0.22 | extrapolated from Intel 18A/14A |
| 06E | 60.0x | 9.2x | 0.1 | False |
| 04A | 85.0x | 12.3x | 0.08 | False |

There is no leakage factor in the model, and the energy factor is not used to compute power: HotSpot takes the per-tile watts set by hand in scenarios_x9.json, so a node change today moves AREA only. SRAM area: CACTI 7, 1.08 mm²/MB at 22 nm × cell factor (1.0 LLC, 1.3 L0-L2, 2.0 multi-port RF). GPU = 305 mm² footprint override (logic die on a 06E SRAM base die).
