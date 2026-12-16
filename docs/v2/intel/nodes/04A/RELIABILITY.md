---
name: 04a-reliability
description: 04A 30-year reliability design point, FIT budget per mechanism, monitors and margin (Dec 2026)
---

# 04A reliability

**Status:** Post-lock change (Francis card, Dec 16 19:46 PH). Read-only sweep; no page or roster text changed.

## Product summary

04A is designed to run for 30 years at use conditions, with at most 0.1% of units failing over that time. At least 20 years is the floor. The margin is built in at the device, the circuit and the system level, and it costs no runtime performance or efficiency.

Three things keep it there. Spare islands on compute are ruled out for area cost, so the design does not rely on them:

- **Idle self-healing.** Threshold drift in the 2D channels is recovered during idle time through back-gate recalibration and recovery bias.
- **Ageing monitors on every island.** The shared Island Sense Mesh senses threshold, contact resistance and switching slope. Hardware Thread Director and the voltage ladder act on those readings, so an island that drifts steps up a rung before it fails.
- **Fencing on real failure only.** Hardware Thread Director fences a unit only when it has actually failed. Compute tiles do not carry twins or replaceable parts; the ladder and monitors do that work. Twins and replaceable tiles apply only to edge choke points such as lasers, regulators and PLLs.

The design point is 30 years. The margins below are recorded so that the mechanisms stay inside it.

## Budget (internal working)

- 0.1% cumulative over 30 years is about 3.8 FIT for the whole chip (computed: 0.001 / 262,980 h).
- The 04A allocation is 1.2 FIT (coordinator ruling).
- The split below was first drawn for the whole chip (3.8 FIT, assumed) and scaled by 1.2 / 3.8 = 0.316 for 04A.

| Mechanism | Chip split (assumed) | 04A allocation |
|---|---|---|
| Threshold drift, top and back gate (BTI) | 1.2 | 0.38 |
| Dielectric breakdown (TDDB), thin stacks | 0.6 | 0.19 |
| Electromigration, rails and vias | 0.6 | 0.19 |
| Bond and BEOL thermal fatigue | 0.5 | 0.16 |
| Contact and Dirac-source drift | 0.4 | 0.13 |
| Unallocated margin | 0.5 | 0.15 |
| **Total** | **3.8** | **1.20** |


## Mechanisms

**1. Threshold drift (BTI).** Source read in part: arXiv 2601.16526, back-gated MoS₂ on 20 nm HfO₂ or Al₂O₃. Positive bias stress gives a negative V_th shift and memory-like drift, driven by oxygen-vacancy motion, with E_A = 1.15 eV. The stress ran at 175 °C. Acceleration from 175 °C to 105 °C is about 250× (computed from E_A). The drift time constant is in a section not read. Fix in design: idle back-gate recovery, HWTD recalibration, back-gate swing capped at 0.3 V.

**2. Dielectric breakdown (TDDB).** Back-gate swing 0.55 V across 1 nm EOT. For HfO₂ (k ≈ 20), physical thickness is about 5.1 nm, so the oxide field is about 1.1 MV/cm (computed). The read paper stressed 20 nm films at sweep biases to 6 V, about 3 MV/cm (computed). Our field is about 0.4× that. Recorded as margin. The 30-year breakdown case still needs TDDB on our own stack.

**3. Electromigration, rails and vias.** The regulator ceiling is 10 A/mm² per island, which is 1,000 A/cm² (computed). In a rail array the current density is J_island / f, where f = w / pitch. For a 150 nm rail at 1 µm pitch (f = 0.15), the rail current density is about 6.7 kA/cm² (computed), against a design rule of about 1 MA/cm² for Cu at 105 °C (assumed, not read). Rails pass with wide margin. Current crowding at vias and narrow M0 is the real weak point. The docs have no via data, so this is open.

**4. Bond and BEOL thermal fatigue.** The diamond carrier sits under the Si and 2D stack. Si is about 2.6 ppm/K and diamond about 1.0 ppm/K (handbook values, assumed). Over an 80 K swing (assumed), the biaxial stress is about 23 MPa per cycle (computed with a biaxial modulus of about 180 GPa, assumed). That is well below what fatigues bulk Si, so the substrate passes at 30 years. The bonded interface and the BEOL above it are open, with no data in the docs.

**5. Contact resistance and Dirac-source drift.** The contact baseline is the verified Li 2023 Sb contact at 42 Ω·µm best and 209 Ω·µm average. Drift over life is not measured. A 40–63 kΩ·µm result from PMC10375162 is a different device or unit and is not used here until its units are checked. Dirac-source ageing is not sourced. Design: in-situ contact-resistance and slope monitors on Island Sense Mesh, feeding the ladder.

**6. Unallocated margin.** Held for the mechanisms above that have not yet been measured.

## Qualification plan

JEDEC-style, on 2D test structures: HTOL, 1,000 hours at 125 °C; TDDB at 105 °C; BTI; JESD22-A104 thermal cycling; Arrhenius extrapolation to 30 years. No 2D device in these docs has passed any of these yet.

## Open items

- Drift time constant in arXiv 2601.16526 (unread section).
- Via and narrow-M0 electromigration data.
- Bond and BEOL thermal-fatigue data.
- Contact-resistance drift test over time.
- Dirac-source reliability data.
- Idle-recovery efficacy on 2D channels (unmeasured).

## Sources

- Read in part: arXiv 2601.16526; PMC10375162 (for the unit check only).
- Verified earlier: Li 2023, Sb contacts (42 Ω·µm best, 209 average).
- Not read: IEDM 2024 DSFET (snippet only); JEDEC standards; handbook CTE and modulus values.

## Soft errors (radiation bit-flips)

**Decision:** Francis's card pick (Dec 16 20:36 PH). Free fixes apply across 04A. Hardened latches apply only at the choke points named below.

**Product summary.** A cosmic-ray or alpha-particle strike can flip a stored bit. 04A handles it in three layers. Memories carry error-correcting codes and are scrubbed in the background, so a single flipped bit is corrected before it is read. Upset counters on each island report to Hardware Thread Director, so a rising upset rate is seen and acted on. The few blocks whose state governs the whole chip use hardened latches, so one strike there cannot take a director, a regulator or a clock down.

**Layer 1: free fixes (no added area or runtime cost beyond the memory's own code bits).**

- *ECC and background scrub on memories.* Single-error-correct, double-error-detect codes on the memories. Scrub walks them in idle time, so single flips are cleared before a second flip can stack. The memories are the L1 and shared local memory and the L2 on the 06E SRAM base die, plus the GRF-L4 tier (see the node table). This is not stated in the 04A docs before this change; it is added here.
- *Upset counters to HWTD telemetry.* Each island counts corrected and detected upsets and reports them with the other ageing monitors. A rising count moves the island up the ladder, the same way drift does.
- *Ferroelectric NV flops: not used on 04A.* The ferroelectric non-volatile flops are decided for 06E only. The 04A docs contain no use of them, so none is claimed here.

**Layer 2: hardened latches at choke points only (DICE-style).** Dual-interlocked storage cells, so a strike on one storage node cannot flip the cell. Used only in:

- Hardware Thread Director director-core state,
- regulator control (the per-island regulators in roster item 41),
- clock and PLL control.

Cost: a few percent of area in those blocks. Ordinary logic latches stay standard, so the cost does not spread to the rest of the tile.

**Open items.**

- Measured upset rate at 0.25 V for the 04A memories and latches: not in the docs.
- Scrub interval and its power cost in idle: not sized.
- Whether the GRF-L4 tier shares the L2 code, or needs its own: not decided.
