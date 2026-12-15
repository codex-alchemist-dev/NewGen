# 06E technology proposals (round 3, content)

Status: PROPOSED by the coordinator, awaiting Francis. Nothing here is decided. Each entry gives the mechanism, the numbers, the basis, and what is still open. Product-voice names are given. Precedent appears only as "Based on" lines.

Overlap check (done before writing): V1 already specs always-on sensing and telemetry classification on the LPNPU (88 TOPS, always-on, predictive thread placement, V1 LPNPU and Thread Director pages). V1 also specs cold-state registers and critical-path replica body bias, which are in TECH-STACK.md. Entries below are new hardware or new uses. Where an entry touches an existing row, the overlap is named.

---

## 1. Balanced Inversa (hysteresis-free)

**Mechanism.** The ferroelectric capacitance and the semiconductor's depletion capacitance are sized to match. When they match, the two polarization states give one threshold instead of two, and the hysteresis loop closes. The gate then switches steeply in both directions without a memory state. Matching is set per device, so the transistor works across temperature and process spread.

**Numbers.**
- Matching condition, as stated in the source: the semiconductor capacitance is modelled to match the ferroelectric capacitance, giving ΔVT = VT at −VT,rev ≈ 0.
- Source's optimum for a fin structure: H = 19.3 nm (trench: 24.3 nm), with AV > 50. Fin spacing of 30 nm gives matching with AV > 30.
- Source's subthreshold swing: about 47% better than a conventional FinFET at H_FinFET/W_FinFET ≈ 3.
- For 06E, the GAA nanosheet geometry differs from the fin, so the matched height must be re-derived for the 06E stack. The number is not carried over.

**Based on.** Hysteresis-free negative-capacitance FinFET design with matched semiconductor and ferroelectric capacitance (Springer, Semiconductor Science and Technology, 2021, DOI 10.1007/s10825-021-01701-y). Negative-capacitance theory (Salahuddin and Datta, 2008).

**Open.** The mechanism of the hysteresis itself is not stated in the abstract. The 06E match needs its own model. Matching across process spread needs a Monte Carlo run, which is not done.

## 2. Vault Ferro (endurance and wake-up for the non-volatile flops)

**Mechanism.** The flops hold state in the ferroelectric polarization. They are written only when the island goes to sleep, not on every clock, so the write count is set by sleep events, not by cycles. The HZO stack carries a CeO₂ interlayer, which stops the early breakdown and fatigue that bare HZO shows.

**Numbers.**
- Required endurance (derived): 1,000 sleep entries a day for 10 years is 3.65 × 10⁶ writes. A 1,000× design margin gives about 3.7 × 10⁹. Requirement: 10¹⁰ cycles.
- Source, final HZO stack (Pt / LSMO / CeO₂ 0.8 nm / HZO 6 nm / LSMO): fatigue-free for up to 10¹¹ cycles, stable polarization after 10¹² cycles, under 5% polarization loss after 10¹¹ cycles, over 10 years of retention at 358 K (85 °C).
- Bare HZO: breakdown at about 10⁵ to 10⁶ cycles. The interlayer is what moves that limit.
- Wake-up: the source reports no wake-up cycle count. It says the final device needs no rejuvenation step. The count stays open.

**Based on.** HZO endurance and retention with a CeO₂ interlayer (arXiv 2501.06754). Non-volatile flip-flops backed by ferroelectric FETs, ISLPED 2016 (IEEE/ACM ISLPED, 2016): backup delay 40 to 50% smaller and backup energy 27 to 40% lower than a ferroelectric-capacitor flop, with 35% area overhead against 76% for the capacitor design.

**Open.** The 06E stack must be proven at 6 nm in a gate stack with the nanosheet. The wake-up count must be measured. The ISLPED paper gives relative figures only, so absolute backup times are not quoted.

## 3. Edge Verify (near-threshold timing-error detection)

**Mechanism.** Selected flops have a shadow latch on a delayed clock. When a late signal changes the value, the shadow latch catches the correct value, and the core replays the affected stage. The core can then run at a voltage below the worst-case timing point, and the errors it sees are caught and corrected. Shadow latches go on a small set of critical flops, not all of them.

**Numbers.**
- Source (Razor, MICRO 2003): 192 of 2,408 flops were converted, about 8%. Power overhead in error-free operation was 3.1%. Average energy saving was 42.4% at fixed energy-optimal voltages, and 41.0% under dynamic voltage scaling. The DVS controller targeted a 1.5% error rate.
- Throughput cost (derived): cost ≈ error rate × replay cycles per error. At a 1.5% error rate and a 3-cycle replay (assumed, not sourced), throughput loses about 4.5%. The IPC budget cannot count that as a gain. Edge Verify is an energy lever, so it runs only in the near-threshold efficiency mode and is off at the IPC operating point (see Mode below).
- The 42% saving is measured on a 2003 processor. It is a precedent, not a 06E number.

**Based on.** Razor (Ernst et al., MICRO 2003). Intel's wide-voltage IA-32 processor with near-threshold operation (ISSCC 2012, DOI 10.1109/ISSCC.2012.6176932).

**Mode.** Edge Verify has two modes. In the near-threshold efficiency state it is on, and the core trades the replay cost for energy. At the IPC operating point it is off, so the replay cost never touches the +22% IPC claim. The mode switch belongs to the per-island state machine, so it follows the same state that picks the cluster voltage.

**Open.** The replay cost for the 06E pipeline is not measured. Hold time on the shadow latch needs the 06E corner data. The error rate at the 06E efficiency voltage is not known.

## 4. Island Sense Mesh (per-island sensors feeding Thread Director)

**Mechanism.** Each always-on island carries a small set of hardware sensors: supply voltage, temperature, activity counter, and a critical-path replica delay. The sensors sample into the LPNPU at a fixed interval, and the Thread Director reads the result when it places threads. Placement can then account for the island's real headroom (droop, heat, and speed) instead of a fixed class map.

**Numbers.**
- Proposed sensor set per island (design): 4 voltage sensors, 2 temperature sensors, 1 activity counter, 1 replica delay line.
- Sampling interval: every 100 µs, matching the adaptive clock step already in V1 (Xe4E).
- Overlap: the classifier on the LPNPU is in V1 (predictive placement, always-on telemetry). This entry adds the sensor fabric beneath it. It does not repeat the classifier.

**Based on.** On-die voltage droop detection (US 6,882,238, "Method and apparatus for detecting on-die voltage variations"). Droop detector with dual-mode logic (US 12,261,600). Both are patents, so they are precedent, not implementation.

**Open.** The sensor count and placement come from a floorplan, not yet done (see eventide-floorplan-x9.md). The power of the sensor set is not estimated.

---

## Extra for 06E use cases (beyond V1)

### 5. Warm Predictor Vault (predictor state kept across sleep)

**Mechanism.** Branch predictor tables are saved into ferroelectric cells when an island sleeps and restored on wake. A core that resumes from sleep does not start cold, so the first thousands of branches are not mispredicted by empty tables.

**Numbers.** Not yet measured. The gem5 O3 run can measure it: warm versus cold predictor at a resume point, on the five static kernels. Cost per resume is the mispredict count times the 13-cycle penalty from the budget (line a).

**Based on.** The Vault Ferro write-on-sleep model (entry 2). Ferroelectric FET flip-flops, ISLPED 2016.

**Open.** The predictor table size, and whether the write time fits inside the sleep-entry window.

### 6. Subthreshold Integer Lane (background integer work at low voltage)

**Mechanism.** One integer lane per cluster can run in the subthreshold range for background threads. Background work is slow by nature, so the lane trades speed for energy. When a thread needs more speed, it moves to the main lanes.

**Numbers.** Not yet derived for 06E. Energy per op scales with V² (the 0.10 curve point in the node model applies). The speed penalty needs a 06E corner.

**Based on.** Intel's wide-voltage IA-32 processor with near-threshold operation (ISSCC 2012, DOI 10.1109/ISSCC.2012.6176932).

**Open.** Whether background work is common enough to justify the lane. The LP Island's always-on threads may already cover it.

---

## Next steps (proposed)
- Run the gem5 warm-versus-cold predictor sweep (entry 5) once the build finishes.
- Monte Carlo for the Balanced Inversa match (entry 1).
- Floorplan the sensor set (entry 4) with the X9 floorplan tool.
- Measure the replay cost for Edge Verify (entry 3).
