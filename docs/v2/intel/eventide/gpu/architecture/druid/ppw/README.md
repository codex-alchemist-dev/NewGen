# D390 V2 performance-per-watt build-up, round 2 (proposed)

> **Superseded figures.** This is the round 2 build-up (3.40×, with ×1.06 regulators, a 30% leakage share and an "Inversa library" factor). Round 3 replaced those three lines (D14 ×1.086, 10% leakage, no Inversa factor). The current chain is round-5-figures.md §F: worst title 4.03×, headline ~4.0× lead / ~3.4× conservative.

Francis (Dec 17): "Best and most over engineered? 😁 I'm sure your figures change after the technologies you add anyway." He chose "Go wide: 20 cores" for D10 on a card (Dec 17, 20:55 UTC). D10 is favoured by Francis but still proposed, not locked.

- **Baseline:** Arc B390, Cyberpunk 2077 1080p Ultra, 47.7 fps at about 39 W GPU, so 1.22 fps/W (Notebookcheck).
- **Target:** RTX 5060 Laptop, about 77.5 fps, so 2.88× B390 at 22 W. With the required ≥10% margin: **3.17×**.
- **Files:** `ppw_buildup.py` (all assumptions inline), `ppw_buildup.svg`, `table.txt`.

## Round 2 changes (Lumen's checks)
1. **D10 sized with the 06E V/f model, not a fixed guess.**
   - Model: ELECTRICAL.md §7h alpha-power fit (α = 1.3, Vt = 0.12 V, 2 GHz at 0.30 V, about 7.8 MHz/mV).
   - V1 D390 at 2.4 GHz needs about 357 mV. 20 cores at 1.68 GHz need about 262 mV (0.73×, steeper than the 0.89× generic estimate, because Druid sits near threshold).
   - Leakage is explicit and scales with core count and V, not with clock; I_leak is held constant, which is conservative.
   - Result: ×1.45 at a 30% leakage share, ×1.56 at 20%. The 6 extra cores are power-gated per core on light frames, using V1's existing gating, so they add no leakage there.

   | Cores | Clock | V | ×, 20% leakage | ×, 30% leakage | Shader area |
   |---|---|---|---|---|---|
   | 16 | 2.10 GHz | 313 mV | 1.22 | 1.19 | +14% |
   | 18 | 1.87 GHz | 283 mV | 1.41 | 1.34 | +29% |
   | **20** | 1.68 GHz | 262 mV | 1.56 | 1.45 | +43% |
   | 24 | 1.40 GHz | 232 mV | 1.77 | 1.58 | +71% |

2. **No double counting between micro-voltage and regulators.** The micro-voltage step (×1.12) removes voltage margin: the setpoint sits 1–2 mV above each island's measured Vmin instead of a fixed process, temperature and ageing guard band. The regulator term (×1.06) counts conversion loss only (>90% vs about 85%) and no voltage margin. They act on different losses. Open: regulator efficiency at D10's lower voltage and higher current is unsized.
3. **Margin priced.**
   - **D4 floor:** on a worst-case title (depth prepass, almost no overdraw), D4 drops from ×1.15 to ×1.03. Only the on-chip blend and render-target traffic remains.
   - **Render-target compression into Kache:** ×1.03. Lossless colour compression plus render targets held in Kache instead of ZAM. Not on Atom, which has no Kache.
   - **Inversa low-leakage library in the shader array:** ×1.08. It takes the leakage share from 30% to 20% and re-runs D10. Cell area is unsized.

## Results
| Path | × B390 | fps at 22 W | vs 5060 target |
|---|---|---|---|
| Typical title | 3.41 | 91.8 | +18% |
| Worst title (D4 floor) | 3.06 | 82.2 | +6% |
| Worst title + Kache RT compression | 3.15 | 84.7 | +9% |
| **Worst title + Kache RT compression + Inversa library** | **3.40** | **91.5** | **+18%** |
| Typical title + both | 3.80 | 102 | +32% |

**The headline holds with ≥10% headroom on the worst title only with both margin items added.** Without them the worst title is +6% to +9%.

**Proposed headline (awaiting Francis):** D390 at about 3.4× the performance per watt of Arc B390, RTX 5060 Laptop-class raster at 22 W with margin.

Not in the headline, by design: D3 (capped content), D5/D6 (ray-traced titles), D9 and GPU Blink (idle and low-activity energy).
