# Eventide nodes: technology comparison (04A, 06E, 14A-E)

Each row lines up the analog for the same job on each node. Names are the roster names. "—" means the node's roster has no entry for that job.

| Category | Intel 04A | Intel 06E | Intel 14A-E |
|---|---|---|---|
| Transistor | Four-stack gate-all-around nanosheets; RibbonFET 3 (2D CFET) | Inversa (ferroelectric HfZrO gate stack on a nanosheet); RibbonFET 2 | RibbonFET 2 |
| Vt tuning | Per-sheet work-function tuning | Multi-Vt set; Self-referenced Vt ladder | — |
| Power delivery | PowerVia 2.0 backside power delivery | PowerDirect | PowerDirect backside power |
| Power gating | — (power gating is set at the island level, see Stacking) | Power islands; Cluster power gating | — |
| Regulators | — | On-die regulator per island | — |
| Cell library | — | Efficiency cells | — |
| SRAM / bitcell | Stacked SRAM on the 06E base | Signature cell (0.010 µm² bitcell, one shared low supply); Ferro-gated read port; Charge-shared bit line | — |
| Cache tiers | Oxide Gain-Cell Stack (Kache Kore tiers) | Private L1 and L2 | — |
| Interconnect metal | Ruthenium local interconnect; MoSi₂ contact; Intercalated graphene interconnect | Efficiency metal stack; Shared upper metal pitch | — |
| Litho | High-NA EUV patterning; Hyper-NA EUV patterning | High-NA EUV (parity with 14A) | High-NA EUV lithography |
| MIM / decoupling | Omni MIM 2 | Omni MIM decoupling | Omni MIM capacitors (397 fF/µm²) |
| Stacking | Native monolithic two-tier logic; Shared-gate vertical wire; ASSI 2.0 hybrid bonding at 0.4 µm | Cross-node Foveros base (SRAM base die under another node's logic) | Foveros Direct hybrid bonding (pitch below 5 µm) |
| Thermal | Bonded diamond spreader; Microfluidic cooling inside the logic tiers | — | — |
| Clocking | Turbo Cells 2 with V8 HyperBOOST; Photonic clock spine; Solar Eclipse clock route (6.5 GHz max turbo) | Resonant clock mesh; 06E-DVFS; Resonant reset tree | — |
| Body bias | — | Self-referenced Vt ladder (body bias per path and cluster) | — |
| Reliability | — | Cold-state registers (ferroelectric hold, no standby power) | — |
| Analog and PHY | Analog and PHY on mature nodes | Analog host | Mature-node analog and PHY |
| Family derivatives | 04A-P; 04A-E | — | 14A-E extended mature node; Intel 18A-P derivative |
| Logic density vs Intel 22 nm | 85× | — | 14× |
| Energy per operation (relative to 04A) | 1.0× (0.08 per operation) | 0.65× (about 0.052) | — |
| Operating voltage floor | 0.35 V | 0.3–0.4 V (Inversa full swing) | — |
| Node label | Intel 04A (0.4 nm-class) | Intel 06E (0.6 nm-class) | Intel 14A-E |

## Notes for the page writer

- **"Label" row:** read as the node name, since the product voice rule rules out status labels.
- **Density and energy:** 85× and 14× come from the X9 floorplan model (`fp.py`). 06E has no density number in its roster, so the cell is "—". 04A energy is the X9 model value; 06E energy is the efficiency-point figure from the coordinator ruling.
- **Empty roster entries in 06E:** "Adaptive body bias (ABB)", "Adiabatic clock lane", "Shallow front end" and "Wide structures at low power" have a name but no body text. The table leaves them out. The author should add text before they go on the page.
- **Power gating on 04A:** the 04A roster has no power-gating entry, so the cell says "—" and points to islands. This is a gap to fill if 04A needs its own gating story.
