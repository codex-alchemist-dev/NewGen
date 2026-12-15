# Foveros 2.0 V2: decisions log

Every decided item on Foveros 2.0 V2, with who decided it and when. "Francis" is Francis Robledo (decisions on goals and canon). "Coordinator" is the coordinator session's ruling, which applies to the Eventide V2 project. Dates are Dec 2026. Where the exact time is not recorded, only the day is given.

## Goals and canon (Francis)

| # | Decision | Who | When | Source |
|---|---|---|---|---|
| D1 | Foveros 2.0 is NewGen's fourth node (packaging and interconnect), alongside 04A, 06E and 14A-E | Francis (via coordinator relay) | Dec 14 | Spawn relay |
| D2 | Beat electrical latency by reducing E-O/O-E conversion to basically nothing. Goal is set on purpose as impossible | Francis | Dec 14 | Thread messages |
| D3 | Latency route is option B: per-reach targets, with the headline as an aggressive goal | Francis | Dec 15 | FOVEROS-2-V2.md section 6 |
| D4 | Energy target for the 1 Pbps fabric is 10 fJ/bit (0.01 pJ/bit), labelled speculative | Francis (card pick) | Dec 15 | FOVEROS-2-V2.md section 5B |
| D5 | Stacking canon: anything can stack on 04A and across nodes through Foveros 2.0. Logic-on-logic included | Francis | Dec 14–15 | FOVEROS-2-V2.md section 5A |
| D6 | No architectural tier cap. Practical depth is set by heat and power delivery (stackception) | Francis | Dec 15 | FOVEROS-2-V2.md section 5A.5 |
| D7 | 04A has native monolithic stacking in its litho process. Foveros 2.0 stacks without a tier limit on top of that | Francis | Dec 14–15 | FOVEROS-2-V2.md section 5A |
| D8 | Double-sided package is dropped | Francis | Dec 15 | Floorplan thread (recorded here for reference) |
| D9 | Photonic data path: all tile-to-tile data on light; copper carries control and power only | Francis (kept from V1) | Dec 14 | FOVEROS-2-V2.md section 2 |
| D10 | Cross-tile fabric and vertical bond stay as two named layers | Coordinator | Dec 15 | FOVEROS-2-V2.md section 2A, item 6 |

## Coordinator rulings

| # | Ruling | Who | When | Source |
|---|---|---|---|---|
| R1 | Fixed E-O/O-E overhead is 25–30 ps at every reach. Flight adds on top (about 7 ps/mm in SiN) | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C(a) |
| R2 | Gen 1 modulator is silicon microring. TFLN carries the 1 Pbps route | Coordinator (Q1) | Dec 15 | V2-SCIENCE.md Part 3 |
| R3 | Laser: integrated per chiplet now; one shared microcomb is the route to 10 fJ/bit | Coordinator (Q2) | Dec 15 | V2-SCIENCE.md Part 3 |
| R4 | Glass light layer is the light layer, based on low-loss glass waveguides at about 0.1 dB/cm | Coordinator (Q3) | Dec 15 | V2-SCIENCE.md Part 3 |
| R5 | Microfluidic cooling inside stacks of three or more tiers | Coordinator (Q4) | Dec 15 | V2-SCIENCE.md Part 3 |
| R6 | Stack depth limit is stated as a power-density limit (W/mm²), not a tier count | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C(b) |
| R7 | Photonic layer goes on the coolest region of the floorplan (the I/O edge), away from CPU and GPU | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C |
| R8 | Lane count for 1 Pbps: about 312 fibres at 16 wavelengths × 200 Gb/s is accepted | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C |
| R9 | Router: 0.5 ns per packet, 0 ns circuit set-up | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C |
| R10 | Dual-rail copper fallback (5.7) stays in reserve, not in the baseline | Coordinator | Dec 15 | FOVEROS-2-V2.md section 5C |
| R11 | Modulation format stays PAM-8, driven directly from logic with no SerDes | Coordinator | Dec 15 | FOVEROS-2-V2.md section 2A, item 5 |
| R12 | Comparator for V1 "−70%" and "×31" claims is copper Foveros 1.0 (V1's own lineage). UCIe-A may be noted in one line | Coordinator | Dec 15 | Thread messages |
| R13 | Bisection is stated once, as 16 TB/s GPU bisection on X9. The 3.2 TB/s figure is retired | Coordinator | Dec 15 | Thread messages |
| R14 | Electrical PHY comparator under 2 ns (TX and RX, adapter included) is stated with the fabric figures | Coordinator | Dec 15 | Thread messages |
| R15 | Gen 1 aggregate is 448 Tbps (140 fibres × 16 λ × 200 Gb/s). Second tier is 1 Pbps on TFLN | Coordinator | Dec 15 | Thread messages |
| R16 | Multi-tile GPU unification is enabled by Foveros 2.0. The full claim lives on the Elementalist thread | Coordinator | Dec 15 | Thread messages |

## Parked or not decided

- Whether "always faster than electrical" holds: the headline is a target (R1). It is not measured.
- Waveguide loss on glass: the 0.1 dB/cm figure is a ruling (R4), not a measurement.
- Receiverless landing numbers, pass-through loss budget, and circuit set-up time: not measured. Derivations are in the thread notes, not decisions.
- Proposed items (not decided): see TECH-ROSTER.md, "Proposed, not decided".

## Not decided here

Page structure, page copy and section layout are not decided in this log. Page planning is led by Francis.
