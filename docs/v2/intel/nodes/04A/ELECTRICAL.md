---
name: 04a-electrical
description: 04A device and interconnect electrical figures (Ion, Ioff, SS, Rc, wire/via R, IR droop) with Vdd, temperature and provenance
---

# 04A electrical sheet

**Status:** Post-lock changes applied: dual-Vt plus dynamic back gate (Dec 16 19:27 PH), and on-package regulators with thick rails (Dec 16 19:33 PH). Working script: `electrical-calc.py`, `electrical-regdroop.py`.
**Working script:** `electrical-calc.py` (same folder). Re-run it to reproduce every computed figure.

## Summary (product voice)

04A carries its current at very low voltage. Its device runs at a 0.25 V floor with a 0.30 V and 0.35 V ladder, and it holds a per-island droop budget that a 0.7 V node cannot match in relative terms. The device stacks three 2D sheets with antimony contacts behind a contact gate, and it draws its power from a diamond-spread backside network. The headline current figures are computed from the stack and anchored to published 2D results. Two numbers are not yet met: off-state leakage at the 1 pA/µm target, and the relative droop budget. Both are stated below with what would close them.

## Provenance key

- **S** = sourced: taken from a cited paper or from the docs.
- **C** = computed here from the model in `electrical-calc.py`.
- **A** = assumed: a design choice or model parameter not yet measured.

## Conditions

- Ion and Ieff: 25 °C, stated Vdd.
- Ioff: 25 °C, Vgs = 0, stated Vdd. The temperature range (−40 to 125 °C) is in the operating-range section.
- SS: 25 °C.

## Device figures

| Quantity | Vdd / condition | Value | Tag | Working / source |
|---|---|---|---|---|
| Ion, intrinsic (3-sheet, per µm footprint) | 1.0 V | 1025 µA/µm | C | 410 µA/µm single-sheet MoS₂ (TSMC IEDM 2022, S) × 2.5 for 3 sheets (A) |
| Ion, intrinsic | 0.70 V | 582 µA/µm | C | α-power model, Vt 0.15 V, α 1.3 (A) |
| Ion, intrinsic | 0.35 V | 156 µA/µm | C | same model |
| Ion, intrinsic | 0.30 V | 108 µA/µm | C | same model |
| Ion, intrinsic | 0.25 V | 64 µA/µm | C | same model |
| Ieff (after contact R, Rc 42 Ω·µm) | 1.0 V | 992 µA/µm | C | series-R loss 3.3% |
| Ieff | 0.70 V | 565 µA/µm | C | loss 2.9% |
| Ieff | 0.35 V | 153 µA/µm | C | loss 2.1% |
| Ieff | 0.30 V | 105 µA/µm | C | loss 2.0% |
| Ieff | 0.25 V | 62 µA/µm | C | loss 1.7% |
| Ioff (Vt 0.15 V, SS 40 mV/dec) | 0.25 V | ~178 pA/µm | C | 1 µA/µm reference at Vt, 3.75 decades (A reference) |
| Ioff, SS sensitivity 48 mV/dec (not a temperature point) | 0.25 V | ~750 pA/µm | C | same method, SS only; 85 °C is not used here, see the operating-range section |
| Ioff target | — | 1 pA/µm | S | roster / ROUND2 ledger line 5 (imec precedent) |
| SS | 25 °C | 40 mV/dec | A | Dirac-source, simulated on 2D (IEDM 2024 HGr-DSFET, S); measured on CNT only (Qiu 2018, S) |
| Contact Rc | — | 42 Ω·µm best; 50 Ω·µm planning | S / A | Sb(01-12) on MoS₂ (Li et al., Nature 2023); 209 Ω·µm average (S) |
| Contact Rc, Cl-doped MoS₂ precedent | — | 0.5 kΩ·µm | S | Yang et al., arXiv 1406.4492 |
| Ion/Ioff/SS measured for 3-sheet stack | — | not in docs | — | no 3-sheet 2D device demonstrated |

### What the device numbers say

1. **Ioff misses the target.** With Vt 0.15 V and SS 40 mV/dec, Ioff at 25 °C is about 180 pA/µm, roughly 180× above the 1 pA/µm target. Reaching 1 pA/µm at 40 mV/dec needs Vt ≈ 0.24 V (six decades). At 0.25 V that leaves only 10 mV of overdrive, so the 0.25 V floor and the leakage target conflict unless the reference current or SS changes. Two options for the coordinator: keep 1 pA/µm and accept a higher floor (about 0.30 V at Vt 0.24 V), or relax Ioff to a sub-nA level for the 0.25 V rung.
2. **Ieff is contact-limited only weakly.** At Rc 42 Ω·µm the series loss is under 3.5% across the ladder, so the contact gate is not the limit on drive. Rc 50 Ω·µm changes Ieff by under 0.5%.
3. **Drive at 0.25 V is low in absolute terms.** About 62 µA/µm. Dense logic at this drive needs wide fins or more sheets to match a 0.7 V node's current.

## Post-lock change: dual-Vt and dynamic back gate (Dec 16)

Francis approved on a card (Dec 16, 19:27 PH) a two-flavour threshold scheme with a dynamic back-gate bias. HWTD steers the bias per island through the shared Island Sense Mesh. The headline stays 0.25 V.

| Item | Value | Tag | Working / source |
|---|---|---|---|
| LVT flavour, Vt | ≈ 0.15 V | A | drive flavour for hot and critical paths; 62 µA/µm Ieff at 0.25 V (C) |
| HVT flavour, Vt | ≈ 0.24 V | C | Vt for 1 pA/µm at SS 40 mV/dec (six decades from the 1 µA/µm reference) |
| Vt shift LVT→HVT | 0.09 V | C | 0.24 − 0.15 |
| Top gate EOT / C_tg | 0.6 nm / 5.8 µF/cm² | S / C | CFET-2D §4a |
| Back gate EOT / C_bg | 1.0 nm / 3.5 µF/cm² | A / C | back dielectric assumed; coordinator note ~1 nm |
| Back-gate swing for 0.09 V, ideal (C_q → ∞) | 0.15 V | C | ΔV_bg = ΔV_t · C_tg / C_bg |
| Back-gate swing, with channel quantum capacitance C_q = 3 / 5 / 8 / 12 µF/cm² | 0.32 / 0.37 / 0.45 / 0.55 V | C | ΔV_t = ΔV_bg · C_bg / (C_tg + C_bg + C_q) |
| Back-gate energy per µm² per swing | 0.39 fJ (0.15 V), 2.4 fJ (0.37 V) | C | ½·C_bg·V² |

**Reading.** Two precedents were read in full (Dec 16). They change the picture in opposite directions:

- **Measured back-gate shift (read).** PMC8235638, dual-gate bilayer MoS₂ on a 20 nm ALD HfLaO back dielectric. The paper states V_th shifts from 1.1 V to 0.1 V as V_bg goes from 0 to 3 V: 1.0 V over 3 V, a measured coupling of about 0.33 V/V (our ratio, not stated by the paper). Applied to our 0.09 V step: ΔV_bg ≈ 0.27 V. This is a different device (bilayer, thick back oxide, no 0.6 nm top EOT). It is the nearest measured number we have.
- **Quantum capacitance (read, adverse).** arXiv 1801.10345 gives C_Q ≈ 84 µF/cm² for monolayer MoS₂ in strong accumulation. Using that value in the coupling formula gives ΔV_bg ≈ 2.5 V, which is not usable. C_Q near threshold is much smaller than the accumulation value, and the paper gives no number at threshold. So the swing depends on C_Q at the operating point, and our 3–12 µF/cm² range is an assumption until that is measured for our stack.

**Working rule.** Plan on 0.3–0.5 V, as the coordinator set, with the lab shift (0.27 V) as the floor. Do not state a swing figure on a page until C_Q near threshold is sourced for a monolayer or three-sheet stack. Back-gate dielectric EOT (1 nm here) remains assumed; the lab device used 20 nm, which would lower coupling.

## Post-lock change: on-package regulators and thick rails (Dec 16, 19:33 PH)

Francis approved on a card, for both 04A and 06E low-voltage domains: a regulator directly under each island, fed from a higher-voltage, low-current rail, with thick backside rails kept as margin.

- **Regulator source.** Intel foundry power-delivery white paper, Aug 2026 (C2VR figures, cited in `nodes/14A-E/tech-roster.md` item P-R1): over 90% efficiency, 10 A/mm², input up to 2.4 V, thinned under 100 µm. **Read status: cited via the 14A-E roster, not read by this thread.** The 14A-E roster notes a footnote disagreement (12.7 W/mm² and 92% from a 2024 IEEE paper); use the body figures only. The node the paper used is not stated. Regulator placement and build are owned by the 14A-E thread.
- **Droop model now applies only from regulator to island.** Upstream droop is the regulator's job. The model is a uniform load over span L fed from one edge: ΔV ≈ J·ρ_s·L²/12, with J = 10 A/mm² (the regulator's capability, used here as the design ceiling), ρ = 40 µΩ·cm (assumed).

| Rail | Sheet R | Island span | Drop | % of 0.25 V | Tag |
|---|---|---|---|---|---|
| Thin, 150 nm | 2.67 Ω/sq | 50 µm | 5.6 mV | 2.2% | C, A (ρ) |
| Thin, 150 nm | 2.67 Ω/sq | 100 µm | 22 mV | 8.9% | C, A (ρ) |
| Thick, 300 nm | 1.33 Ω/sq | 50 µm | 2.8 mV | 1.1% | C, A (ρ) |
| Thick, 300 nm | 1.33 Ω/sq | 100 µm | 11 mV | 4.4% | C, A (ρ) |

**Reading.** With regulators in place, a 50 µm island on thin rails sits at about 2% droop at full regulator current. Thick rails halve it. Islands near 100 µm need thick rails to stay under about 5%. The earlier "2× better than a 0.7 V node" comparison is no longer used as a target (coordinator). The regulator's efficiency and dropout are not included here, and the 10 A/mm² ceiling is a capability figure, not a measured design point.

**Open.** Regulator efficiency at 0.25 V output, dropout, and input-rail voltage are not in these docs. Island span per island type is not yet fixed.

## Interconnect figures

| Quantity | Condition | Value | Tag | Source / working |
|---|---|---|---|---|
| Local metal M0 resistance | 16 nm pitch | 656 Ω/µm | S | imec, ROUND2 row 39; 40% of structures met target |
| Implied M0 effective ρ | 8 × 16 nm line | ~84 µΩ·cm | C | from 656 Ω/µm |
| Backside power rail (100 × 100 nm) | ρ 40 µΩ·cm | 40 Ω/µm | C | ρ assumed (A) |
| Backside power rail (150 × 150 nm) | ρ 40 µΩ·cm | 17.8 Ω/µm | C | same |
| Backside power rail (200 × 200 nm) | ρ 40 µΩ·cm | 10.0 Ω/µm | C | same |
| Global metal R | — | not in docs | — | no 04A global-layer figure |
| Backside via R | — | not in docs | — | no figure |
| Ru backside | — | not in docs | — | no figure |

Wire and via values for global and via layers are not in the docs and are not invented here. The rail rows use an assumed effective resistivity and only show the scale a backside rail needs.

## IR-droop budget

Relative droop for fixed tile power P and PDN resistance R is **d = P·R / V²**. Equal power and equal R give a relative droop that scales with 1/V².

Reference only: the "2× better than a 0.7 V node" comparison is a coordinator working target, not a spec. Treat the table as a sizing guide.

| Ladder rung | Droop penalty vs 0.7 V node (same P, R) | PDN R must be at most | Equivalent reduction |
|---|---|---|---|
| 0.25 V floor | 7.8× | 0.064 × 0.7 V-node R | 15.7× lower |
| 0.30 V | 5.4× | 0.092 × 0.7 V-node R | 10.9× lower |
| 0.35 V | 4.0× | 0.125 × 0.7 V-node R | 8.0× lower |

Taking the 0.7 V-node reference as frontside M0 at 656 Ω/µm, the 0.25 V rung needs a PDN of about **42 Ω/µm equivalent**. The backside rails above reach that only with about 100 × 100 nm cross-section at ρ 40 µΩ·cm, which is an assumption and not a demonstrated rail. **Not yet met as a figure.** Closers, in order of expected impact: (1) wider backside rails at the 150–200 nm scale or lower ρ; (2) diamond-spread power taps; (3) the Vmin ladder cutting active islands so P per island falls; (4) per-island on-package regulation (overnight research), which shortens the current path from regulator to island.

## Operating range: junction −55 to 125 °C external, self-heating ≤105 °C (Dec 16, 20:42 and 12:43 UTC)

Francis's card pick, for all four nodes. The self-heating limit is **Tj ≤ 105 °C**, enforced by Hardware Thread Director thermal control. The external environment can drive the junction across **−55 to 125 °C**, space-grade cold end to automotive and space hot end, and the node must work across that whole range. The 30-year life is quoted on the mission profile, with 125 °C as the rated maximum and not a continuous use point.

**Subthreshold swing scales with temperature**, SS = 40 mV/dec × T/298 K: 29 mV/dec at −55 °C, 40 at 25 °C, 53 at 125 °C (computed). Vt moves about 1 mV/K, so Vt rises about +80 mV at −55 °C and falls about −100 mV at 125 °C (relative to 25 °C).

| Corner | Vt shift (LVT / HVT) | Effect at 0.25 V (computed, Vt-only model) | Fix |
|---|---|---|---|
| Cold, −55 °C | +80 mV | LVT drive falls from 63 to ~9 µA/µm (about 7× slower). Leakage falls. | Forward back-gate bias, temperature-compensated from the existing sensors |
| Hot, 125 °C | −100 mV | HVT leakage rises from 1 pA/µm to ~2.4 nA/µm; LVT leakage to ~116 nA/µm. | Reverse back-gate bias, plus the Vmin ladder stepping to 0.30 and 0.35 V |

Both fixes reuse the decided dynamic back gate. Mobility and series-resistance effects are not in this Vt-only model, so the cold slowdown and hot leakage are first-order figures. The cold slowdown is larger than the earlier −40 °C figure (about 3.5×), because the −55 °C corner adds 15 mV more Vt shift.

**Back-gate swing needed across the range (open item, as numbers).** The total Vt shift is 180 mV (80 cold plus 100 hot). Swing = 0.18 V / coupling:

| Coupling case | Swing across range | Within the 0.3 V cap? |
|---|---|---|
| Ideal, quantum capacitance → 0 (0.60) | 0.30 V | At the cap |
| C_q 3 µF/cm² (0.28) | 0.64 V | No |
| C_q 5 µF/cm² (0.24) | 0.74 V | No |
| C_q 12 µF/cm² (0.16) | 1.1 V | No |

Only the ideal coupling case reaches the 0.3 V cap, and only just. With realistic quantum capacitance, the back gate alone cannot compensate the full range. The Vmin ladder and HWTD cover the rest. This stays open until C_q near threshold is measured for our stack.

**Cold start (coordinator ruling, Dec 16 12:44 UTC).** A running chip heats its own junction well above ambient, so a −55 °C junction happens only at power-on or in deep idle.

- At cold start, Hardware Thread Director steps the Vmin ladder up to 0.30 V or 0.35 V and uses the back gate, within its 0.3 V cap, to pull threshold back.
- Once self-heating lifts the junction, the island drops back to 0.25 V.
- Cold leakage is orders of magnitude lower than hot leakage, so the brief higher-voltage window at start costs little net energy. This is stated qualitatively; it is not yet computed from the numbers above.
- The back gate alone cannot cover the full cold swing at realistic quantum capacitance (see the table above). The higher ladder rung carries the rest of the cold-start margin. C_q stays open.


## Fine-grain steps: micro-voltage, micro-current, fine clock (decided, post-lock)

Francis's card pick (Dec 16 2026, 21:06 PH, post-lock addition), applied to 04A and 06E. The motivation: finer steps give the scheduler more operating points to snap to at any moment. Three parts:

1. **Voltage steps, about 1–2 mV**, on the per-island on-package regulators (roster item 41). At the 0.25 V floor, 1–2 mV is about 0.4–0.8% of the supply (computed).
2. **Current budgets, about 10 mA per island**, allotted by Hardware Thread Director. This is a power-budget grain, separate from the voltage grain.
3. **Clock steps, about 1 MHz**, from a fractional-N digital PLL, with glitch-free, zero-stall switching. The reference point is Lunar Lake's 16.67 MHz step, **verified** (Intel's published figure, as checked by the coordinator). At a 3 GHz-class clock, 1 MHz is about 0.03% (computed).

**Confirmed (Francis, Dec 17 2026, 12:34 UTC).** The 1 MHz clock steps are confirmed.

**Island ripple budget.** Island supply ripple is held to ≤2 mV peak, using multiphase interleaving of the per-island regulators plus on-die decap. This is what lets the fine steps pay off: at 2 mV peak, the ripple is about the same size as a 1–2 mV voltage step (computed comparison, at 0.25 V about 0.8%). Ripple larger than the step would mask it.

**Where the win lands on 04A.** Turbo. Watts saved at finer steps become clock under power limits, so the gain shows up as sustained or burst frequency inside the same envelope. The gain is not quantified here.

**Cost.** Regulator control logic and the PLL control. Nothing is added to the compute path, so the cost is on the control side only. The cost has not been sized in area or power.

**Open.** Ripple of 2 mV peak is a budget, not yet measured. Settling time of the regulator at 1–2 mV steps, retune settling for 1 MHz steps (a fractional-N retune changes the divider without a full relock), and the 10 mA budget's accuracy under the ageing monitors: none are measured.

### REJECTED (Dec 18): transition ordering, V/f slope, droop handling (coordinator)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Status: **rejected (Francis, Dec 18).**

1. **Transition ordering.** Going up, voltage leads frequency by the regulator settling time plus a guard band. Going down, frequency drops first, then voltage follows.
2. **V/f slope.** About 10 MHz per mV at both the 04A top (6 GHz, 0.5 V) and near the 06E floor (2 GHz, 0.30 V). Computed from the alpha-power model, df/dV = f·(α/(V − Vt) − 1/V), with α = 1.3 and Vt = 0.15 V: 10.3 MHz/mV for 04A and 10.7 MHz/mV for 06E. The 06E figure depends on Vt. At Vt = 0.20 V it rises to 19 MHz/mV, so the 06E Vt needs checking. At this slope, 1 MHz clock steps interpolate about 10× finer than the 1–2 mV voltage steps.
3. **Transient droop.** Handled by droop detectors with adaptive clock stretch, reusing the critical-path monitors with clock stretch already proposed or kept on the Solar and Lunar cores. The 2 mV ripple budget covers steady-state ripple only, not these transients.
4. **Current budgets.** Set from measured regulator current telemetry. Leakage drift with temperature is then tracked through the Island Sense Mesh without a separate model.

**Open (proposed items).** Regulator slew rate (dV/dt), settling time, V-lead time, and droop detector response. None is measured.

### REJECTED (Dec 18): current resolution, droop budget, slew and settling (coordinator)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Status: **rejected (Francis, Dec 18).**

1. **Current resolution.** The 1 µA step applies to gated and retention islands that draw milliamps or less, which get a separate low-range current sense. On active rails, regulator telemetry resolves about 1/1000 of full scale, roughly 10–60 mA. That matches the 10 mA slices.
2. **Target impedance.** For a 30 A load step against the 2 mV steady-state ripple: Z = 2 mV ÷ 30 A ≈ 67 µΩ (computed).
3. **Capacitance needed.** Holding that from on-die capacitance alone over a 1 ns regulator reaction needs C = I·t/ΔV ≈ 15 µF (computed). Deep-trench capacitance at roughly 1 µF/mm² on a few mm² gives a few µF, so on-die capacitance alone does not meet it.
4. **How the droop is shared.**
   - HWTD staggers planned wakes into ramps of 10 ns or more, so the per-island regulator tracks the ramp.
   - On-die deep-trench capacitance and the backside rails cover the first nanosecond.
   - Droop detectors with clock stretch absorb a separate unplanned-transient budget of about 15–20 mV.
5. **Slew, settling and V-lead.** Regulator slew about 5 mV/ns. Settling to ±2 mV about 20 ns. V-lead time is slew plus settling, about 40 ns for a 100 mV step. Droop detector response within 1 cycle; clock stretch acts within 1–2 cycles.

**Consistency check (computed, flagged).** Items 3 and 5 do not agree. A 5 mV/ns regulator delivers almost no correction in its first nanosecond, so the 1 ns reaction assumed in item 3 is not what the slew figure allows. Taking the regulator as silent for 20 ns to settling, a 30 A step on 5 µF of on-die capacitance droops about 120 mV, and on 15 µF about 40 mV. Neither meets the 2 mV steady-state figure unaided. Planned HWTD ramps avoid the step. The unplanned case relies on the 15–20 mV detector budget, which the figures above do not yet support. This needs resolving before the droop budget is treated as closed.

**Coordinator ruling (Dec 17), rejected with the proposal (Dec 18):**

1. **Unplanned steps.** HWTD issues every island wake, so a full 30 A step is always planned. Unplanned steps are bursts inside a running core, about 10 A or less within a few ns. On-die deep-trench capacitance is sized at about 5 µF per core. Adaptive clock stretch absorbs droop up to about 10% of V (roughly 25–50 mV at 0.25–0.5 V). Arithmetic (computed): 10 A over 20 ns into 5 µF gives about 40 mV, inside the stretch budget. The 2 mV figure stays as steady-state ripple only.
2. **Two impedances, two budgets.** Ripple target 2 mV / 30 A ≈ 67 µΩ (steady state). Droop budget 20 mV / 30 A ≈ 0.67 mΩ (transient). Both are correct for different budgets.
3. **Precedent (coordinator-cited, not read here).** Shipping adaptive-clocking designs from Intel, AMD and IBM are said to tolerate about 10% droop at reduced clock without errors. Unverified in this thread.

**Flagged after the ruling (computed).** The 60 A peak is covered only because it is planned. If the same 60 A arrived unplanned inside a running core, 60 A over 20 ns into 5 µF gives about 240 mV, far beyond the 25–50 mV stretch budget. The planned-ramp argument therefore depends on every peak being a scheduled wake. This needs confirming before the 60 A peak is treated as closed.

### REJECTED (Dec 18): unplanned droop at or below 5 mV (coordinator)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Status: **rejected (Francis, Dec 18).** This supersedes the 25–50 mV unplanned-droop goal above as the target. Clock stretch stays as the backstop.

**Two different slews.** The setpoint slew (5 mV/ns) is how fast the target voltage moves. Load-current response is how fast the per-island regulator, a digital or hybrid LDO-class stage fed from the 1.4 V rail, can supply extra current at a fixed setpoint. The second can be about 1 ns (coordinator-cited precedent: on-die LDOs with sub-ns transient response; not read here).

**Capacitance for a 10 A unplanned burst with 1 ns response (computed).** C = I·t / ΔV = 10 A × 1 ns / 5 mV = 2 µF per core.

Supplied by three layers:
1. **Backside deep-trench capacitance** under the whole core footprint, at about 0.5–1 µF/mm² (IBM and TSMC DTC/SHDMIM precedent, coordinator-cited). Over 3–4 mm² that is about 1.5–4 µF, which covers the 2 µF requirement.
2. **On-package silicon capacitors** under each island, covering the next 10–100 ns.
3. **Predictive clock stretch.** HWTD flags instruction-mix changes and wakes ahead of time, so stretch fires before the dip. Reactive stretch stays as the backstop.

**Result (proposed).** Unplanned droop ≤5 mV, with the capacitance figures above. The 25–50 mV stretch figure from the earlier ruling is now the backstop budget, not the target.

**Scale check (computed).** The planned staggered wake of 10 ns is 10⁻⁸ s. Against a 10 ms perception threshold it is six orders of magnitude below, so it has no effect on perceived responsiveness.

**Open.** Load-response time of the per-island stage (about 1 ns) is not measured. The predictive stretch depends on HWTD predicting instruction-mix changes ahead of time, which is not yet shown. The on-package capacitor value per island is not sized.

### REJECTED (Dec 18): di/dt limiter per core (coordinator)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Status: **rejected (Francis, Dec 18).**

- **Mechanism.** Each core has a hardware di/dt limiter that caps current rise at about 10 A per 20 ns (0.5 A/ns, computed).
- **Release.** HWTD can lift the cap when it has pre-announced the step and the regulator ramp has already started.
- **Intended result.** An unplanned core cannot reach 60 A, so the 60 A peak is always a planned ramp.
- **Cost.** A few ns of ramp on the first wide burst (coordinator estimate).
- **Precedent.** IBM POWER and Intel cores throttle issue during di/dt events, and Intel stages wide-vector wake-ups (coordinator-cited, not read here).

Every Lunar Eclipse wake and every input-driven path is pre-announced by HWTD, so the limiter never fires on them. It only catches rogue bursts. (Design claim, coordinator, Dec 17; the word "every" depends on HWTD pre-announcing all such paths, which is not yet shown.)

**Coordinator ruling (Dec 17), rejected with the proposal (Dec 18).** The slope limit alone closes the electrical case, so no level cap is needed.

- At a 0.5 A/ns ramp, the per-island regulator, which responds in about 1 ns, tracks the load continuously. Droop is then set by the slope, not the level: ΔI·t / C = 0.5 A × 1 ns / 2 µF ≈ 0.25 mV (computed), inside the 5 mV target.
- An unplanned 60 A is reachable only as a ramp of at least 120 ns (60 A ÷ 0.5 A/ns, computed), which the regulator tracks.
- The cost is about 120 ns on a cold wide burst. This is imperceptible and occurs only when HWTD did not pre-release the step.

**Dependency (open, unmeasured).** The result assumes the per-island regulator responds in about 1 ns. That is not measured here, and the 0.25 mV figure falls apart if its response is much slower.

### REJECTED (Dec 18): whole-rail decoupling capacitance per power domain (Thread Director query, Dec 17)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Status: **rejected (Francis, Dec 18).**

| Item | Value | Tag | Basis |
|---|---|---|---|
| Requirement, 10 A unplanned burst, 1 ns response, 5 mV | 2 µF per core | C | 10 A × 1 ns / 5 mV (the figure at line 214; it is a requirement, not a supplied value) |
| Backside deep-trench (DTC) pool under the core footprint | 0.5–1 µF/mm² over 3–4 mm² = about 1.5–4 µF per core | C, A (density) | IBM and TSMC DTC/SHDMIM precedent, coordinator-cited, not read here |
| On-package silicon capacitors per island | not sized | not in docs | Covers the 10–100 ns window; no value yet |
| Total on-rail capacitance per core | at least 1.5–4 µF from DTC; on-package adds an unsized amount | C (lower bound) | Sum of the two rows above |

**Answer to the query.** Total on-rail capacitance is larger than the deep-trench pool alone, because on-package capacitors add to it. But the on-package value has not been sized, so no total figure is supported by the docs. The defensible number is the DTC lower bound of about 1.5–4 µF per core. The 2 µF requirement falls within that range.

**Resolved (coordinator, Dec 17).** The 5 µF per core figure was unsupported and is dropped. The trench pool of 1.5–4 µF per core is used, which covers the 2 µF requirement.

## REJECTED (Dec 18): power-gate loop inductance per domain (Thread Director query)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Asked by the Thread Director design (staged gate fingers): a fault cut keeps the rail within 5 mV only if the loop inductance per power domain is at most 33 pH. Computed from the backside-rail geometry on this sheet (script: `electrical-loopL.py`).

| Path | Geometry (assumed where marked) | Loop inductance |
|---|---|---|
| On-die backside VDD/VSS rail pairs | 150 nm rails, 1 µm pitch (assumed), 2 mm domain width (assumed, core 3–4 mm²), distributed load | 0.008 pH (100 µm finger spacing) to 0.08 pH (1 mm travel) |
| Same, thick 300 nm rails | as above | 0.003 to 0.034 pH |
| Vertical path, per-island regulator under the island | 50 µm high, 40 µm pillar pitch (assumed), ~1,100 pairs over 3.5 mm² | 0.025 pH |
| Same, coarser | 100 µm high, 100 µm pitch (assumed), ~175 pairs | 0.32 pH |

**Result: about 0.03 to 0.4 pH per domain**, roughly 100x under the 33 pH bound. It also clears 10 pH, the bound at the 0.5 A/ns di/dt limiter rate (the 33 pH figure implies a cut di/dt of about 0.15 A/ns). Package and board inductance sit behind the per-island regulator and its trench capacitance, so they are outside the domain loop.

Open: rail pitch, pillar pitch and height are assumptions; the regulator ~1 ns response (open item above) still governs anything slower than the local capacitance can hold.

### REJECTED (Dec 18): island power-switch open time (Thread Director query)

**REJECTED by Francis (Dec 18 2026): all V2 proposals he did not decide himself are rejected. Kept for the record only; not part of 04A.**

Open time means the time from the gate command until rail-side island current is near zero. **Estimate: about 0.1 to 0.3 ns.** The switch is not the limit. The limit is the 5 mV bound on L·di/dt, which sets the minimum staged-finger ramp: L·I / 5 mV = 2.4 ns at 0.4 pH, or 0.18 ns at 0.03 pH, for a 30 A island.

Basis:
1. **Header size.** For a 30 A island at 0.35 V with a 1% drop budget across the header, R ≈ 0.12 mΩ. Ron at 0.7 V gate drive is about 0.6 kΩ·µm (assumed: linear region, from 582 µA/µm at 0.7 V and Sb contacts at 42–209 Ω·µm). That gives a total header width of about 5 m, or about 9 m at a 0.5 V gate.
2. **Gate load.** At about 1.2 fF/µm for the 3-sheet stack (assumed), the total is about 6–10 nF, about 4–5 nC, and about 3 nJ per cut, which is negligible.
3. **Timing.** The header is split into staged fingers with local drivers, and each finger turns off in tens of ps. The command tree across a ~2 mm island adds about 50–100 ps.
4. **Load side.** The island's own trench capacitance keeps feeding its load after the cut. Only the rail-side current has to fall.

Header area at ~5 m width is a few percent of a 3–4 mm² core. This is judgement and is not computed. Open: Ron in the linear region and the gate capacitance per µm for the 3-sheet 2D stack are not sourced.

## Voltage rating ladder (Francis, Dec 17 2026, card; applies to 04A and 06E)

The ratings are set by the clamps upstream of the cores, so a core never sees more than its fused maximum.

| Rail | Rating | Value |
|---|---|---|
| System input | Total system rating | up to 48 V |
| Package | Survival on any internal rail | 5.0 V |
| Intermediate rail (feeds the per-island regulators) | Soft clamp | 1.4 V |
| Intermediate rail | Hard clamp | 2.0 V |
| 04A core rail | Normal operating range | 0.25–0.5 V |
| 04A core rail | HWTD emergency ceiling | 0.7 V |
| 04A core rail | Hardware-fused absolute maximum | 1.0 V |
| 06E core rail | Normal operating range | 0.20–0.45 V |
| 06E core rail | HWTD emergency ceiling | 0.65 V |
| 06E core rail | Hardware-fused absolute maximum | about 0.9 V (estimate, not characterised) |

**How the ladder fits together.** The 48 V input is brought down to the intermediate rail, which the clamps hold at 1.4 V soft and 2.0 V hard. The per-island regulators step that down to each core rail. The 04A normal range, 0.25–0.5 V, contains the Vmin ladder (0.25, 0.30, 0.35 V) and the back-gate-compensated range above it. The 0.7 V emergency ceiling is an HWTD action, and the 1.0 V fused maximum is hardware, not software.

## Current rating ladder (Francis, Dec 17 2026, card; 04A cores)

| Quantity | Value | Basis |
|---|---|---|
| Minimum current step | 1 µA | Precision Power current slices, about 1% of an island's draw at the bottom of the range |
| Operating peak per core | about 60 A | Solar Eclipse burst at 0.5 V plus spike headroom |
| Fault survival per core rail | 220 A | Short clamped; the island disconnects |

**Two HWTD levers.**

1. *Delivery side.* HWTD slides the intermediate rail between about 1.0 V and 1.4 V to minimise delivery loss. A higher rail carries fewer amps; a lower rail gives better light-load conversion.
2. *Core side.* HWTD chooses wide-and-slow (many cores at low voltage) or narrow-and-fast (few cores at higher voltage) for the same watts.

A core's current at a given voltage and clock is set by its logic. HWTD does not set current independently of voltage and clock; it chooses among operating points that the logic already allows.

**FOveros docked tiles.** A docked tile at 0 W means its power switch is open: no voltage, no current, nanoamp leakage only. No change to FOveros.

**Open.** The 60 A operating peak and 220 A fault figure are derived from the Solar Eclipse burst and the clamp design, not measured. The 1 µA step is a current-slice figure; whether a regulator holds it at light load is not characterised.

**Conversion and protection (coordinator follow-up, same approval).**

1. **First conversion stage, 48 V to the 1.4 V intermediate rail.** Placed on the board or at the package edge, upstream of the per-island regulators. This follows the 48 V-to-point-of-load converter precedent. The per-island regulators are downstream of it.
2. **Per-island output clamp and disconnect at 1.0 V.** Each per-island regulator has an output clamp and a disconnect set at 1.0 V. If a regulator fails high, the clamp and disconnect stop it passing the 1.4 V intermediate rail to a core. The 1.0 V value matches the 04A hardware-fused absolute maximum.

**Open.** The 06E fused maximum (about 0.9 V) is an estimate and not characterised. The 48 V converter's topology, efficiency and location are not sized. The clamp's response time against a fast overvoltage is not measured. The 5.0 V package survival figure has not been checked against the regulator's switching stress.

## Open items

- Measured Vt and α for a 3-sheet 2D stack: not in docs.
- Global metal and via R, backside via R: not in docs.
- Ru backside R: not in docs.
- Mobility and series-resistance temperature dependence: not in the model.
- Back-gate swing across the full range versus the 0.3 V cap: open until C_q is measured (see operating-range section).
- Decision needed: the 1 pA/µm target against the 0.25 V floor (see device point 1). Open card with Francis. Options under consideration: dynamic back-gate Vt on the 2D channel via the backside layers, dual-Vt, or a higher floor.
- Ioff card resolved (Dec 16): dual-Vt plus dynamic back gate. See the post-lock section. Back-gate swing and C_q need a measured source before the figure is final.
