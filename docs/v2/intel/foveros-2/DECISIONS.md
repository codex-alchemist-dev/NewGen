# FOveros 2.0 V2: decisions log

Dates are Dec 2026. "Francis" is Francis Robledo (goals and canon). Items under "Awaiting Francis" are not decided until Francis rules on them.

## Decided by Francis

| # | Decision | Who | When | Source |
|---|---|---|---|---|
| D1 | FOveros 2.0 is NewGen's fourth node (packaging and interconnect), alongside 04A, 06E and 14A-E | Francis (via coordinator relay) | Dec 14 | Spawn relay |
| D2 | Beat electrical latency by reducing E-O/O-E conversion to basically nothing. Goal is set on purpose as impossible | Francis | Dec 14 | Thread messages |
| D3 | Latency route is option B: per-reach targets, with the headline as an aggressive goal | Francis | Dec 15 | FOVEROS-2-V2.md section 6 |
| D4 | Energy target for the 1 Pbps tier is 10 fJ/bit (0.01 pJ/bit), labelled speculative | Francis (card pick) | Dec 15 | FOVEROS-2-V2.md section 5B |
| D5 | Stacking canon: anything can stack on 04A and across nodes through FOveros 2.0. Logic-on-logic included | Francis | Dec 14–15 | FOVEROS-2-V2.md section 5A |
| D6 | No architectural tier cap. Practical depth is set by heat and power delivery (stackception) | Francis | Dec 15 | FOVEROS-2-V2.md section 5A.5 |
| D7 | 04A has native monolithic stacking in its litho process. FOveros 2.0 stacks without a tier limit on top of that | Francis | Dec 14–15 | FOVEROS-2-V2.md section 5A |
| D8 | Double-sided package is dropped | Francis | Dec 15 | Floorplan thread (recorded here for reference) |
| D9 | Photonic data path: all tile-to-tile data on light; copper carries control and power only | Francis (kept from V1) | Dec 14 | FOVEROS-2-V2.md section 2 |

## Decided: V1 canon, promoted to the roster

| # | Item | Source |
|---|---|---|
| C1 | Photonic Scheduling Bus (roster row 26): the Thread Director scheduling bus is FOveros 2.0 photonic | V1 Eventide index, core section |
| C2 | Photonic Coherence Fabric (roster row 25): hardware cache coherency across tiles, under 2 ns signalling | V1 SKU generator |
| C3 | Cross-Die Bond (roster row 27): the 04A and 06E bond under FOveros 2.0, with no bridge chip | V1 Druid page |
| C4 | V1 gen-1 energy is 0.08 pJ/bit. At 448 Tbps that is about 36 W (CALC), which keeps the ×31 comparison | V1 Eventide index stats |
| C5 | V1 "photons travel faster through the waveguide medium than electrons through copper" stays as V1 wording | V1 Eventide index; data/quotes.json |

## Decided by Francis (Dec 16 02:31 PH)

Francis approved the FOveros 2.0 items below. Items are listed with their original IDs.

| # | Decision | Who | When | Source |
|---|---|---|---|---|
| P1 | Cross-tile fabric and vertical bond stay as two named layers | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 2A, item 6 |
| P2 | Stack depth limit is stated as a power-density limit (W/mm²), not a tier count | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C(b) |
| P3 | Photonic layer goes on the coolest region of the floorplan (the I/O edge), away from CPU and GPU | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P4 | Lane count for 1 Pbps: about 312 fibres at 16 wavelengths × 200 Gb/s is accepted for the silicon-ring route | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P5 | Dual-rail copper fallback (5.7) stays in reserve, not in the baseline | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P6 | Modulation format stays PAM-8, driven directly from logic with no SerDes | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 2A, item 5 |
| P7 | Comparator for the V1 "−70%" and "×31" claims is copper FOveros 1.0 (V1's own lineage). UCIe-A may be noted in one line | Francis | Dec 16 02:31 PH | Thread messages |
| P8 | Bisection is stated once, as 16 TB/s GPU bisection on X9 | Francis | Dec 16 02:31 PH | Thread messages |
| P9 | Electrical PHY comparator at 1–2 ns (TX and RX, adapter included) is stated with the fabric figures | Francis | Dec 16 02:31 PH | Thread messages |
| P10 | Gen 1 aggregate is 448 Tbps (140 fibres × 16 λ × 200 Gb/s). Second tier is 1 Pbps on TFLN | Francis | Dec 16 02:31 PH | Thread messages |
| P11 | Multi-tile GPU unification is enabled by FOveros 2.0. The full claim lives on the Elementalist thread | Francis | Dec 16 02:31 PH | Thread messages |
| P12 | Gen-1 modulator is silicon microring. TFLN carries the 1 Pbps route | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P14 | Glass light layer is the light layer, based on low-loss glass waveguides at about 0.1 dB/cm | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P15 | Microfluidic cooling inside stacks of three or more tiers | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P16 | Router: 0.5 ns per packet, 0 ns circuit set-up | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P17 | Fixed E-O/O-E overhead is 25–30 ps at every reach. Flight adds on top (about 7 ps/mm in SiN) | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C(a) |
| P18 | Rename "Attojoule Link Stack" (roster row 13). The number is 10 fJ/bit, which is 10,000 aJ, so the name uses a different unit from the number | Francis | Dec 16 02:31 PH | Audit batch 4, C5 |

## Awaiting Francis

The laser route stays as two routes. Francis picks between them.

| # | Proposal | Who | When | Source |
|---|---|---|---|---|
| P13 | Laser: integrated per chiplet now; one shared microcomb is the route to 10 fJ/bit | Coordinator (Q2) | Dec 15 | V2-SCIENCE.md Part 3 |
- Faceplate laser module (PROPOSED-TECHNOLOGIES.md, item 2), the second route beside R3.
- Rename "Attojoule Link Stack" is decided (P18). Check the roster row name at the next roster pass.

## Parked or not decided

- Whether "always faster than electrical" holds: the headline is a target (P17). It is not measured.
- Waveguide loss on glass: the 0.1 dB/cm figure is a proposal (P14), not a measurement.
- Receiverless landing numbers, pass-through loss budget, and circuit set-up time: not measured.
- Proposed items not yet in the roster: see PROPOSED-TECHNOLOGIES.md.

## Not decided here

Page structure, page copy and section layout are not decided in this log. Page planning is led by Francis.
