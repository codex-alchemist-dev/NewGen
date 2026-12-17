# Druid V2 round 3: open items closed, wake figures, new technologies (proposed, awaiting Francis)

Everything here is a pitch. Figures are estimates from `round3/round3.py` (output in `round3/results.txt`). Each input is tagged there as sourced, assumed or computed. Built on Xe4E and judged on Druid's V1 purpose: performance per watt and low-power snappiness, with nothing that adds latency.

## 1. Static (leakage) share: closed

Bottom-up for the D390 V2 (20 cores, 1.68 GHz at 262 mV):
- ~22 billion transistors (RTX 5060's GB206 is 21.9 billion with 32 MB L2, display and media), half off at any time, 0.18 µm effective width each.
- V1 06E is "Multi-Vt (high-Vt dominant)". Modelled as 80% high-Vt at the 06E sheet's Ioff (1 pA/µm at 25 °C, ~75 pA/µm at 85 °C) and 20% low-Vt (Vt 0.12 V, Inversa swing 44–53 mV/dec).
- Result: **~0.21 W at 85 °C (0.9% of 22 W)** and ~0.06 W at 25 °C (0.3%). SRAM on the 0.45 V rail adds about 1 mW.
- **Planning share: 10%**, about 5× the hot figure, to cover gate leakage, analog, always-on blocks and model error. Round 2 used 30%.

With the 10% share, D10 (20 cores) gives **×1.70** instead of ×1.45 (5%: ×1.77, 20%: ×1.56).

## 2. Inversa cell area: closed (no delta)

The 06E node sheet (`docs/v2/intel/nodes/06E/INVERSA.md`) defines Inversa as "The 06E transistor". So every 06E cell is already an Inversa cell, and there is no separate "Inversa library" to compare against. Round 2's "Inversa library" line (30% → 20% leakage) is dropped. Its effect is now inside the bottom-up static share above, which uses the Inversa swing. That avoids counting it twice.

For the record, the ferroelectric layer (~3 nm) lines the gate cavity. It grows the vertical spacing between sheets (about +6 nm per gap), not the cell footprint. Footprint change: **~0%**. Risk case: **+4%** if the contacted gate pitch has to grow by ~2 nm.

## 3. Regulator efficiency at low voltage: closed, and it needed a fix

The approved per-island regulator is sourced at ">90%" (Intel C2VR). Taken at a ~0.75 V output with optimally sized switches, loss scales roughly with output current, so with 1/V at fixed power:

| Output | Current at 22 W | Single-stage efficiency |
|---|---|---|
| 750 mV | 29 A | ~90% |
| 450 mV | 49 A | ~83% |
| 300 mV | 73 A | ~75% |
| **262 mV (D10)** | **84 A** | **~71%** |
| 200 mV | 110 A | ~63% |

**Finding.** Round 2 counted the regulators as ×1.06 (90% vs 85% board). At D10's 262 mV a plain per-island buck gives about **×0.84**. That alone would cut the worst title from round 2's margin to **+1%**.

**Fix: D14 Stacked Islands** (below) brings it back to ×1.09.

## 4. Druid's ZAM bandwidth: closed

| Reference | FP32 | Bandwidth | Bytes per kFLOP |
|---|---|---|---|
| RTX 5060 Laptop | 16.6 TFLOPS | 384 GB/s | 23.1 |
| Arc B390 | 7.7 TFLOPS | 154 GB/s | 20.0 |

- D390 V2 (17.2 TFLOPS) needs about 371 GB/s raw-equivalent. After D4 binning (−35%, Elementalist V1 Kachelraster figure) and D1's L2, it needs **~222 GB/s sustained**.
- **Proposed allocation: 256 GB/s sustained, 400 GB/s burst**, set through ZAM DVFS by HWTD. That is 6–13% of the 2–4 TB/s battery ZAM pool (Elementalist V2).
- Memory energy: **~2.1 W at 222 GB/s** (V1 ZAM ~1.2 pJ/bit). The same traffic on LPDDR5X-class memory (~4.5 pJ/bit) is ~8 W. That is a system-level efficiency gain on top of the GPU-only PPW figures, not counted in them.
- Smaller parts at full clock: D360 (17 cores) ~188 GB/s, D330 (14) ~155 GB/s, D310 (10) ~111 GB/s. On Atom (LPDDR only, V1) the D310 fits a 128-bit LPDDR6 bus.

## 5. Per-frame wake energy and wake time under HWTD power-cut (for 2D Kanvas)

Francis: "ANYTHING can technically be powercut by HWTD … no 3d? Only the 2dkr actually needs to run." This section sizes Druid's side of that.

**Two cut levels (proposed):**
- **Warm-cut:** rails off, PLL kept locked, L2 in retention.
- **Deep-cut:** PLL off as well.

| Figure | Value |
|---|---|
| Rail capacitance (switched 172 nF at 10% activity, plus 2 µF on-die decap) | ~3.7 µF |
| Energy per cut and wake: rail recharge 0.28 µJ + state save 0.20 µJ + restore 0.02 µJ | **~0.5 µJ** |
| Warm-cut wake time: staged rail ramp at 20 A 49 ns + state restore 5 ns + HWTD sequencing 50 ns | **~104 ns** (inside V1 TD's 100–500 ns Druid↔2DKR path swap) |
| Deep-cut wake time (adds ~1.5 µs fast-lock PLL) | ~1.6 µs |
| Warm-cut residual power (PLL 2 mW, sensors and isolation 1 mW, L2 retention) | ~3.7 mW at 85 °C, ~3.0 mW at 25 °C |
| Deep-cut residual power | ~1.7 mW at 85 °C, ~1.0 mW at 25 °C |
| Cut beats clock-gated idle (~0.2 W hot) for gaps over | **~2.5 µs** |
| Cut beats V1 standby (<50 mW) for gaps over | ~11 µs |
| Druid energy per 2D-only frame at 60 Hz (warm-cut) | ~50 µJ |
| One wake when a 3D frame arrives | ~0.5 µJ |

State is saved through GPU Blink (NV flops, proposed in round 1): ~2 Mbit of config and state across 20 cores. The GRF is not saved, because cuts happen at frame boundaries.

**L2 is never dropped by default.** This follows Francis: "power cutting stuff like memory is bad". Holding the 16 MB L2 in retention costs 0.7 mW at 85 °C (0.01 mW at 25 °C). Refilling it from ZAM costs 0.16 mJ and up to ~75 µs. HWTD drops L2 only after a cut lasts longer than the break-even: **~0.24 s hot, ~18 s at 25 °C**.

Default per HWTD: warm-cut for 2D-only stretches. Deep-cut only after the 2D Kanvas "five 2D-only frames in a row" rule (V1 TD) has held for ~1 s, because deep-cut's 1.6 µs wake is still far inside one frame.

## 6. New technologies (round 3)

### D14. Stacked Islands (voltage-stacked shader array)
- **What.** The 20 cores sit in 4 layers of 5 cores, wired in series: 4 × 262 mV = a **1.05 V** rail. Current falls from 84 A to 21 A. A small charge-recycling regulator between layers carries only the mismatch current. HWTD keeps the layers balanced by dispatching the same kind of work to each layer and gating cores in matching sets, which is how GPU work naturally runs. Per-island micro-voltage trims (approved 06E) set each layer's node voltage.
- **V1 check.** Not in V1. It changes power delivery only, not Druid's role or ISA.
- **Precedent.** Zou et al., MICRO 2018, "Voltage-Stacked GPUs": **92.3% system power-delivery efficiency**, 12.3 points over a single-layer delivery system, cutting 61.5% of delivery loss, and 88% less area overhead than a circuit-only solution.
- **Figures.** ×1.09 vs board regulation (replaces round 2's ×1.06, which was not valid at 262 mV). Copper and bumps carry a quarter of the current.
- **Latency.** None added. Layer balance runs in the HWTD control loop, not in the frame path.
- **What must come true.** Workload balance across layers within the charge-recycling regulator's rating, assumed ~20% of layer current, and level shifting between layers for signals that cross them (on 06E, ~1 gate delay).

### D15. Warm-cut and deep-cut, with L2 retention (section 5)
- **Figures.** ~104 ns and ~0.5 µJ per wake. 3.7 / 1.7 mW residual. Pays off for gaps over 2.5 µs.
- **V1 check.** V1 has per-EU sleep (1 clock) and wake (2 clocks), and TD's power-cut. This adds the tile-level sequence, its figures and the L2 retention rule.

### D16. Floor-then-cut
- **What.** D3 stretches frames down the V/f curve. At the 0.20 V floor, Druid runs at **1.05 GHz** and voltage can't fall further. Below that demand, slowing the clock again saves nothing (dynamic energy per operation stays at the floor), so HWTD runs at the floor and warm-cuts the rest of the frame.
- **Figures.** At 30 fps on a light title needing 40% of floor throughput: the GPU is cut ~60% of each frame at 3.7 mW instead of idling clock-gated (~0.2 W hot). That saves ~0.12 W, or ~4 mJ per frame.
- **Latency.** None: wake is 104 ns and the frame deadline is untouched. Off in low-latency mode only if HWTD says so. The D3 rule stays: no stretching of input-driven frames.

## 7. PPW chain, round 3 (worst title)

| Item | × | Cumulative | fps at 22 W |
|---|---|---|---|
| V1 D390 (+58%) | 1.58 | 1.58 | 42.5 |
| D1 16 MB L2 | 1.08 | 1.71 | 45.9 |
| D4 floor | 1.03 | 1.76 | 47.3 |
| D2 lane-group gating | 1.01 | 1.78 | 47.8 |
| Micro-voltage steps (voltage margin only) | 1.12 | 1.99 | 53.5 |
| D14 Stacked Islands (conversion only) | 1.086 | 2.16 | 58.1 |
| D10 20 cores, 10% leakage on +43% area | 1.695 | 3.66 | 98.5 |
| RT compression into Kache (not on Atom) | 1.03 | 3.77 | 101.4 |

**Result: ~3.77× B390 on the worst title, +31% over the 5060 Laptop-class target** (round 2: 3.40×, +18%). Without D14, using a plain low-voltage buck: 2.91×, +1%.

Proposed headline: keep round 2's **"about 3.4× B390 PPW"** as the stated figure, with 3.7× as the computed value. That gives ~10% of the 30% margin as reserve for the assumed inputs (switch count, layer balance, decap).
