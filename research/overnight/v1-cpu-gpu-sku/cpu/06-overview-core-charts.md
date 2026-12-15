# Overview "Core Architecture Comparison" charts, read back to numbers

Source: overview `Intel/Eventide/index.html` L2088–L2290, the three SVG charts under "Thread Director Analytics · Architecture Efficiency" ("PERFORMANCE PER WATT · ALL CORE CLASSES", "CLOCKS PER WATT · FREQUENCY vs POWER", "IPC PER WATT · INSTRUCTIONS PER CYCLE"). Each curve's path points were converted to values from the chart's own axis ticks: x = 0–20 W (45 → 320 px), y from the 0/2/4/6/8 (or 0–1.0×, 0–10 GHz) labels. Values are what the chart draws, to ±0.1. Numbers only.

## Read-back values (point by point)

**Relative perf vs active power**
| Core | points (W : rel. perf) |
|---|---|
| LPE | 0.7:0.08 · 1.8:0.18 · 3.3:0.25 · 4.7:0.29 · 6.2:0.31 |
| UHE | 0.7:0.12 · 2.9:0.31 · 5.1:0.47 · 7.6:0.56 · 9.8:0.58 |
| SPE | 3.3:0.07 · 6.2:0.18 · 9.1:0.27 · 12.0:0.32 · 14.9:0.34 · 17.8:0.36 |
| DP | 4.0:0.07 · 6.9:0.25 · 9.8:0.47 · 12.7:0.67 · 15.6:0.79 · 18.5:0.84 |
| UHP | 6.9:0.04 · 9.8:0.28 · 12.7:0.61 · 15.6:0.89 · 18.5:1.03 · 20.0:1.08 |

**Frequency (GHz) vs active power**
| Core | points | Page max turbo |
|---|---|---|
| LPE | 0.7:1.39 · 1.8:1.94 · 3.3:2.33 · 4.7:2.56 · 6.2:2.67 | 3.0 |
| UHE | 0.7:1.78 · 2.9:2.89 · 5.1:3.78 · 7.6:4.33 · 9.8:4.56 | 4.8 |
| SPE | 3.3:1.67 · 6.2:2.50 · 9.1:3.06 · 12.0:3.44 · 14.9:3.67 · 17.8:3.78 | 3.6 |
| DP | 4.0:2.33 · 6.9:4.17 · 9.8:5.56 · 12.7:6.56 · 15.6:7.11 · 18.5:7.33 | **5.2** |
| UHP | 6.9:2.78 · 9.8:5.28 · 12.7:7.50 · 15.6:9.00 · 18.5:9.72 · 20.0:10.00 ("10 GHz BURST") | 6.0 (V8 10) |

**IPC vs active power**
| Core | points | End value |
|---|---|---|
| LPE | 0.7:1.69 … 6.2:2.13 | 2.13 |
| UHE | 0.7:2.89 … 9.8:4.18 | 4.18 |
| SPE | 3.3:2.44 … 17.8:3.56 | 3.56 |
| DP | 4.0:4.67 … 18.5:7.78 ("720-ENTRY ROB" callout) | 7.78 |
| UHP | 6.9:4.00 … 20.0:7.33 | 7.33 |

## Findings

| ID | Severity | Finding |
|---|---|---|
| CH-1 | Medium | **DP frequency curve runs to 7.33 GHz** at 18.5 W, 41% above Sunset Cove's 5.2 GHz max turbo. The DP curve passes 5.2 GHz at about 9 W. |
| CH-2 | Medium | **UHP curve passes its 6.0 GHz max turbo at ~10.5 W and keeps climbing to 10 GHz** at 20 W. V1 defines 10 GHz as a V8 HyperBOOST burst across an 8-core octet, but the chart draws it as one core's continuous frequency/power curve. |
| CH-3 | Low | SPE curve ends at 3.78 GHz, above its 3.6 GHz turbo; LPE ends at 2.67 (turbo 3.0) and UHE at 4.56 (turbo 4.8), so those two stop short of their turbo. |
| CH-4 | Low | IPC ratio DP / UHP on the chart is 7.78 / 7.33 = 1.06. The page claims (+38% and +18% over the same PTL P-core) imply 1.38 / 1.18 = 1.17. |
| CH-5 | Low | Per-core power ranges on the chart (SPE to 17.8 W, LPE to 6.2 W) vs page power facts: Darkmont "0.18W per core", system "1–5 W"; Venusmont "sub-µW idle" with no stated active max; Lunar Eclipse "1.2–8 W" (chart UHE goes to 9.8 W). The chart doesn't say whether it is per core or per class. |
| CH-6 | Note | IPC is drawn as rising with power for every class (e.g. LPE 1.69 → 2.13). The chart gives no reason. |
| CH-7 | Note | Read-back IPCs give an order: DP 7.8 > UHP 7.3 > UHE 4.2 > SPE 3.6 > LPE 2.1. No CPU page states an absolute IPC, so these are V1's only absolute IPC numbers. |

Coverage note: of the five CPU pages, only Lunar Eclipse has a data chart (PPW vs PTL LP-E, already read in H6 / `cpu/04-lunar-eclipse-uhe.md`). The other CPU-page SVGs are pipeline diagrams. Druid's PPW curve is labelled "shape-illustrative" on the page; Elementalist has no path charts.
