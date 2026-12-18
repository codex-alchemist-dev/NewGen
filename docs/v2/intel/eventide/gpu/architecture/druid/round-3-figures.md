# Druid V2 round 3: open items closed, wake figures, new technologies (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> **Correction (round 18):** the ZAM allocation (§4) holds on Core, Core Ultra and Xeon only. Atom is LPDDR6X and i500 is DDR6. See round-18-family-audit.md §3.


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

### 5b. Shader warm after a cut (checked in GPGPU-Sim / AccelWattch, Dec 17)

2D Kanvas (round 13, PR 554) derived ~98 nJ per Xe core from about 12 KB of shader code, constants and descriptors refilled from the retained L2 at an assumed 1 pJ/bit. My check is in `shader-warm/`. The setup and its results:

- **Test.** A composition-style kernel blends two RGBA8 layers with a constant colour matrix. It is launched three times on the QV100 config with AccelWattch on.
  - In run A, L1 is flushed between launches and L2 is kept: the warm-cut case, where cores are cold and L2 is retained.
  - In run B, nothing is flushed, so cores stay warm.
- **Measured.** Refilling 160 KB (1.31 Mbit) from L2 into L1 cost **1.84–2.45 µJ** more in L1D + L2 + NoC energy. That is **1.4–1.9 pJ/bit**, plus ~250 cycles of stall.
- **Limit of the tool.** PTX mode does not model instruction-cache misses (IC_M = 0 in every launch). So shader code is costed at the measured data-refill rate, which uses the same L2 → L1 path.
- **Scaled to Druid V2.** Volta runs at ~0.8–1.0 V. Druid's L2 and fabric sit on the 0.45 V SRAM rail, so I scale by V², about ×0.20–0.32, giving **~0.3–0.6 pJ/bit**. No node-capacitance credit is taken.

| Figure | 2DKR estimate (14 cores, 1 pJ/bit) | Druid V2 (20 cores, ~0.4 pJ/bit) |
|---|---|---|
| Shader warm per core (12 KB) | ~98 nJ | **~39 nJ** (28–59 nJ) |
| Smallest wake: one set of 4 cores (D14 gates one core per layer) | — | **~160 nJ** |
| All cores | 1.4 µJ | **~0.79 µJ** |
| Time to the first instruction after the rail is up | — | +~90–150 ns (one L2 round trip at 1.68 GHz) |

So the D15 wake becomes: rail up at ~104 ns, then shader code at **~200–250 ns**. That is still inside V1's 100–500 ns path swap. Per small 2D burst against a cut Druid: ~0.5 µJ wake plus ~0.16 µJ warm.

**Note for 2D Kanvas.** Under D14, a cut Druid wakes at least **4 cores, one per layer**, not 1. Its smallest burst is therefore 4 cores' warm and hold, which helps 2DKR's ratios slightly.

## 6. New technologies (round 3)

### D14. Stacked Islands (voltage-stacked shader array)
- **What.** The 20 cores sit in 4 **electrical** layers of 5 cores, wired in series: 4 × 262 mV = a **1.05 V** rail. Current falls from 84 A to 21 A. A small charge-recycling regulator between layers carries only the mismatch current. HWTD keeps the layers balanced by dispatching the same kind of work to each layer and gating cores in matching sets, which is how GPU work naturally runs. Per-island micro-voltage trims (approved 06E) set each layer's node voltage.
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

> **Superseded.** Round 4 added D17+D18 (×1.07): the current chain is round-5-figures.md §F, 4.03× worst title, headline ~4.0× lead / ~3.4× conservative.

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

**Result: ~3.77× B390 on the worst title, +31% over the 5060 Laptop-class target** (round 2: 3.40×, +18%). With a plain low-voltage buck instead of D14 it would be 2.91×, +1%.

**Headline (coordinator, per Francis's "best and most over-engineered"):** lead with **about 3.8× B390 performance per watt, 5060 Laptop-class at 22 W with 31% to spare on the hardest title**. Keep **about 3.4×** as the conservative line. *(Superseded in round 4: the lead is now ~4.0×, see round-4-technologies.md.)* The lead figure depends on §8 holding, and it does under the policy there.

## 8. D14 against HWTD power-cut and DVFS

Figures from `round3/stack_hwtd.py` (output in `round3/stack_hwtd.txt`). The stack is 4 layers × 5 cores at 262 mV, a 1.05 V rail, 21 A.

**Worst case: one layer cut, three busy, no bypass.**
- The recycler would have to carry the whole layer current, **21 A**. It would move 5.5 W and lose **~0.55 W**.
- Its area at full rating across the 3 internal nodes is **6.3 mm²**, against 1.26 mm² at the 20% rating (+5.0 mm²).
- Transient: if a layer's load fell to zero at once, the on-die decap would hold 5% droop for only **~1 ns**. That is far too fast for HWTD (<100 ns, V1). So balance can't be HWTD's job alone.

**Policy (proposed).** Whole-stack cut only, no per-layer bypass.
1. **Power-cut:** the whole stack, all 4 layers together. This is the D15 / 2D Kanvas case, where Druid is cut as a unit anyway.
2. **DVFS:** the whole stack. HWTD steps the 1.05 V rail. Per-layer changes are limited to micro-voltage trims of a few mV, within the recycler's 20% rating.
3. **Partial load:** cores are gated in **sets of 4, one per layer**, giving 20, 16, 12, 8 or 4 active cores. The layers stay balanced by construction.
4. **Every clock:** the wave dispatcher spreads each draw's waves round-robin across the layers, so no layer runs dry alone. V1's per-EU gating (sleep in 1 clock) then averages out over 5 cores per layer.
5. **Clamp:** if a layer's node leaves its window anyway, a per-layer droop detector stretches that layer's clock for a few cycles. Precedent: adaptive clocking in shipping CPUs and GPUs, which responds within about a cycle. That is a momentary slowdown on a rare event and adds no latency to the frame path.

**Bypass switches: not recommended.**
- They would allow 15, 10 or 5 active cores. In the power curve below, sets of 4 already win at every power level, so bypass adds no performance per watt.
- They cost ~2.1 mm² per layer (8.4 mm² total) and ~0.44 W conduction loss per bypassed layer at full current.
- The top rail also has to re-target, which takes ~1–2 µs.

**Power curve, Cyberpunk 2077 1080p Ultra.** Worst-title chain without Kache. Best stack configuration at each power. V1 uses the same model.

| GPU power | V2 D390 fps (active cores) | V1 D390 fps | V2 / V1 |
|---|---|---|---|
| 3 W | 19.6 (8) | 12.0 | 1.63× |
| 5 W | 33.1 (12) | 21.3 | 1.55× |
| 8 W | 52.3 (16) | 27.8 | 1.88× |
| 10 W | 65.4 (20) | 31.0 | 2.11× |
| 12 W | 71.9 (20) | 33.4 | 2.15× |
| 15 W | 81.8 (20) | 36.8 | 2.23× |
| 18 W | 88.8 (20) | 39.3 | 2.26× |
| 22 W | 97.6 (20) | 42.4 | 2.30× |

**Why Cyberpunk at 22 W moved from ~91 to ~98 fps.** Round 2's ~91 fps came from the 3.40× chain (worst title + Kache RT compression + Inversa library). Round 3 changes three lines in that chain:
- Leakage share 30% → 10% (bottom-up, §1). D10 moves from ×1.45 to ×1.70.
- The "Inversa library" ×1.08 is dropped, because every 06E cell is already Inversa (§2).
- Regulators ×1.06 → D14 ×1.086 (§3).

Net: 3.66× without Kache, which is 98.5 fps at 22 W. The curve above shows 97.6 because of its 2 mV voltage steps. With Kache it is 3.77×, ~101 fps. The named-title list in round-2-figures.md (×3.40) stays as the conservative set. At ×3.77, every title there rises by about 11%.

**What must come true.**
- The recycler responds within nanoseconds. Switched-capacitor converters switch at hundreds of MHz, so this is plausible.
- Round-robin wave dispatch across layers keeps imbalance under 20% of layer current.

## 9. D14 clarifications (coordinator review)

**Layers are electrical, not physical.** D14 "layers" are voltage-stack layers on the same die, side by side in the plane, as in Zou et al. Each layer is a group of 5 cores whose ground is the next layer's supply. There are no stacked dies and no change to the Druid tile's 3D build. Thermals are the same as an unstacked 20-core floorplan: one die, one Tj map under HWTD's 105 °C self-heating cap. No per-layer Tj or thermal stack is needed.

**A cut never adds latency to other units.**
- Druid's stack has its own rail from its own per-island regulators, so cutting or DVFS-stepping it touches no other unit's supply.
- Cuts and DVFS steps are whole-stack only, so no other unit waits on a layer rebalance.
- The 2DKR, the display tile, Elementalist and the CPUs keep running throughout. HWTD only redirects Druid's work (V1 path swap, 100–500 ns).

**di/dt at the rail.**
- *Normal cut.* HWTD cuts at a frame boundary, after the stack has gone to clock-gated idle. The step is from ~0.2 A (about 0.2 W idle at 1.05 V) to 0. That is negligible.
- *Forced cut under load* (e.g. a thermal emergency). HWTD first steps the clock down over ~100 ns, so 21 A → 0 in 100 ns, or **~0.21 A/ns** on the 1.05 V rail.
- *Wake, charge phase.* The inrush is limited to ~5 A on the stack rail. The charge per layer (0.92 µF × 262 mV ≈ 0.24 µC) flows through all layers in series, so charging takes ~48 ns. That is ~0.1 A/ns at the edges, matching the round 3 wake figure.
- *Wake, load ramp.* The 5 sets of 4 cores start 20 ns apart. That spreads the 0 → 21 A load step over ~100 ns: **~0.21 A/ns**, instead of ~21 A/ns for an instant start.
- *Totals.* The first waves run at ~104 ns and full load arrives at ~200 ns. Both are inside the V1 100–500 ns path swap, so the staged ramp adds no latency anyone sees.

Precedent for staggered domain wake: per-core power-gate sequencing in shipping CPUs, which limits rush current the same way.
