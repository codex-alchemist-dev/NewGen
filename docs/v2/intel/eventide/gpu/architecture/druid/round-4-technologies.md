# Druid V2 round 4: more technologies and figures (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


Everything here is a pitch, built on Xe4E with its own instruction set. None of these items changes the ISA; all of them are microarchitecture. They are judged on Druid's V1 purpose: performance per watt and low-power snappiness, with nothing that adds latency.

Round 3 showed leakage is under 1% at the operating point (round-3-figures.md §1). So the levers left are dynamic energy: moving fewer bits, and switching fewer of them.

## D17. Register-file cache and operand reuse (borrowed from Elementalist V2)
- **What.** A small per-thread register-file cache (~6 entries) in front of the main register file, plus operand reuse latches on the ALU inputs. Most operands are read from tiny structures near the ALUs, not from the large array.
- **V1 check.** Not in V1 Druid. Elementalist V2 kept the same item for Xe5. Here it is applied to Xe4E's own register file, with no ISA change.
- **Precedent.** Gebhart et al., ISCA 2011 (NVIDIA Research): a 6-entry register-file cache cuts main register-file reads by 50% and writes by 59%, for **36% less register-file energy**.
- **Figures (mine).** The register file is ~12% of GPU dynamic energy (assumed). 36% of that gives **×1.045** PPW. Area is ~6 entries × 128 bits × the hardware threads, roughly 1–2% of an Xe4E core (estimate).
- **Latency.** None. A miss reads the main file on the normal path.

## D18. Runtime uniform-value detection (borrowed from Elementalist V2)
- **What.** The hardware notices when every active lane of a wave would compute the same value, runs that operation once on a single lane, and broadcasts the result. The register holds one copy, with a "uniform" bit.
- **V1 check.** Not in V1 Druid. Elementalist V2 kept runtime uniform and affine detection. On Druid it is microarchitecture only.
- **Precedent.** Xiang et al., ICS 2013 (with AMD): uniform instructions average **18.4%** of operations (up to 42.4%), giving **12.7% average total energy savings** (up to 25.3%) and 12.0% average speed-up on GPGPU work.
- **Figures (mine).** Graphics shaders already get many uniforms from the compiler, so I count half: ~6% energy, **×1.07**.
- **Overlap.** D17 and D18 both cut register-file reads. Together they compute to ×1.09 with a 30% overlap. **×1.07 is used for planning.**
- **Latency.** None. A wave that stops being uniform simply runs full width.

## Uncounted reserve: 06E resonant clock mesh (inherited, approved node item)
The 06E node carries a resonant clock mesh, with a 9–16% recovery figure estimated at 0.30 V (LOW-VOLTAGE-0.2V.md says it needs a re-run at 0.2 V). It is not in any Druid PPW chain.

**06E re-run at 262 mV** (docs/v2/intel/nodes/06E/CLOCK-MESH-DRUID.md, PR 557):
- ×1.10 PPW at equal throughput (range 1.07–1.17), but only **×1.05 fps at the 22 W cap** (1.03–1.07).
- D3's swings to 1.05 GHz and 2.15 GHz fall outside the tank band and get no saving.
- If V1's overview resonant mesh already covers the GPU tile, only ×1.01–1.04 of this is new. That reading is Francis's call.

It stays an **uncounted reserve with both readings**: ×1.05 fps if it is new, ×1.01–1.04 if V1 covers it.

## PPW chain with D17 and D18 (worst title)
Round 3: 3.77×. With D17 and D18 at ×1.07: **~4.0× B390, ~108 fps in Cyberpunk 2077 1080p Ultra at 22 W, +40% over the 5060 Laptop-class target.** **Headline (coordinator, Dec 17, per Francis's "best and most over-engineered"):** lead with **about 4.0× B390 performance per watt (worst title, +40% over the 5060 Laptop-class target)**, and keep **about 3.4×** as the conservative line. This supersedes round 3's ~3.8× lead.

## Figures for the pages (D390 V2, all estimates)

| Figure | Value | Basis |
|---|---|---|
| Shaders / cores | 5,120 / 20 | D10 |
| Clock at full throughput | 1.68 GHz at ~262 mV | 06E alpha-power model |
| Clock at the 0.20 V floor | 1.05 GHz | same model |
| FP32 | 17.2 TFLOPS | 5,120 × 2 × 1.68 GHz |
| XMX4E | 160 units, ~553 TOPS INT4 | V1 figure, kept |
| RTU4 | 80 units, ~33.6 G BVH8 nodes/s | one node per 4 clocks per RTU |
| Rays per second | ~1.1 G incoherent, ~2.2 G coherent | ~30 / ~15 node visits per ray (assumed) |
| Rays per watt | ~93 M rays/s per W at 12 W RT active | V1's 10–15 W RT budget |
| L2 | 16 MB | D1 |
| ZAM bandwidth | 256 GB/s sustained, 400 GB/s burst, ~2.1 W | round 3 §4 |
| Wake from power-cut | ~104 ns warm, ~1.6 µs deep, ~0.5 µJ | round 3 §5 |
| Power-cut residual | 3.7 mW warm, 1.7 mW deep (85 °C) | round 3 §5 |
| Cyberpunk 2077 1080p Ultra | 19.6 fps at 3 W, 52 at 8 W, 82 at 15 W, 98 at 22 W | round 3 §8, before D17/D18 |
| PPW vs B390 | ~4.0× lead (worst title), ~3.4× conservative | round 4 headline |
| Power range | 3–22 W | V1 |
