# 06E electrical sheet: Ion, Ioff, SS, contact Rc, wire and via R, IR droop

Status: draft for coordinator review. Not merged. Internal doc.

## Summary (product voice)

06E is built for low voltage. At 0.20 to 0.30 V the device runs on a small charge per switch, and standby leakage stays at picoamps per micron. The Inversa gate stack steepens the switch below the 60 mV/dec room-temperature limit. The current figures here are computed from first principles and sourced precedents, not measured. Each figure is tagged as computed (C), sourced (S) or assumed (A).

Tags: **[S]** sourced, with a link or repo reference. **[C]** computed from the stated formula and inputs. **[A]** assumed input, to be replaced by a model or measurement. Every number below states its Vdd and temperature.

## 1. Inputs

| Input | Value | Tag | Source or basis |
|---|---|---|---|
| Ioff, 0.30 V, 25 °C | ≤ 1 pA/µm | S | LOW-VOLTAGE-0.2V.md §Standby; DEC16 §4 |
| Ioff, 0.30 V, 85 °C | not in repo | — | DECISIONS.md refers to "an 85 °C figure" but gives no value. The repo does not state it. See §6. |
| Thermal voltage kT/q at 298 K | 25.7 mV | C | physics |
| Thermal voltage kT/q at 358 K (85 °C) | 30.9 mV | C | physics |
| Drain-induced barrier lowering (DIBL) | 50 mV/V | A | GAA nanosheet typical range, assumed |
| Ion precedent, 04A-class device | 220 µA/µm at 1 V, SS 72 mV/dec | S | 04A ROUND2-LEDGER (imec/Soitec top-device precedent). Not a 06E measurement. |
| Copper effective resistivity at 20 nm lines | 3.5 µΩ·cm | A | size-effect estimate, assumed |
| Per-island power at each Vdd | 0.5 W | A | planning assumption for IR droop only |

## 2. Subthreshold swing (SS)

Baseline (no ferroelectric): SS₀ = 2.303·kT/q.

- 25 °C: SS₀ = 2.303 × 25.7 = **59.2 mV/dec** [C]
- 85 °C: SS₀ = 2.303 × 30.9 = **71.0 mV/dec** [C]

Inversa (negative capacitance) lowers the swing by the factor (1 − C_d/|C_fe|), where C_d is the depletion capacitance and C_fe the magnitude of the ferroelectric capacitance. The ratio is not measured. Assumed ratio C_d/|C_fe| = 0.25 [A]:

- 25 °C: SS = 59.2 × 0.75 = **44.4 mV/dec** [C, from A]
- 85 °C: SS = 71.0 × 0.75 = **53.3 mV/dec** [C, from A]

Range from C_d/|C_fe| = 0.15 to 0.35: 25 °C gives 50.3 to 38.5 mV/dec. [C]

Note: SS below 60 mV/dec is only real if |C_fe| exceeds C_d, which is the negative-capacitance condition. No measured Inversa SS at 0.2 V exists in the repo.

## 3. Off-state leakage (Ioff)

Ioff depends on Vdd through DIBL. Lower drain bias raises the effective threshold, so Ioff falls.

Ioff(V_ds) = Ioff(0.30 V) × 10^(−DIBL·ΔV / SS), with ΔV = 0.30 − V_ds.

- **0.20 V, 25 °C:** ΔV = 0.10 V, DIBL·ΔV = 5 mV, SS = 44.4 mV/dec. Factor 10^(−0.113) = 0.77. Ioff = 1.0 × 0.77 = **0.77 pA/µm** [C, from A]
- **0.25 V, 25 °C:** ΔV = 0.05 V, factor 10^(−0.056) = 0.88. Ioff = **0.88 pA/µm** [C, from A]
- **0.30 V, 25 °C:** **1 pA/µm** [S]

Ioff at 85 °C is not stated in the repo. A computed estimate uses the threshold temperature coefficient of −1 mV/K [A] (threshold falls 60 mV from 25 °C to 85 °C) and the SS values from §2. Let V₀ be the 25 °C threshold at Vds = 0.30 V. The ratio of Ioff at 85 °C to 25 °C is 10^(3.76·V₀ + 1.13). With V₀ = 0.20 V [A]:

- **0.30 V, 85 °C: about 75 pA/µm** [C, from A]. Range for V₀ from 0.15 to 0.25 V: 49 to 115 pA/µm. [C]

This estimate is a model result, not a sourced figure. It replaces nothing in the repo until the 85 °C number is measured or modelled by the node team.

## 4. Drive current (Ion)

Scaled from the 04A-class precedent, using Ion ∝ (V − V_t)^1.3 [A] with V_t = 0.12 V [A]:

| Vdd | Ion (µA/µm) | Tag |
|---|---|---|
| 0.20 V | about 9.7 | [C, from A and S] |
| 0.25 V | about 18 | [C, from A and S] |
| 0.30 V | about 28 | [C, from A and S] |
| 0.45 V | about 61 | [C, from A and S] |

Method check: 220 × ((V − 0.12)/0.88)^1.3. Inversa's extra drive is not included. These are scale estimates, not device numbers.

## 5. Contact resistance (Rc)

No sourced Rc for a silicon nanosheet contact on 06E is in the repo. The 04A figures (42 and 209 Ω·µm) are for MoS₂ channels and do not apply to 06E silicon.

Computed illustration, with assumed inputs [A]: contact resistivity ρc = 10⁻⁹ Ω·cm² = 0.1 Ω·µm². Contact area 20 nm × 30 nm = 6×10⁻⁴ µm².

- R_contact = ρc / A = 0.1 / 6×10⁻⁴ = **167 Ω per contact** [C, from A]
- Normalised to a 30 nm contact width: 167 × 0.03 = **about 5 Ω·µm** [C, from A]

Target: at most 30 Ω·µm per contact width [A]. Rc is not sourced for Si on 06E, so this stays marked assumed until a contact study exists.

## 6. Wire and via resistance

Copper lines, 20 nm wide × 30 nm tall, ρ = 3.5 µΩ·cm [A]:

- Per µm of length: R = ρ·L / A = 3.5×10⁻⁸ Ω·m × 10⁻⁶ m / (6×10⁻¹⁶ m²) = **58 Ω/µm** [C, from A]

Via, 20 nm × 20 nm cross-section, 30 nm tall:

- R = ρ·h / A = 3.5×10⁻⁸ × 3×10⁻⁸ / 4×10⁻¹⁶ = **2.6 Ω per via** [C, from A]

Precedent: Intel PowerVia reports via resistance 24 to 49% lower than front-side routing [S, README §5]. No 06E-specific wire or via figure is sourced.

## 7. IR-droop budget

Budget: 5% of rail. Current per island at 0.5 W [A]: I = P / V.

| Rail | Rail (V) | Droop budget (mV) | Current per island (A) | Max PDN R (mΩ) |
|---|---|---|---|---|
| Logic, Vmin Ladder step 1 | 0.20 | 10.0 | 2.50 | **4.0** |
| Vmin Ladder step 2 | 0.25 | 12.5 | 2.00 | 6.25 |
| Vmin Ladder step 3 | 0.30 | 15.0 | 1.67 | 9.0 |
| SRAM large-array rail | 0.45 | 22.5 | 1.11 | **20.3** |

All values [C, from A]. The 0.20 V case needs a power-delivery network at or below 4 mΩ per island. The 0.45 V SRAM rail has about five times more budget. As the Vmin Ladder steps up, the budget loosens. Note the 58 Ω/µm figure in §6: one 1 µm copper wire alone is far above the budget, so the network must be a wide, parallel backside mesh [C].

## 7b. IR droop with per-island regulators (post-lock, Francis card, Dec 16 19:33 PH)

Francis approved per-island on-package regulators for the 04A and 06E low-voltage domains, with thick backside rails kept as margin. With a regulator beside each island, the droop path runs from the regulator output to the island only. The 5% budget in §7 is unchanged; what changes is the path length and the copper needed.

**Regulator (sourced).** Intel's foundry power-delivery white paper (Aug 2026, p. 7) states for the C2VR: "more than 90% efficiency and 10 A/mm2 on a single piece of silicon". Efficiency η = 0.90 and current density 10 A/mm² are taken from that line. Its footnote (p. 9) cites a related IEEE JSSC (Dec 2024) switched-capacitor converter at 92% peak efficiency and 12.7 W/mm². That is a power density, not a current density, and is not used here. Applying the C2VR density to 06E is an assumption [A], because the C2VR is a 2.4 V input part.

| Rail | Output current per island (A) | Regulator input power (W, η = 0.90) | Regulator loss (W) | Regulator area at 10 A/mm² (mm²) | Tag |
|---|---|---|---|---|---|
| 0.20 V | 2.50 | 0.556 | 0.056 | 0.25 | C from S and A |
| 0.25 V | 2.00 | 0.556 | 0.056 | 0.20 | C from S and A |
| 0.30 V | 1.67 | 0.556 | 0.056 | 0.17 | C from S and A |
| 0.45 V (SRAM rail) | 1.11 | 0.556 | 0.056 | 0.11 | C from S and A |

Input power is the 0.5 W island load over η. The regulator area is the output current over the density. Both rows assume 0.5 W per island [A].

**Copper needed on the regulator-to-island path (computed).** Required cross-section A = ρ·L / R_max, with ρ = 3.5 µΩ·cm [A] and a local path length L = 100 µm [A]. The R_max values come from §7.

| Rail | Max path R (mΩ) | Copper cross-section over 100 µm (µm²) | Copper over 1000 µm, no regulator (µm²) |
|---|---|---|---|
| 0.20 V | 4.0 | 875 | 8,750 |
| 0.25 V | 6.25 | 560 | 5,600 |
| 0.30 V | 9.0 | 389 | 3,890 |
| 0.45 V (SRAM) | 20.3 | 172 | 1,720 |

The regulators cut the path by 10× in length. The 0.20 V rail needs about 875 µm² of copper over a 100 µm local path. Backside rails sized above that carry the margin Francis asked for. [C]

**What is still open.**
- Regulator load regulation (the regulator's own output droop under a load step) is not computed. It is not in the repo or the cited paper. [open]
- The 10 A/mm² density is the C2VR figure. It is applied to 06E, which is an assumption. [A]
- The local path length of 100 µm is assumed. A floorplan run must set it. [A]
- Regulator area is a floorplan cost (0.11 to 0.25 mm² per island). It is not yet placed in the X9 floorplan. [open]

## 7c. Back-bias re-tune (Francis card, Dec 16 20:05 PH, "Both")

A thin buried bias layer sits under each 06E island, like 04A's dynamic back gate. It sets threshold per island and is the first fix for aged islands. The Vmin Ladder step-up is the fallback.

- **Ioff sensitivity.** Ioff ∝ 10^(−ΔVth/SS). At SS = 44 mV/dec (§2, assumed), a 100 mV threshold shift changes Ioff by 10^(0.1/0.0444) ≈ **180×** [C, from A]. Reverse bias lowers Ioff by the same factor. Forward bias raises it. The bias range must be bounded so Ioff stays within the ≤1 pA/µm figure at 0.30 V and 25 °C [S, LOW-VOLTAGE-0.2V.md].
- **Not sized.** Bias-layer thickness, the bias voltage range, the bias-generation loss and the layer's area are not in the repo. [open]
- **Not applied to Inversa.** Back bias does not change the C_fe/C_ox match. The match drift is handled by margin and the ageing monitor.

## 7d. Operating range: external −55 to 125 °C, self-heating Tj ≤ 105 °C (Francis, Dec 16 20:42 and 12:43 UTC)

Two limits. The self-heating limit is Tj ≤ 105 °C, enforced by HWTD thermal control. That is what the chip mitigates to at most when it generates its own heat. The external environment can drive the junction across −55 to 125 °C (space-grade cold end, auto and space hot end). The node must work across that whole range. The 30-year life is quoted on the mission profile.

Model inputs are the assumed values from §2 to §4 [A]: threshold falls about 1 mV/K with temperature, and the swing scales with kT/q. Every figure below is computed from those inputs, not measured.

**Cold, −55 °C (218 K).**
- Threshold rises about 80 mV from 25 °C: 0.20 V to about 0.28 V [C, from A].
- Swing with the Inversa factor: about 33 mV/dec [C, from A].
- At 0.20 V the overdrive is gone in the §4 model: threshold 0.20 V equals the supply. The chip does not run at 0.20 V cold without compensation. This is a temperature inversion, and it is the main cold risk [C, from A].
- **Fix:** temperature-compensated forward bias from the approved buried bias layer (§7c), set from the per-island temperature sensors. Threshold shift per volt of bias is the body coefficient, which is about 0.1 to 0.3 for back-bias coupling. UTBB FD-SOI is near 85 mV per volt, which is 0.085 [S, coordinator, Dec 16]. An 80 mV forward-bias correction therefore needs about 0.3 to 0.9 V on the bias layer [C, from A]. The bias-voltage range is open.

**Hot, 125 °C external (398 K).**
- Swing: about 59 mV/dec with the Inversa factor [C, from A].
- Ioff at 0.30 V: about 650 pA/µm, about 8.7× the 85 °C estimate in §3 [C, from A]. §3's figure is itself a model estimate, not a sourced value.
- **Fix:** reverse bias plus the Vmin Ladder. A 100 mV reverse threshold shift, which takes the 125 °C Ioff to about 13 pA/µm [C, from A], needs about 0.3 to 1.2 V of reverse bias at the same coefficients. The bias-voltage range is open.
- **Self-heating above 105 °C Tj** is not allowed. HWTD thermal control keeps Tj at or below 105 °C, even when the external environment reaches 125 °C.
- **IGZO:** the Heat-Aware Refresh Ladder (LOW-VOLTAGE-0.2V.md) raises refresh rate when hot. This follows the JEDEC practice of doubling DRAM refresh above 85 °C [JEDEC standard, from memory, not re-read in this pass]. The 85 to 125 °C retention measurement stays an open gate. No hot retention figure is cited.
- **HZO and Inversa:** HZO's Curie point is quoted as far above 125 °C. Not verified in this pass. [unverified]

**Open.**
- The bias-voltage range is open: about 0.3 to 0.9 V forward for cold, and about 0.3 to 1.2 V reverse for hot, at body coefficients from 0.085 to 0.3. The bias layer needs sizing (§7c) before the range is fixed.
- The cold result (no overdrive at 0.20 V without compensation) depends on the assumed threshold coefficient and drive scaling. A measured 06E device at −55 °C would replace it.

## 7e. Micro-voltage, micro-current and micro-clock steps (post-lock addition, Francis card, Dec 17)

Francis's card: "Add micro-voltage and micro-current steps to 06E's per-island regulators?" → "Add to 06E and 04A". Decided. Parts:

1. **Voltage steps, about 1 to 2 mV,** on the per-island on-package regulators.
2. **Current budgets, about 10 mA per island,** allotted by HWTD.
3. **Clock steps, about 1 MHz,** from a fractional-N digital PLL. Switching is glitch-free and takes zero stall cycles.

**Purpose.** Each core sits just above its real Vmin, and HWTD gets a near-continuous power and performance dial. Lunar Lake's clock steps are the reference Francis gave. Its P-core clock step is 16.67 MHz, Intel's published figure from the Lunar Lake launch (2024).

**Cost.** Regulator control logic and the PLL's fractional divider. Nothing on the compute path. Area and power of the added control logic are not sized. [open]

**Computed sizes, from the §4 and §7 inputs [A].**

| Step | Size | Relative to operating point | Basis |
|---|---|---|---|
| Voltage step, 1.5 mV at 0.20 V | 0.75% of rail | about 1.5% change in dynamic energy per switch (energy ∝ V²) | [C, from A] |
| Current budget, 10 mA per island | 0.4% of the 2.5 A island current at 0.20 V | [C, from A] |
| Clock step, 1 MHz at 4.8 GHz | about 0.02% of the top clock | [C] |

**Interaction with the Vmin Ladder and back-bias re-tune (§7c, RELIABILITY.md).** The Vmin Ladder steps are coarse (0.20, 0.25, 0.30 V). The micro-voltage steps trim inside each coarse step, so the island can sit just above its measured Vmin. Back-bias re-tune sets the long-term threshold. The micro steps are the fast trim on top of both. [design]

**Open.**
- The micro-voltage steps need a regulator that holds 1 to 2 mV resolution at 10 A/mm² (C2VR basis, §7b). Not checked against the C2VR paper.
- Ripple: the step only pays off if worst-case droop and ripple shrink with it. Island ripple is held to about 2 mV peak or less by multiphase interleaving plus on-die decap. The fine DAC sets the mean, and the HWTD sensors close the loop on the real Vmin. The ripple budget is a design target, not yet measured. [design target]

## 7f. Voltage rating ladder (Francis-approved card, Dec 17 17:56 UTC; 04A and 06E)

Francis approved this ladder. Docs only; no new area or cost is claimed.

| Level | Value | Where it applies |
|---|---|---|
| System input | up to 48 V | Board input to the first conversion stage |
| Intermediate rail, soft clamp | 1.4 V | Feeds the per-island on-package regulators |
| Intermediate rail, hard clamp | 2.0 V | Upstream of the regulators |
| Package survival | 5.0 V | Any internal rail survives this, rated for survival only |
| Core rail, normal | 0.20 to 0.45 V | Operating range; 0.45 V is the SRAM rail (§7) |
| Core rail, HWTD emergency ceiling | 0.65 V | Set by HWTD; a short-term limit |
| Core rail, hardware-fused absolute max | about 0.9 V | Estimate, not characterised |

**Conversion chain (coordinator note, Dec 17 18:00 UTC).**
- **Stage 1, 48 V to 1.4 V intermediate rail.** A first conversion stage sits on the board or at the package edge. It is a hybrid switched-capacitor or factorised converter, the class used for 48 V point-of-load conversion [S, coordinator; precedent names only, not re-read]. The C2VR per-island stage stays downstream, so the 34:1 ratio is never asked of the C2VR part.
- **Stage 2, 1.4 V to 0.20 to 0.45 V.** The per-island on-package regulators (§7b). The C2VR input range covers this step.

**Regulator output clamp.** Each per-island regulator has an output clamp plus disconnect at the core's fused maximum (06E about 0.9 V). A regulator that fails high cannot pass 1.4 V to a core: the clamp caps the output, and the disconnect isolates the island. [design; not characterised]

The clamps sit upstream of the regulators, and the per-island clamp sits at the core, so a core is meant never to see more than its fused maximum. [design intent]

**Open, found in this pass.**
- **Stage 1 part.** Not chosen. The precedent names are not a part number, and the efficiency and size of stage 1 are not computed. [open]
- **Clamp response time.** Whether the clamp acts before a fast overshoot stresses the core's transistors is not characterised. [open]
- **Emergency ceiling.** The 0.65 V HWTD ceiling and the 0.9 V fused maximum are not characterised. The gap between them is a design margin, not a measured one. [open]

## 7g. Current rating ladder (Francis-approved card, Dec 17 18:08 UTC; 04A and 06E)

Francis approved this ladder, next to the voltage ladder in §7f. Docs only; no new area or cost is claimed.

| Level | Value | Where it applies |
|---|---|---|
| Minimum current step | 1 µA | Precision Power current slices scale with the island, about 1% of its draw [coordinator] |
| Operating peak, per core | about 60 A ceiling | Package-wide figure for the burst cores. 06E cores draw far less, so this is a ceiling, not a target |
| Fault survival, per core rail | 220 A | Short is clamped and the island disconnects |

**Two HWTD levers.**
- **Delivery side.** HWTD slides the intermediate rail between about 1.0 V and 1.4 V to minimise delivery loss.
- **Core side.** HWTD picks wide-and-slow or narrow-and-fast for the same watts.

A core's current at a given voltage and clock is set by its logic. HWTD therefore does not set current independently; it chooses among the operating points the logic allows. [design]

**Open.**
- The 1.0 to 1.4 V delivery sweep needs a loss curve for the stage-1 converter, which is not yet chosen (§7f). [open]
- The 220 A fault figure is a rating, not a measured clamp response time. Clamp response is open (§7f). [open]
- The 60 A burst ceiling is package-wide. Whether any 06E core is designed to it is not stated. [open]

## 7h. Proposed, pending Francis: transitions, V/f slope, droop, telemetry budgets

- *Mirror of 04A di/dt limiter (proposed, pending Francis):* each core caps current rise at about 10 A per 20 ns, released by HWTD only after a pre-announced step. Slope cap only, closed as proposed (coordinator, Dec 17): the regulator tracks the ramp, so droop is set by slope (about 0.25 mV). A full 60 A burst under this cap takes about 120 ns. Dependency: regulator response of about 1 ns, unmeasured. Every Lunar Eclipse wake and every input-driven path is pre-announced by HWTD, so the limiter never fires on them. It only catches rogue bursts. (Design claim; relies on HWTD pre-announcing all such paths, not yet shown.)

Status: **proposed, not decided.** Pending Francis's go-ahead. Parallels the 04A proposal (04A ELECTRICAL.md, PR 473).

**Threshold voltage.** The slope uses the alpha-power fit threshold from the §4 drive-current fit, **Vt = 0.12 V** [A]. The 0.20 V value in §3 and §7d is a constant-current threshold used for leakage, a different definition. Both are correct for their use and neither is changed. The 04A proposal's 0.15 V is a 04A figure and is not used here.

**1. Transition ordering.**
- Going up, voltage leads frequency by the regulator settling time plus a guard band.
- Going down, frequency drops first, then voltage follows.
- Settling time is not measured. [open]

**2. V/f slope.** Alpha-power model, df/dV = f·(α/(V − Vt) − 1/V), with α = 1.3 [A], Vt = 0.12 V, and f = 2 GHz at V = 0.30 V, the 06E floor point. The slope is **about 7.8 MHz per mV** [C, from A]. A 1 to 2 mV voltage step therefore moves frequency by 7.8 to 15.6 MHz, which makes the 1 MHz clock steps about 8 to 16 times finer than the voltage steps. [C]

**3. Droop detectors with clock stretch.** On a transient droop, a detector stretches the clock rather than letting a timing path fail. It reuses the critical-path monitors already proposed on the Solar and Lunar cores. The 2 mV ripple budget (§7e) covers steady-state ripple only, not these transients. [design; proposed]

**4. Telemetry-based current budgets.** The 10 mA island budgets (§7e) and the §7g current ceiling are set from measured regulator current telemetry. Leakage drift with temperature is then tracked through the Island Sense Mesh, without a separate model. [design; proposed]

**Proposed additions, pending Francis (coordinator note, Dec 17 20:40 UTC).**

- **(a) Current steps by island type.** The 1 µA step applies only to gated and retention islands, which get a low-range current sense. Active rails use a 16-bit current sense across the 60 A operating peak, so one step is 60 A / 65,536 ≈ 1 mA. That meets the 10 mA island budget in §7e with room to spare, and it replaces the earlier 1/1000 full-scale figure (about 60 mA), which was too coarse. [proposed]
- **(a2) Unplanned steps.** Unplanned load steps are 10 A or less, within a running core. Each core carries about 5 µF of deep-trench capacitance, and the adaptive clock stretch absorbs up to about 10% droop. Same text as the 04A proposal. [proposed]
- **(b) Supply noise on load steps.** The 2 mV ripple figure in §7e is steady state only. For load steps the plan has three parts [proposed]:
  - HWTD staggered ramps of 10 ns or more, so the regulator can track them.
  - On-die deep-trench capacitance plus backside rails carry the first nanosecond.
  - A 15 to 20 mV droop budget, absorbed by clock stretch.
  Two target-impedance figures are in use and both are correct for what they label. **67 µΩ** is the 2 mV steady-state ripple target. **0.67 mΩ** is the 20 mV load-step droop budget: 20 mV / 30 A [C]. Holding that step with decoupling alone over a 10 ns ramp needs ΔQ = I·t = 300 nC, so C = 300 nC / 20 mV = **15 µF** [C, from A]. That matches the note.
- **(d) Unplanned droop, layered response.** Setpoint slew and load-current response are separate problems. The per-island regulator responds to a load step within about 1 ns, so a 10 A burst needs only C = 10 A × 1 ns / 5 mV = **2 µF per core**. Three layers [proposed]:
  - Backside deep-trench capacitance under the whole core, about 0.5 to 1 µF/mm² [proposed].
  - On-package silicon capacitors under each island [proposed].
  - Predictive clock stretch triggered by HWTD, with reactive stretch as the backstop [proposed].
  Target: unplanned droop of **5 mV or less** [proposed]. Unplanned steps are 10 A or less within a running core (see (a2)). The 15 to 20 mV budget in (b) is the backstop budget for the reactive path, not the target.
  Lunar Eclipse snappiness is unaffected: the ≥10 ns staggered wake is below what a user can perceive [C].
- **(c) Timing.** Slew about 5 mV/ns, so 100 mV takes 20 ns. Settling about 20 ns. V-lead about 40 ns per 100 mV, which is the 20 ns slew plus the 20 ns settling [C]. Droop detector response within one cycle [proposed]. None is measured.

**Open (proposed items).**
- Regulator slew rate (dV/dt), settling time, V-lead time and droop-detector response. None is measured.
- Current-sense resolution (16-bit, about 1 mA per step at 60 A) is a design choice, not yet built. [proposed]
- The Vt is the §4 fit value (0.12 V). Re-fit the alpha-power model at the 06E corners before quoting the slope. [open]

## 8. Open items and what would close each

1. Ioff at 85 °C: needs a measured or modelled value. Closes the 75 pA/µm estimate.
2. SS with Inversa: needs the C_d/|C_fe| ratio, or a measured SS at 0.2 V. Closes the 44 mV/dec estimate.
3. Ion at 0.2 to 0.3 V: needs a 06E device model. Closes the scaled values in §4.
4. Contact Rc: needs a silicon contact study on the decided stack. Closes the 5 Ω·µm estimate.
5. Wire and via R: needs 06E back-end geometry and a measured resistivity at 20 nm. Closes §6.
7. Back-bias range: needs the bias-layer thickness, the voltage range and the generator loss. Closes §7c.
6. IR droop: needs the real island power and PDN geometry. Closes §7 and §7b. The regulator load-regulation figure and the local path length are added to this item.

## 9. Corrections to earlier notes

- The 60 pA/µm figure at 85 °C, recorded in an earlier summary, does not appear in any repo doc. Only "an 85 °C figure" is named (DECISIONS.md, standby leakage). This sheet does not treat 60 as sourced.
