# Round 11: 2 kW dock ledger on HotSpot (+ per-channel ZAM PHY sleep)

Status: all PROPOSED. B6c, canon VC-fin LHP dock (dock_vcfin_lhp_base), grid 32, Unleashed 2 kW with ZAM at 42 TB/s. Scenarios r11_* in /tmp/fpc copy of fp.py (floorplan thread's files untouched). Results: sims/r11_hotspot/*.json + heat PNGs.

## Dock ledger (watts that the dock-tagged proposals add or remove)
| Line | Without proposal | With proposal | Check |
|---|---|---|---|
| Package power delivery | board VRs: ~356 W board loss, 2,667 A | IVR 97%: 62 W on package (88%: 273 W) | C20, C21, C28 |
| Ring tuning (31,250 rings) | classic heaters 106 W | athermal + NV trim 0.06 W (F1) | C30, C40 |
| ZAM refresh at hot ZAM | ~37 W and ~20% BW loss (JEDEC at 88.8 °C) | 06E-M 10×: ~4 W, ~2% loss (R4-4/R2-ZAM-1) | C11, C29 |
| V8 Redline ripple | +6.8 K at 1 ms bursts, uncontrolled order | firing order ≤0.8 K | C6, C14 |

## HotSpot (peak / compute / GPU / ZAM / photonic zone, °C)
| Case | Total W | Peak | Compute | GPU | ZAM | Photonic zone |
|---|---|---|---|---|---|---|
| r11_base: IVR 97% + F1 rings, ZAM 42 TB/s | 2,346 | **100.7** | 100.7 | 98.8 | 89.5 | 85.3 |
| r11_heaters: same, classic ring heaters (+106 W) | 2,452 | **117.8** | 103.9 | 100.1 | 90.3 | **117.8** |
| r11_retention: base + 06E-M 10× (ZAM −37 W) | 2,291 | **99.9** | 99.9 | 98.1 | 88.2 | 85.1 |
| r11_ivr88_heaters: worst (IVR 88% + heaters) | 2,641 | **122.5** | 110.0 | 106.2 | 94.5 | 122.5 |

(r11_base matches C34's grid-64 97% case, 101.0 °C, within 0.3 K.)

## Findings
1. **F1 is dock-critical too, not only battery-critical.** Classic heaters put 106 W into the photonic edge zone and make it the package hotspot at 117.8 °C, 13 K over Tj 105. With F1 the zone sits at 85 °C. F1's case tag changes to **both (critical on both)**.
2. The dock case holds at 105 °C only with **all three** dock items: IVR ≥92-97% (C21/C34), F1 rings, and the ZAM retention target. Remove any one and the peak goes over (heaters 117.8; IVR 88% 107.7 per C34) or margin shrinks.
3. The 06E-M retention gain at 2 kW is small thermally (−0.8 K, ZAM −1.3 K). Its real dock value is bandwidth: 20% → 2% refresh loss at 42 TB/s.
4. The V8 Redline firing order keeps burst ripple to ≤0.8 K on top of these steady peaks (C14), so it does not change the ranking.

## R11-1 · Per-channel ZAM PHY sleep (the next battery lever after R10-1) — PROPOSED
Script sims/zam_phy_sleep.py. A: PHY 0.15 W/stack active, 16 channels, the fast power-down keeps 30%.
- **Option A, lane drivers off on idle channels with the shared stack clock kept** (forwarded clock, no CDR relock): PHY 45 → 17 mW/stack, exit ~20-50 ns (A), still inside the HWTD's <100 ns. ZAM in power-down 1.24 → 1.02 W (×8). Efficiency-mode ZAM 1.76 → **1.55 W**.
- Option B, bias fully off: only 3 mW/stack more saving, at ~0.5 µs exit. Not worth it.
- **Verdict:** a modest lever (−0.2 W). What is left of the 0.127 W/stack is mostly the DRAM core (~60 mW, refresh-dominated, so 06E-M retention again) and the base die (~50 mW). The next lever after this is base-die power gating of everything except the controller state. Battery.
