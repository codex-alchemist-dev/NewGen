# FOveros 2.0 V2: decisions log

**LOCKED — Dec 16 2026 20:48 PH (Francis). Any change needs Francis's explicit go-ahead.**

**Status: LOCKED (Dec 16, Francis card, relayed by coordinator).** The four nodes are locked now that their checks have closed. Any change to FOveros 2.0 needs Francis's explicit go-ahead.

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
| C3 | Cross-Die Bond (roster row 27): the 04A and 06E bond is plain Foveros (copper), with no bridge chip. Naming call, Dec 16 (N3) | V1 Druid page |
| C4 | V1's energy figure is 0.08 pJ/bit. At 448 Tbps that is about 36 W (CALC), which keeps the ×31 comparison | V1 Eventide index stats |
| C5 | V1 "photons travel faster through the waveguide medium than electrons through copper" stays as V1 wording | V1 Eventide index (hub showcase). Citation corrected Dec 18: data/quotes.json says "riding actual photons between tiles instead of electrons through copper", not "faster" |

## Decided by Francis (Dec 16 02:31 PH)

Francis approved the FOveros 2.0 items below. Items are listed with their original IDs.

| # | Decision | Who | When | Source |
|---|---|---|---|---|
| P1 | Cross-tile fabric and vertical bond stay as two named layers | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 2A, item 6 |
| P2 | Stack depth limit is stated as a power-density limit (W/mm²), not a tier count | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C(b) |
| P3 | Photonic layer goes on the coolest region of the floorplan (the I/O edge), away from CPU and GPU | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P4 | Lane count for 1 Pbps: about 312 fibres at 16 wavelengths × 200 Gb/s is accepted for the fabric lanes | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P5 | Dual-rail copper fallback (5.7) stays in reserve, not in the baseline | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P6 | Modulation format stays PAM-8, driven directly from logic with no SerDes | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 2A, item 5 |
| P7 | Comparator for the V1 "−70%" and "×31" claims is copper FOveros 1.0 (V1's own lineage). UCIe-A may be noted in one line | Francis | Dec 16 02:31 PH | Thread messages |
| P8 | Bisection is stated once, as 16 TB/s GPU bisection on X9 | Francis | Dec 16 02:31 PH | Thread messages |
| P9 | Electrical PHY comparator at 1–2 ns (TX and RX, adapter included) is stated with the fabric figures | Francis | Dec 16 02:31 PH | Thread messages |
| P10 | Fabric aggregate is 1 Pbps (V2 spec). V1's 448 Tbps (140 fibres × 16 λ × 200 Gb/s) is kept as the V1 value in the change table | Francis | Dec 16 02:31 PH | Thread messages |
| P11 | Multi-tile GPU unification is enabled by FOveros 2.0. The full claim lives on the Elementalist thread | Francis | Dec 16 02:31 PH | Thread messages |
| P12 | The fabric uses silicon microring and TFLN dual-pol lanes. Silicon microring is the shipping-energy reference (V2-SCIENCE A) | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P14 | Glass light layer is the light layer, based on low-loss glass waveguides at about 0.1 dB/cm | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P15 | Microfluidic cooling inside stacks of three or more tiers | Francis | Dec 16 02:31 PH | V2-SCIENCE.md Part 3 |
| P16 | Router: 0.5 ns per packet, 0 ns circuit set-up | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C |
| P17 | Fixed E-O/O-E overhead is 25–30 ps at every reach. Flight adds on top (about 7 ps/mm in SiN) | Francis | Dec 16 02:31 PH | FOVEROS-2-V2.md section 5C(a) |
| P18 | Rename "Attojoule Link Stack" (roster row 13). The number is 10 fJ/bit, which is 10,000 aJ, so the name uses a different unit from the number | Francis | Dec 16 02:31 PH | Audit batch 4, C5 |

## Decided by Francis (Dec 16, relayed by coordinator)

| # | Decision | Who | When | Source |
|---|---|---|---|---|
| N1 | Laser: the integrated laser stands (Francis's pick). Struck Dec 18: ~~V1's integrated laser stands (per chiplet, as V1 describes it)~~. No V1 page mentions a laser (V1-AUDIT.md section 13); the basis is on Francis's list. The external laser module is dropped, so PROPOSED-TECHNOLOGIES.md item 2 is removed. Eventide has no gen 1 or gen 2: V2 is a richer rewrite of the same release, so the generational framing is removed. | Francis | Dec 16 | Coordinator relay |
| N2 | SoRT: four SoRT dies as two 2-high stacks on the 18 mm² Klangkerne base (V1 has one 7.2 mm² die). Two 7.2 mm² footprints (14.4 mm²) fit the 18 mm² base (CALC). Stack height is about 80 µm per stack (coordinator estimate, not measured: two 38 µm dies plus a hybrid-bond layer) | Francis | Dec 16 | Coordinator relay |
| N3 | Naming: the copper Klangkerne bond ("Foveros 2.0 hybrid bond", ASSI 2.0 in V1) and the copper cross-die bond are plain copper Foveros. FOveros 2.0 is the photonic fabric only | Francis | Dec 16 | Coordinator relay |

| N4 | FOveros 2.0 rings are athermal, with non-volatile trim and no heater power. Basis (overnight research): heaters alone push the 2 kW package to about 118 °C, over V1's 105 °C Tj max. With athermal rings plus NV trim, the 10 fJ/bit ledger closes at about 8.3 fJ, provided the QD comb holds about 30% wall-plug efficiency near 100 °C. **Post-lock change (Dec 16, Francis card, relayed by coordinator 17:55 PH): the NV trim material is Sb₂Se₃, not GST.** Reason: GST's loss at 1310 nm is about 2.7 dB per ring (measured on a GST-trimmed microring, Nature Communications 2025, DOI 10.1038/s41467-025-64126-2), which would take about half of the 5.5 dB path budget, and GST's setting can drift near 150 °C. Sb₂Se₃ is near-lossless at 1310 nm. Trade-off: Sb₂Se₃ gives a weaker index shift, so trim sections are slightly longer. Precedent for the change: Nature Communications 2024, DOI 10.1038/s41467-024-47206-7, monolithic back-end-of-line Sb₂Se₃ on foundry silicon photonics: micro-ring filters with more than 5-bit wavelength-selective intensity modulation and zero static power. Read: abstract and trench loss (0.083 dB at 1550 nm). Read in full text (Dec 16 check): all measurements are at C-band (1550 nm); the paper has no 1310 nm data, so 1310 nm transparency is NOT confirmed by it. Trim numbers from the paper: 0.3π phase shift; crystallisation-induced loss 0.0223 dB/µm (at 1550 nm); trim unit insertion loss 0.46 dB (cut-back). Write is electrical, not optical: amorphise with 7.15 V / 500 ns, crystallise with 2.25 V / 100 ms; write energy is not computed (contact resistance not reported). Endurance: 1500 switching cycles on an intensity modulator, not on a ring. Unverified: Sb₂Se₃ band gap at 1310 nm (the coordinator's ~1.2 eV crystalline figure is not in this paper). Delaney et al. (2020, Sb₂S₃ and Sb₂Se₃ low-loss material) is not read and is not cited as verified. The athermal-ring precedent (TiO₂ cladding, Columbia, 2013) is checked from its abstract only and is not verified.
| N5 | Post-lock change, Francis-approved on a card (Dec 16, 19:06 PH, relayed by coordinator): a comb-fed coherent receiver. Each receiver mixes the incoming signal with a local-oscillator line taken from the same on-package comb (self-homodyne), so Tx and Rx are phase-related and carrier recovery is light. Francis added 16-QAM as the primary lane format (4 bits per symbol, against PAM-8's 3). PAM-8 stays as the fallback and compatibility mode. Cost: two IQ arms, so twice the modulator count per lane. Ledger in LEDGER.md: 5.0 fJ/bit at 32 G, 6.6 at 200 G, 9.7 at 512 G (16-QAM, assumptions flagged). Open: the silicon IQ modulation precedent reads 10 fJ/bit (arXiv 2509.20584), which would break the budget; the receiverless 0.4 line is a placeholder for a coherent front end; the dock-cooled comb is a proposal (PROPOSED-TECHNOLOGIES item 11), not decided | Francis (card), 16-QAM add-on from Francis's message (Dec 16 11:07 UTC) | Dec 16 | Coordinator relay |

| N6 | Post-lock change, Francis-approved on a card (Dec 16, 19:14 PH, relayed by coordinator): the photonic edge is cooled. The comb lasers and modulators sit on a package edge served by the dock cooling path. Undocked, they rely on normal cooling and dynamic throttling by HWTD, with AFFINITY as its input. This is what keeps the 0.55 fJ/bit demo modulator line (N5, LEDGER.md) at its cool-edge operating point. Floorplan cross-reference: docs/v2/intel/eventide/packaging/floorplan-x9.md (placement not redesigned here) | Francis (card) | Dec 16 | Coordinator relay |
| N7 | Post-lock change, Francis card (Dec 16, 19:46 PH, relayed by coordinator): 30-year life by twins at choke points and replaceable edge tiles, with no runtime cost to performance or efficiency. (a) A third, unpowered QD comb on the cooled edge, switched in on failure. (b) One spare fibre position per off-package attach. (c) The comb lasers sit on a service-replaceable light tile, coupled to the fabric across a small optical gap (evanescent or grating/expanded-beam, no permanent bond). It stays on-package; compute tiles stay permanently hybrid-bonded. (d) Reliability split of the chip-wide 3.8 FIT (≤0.1% over 30 years): 04A 1.2, 06E 1.2, 14A-E 0.8, FOveros 2.0 0.6 FIT. Mechanisms must fit within 0.6. (e) Idle re-trim and self-healing; ageing monitors feed HWTD with no runtime derating. Ledger effect (LEDGER.md, Path budget): gap loss assumed 2.0 dB, laser variable term 0.9 → about 1.4; 512 G total 9.2 → 9.7, still under 10. Demountable-coupling precedent: patent titles only, unread. | Francis (card) | Dec 16 | Coordinator relay |
| N8 | Security additions, Francis go-ahead (Dec 16, 20:07 PH, relayed by coordinator), limited to items with zero cost to performance, efficiency or area: (a) optical tapping: light stays in on-package waveguides, and the coherent 16-QAM receiver needs the comb's phase reference (N5) to decode, so a passive tap gets no clean signal; (b) tamper sensing: receiver power and BER monitors, already reporting to HWTD, flag a tap as a sudden loss or BER rise and alert the security tile. No new hardware. Items that would need area or cost are listed as awaiting Francis in SECURITY.md, not added. | Francis (go-ahead) | Dec 16 | Coordinator relay |
| N9 | Operating range, Francis card (Dec 16, 20:42 PH, refined 12:43 UTC, relayed by coordinator): self-heating limit Tj ≤ 105 °C, enforced by HWTD thermal control; external environment drives the junction across −55 to 125 °C (space-grade cold end, auto and space hot end), auto grade, all four nodes including FOveros 2.0. Photonics must work across the full span (trim range to −55 °C is open). Logged in OPERATING-RANGE.md. Open items: BTO Curie point and r(T) for strained thin film (Choi 2004, title only); comb wall-plug at 110 to 125 °C; athermal residual and trim range at −40 °C; Sb₂Se₃ retention at 125 °C. The 0 to 105 °C lines in FOVEROS-2-V2.md and TECH-ROSTER row 9 predate this card and are not yet updated (coordinator's call). | Francis (card) | Dec 16 | Coordinator relay |

## Awaiting Francis

On Francis's list (Dec 18, from V1-AUDIT.md):

1. Laser basis (N1): the pick stands; its V1 citation is struck because no V1 page mentions a laser.
2. Modulator route: PROPOSED items 12–14 (BTO ring, driverless drive, sub-7 fF junction) are REJECTED, so the 0.55 fJ/bit demo line in LEDGER.md has no accepted route.
3. V1 conflict: the "−70%" comparator is "vs Foveros 1.0 copper" on the hub but "vs DDR6 DRAM" on the Lunar Eclipse, Solar Eclipse and Venusmont pages.
4. V1 conflict: the hub gives 448 Tbps aggregate; Elementalist gives "over 3.2 TB/s aggregate bisection bandwidth".
5. V1 conflict: V1 writes "Foveros 2.0" for the photonic fabric on Elementalist, Thread Director and divisions.json, and "FOveros 2.0" for the copper Druid cross-die bond.
6. V1 conflict: Elementalist calls FOveros 2.0 "a second-generation photonic interconnect"; N1 records that Eventide has no gen 1 or gen 2.
7. V1 conflict: Thread Director gives the tile power-cut as "<1 µs" in one table and "in microseconds" in another.

Earlier note (Dec 16): nothing was awaiting Francis from this thread on that date.

Coordinator decisions on Dec 16: the shared microcomb is a parked path to 10 fJ/bit (see Parked); the SoRT stack height is a labelled estimate; 1 Pbps is the V2 spec. Nothing is open from this log.

## Parked or not decided

- Whether "always faster than electrical" holds: the headline is a target (P17). It is not measured.
- Waveguide loss on glass: the 0.1 dB/cm figure is a proposal (P14), not a measurement.
- Receiverless landing numbers, pass-through loss budget, and circuit set-up time: not measured.
- Proposed items not yet in the roster: see PROPOSED-TECHNOLOGIES.md.
- QD comb wall-plug (open, decides the ledger): overnight research puts the 10 fJ/bit ledger at about 8.3 fJ with athermal rings (N4), provided the QD comb holds about 30% wall-plug at 90–100 °C. Otherwise it is about 11 fJ/bit. The 10 fJ/bit target (D4) stays the V2 target until that result is in.
- Precedent checks. Verified by reading the abstract and loss figures: Sb₂Se₃ monolithic BEOL trim on foundry silicon (Nature Communications 2024, s41467-024-47206-7; C-band only, read in full; 1310 nm NOT confirmed). Not verified: TiO₂-clad athermal rings (Columbia, 2013; abstract only); GST loss and drift near 100–150 °C (GST is no longer the trim material).

## Not decided here

Page structure, page copy and section layout are not decided in this log. Page planning is led by Francis.
