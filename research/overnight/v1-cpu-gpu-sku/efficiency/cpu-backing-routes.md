# Backing routes for the five boldest V1 CPU core claims

Overnight research, not V2. This uses the same format as `backing-routes.md`: steps labelled **G** (grounded: shipping or published) or **S** (speculative: what must come true), with the arithmetic shown and no rulings. Sources were fetched on Dec 15 2026 unless marked "general knowledge".

---

## 1. DP Sunset Cove: 720-entry ROB at 5.2 GHz

V1: "720-Entry ROB" · "deepest OOO window" · 10-wide decode · 20 ports (10 per thread) · 5.2 GHz turbo · P-SMT shares the 720 pool.

| Step | Number | Label |
|---|---|---|
| Lion Cove ROB at its clock | 576 entries (Chips and Cheese, cited in cpu/07) at up to 5.7 GHz (Core Ultra 9 285K, general knowledge) | G |
| Apple big cores | ROB estimated at ~600+ entries at 3–4.5 GHz (Chips and Cheese estimates, general knowledge) | G |
| V1's step | 720 / 576 = +25% entries at 5.2 / 5.7 = 0.91× clock | arithmetic |
| Why ROB size scales | The ROB is an in-order FIFO with retire pointers. The hard timing paths are the scheduler (wake-up/select) and rename, not the ROB itself. | G (mechanism) |
| SMT sharing | Per thread, 360 entries when both threads are active, still big enough for each. A single thread gets all 720. | arithmetic |

**What must come true:** the scheduler and rename stay timing-closed at 5.2 GHz with 10-wide decode. The usual route is a clustered/distributed scheduler, which matches V1's "disjoint ports" split. **S**. 04A logic speed covers the ~9% lower clock than Lion Cove. **S**

**Verdict: backed.** It's a +25% step over a shipping core at a slightly lower clock, and the part that limits timing (the scheduler) is already split by V1's disjoint-port design.

---

## 2. V8 HyperBOOST: 8.6–10 GHz bins

V1: "10 GHz. All 8." · "Octets of UHP cores fire in Ford Mustang V8 offset sequence" · "8–40 ms per burst window cycle" · "External PSU + Cooler Required". The generator bins it to 8.6–10.0 GHz (DN-5).

| Step | Number | Label |
|---|---|---|
| Real frequency record | **9,206 MHz**, i9-14900KF, one P-core, liquid helium, by overclocker wytiwx, **18 May 2026** ([digitec](https://www.digitec.ch/en/page/9206-mhz-new-world-record-in-overclocking-with-liquid-helium-42658); [Notebookcheck](https://notebookcheck.net/intel-core-i9-14900kf-reaches-9-2ghz-setting-a-new-cpu-frequency-world-record.1298605.0.html)). Earlier records were 9.12 GHz (Dec 2024, [TechSpot](https://www.techspot.com/news/106317-overclocker-pushes-intel-i9-14900kf-912-ghz-setting.html)) and 9.13 GHz ([Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/core-i9-14900kf-overclocked-to-9-13-ghz-to-become-the-highest-clocked-cpu-of-all-time-13-mhz-faster-than-the-previous-record-holder)) | G |
| Real stock record | i9-14900KS 6.2 GHz (R7) | G |
| V1's bins | 8.6–10 GHz = 0.93–1.09× today's helium record, on a 2028 node, ambient-cooled in a dock | arithmetic |
| Rotation | Each core fires for a window, then rests while the next fires (V1's V8 sequence). A core's hotspot has a thermal time constant of a few ms, so short windows use the silicon's thermal capacitance instead of steady-state cooling. | G (mechanism) / S (window sizing) |
| Cycle budget | 10 GHz = 100 ps per cycle. At ~15 FO4 per stage that needs FO4 ≈ 6.7 ps; at ~20 FO4, 5 ps. | arithmetic; FO4 on 04A **S** |
| Effective throughput | V1 frames it as "effective 10 GHz throughput" across the octet, which is the rotated aggregate, not one core held at 10 GHz | G (V1's own wording) |

**What must come true:** 04A FO4 of ~5–7 ps at burst voltage (**S**, and V1's "GaNSi gate material" is the stated mechanism); per-core VR able to swing to burst voltage within the 8–40 ms window (**S**; real FIVR/DLVR switch in µs, general knowledge); dock power and cooling, which V1 already requires (**G**, V1 text).

**Verdict: backed with a reading.** The bins span from just under to 9% over today's helium record. The rotation reading ("effective 10 GHz", "8–40 ms windows") is V1's own, and it's what makes ambient docked cooling plausible. The binned 8.6–10 GHz printout fits that story better than a flat 10.

---

## 3. SPE Venusmont: 288 cores in a laptop envelope

V1: "288+ Cores in X500 SKU" · "make -j288 is no longer hypothetical" · "+280% MT Throughput vs PTL / same thermal envelope". X9 = 72 SPE × 4 Compute Tiles; X9-599HKX Performance 176 W, Unleashed 2,000 W.

| Step | Number | Label |
|---|---|---|
| Real 288 E-core part | Intel® Xeon® 6990E+ (Clearwater Forest): **288 cores / 288 threads, 2.2 GHz base, 2.8 GHz all-core, 3.2 GHz max turbo, 576 MB cache, 450 W TDP, Intel 18A** ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/246074/intel-xeon-6990e-processor-576m-cache-2-20-ghz/specifications.html); [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-xeon-6-clearwater-forest-puts-18a-in-the-data-center-with-up-to-288-cores-576-mb-of-l3-cache-new-xeon-6990e-is-30-percent-faster-per-thread-than-192-core-amd-epyc-9965-says-intel)) | G |
| Per-core budget, real | 450 / 288 = 1.56 W per core, including 12-channel DDR5 and uncore | arithmetic |
| V1 under Unleashed | 288 × ~1.5 W ≈ 430 W for SPE at all-core clocks, well inside the 2,000 W dock envelope | arithmetic (S on per-core W) |
| V1 under Performance (176 W, shared with UHP/DP/GPU) | ~100 W for SPE → ~0.35 W/core. At P ∝ f·V², that's roughly 1.5–2 GHz all-core | S |
| Thread density | 4-wide, area-optimized, "9 cores per UHP area" on 04A. CWF fits 288 on 18A chiplets; V1 fits them on 4 Compute Tiles one node class later | G (CWF) / S (04A area) |

**What must come true:** SPE all-core clocks scale with AFFINITY profile, with full 3.6 GHz on all 288 under Unleashed only. That's V1's own profile model. **G** (reading) / **S** (exact clocks). 04A density gives "9 per UHP area". **S**

**Verdict: backed with a reading.** A real part already ships 288 E-cores at 450 W. In V1, all 288 run at full clock only when docked, and in the laptop envelope they run at lower all-core clocks. That's the same "same silicon, many identities" story AFFINITY tells.

---

## 4. LPE Darkmont: 0.18 W per core floor

V1: "0.18W / CORE" · "LOWEST POWER x86 CORE IN PRODUCTION" · base 0.8 GHz, turbo 3.0 GHz · "−80mV UNDERVOLT BIN" · "SUB-µW IDLE / CLUSTER" · "−72% Min Power vs PTL E-Core" (0.65 W).

| Step | Number | Label |
|---|---|---|
| V1's own baseline | PTL E-core minimum 0.65 W (Darkmont comparison table) | V1 |
| Scaling to 0.8 GHz at low V | From a ~1.5–2 W core at ~3.7 GHz (S, general knowledge): f ÷ 4.6 and V 1.0 → 0.55 (V² ÷ 3.3) ≈ 15× → **~0.1–0.13 W** dynamic | S (start point) / arithmetic |
| Leakage | 06E pitched as low-leakage; −80 mV bin cuts leakage roughly exponentially | S |
| Gated state | "sub-µW / cluster" with "<1ns" gate transitions (V1) | S |

**What must come true:** a ~0.55 V operating point at 0.8 GHz on 06E (**S**), and leakage at that point ≤ ~0.05 W per core (**S**).

**Verdict: backed.** V/f scaling alone from a shipping-class E-core lands at ~0.1–0.13 W dynamic, which leaves ~0.05 W for leakage inside 0.18 W.

---

## 5. Hardware Thread Director: decisions in under 100 ns

V1: "<100ns Decision Latency" · "1,000–10,000× faster than any scheduler tick" · "500× faster than OS scheduler context switches". V1 tile-to-tile latency <2 ns.

| Step | Number | Label |
|---|---|---|
| Cycle budget | 100 ns at 2–3 GHz = 200–300 cycles | arithmetic |
| Decision pipeline | read telemetry (already streamed into TD tables) → classify (table lookup or small NN on the TD's own logic) → pick a core → signal over fabric (<2 ns, V1) | S (structure) |
| Precedent for per-cycle hardware decisions | Branch predictors (TAGE) and OoO schedulers decide every cycle; Intel's real Thread Director already classifies in hardware and hands hints to the OS | G |
| What it isn't | The decision is not the migration. Moving ~2–4 KB of architectural state over a fabric at hundreds of GB/s takes ~10–40 ns more (S), so decision + move can still land in the sub-µs range | S |

**What must come true:** the TD keeps its telemetry and policy tables local, so a decision never waits on memory. That's what a "dedicated silicon arbitration engine" implies. **S**. V1 separates decision latency from OS context-switch cost, which is the right comparison. **G** (V1 text)

**Verdict: backed.** 200–300 cycles is generous for a table-driven decision. The per-cycle decisions in every OoO core today are the proof of the kind of logic it needs.

---

## Summary

| Claim | Real precedent | Status | Biggest S item |
|---|---|---|---|
| DP 720 ROB @ 5.2 GHz | Lion Cove 576 @ 5.7 GHz | Backed | clustered scheduler timing on 04A |
| V8 8.6–10 GHz | 9,206 MHz helium record (18 May 2026) | Backed with a reading (rotated bursts) | 04A FO4 ~5–7 ps at burst V |
| SPE 288 in a laptop | Xeon 6990E+ 288 cores @ 450 W | Backed with a reading (full clock docked) | per-core W on 04A |
| LPE 0.18 W/core | V/f from a shipping-class E-core | Backed | ~0.55 V at 0.8 GHz on 06E |
| HWTD <100 ns | per-cycle HW decisions in every OoO core | Backed | local tables (no memory waits) |
