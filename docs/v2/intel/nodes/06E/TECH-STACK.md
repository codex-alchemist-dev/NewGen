# 06E technology stack (20–30 named technologies)

Dec 15 2026. Canon rules: V1 06E pages outrank outside research (Francis, standing rule). 06E is not a stacking node; the only stacking is cross-node Foveros, with 06E as a base die under another node's die. Each item must reach parity with 14A-E or go one generation past it.

Labels: **G** grounded (public number or shipped precedent), **E** extrapolated from G, **S** speculative. "V1 canon" = already on a V1 page; kept unless a ruling changed it. Parity = matches 14A-E. Past = a generation beyond 14A-E.

| # | Name (proposed) | What it does | Precedent | Numbers | Label | vs 14A-E | V1 source |
|---|---|---|---|---|---|---|---|
| 1 | **PolarFET** (NCFET nanosheet) | ferroelectric HfZrO gate layer gives sub-60 mV/dec switching; full switch at about 0.3–0.4 V | Salahuddin–Datta NC proposal; HZO in FeRAM/FeFET; NC-FinFET and GAA demos (lab) | 0.3–0.4 V full switch (coordinator); SS below 60 mV/dec (lab) | S | past | none (new, see POLARFET.md) |
| 2 | **Signature cell** (assist-free low-Vdd SRAM) | 6T-footprint bitcell drawn for one shared low Vdd, no assists | 3 nm nanosheet SRAM at 0.45 V cell supply with assists; HD cell 0.026 µm² (IEEE OJSSCS 2025) | target 0.010 µm²; fallback 0.026 µm² (3.5× vs 22 nm) | S | past | none (ruling, ROUND2 section 6) |
| 3 | **Efficiency cells** (efficiency-cell library) | low-power standard-cell library in place of Turbo Cells | 22FFL three device families on one node | none yet | E | past (lower Vdd) | none; ruling replaces Turbo Cells |
| 4 | **High-NA litho** (High-NA EUV) | lithography for 06E | Intel 14A, first High-NA node | n/a | G | parity | none; ruling (ROUND2 section 7) |
| 5 | **RibbonFET 2** (four stacked nanosheets) | gate-all-around nanosheet device | Intel 14A "RibbonFET 2" (14A-E section 14.2) | 4 sheets; sheet count a low-leakage candidate | G | parity | V1 cites "3rd-gen RibbonFET" (to be fixed to RibbonFET 2) |
| 6 | **PowerDirect** backside power | power delivered to source and drain from the back | Intel 14A PowerDirect; PowerVia on 18A | PowerVia droop up to 10× lower than frontside (Intel 18A brief) | G | parity | V1 Eventide index: "RibbonFET generation ... with Backside Power Delivery" |
| 7 | **Power islands** (per-island backside power gating) | separate PDN and gate per always-on island | PowerDirect (G) plus power-gate practice | per-island standby; numbers to measure | E | past (06E-native gating) | V1: "SUB-µW IDLE / CLUSTER" (Darkmont) |
| 8 | **Multi-Vt ABB** (adaptive body bias) | per-cluster body bias shifts Vt in light and turbo phases | FD-SOI body bias (22FDX); 18A-P 5+ Vt pairs | leakage floor <0.3 nA/µm (V1; rewrite as Ioff, ROUND2 ruling) | G | past (per-cluster) | V1 Lunar Eclipse: "Multi-Vt adaptive body biasing (ABB)" |
| 9 | **06E-DVFS** (per-cluster DVFS) | voltage and frequency per cluster, not per island | standard DVFS practice | per-cluster, finer than LP Island | G | past | V1 Lunar Eclipse: "06E-DVFS", "per-cluster granular DVFS" |
| 10 | **Resonant clock mesh** | LC-resonant clock distribution recovers clock energy | Intel and academic resonant clocking | energy saving needs a measurement | G | parity | V1 Lunar Eclipse: "resonant clock mesh" |
| 11 | **Sub-µW cluster idle** (cluster power gating) | sub-µW idle for each cluster | power gating with 06E leakage floor | V1: "SUB-µW IDLE / CLUSTER"; check vs row 17 leakage | E | past | V1 Darkmont hero |
| 12 | **Gate-off idle** (<0.2 W) | UHE core idle with ABB and clock gating | ABB (row 8) plus clock gating | V1: "<0.2W gate-off idle power" | E | past | V1 Lunar Eclipse |
| 13 | **−80 mV undervolt bin** | factory-certified Vdd floor on every Darkmont core | Intel binning practice | −80 mV | G | parity | V1 Darkmont |
| 14 | **Adiabatic clocking** for slow always-on blocks | charge-recovery clocking at low clock rates | 2LAL, PFAL (research) | none; only slow blocks | S | past | none |
| 15 | **06E on-die IVR** (per-island regulator) | per-island regulator at the efficiency Vdd | Intel Fivr (Haswell-era on-die regulation) | efficiency at light load to verify | E | past | none |
| 16 | **Non-volatile cold registers** (FeRAM) | keeps state across sleep with no standby power | FeRAM in MCUs; HfO2 FeFET (research) | zero standby power for kept state | G (FeRAM), S (logic-embedded) | past | V1 E1080 base die holds cold registers (ROUND2 section 2) |
| 17 | **Ultra-low standby leakage** (Ioff family) | high-Vt, long-gate devices for standby | 22FFL ultra-low-leakage family: sub-1 pA/µm | V1 "<0.3 nA/µm" rewritten as pA/µm (ruling) | G | past | V1 Lunar, XCD-LED |
| 18 | **Near-threshold logic library** | logic that runs at 0.45–0.55 V | NTV research; 0.45 V SRAM with assists (row 2) | gated on rows 2 and 3 | S | past | none |
| 19 | **Single-cycle wakeup-select** | wakeup and select close in one cycle across the 9-wide window | more FO4 per cycle at the efficiency clock (canon) | gem5 measurement pending (PR 181) | E | past | canon (Francis, Dec 15) |
| 20 | **Shallow front end** | fewer stages from more FO4 per cycle | same as 19 | gem5 measurement pending | E | past | canon |
| 21 | **Low-latency private L1/L2** | L1 load-to-use 5→4, L2 17→12, on 06E | faster SRAM access in ns | gem5 measurement pending | E | past | V1 Lunar: "128 KB private L1", "3 MB private L2" |
| 22 | **Wide low-power structures** | larger ROB, PRF and predictor at the same power | low leakage and low Vdd (canon) | gem5 measurement pending | E | past | canon (line e, PR 181) |
| 23 | **LPNPU always-on NPU** | 88 TOPS, always on, with the co-pilot model | V1 canon; not a process claim | 88 TOPS (V1) | G (V1) | parity | V1 LPNPU tile; Solar Eclipse |
| 24 | **Thread Director Class 0** | UHE cores are the first dispatch target | Intel Thread Director (G) | Class 0 first assignment (V1) | G | parity | V1 Lunar Eclipse |
| 25 | **Druid RTU4** (ray-tracing unit on an efficiency GPU) | RT hardware on the LP iGPU | Intel RTU on Xe-class GPUs | V1 Druid canon | G | parity | V1 Druid: "RTU4" |
| 26 | **AVX-512 exclusion** | no 512-bit vector unit on UHE | area and idle power trade (design choice) | V1 canon | G | design choice | V1 Lunar Eclipse |
| 27 | **Cross-node Foveros base die** (06E as base, not native) | another node's die bonds on a 06E SRAM base | V-Cache; Clearwater Forest (Intel 3-T base) | 9 µm production; 3 µm 2nd gen | G | parity | README 4.7 (cross-node only) |
| 28 | **Omni MIM decoupling** for always-on LDO and PLL | high-density MIM capacitance | Omni MIM on 18A, 397 fF/µm² | 397 fF/µm² (18A) | G | parity | ROUND2 section 5 |
| 29 | **Analog host** (non-leading analog) | always-on analog stays off the densest node | analog does not scale (Siemens EDA) | n/a | G | parity | 14A-E section 14.2 |
| 30 | **Lower-capacitance lower metal stack** | lower-k lower metal for efficiency logic, upper pitch fixed for bonding | general BEOL practice; bond pitch rule | none yet | E | past | README 4A.5 |

**Notes for the coordinator.**
- Rows 1–2 and 14, 18 are the speculative core. Rows 4–6, 9–10, 13, 17, 23–29 are grounded or V1 canon and carry parity.
- Rows 19–22 are the rIPC route, measured in PR 181 (gem5 pending).
- V1 names kept as canon: efficiency Vdd "−80 mV", "06E-DVFS", "resonant clock mesh", "Multi-Vt ABB", "RTU4", "Thread Director Class 0", LPNPU 88 TOPS, BionzXR (8 cores, Intel × Sony).
- Fixes from earlier rulings are applied (RibbonFET 2 not "3rd-gen"; Ioff in pA/µm; no "0.6 nm effective gate pitch").

## Bold S inventions (no precedent needed; physical idea given)

Francis, Dec 15: precedent is not required for these. Each is S and gives the physical idea. They sit beside the 30 rows above and can replace any row that a ruling drops.

31. **Ferro-gated read port.** A 06E SRAM read port gated by a PolarFET (row 1), so the read path switches at a lower swing. Idea: the negative-capacitance gain lowers the read-bit-line swing needed for a sense decision, cutting read energy per bit.
32. **Charge-shared bit line.** Bit lines precharged by charge recycled from the previous read, not from the supply. Idea: charge conservation returns most of the bit-line energy to the next access.
33. **Self-referenced Vt ladder.** A Vt set chosen per path by a replica of the path's own delay (a critical-path monitor sets the body bias). Idea: the bias tracks the actual process corner, so the margin stays minimal at every Vdd.
34. **Pulse-latched cold registers.** Registers kept by a single ferroelectric polarization state (row 16) with no refresh. Idea: polarization is a bistable state, so holding it costs no current.
35. **Clock-gated reset tree.** Reset distributed by a resonant mesh (row 10) at the clock frequency, not a separate tree. Idea: the same LC resonance that recovers clock energy also carries reset, so reset costs no extra power.
36. **Subthreshold predictor tables.** Branch predictor tables run in subthreshold (a fraction of Vdd) with slow but accurate reads. Idea: predictor reads are not on the critical path, so slow subthreshold reads cost nothing in cycles while cutting energy per read.

These six are bold and unproven. Each needs a physical check before it goes on a page.
