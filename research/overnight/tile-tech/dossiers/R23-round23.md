# Round 23: what could break the 2 kW dock route? (HotSpot sensitivity)

Status: check only. B6c, grid 32, scenarios built from c7_*_z42 (IVR loss interpolated between the 97% and 88% cases). Results in sims/r23_hotspot/*.json.

| Case | Total W | Peak °C | Compute | GPU | ZAM | Photonic zone |
|---|---|---|---|---|---|---|
| Base: IVR 97%, ZAM 42 TB/s, canon dock (C67) | 2,346 | 100.7 | 100.7 | 98.8 | 89.5 | 85.3 |
| IVR 95% | 2,385 | **101.9** | 101.9 | 100.1 | 90.4 | 86.2 |
| IVR 92% | 2,446 | **103.9** | 103.9 | 102.0 | 91.7 | 87.8 |
| IVR 97%, **worst dock corner** (h 60, 1.5 m², vapour 47.2 °C) | 2,346 | **116.2** | 116.2 | 114.2 | 104.5 | 99.8 |
| Worst dock, ZAM at the decided DVFS ~20 TB/s | 2,029 | **111.3** | 111.3 | 109.1 | 96.4 | — |

## Findings
1. **The IVR has margin.** Even at 92% the peak stays under 105 °C (103.9) with ZAM at the 42 TB/s peak. This confirms C34's "≥92%" floor on the canon dock.
2. **The dock's worst corner is the real load-bearing factor.** It already ran ~109 °C in the floorplan's own runs without the ZAM peak. With ZAM at 42 TB/s it reaches 116.2 °C, and 111.3 °C even with ZAM held at 20 TB/s.
3. **On a worst-corner dock the sustained ceiling is ~1.83 kW of package power** (0.0316 K/W above a 47.2 °C vapour). That is the job Francis gave the HWTD: it governs to the thermal budget rather than a hard limit ("We have HWTD for a reason"). Two options sit inside existing decisions: the HWTD trims ~200 W of compute/GPU on a hot day, or ZAM steps to its decided ~20 TB/s DVFS point. Neither is a new proposal.
4. Nothing here is a new item. The route's load-bearing parts are the dock spec (coordinator canon), F1 (C67) and the IVR at ≥92%.
