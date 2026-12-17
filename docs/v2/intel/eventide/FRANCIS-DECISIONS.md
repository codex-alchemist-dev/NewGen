# Francis's decisions (go-signal log)

Only decisions Francis gave the go-signal to. Entries are recorded as relayed by the project coordinator. Where the exact wording or date was not in the relay, that is marked.

- **HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares).** Dated: not recorded in the relay. Exact wording: not recorded in the relay.
- **Kache Kore tiers = SRAM hot tier + IGZO 2T0C gain-cell tiers.** Dated Dec 15 (Francis's card). Exact wording: not recorded in the relay.
- **Kache stays central, never under the GPUs.** Dated Dec 15. Exact wording: not recorded in the relay. Locked layout: B6c, two stacked tiers in the central slot.
- **Node approval: "Everything from 04A, 06E, 14A-E, and FOveros 2.0, elementalist, I approve."** Dated 2026-12-15 18:31 UTC (Francis, project thread). Exact wording: as quoted. Scope: the process-node assignments (04A, 06E, 14A-E) and the FOveros 2.0 photonic packaging route. Elementalist is approved in the same line. Other tile values from coordinator rulings are not Francis go-signals.
- **04A voltage floor stays at 0.25 V; 06E Inversa at 0.2 V (06E stays lowest).** Dated 2026-12-16 (Francis, relayed by coordinator 09:25 UTC). Exact wording: not recorded in the relay.
- **Kache tiers placement: SRAM hot tier on 04A, IGZO capacity tiers on 06E; Kache stays central; V2 tiers apply to every family, sized by tier.** Dated 2026-12-16. Exact wording: not recorded in the relay.
- **Power and clocks fully dynamic: AFFINITY and HWTD adapt to the environment; every chip idles below 1 W.** Dated 2026-12-16. Exact wording: not recorded in the relay.
- **L3 24 MB per Compute Tile (X9 = 96 MB).** Dated 2026-12-16. Exact wording: not recorded in the relay.
- **CPU caches: L0 instruction-side buffer at V1 sizes (UHP 96 KB, DP 128 KB); L1 256 KB (UHP) and 512 KB (DP); L2 unchanged.** Dated 2026-12-16. Exact wording: not recorded in the relay.

## Dec 16 calls touching 06E (coordinator-relayed, wording not recorded)

- **Inversa floor 0.2 V.** Dated Dec 16 (relayed). 06E stays the lowest-voltage node; 04A stays at 0.25 V. Details: nodes/06E/DEC16.md and LOW-VOLTAGE-0.2V.md.
- **Efficiency claim: both comparisons.** Dated Dec 16 (relayed). State −35% power vs 04A and the recomputed 2.96× perf/W vs 14A. Details: nodes/06E/DEC16.md.
- **Kache hot tier on 04A, IGZO capacity tiers on 06E.** Dated Dec 16 (relayed). Updates the Dec 15 Kache entry above: the SRAM hot tier moves to 04A. The V2 tiers apply to every family, sized by tier.
- **Power is fully dynamic; every chip idles below 1 W.** Dated Dec 16 (relayed). "Fully dynamic" means the power and clock envelope adapts to the environment. Standby leakage stays a separate static term.
- **04A gets a CVD diamond carrier under the backside power network (roster item 36).** Dated 2026-12-16 (Francis card, relayed by coordinator 09:30 UTC). Basis from overnight research: a Solar Eclipse core is about 0.84 mm² at 10–25 W/mm², so the heat-spreading rise is about 51 K through silicon (about 106 K in a V8 burst) and about 4 K through diamond. Ties in with the approved inter-tier heat channels (item 34). Precedent: diamond heat spreaders on GaN RF chips. Exact wording: not recorded in the relay.
- **85× density breakdown closed: backside signal routing on top of backside power, plus a shorter 2D-CFET cell.** Dated 2026-12-16 (Francis card, relayed by coordinator 09:31 UTC). Recorded target 5.0–6.0× beyond N2 against 4.5× needed (routing ×1.11–1.18, cell ×1.13 on the 4.0–4.55× product). Exact wording: not recorded in the relay.
- **06E SRAM: separate rail plus Inversa assist cells.** Dated Dec 16 (Francis's card, relayed by the coordinator). Small hot arrays (L0, register files and similar) get Inversa read and write assist to run at 0.2 V with logic. Large arrays sit on a dynamic rail that parks around 0.45 V and scales with load. Both rails are fully dynamic. Details: nodes/06E/LOW-VOLTAGE-0.2V.md.
- **ZAM: long-retention cells on 06E ("06E-M") and active power-down states.** Dated Dec 16 (Francis's card, relayed by the coordinator). Target retention at least 10× JEDEC (640 ms derived from the 64 ms window). Reason: V1's 0.5 W Supersaver floor needs both. Details: nodes/06E/DEC16.md section 5. ZAM's own V2 topic owns the design.

## Dec 16: FOveros 2.0 LOCKED (relayed by coordinator, wording not recorded)

- **FOveros 2.0 is locked (Dec 16).** Francis chose on a card to lock the four nodes once their checks closed, and they have. Any change to FOveros 2.0 now needs Francis's explicit go-ahead. Logged in docs/v2/intel/foveros-2/DECISIONS.md.

## Dec 16 card (relayed by coordinator, wording not recorded)

- **FOveros 2.0 rings are athermal, with non-volatile trim and no heater power.** Dated Dec 16 (Francis card, relayed by coordinator 09:38 UTC). Exact wording: not recorded in the relay. Basis: heaters alone push the 2 kW package to about 118 °C, over V1's 105 °C Tj max; with athermal rings plus NV trim the 10 fJ/bit ledger closes at about 8.3 fJ, provided the QD comb holds about 30% wall-plug near 100 °C. Logged as DECISIONS N4 in docs/v2/intel/foveros-2/.
- **06E SRAM cells: two stated cells.** Dated Dec 16 (Francis's card, relayed by the coordinator). Signature cell 0.010 µm² per bit on the 0.45 V rail for large arrays (density about 9.2×; planning number with per-column assist 0.0102 to 0.0105 µm²). Assist cell (8T-style) about 0.013 to 0.014 µm² per bit for small hot arrays at 0.2 V. Pending a layout. Details: nodes/06E/LOW-VOLTAGE-0.2V.md and DEC16.md section 6.
- **04A is LOCKED (Dec 16, Francis card).** Any change to 04A needs Francis's explicit go-ahead. Relayed by coordinator 09:50 UTC; exact wording: not recorded in the relay.
- **06E LOCKED (Dec 16).** Dated Dec 16 (Francis's card, relayed by the coordinator). The four nodes lock once the checks close, and 06E is locked. Any change needs Francis's explicit go-ahead.

- **Lock the nodes (14A-E, and the other nodes once their checks closed).** Dated 2026-12-16 (exact time not in the relay). Francis chose on a card to lock the nodes once the checks closed. Recorded as relayed by the project coordinator. From this point any change to 14A-E needs Francis's explicit go-ahead.

## Dec 16: post-lock change to FOveros 2.0 (Francis-approved on a card, relayed by coordinator 17:55 PH)

- **Ring NV trim material: Sb₂Se₃ replaces GST.** Francis approved this on a card. FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N4. Reason: GST's loss at 1310 nm (about 2.7 dB per ring) would take about half of the 5.5 dB path budget. Trade-off: weaker index shift, so trim sections are slightly longer.

## Dec 17: micro-voltage, micro-current and micro-clock steps for 04A and 06E (Francis card, Dec 17, plus 1 MHz confirm; relayed by coordinator 12:35 UTC)

- **Add to 06E and 04A.** Micro-voltage and micro-current steps on the per-island on-package regulators, for 06E and 04A.
- **Voltage steps, about 1 to 2 mV.** Island ripple is held to about 2 mV peak or less, by multiphase interleaving and on-die decap. The fine DAC sets the mean; HWTD sensors close the loop on the real Vmin.
- **Current budgets, about 10 mA per island,** allotted by HWTD.
- **Clock steps, about 1 MHz,** fractional-N digital PLL, glitch-free, zero stall cycles. Confirmed by Francis on Dec 17. Lunar Lake's 16.67 MHz P-core step is the reference.
- **Purpose:** each core sits just above its real Vmin, and HWTD gets a near-continuous power and performance dial. Cost: regulator control logic and the PLL divider only.
- Detail: nodes/06E/ELECTRICAL.md §7e.

## Dec 16 20:42 PH: operating range for all four nodes (Francis picked on a card, relayed by coordinator 12:42 UTC)

- **External −55 to 125 °C, auto and space grade (refined 12:43 UTC).** The self-heating limit is Tj ≤ 105 °C, enforced by HWTD thermal control. The 30-year life is quoted on the mission profile.
- **Cold:** forward bias from the buried bias layer, set by the per-island temperature sensors, compensates the threshold rise.
- **Hot:** reverse bias plus the Vmin Ladder; the IGZO refresh ladder rises when hot. The 85 to 125 °C retention measurement stays an open gate.
- Detail: nodes/06E/ELECTRICAL.md §7d.

## Dec 16 20:36 PH: soft errors for 06E (Francis picked on a card, relayed by coordinator 12:36 UTC)

- **Free fixes:** ECC and scrub on IGZO, ZAM and SRAM memories; upset counters report to HWTD telemetry; the decided and approved NV flops, with their limits stated.
- **Hardened latches (DICE-style) only at HWTD director state, regulator control and clock/PLL control.** Ordinary logic stays standard. The area figure is a coordinator estimate, not derived.
- Detail: nodes/06E/RELIABILITY.md, Soft errors section.

## Dec 16 20:07 PH: device-level security for 06E, zero-cost items only (Francis go-ahead, relayed by coordinator 12:07 UTC)

- **Disturb.** IGZO and ZAM gain cells hold charge on isolated nodes, with no shared plate, so hammer-style disturb is weak. Mitigation: the planned scrub and ECC, with no new hardware.
- **Fault injection.** Glitch and fault detectors are the HWTD telemetry sensors already approved. Alarms go to the security tile. No new sensor area.
- **Power side channel.** Per-island regulators hide each island's current from the package pins. No added cost.
- Costed items are listed under 'Proposed, awaiting Francis' in nodes/06E/SECURITY.md and are not added. Detail: nodes/06E/SECURITY.md.

## Dec 16 20:05 PH: aged-island fix for 06E (Francis picked "Both" on a card, relayed by coordinator 12:06 UTC)

- **Back-bias re-tune first, Vmin Ladder step-up as fallback.** A thin buried bias layer under each 06E island, like 04A's dynamic back gate, re-tunes threshold on aged islands. The step-up applies only when re-tuning runs out of range. Detail: nodes/06E/RELIABILITY.md fix 0; nodes/06E/ELECTRICAL.md §7c. Open: bias-layer sizing and range (Ioff moves about 180× per 100 mV).

## Dec 16 19:46 PH: 30-year reliability target for 06E (Francis-decided on a card, relayed by coordinator 11:47 UTC)

- **30 years at use conditions, floor 20 years, ≤0.1% cumulative failure** (3.8 FIT chip-wide; 06E share 1.2 FIT). Margin designed in; idle self-healing; ageing monitors feeding HWTD and the ladders, at zero runtime performance or efficiency cost. Fixes: in-poor IGZO channel for the 2T0C tiers; Vmin-drift ladder step. Fencing: HWTD fences only on real failure; twins and replaceable tiles on edge choke points, not 06E compute or memory. Detail: nodes/06E/RELIABILITY.md. Open for Francis: whether the ladder step is rare (aged islands only) or fixed at design time, since a step to 0.30 V costs 2.25× energy per switch on that island.

## Dec 16 19:43 PH: Inversa operating mode (Francis-decided on a card, relayed by coordinator 11:43 UTC)

- **Matched negative-capacitance mode.** The polarisation leans around the matched point each transition and never fully reverses. Same steep switching at 0.2 V. Logged in nodes/06E/DECISIONS.md and INVERSA.md wording.

## Dec 16 19:33 PH: post-lock change to 04A and 06E low-voltage domains (Francis-approved on a card, relayed by coordinator 11:33 UTC)

- **Per-island on-package regulators, plus thick backside rails as margin.** Based on the Intel C2VR (>90% efficiency, 10 A/mm², foundry power-delivery white paper, Aug 2026, p. 7). IR droop recomputed in nodes/06E/ELECTRICAL.md §7b: the droop path runs regulator to island only.

## Dec 16 19:08 PH: post-lock change to 06E (Francis-approved on a card, relayed by coordinator 11:08 UTC)

- **Vmin Ladder.** Hot arrays on the 0.2 V assist cells step 0.20, 0.25, 0.30 V per island, chosen by Island Sense Mesh variation sensors. Large arrays stay on the 0.45 V rail. Logged in nodes/06E/DECISIONS.md and nodes/06E/LOW-VOLTAGE-0.2V.md.
- **Heat-Aware Refresh Ladder.** IGZO refresh interval set by measured temperature; clean Kache lines re-fetched above a threshold, dirty lines get a shorter refresh. Cross-referenced to the overnight temperature-binned refresh and correcting scrub.
- **Retention citation.** Above 10³ s is single-device at room temperature. Science Advances May 2025 array: above 100 s at room temperature, 3-bit. The 85 °C figure stays marked unverified.
- **Sensor cost (Francis, Dec 16 11:08 UTC):** Island Sense Mesh sensors feeding both ladders are shared with HWTD telemetry. Dense sensing everywhere is wanted for HWTD anyway, so the cost is not booked as ladder overhead.
## Dec 16 19:06 PH: post-lock change to FOveros 2.0 (Francis-approved on a card, relayed by coordinator)

- **Comb-fed coherent receiver (self-homodyne), with 16-QAM as the primary lane format and PAM-8 as the fallback.** FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N5. Francis's 11:07 UTC message asked for 16-QAM to be added. Ledger in docs/v2/intel/foveros-2/LEDGER.md.

- **Post-lock 04A change: Sb(01-12) contacts (42 Ω·µm best, 209 Ω·µm average), three stacked 2D sheets per device, heavy contact doping toward ≤10 Ω·µm.** Dated 2026-12-16 19:09 PH (Francis card, relayed by coordinator 11:09 UTC). Recomputed 85× not closed: 4.2–5.1× with the taller three-sheet cell. Exact wording: not recorded in the relay.
- **Post-lock 04A decided (Dec 16 19:09 PH, Francis card): Sb(01-12) contacts with a buried contact gate (roster item 37) and a three-sheet 2D stack (roster item 38).** Ieff and energy derivations closed by the coordinator (11:12 UTC). Exact wording: not recorded in the relay.

## Dec 16 19:14 PH: post-lock change, cooled photonic edge (Francis-approved on a card, relayed by coordinator)

- **The comb lasers and modulators sit on a package edge served by the dock cooling path.** Undocked, they rely on normal cooling plus dynamic throttling by HWTD, with AFFINITY as its input. FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N6. Floorplan cross-reference: docs/v2/intel/eventide/packaging/floorplan-x9.md, not redesigned here.

- **Post-lock 04A: Vmin Ladder (roster item 39).** Per-island floor 0.25 → 0.30 → 0.35 V, chosen by Island Sense Mesh; 0.25 V headline. Francis card, Dec 16 19:20 PH (reposted after a misclick). Cross-referenced to 06E's ladder. Exact wording: not recorded in the relay.

- **Post-lock 04A: dual-Vt plus dynamic back gate (Dec 16 19:27 PH, card).** Two threshold flavours (LVT ≈0.15 V for drive, HVT ≈0.24 V for leakage at 1 pA/µm). A back gate in the backside layers moves Vt per island, steered by HWTD through Island Sense Mesh. Headline stays 0.25 V. Logged as roster item 40 and in `docs/v2/intel/nodes/04A/ELECTRICAL.md`.

- **Post-lock 04A and 06E: on-package regulators plus thick backside rails (Dec 16 19:33 PH, card).** A regulator under each low-voltage island, fed from a higher-voltage low-current rail; thick rails stay as margin. Droop applies only regulator to island. Logged as 04A roster item 41 and in `docs/v2/intel/nodes/04A/ELECTRICAL.md`. Regulator build sits with the 14A-E thread.

- **Post-lock 04A: 30-year reliability design point (Dec 16 19:46 PH, card).** ≤0.1% cumulative over 30 years, built-in margin with no runtime cost: idle self-healing, ageing monitors feeding HWTD and the ladder, fencing on real failure only. 04A allocation 1.2 FIT of the ~3.8 FIT chip budget. Documented in `docs/v2/intel/nodes/04A/RELIABILITY.md`.

## Dec 16 19:46 PH: post-lock change, replaceable regulator edge tiles (Francis card, relayed by coordinator)

- **Regulator phases N+1 on every per-island regulator; a twin reference-clock PLL; regulator edge tiles are service-replaceable on a demountable power interface. Compute tiles stay permanently bonded.** Zero runtime cost to performance or efficiency. Budget: ≤0.1% over 30 years, about 3.8 FIT chip-wide; 14A-E takes 0.8 FIT. Detail in `docs/v2/intel/nodes/14A-E/REPLACEABLE-EDGE-TILES.md`. Exact card wording: not recorded in the relay.
## Dec 16 19:46 PH: post-lock change, replaceable light tile (Francis card, relayed by coordinator)

- **30-year life by twins at choke points and replaceable edge tiles, at no runtime cost.** FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N7. Parts: an unpowered third comb on the cooled edge, a spare fibre position per off-package attach, and comb lasers on a service-replaceable light tile that couples across a small gap. Reliability budget: chip-wide 3.8 FIT, FOveros 2.0 share 0.6 FIT. Floorplan not redesigned.

## Dec 16 20:07 PH: security additions, zero-cost only (Francis go-ahead, relayed by coordinator)

- **Optical tapping is not a practical attack: light stays in on-package waveguides, and the coherent receiver needs the comb's phase reference to decode.** Tamper sensing uses the receivers' existing power and BER monitors, which already report to HWTD, so a tap shows up as a sudden loss or BER rise and alerts the security tile. No new hardware. FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N8. Written up in docs/v2/intel/foveros-2/SECURITY.md, with items that would need area or cost listed as awaiting Francis.
## Dec 16 20:07 PH: 14A-E device-level security additions (Francis go-ahead, relayed by coordinator)

- **Fault-injection detection on the glitch detectors (HWTD telemetry sensors), alerting the PSM security tile. Power side channel: the regulator edge tiles hide per-island current from the package pins.** Zero cost to performance, efficiency or area. Reduced leakage, not elimination. Proposed, awaiting Francis (not added): a separate clock-glitch detector bank; per-island current randomisation. Detail in `docs/v2/intel/nodes/14A-E/SECURITY.md`; logged in `docs/v2/intel/nodes/14A-E/DECISIONS.md`.

## Dec 16 20:07 PH: 04A device-level security (same card, relayed by coordinator)

- **Post-lock 04A: device-level security, zero-cost additions (Dec 16 20:07 PH, card go-ahead).** Fault detection at 0.25 V on the approved glitch, laser and EM sensors, alarms to the security tile, back-gate re-centring after a glitch. Power side channel hidden by regulators and thick rails. Anything needing area is listed as awaiting Francis. Documented in `docs/v2/intel/nodes/04A/SECURITY.md`.

- **Post-lock 04A: soft-error handling (Dec 16 20:36 PH, card pick).** ECC and scrub on memories, upset counters to HWTD telemetry, DICE-style hardened latches only at HWTD director state, regulator control and clock/PLL control. Ferroelectric NV flops stay 06E only. Documented in `docs/v2/intel/nodes/04A/RELIABILITY.md`.

- **Post-lock, all four nodes incl. 04A: operating range −40 to 125 °C Tj, auto grade (Dec 16 20:42 PH, card).** Cold fixed by temperature-compensated forward back-gate bias; hot fixed by reverse back-gate bias plus the Vmin ladder. 30-year life on the mission profile, 125 °C as rated maximum. Documented in `docs/v2/intel/nodes/04A/ELECTRICAL.md`.
## Dec 16 20:42 PH: operating range −40 to 125 °C, auto grade, all four nodes (Francis card, relayed by coordinator)

- **Operating range for all four nodes, FOveros 2.0 included: −40 to 125 °C junction, auto grade.** FOveros 2.0 stays LOCKED; this is an approved change, logged as DECISIONS N9. The photonic layer's BTO, comb, athermal ring and Sb₂Se₃ trim parts are listed as open in docs/v2/intel/foveros-2/OPERATING-RANGE.md. The older 0 to 105 °C lines are not yet updated.

## Dec 16 12:43 UTC: operating range refinement (Francis, relayed by coordinator)

- **Self-heating limit Tj ≤ 105 °C, enforced by HWTD thermal control. External environment drives the junction across −55 °C to 125 °C (space-grade cold end, auto and space hot end).** The photonics must work across that full span. Logged as DECISIONS N9. Trim range to −55 °C is open (OPERATING-RANGE.md).
## Dec 16 20:42 PH: operating range, all four nodes (Francis card, relayed by coordinator)

- Operating junction temperature −40 °C to 125 °C, auto grade, for all four nodes. 125 °C is the rated maximum; the 30-year life is quoted on the mission profile. 14A-E range stated in `docs/v2/intel/nodes/14A-E/ELECTRICAL.md` §5; hot and cold Ion and Ioff are open items.

- **Refinement, all four nodes incl. 04A (Dec 16 12:43 UTC, Francis): self-heating limit Tj ≤105 °C enforced by HWTD thermal control; external environment −55 to 125 °C.** Cold numbers at −55 °C. Documented in `docs/v2/intel/nodes/04A/ELECTRICAL.md`.
## Dec 16 12:43 UTC: operating range refinement, all four nodes (Francis refinement, relayed by coordinator)

- Self-heating limit Tj ≤ 105 °C, enforced by HWTD thermal control. External environment can drive the junction across −55 °C to 125 °C (space-grade cold end; automotive or space hot end); every node must work across that range. This supersedes the 20:42 PH entry above (−40 to 125 °C, rated maximum 125 °C). 14A-E range in `docs/v2/intel/nodes/14A-E/ELECTRICAL.md` §5.

- **Cold-start rule, all four nodes incl. 04A (Dec 16 12:44 UTC, coordinator ruling).** Cold junction occurs only at power-on or deep idle; HWTD raises the Vmin ladder and uses back-gate bias within the cap, then drops to nominal once self-heating lifts Tj. Documented in `docs/v2/intel/nodes/04A/ELECTRICAL.md`.

- **LOCKED — Dec 16 2026 20:48 PH (Francis, card): all four nodes, 04A, 06E, 14A-E and FOveros 2.0, locked for good.** Any change needs Francis's explicit go-ahead.

- **04A V2 HERO (Francis, Dec 16 2026, final): "The world's first process node below half a nanometre."** Supporting details sit below it: 85x logic density, the 0.25 V floor with the Vmin ladder, and V1's "most advanced transistor node Intel has ever mass-produced." Older "headline" lines in 04A DECISION.md and TECH-ROSTER item 39 are marked superseded. Docs only.

- **Node headlines approved (Francis, Dec 16 2026, 21:06 PH).** 04A, 06E, 14A-E and FOveros 2.0 headlines recorded verbatim in `docs/v2/intel/nodes/HEADLINES.md`, each with notes for later. Headlines only; page content is decided when pages are written.

## Dec 16 22:43 PH: Frame-Time Lanes on the GPU (Francis card, relayed by coordinator)

- **Elementalist uses 04A Frame-Time Lanes (roster item 33, Dirac-source cells) only on the Xe5 front end and the V8 burst critical paths, at about 6% area on those paths.** Clock figures unchanged: 6.2 GHz V8 burst, 5-6 GHz front end. Documented in `gpu/architecture/elementalist/clocks.md` and `tile-area.md`. Exact wording: not recorded in the relay.

## Dec 16 23:11 PH: external DRAM capacity (Francis, relayed by coordinator)

- **DDR, LPDDR, CAMM and LPCAMM are not on-package.** They are standard RAM that the laptop maker adds, run by the third memory controller, and fully optional (required only on APUs with no ZAM). Francis's words: "Those arent pakcaged like ZAM. Theyre standard RAM that the laptop manufacturer adds. Its completely optional (except for apus with no zam ofc)". **2 TB is the X9 controller's maximum supported external capacity, not a figure the package ships with.** V1's "2 TB ZAM + 2 TB DDR6 / 4 TB total" reads accordingly. Recorded in `gpu/architecture/elementalist/` (README, headlines, targets, v1-reconcile, rubin-compare).

## Dec 16 23:14 PH: AI headline precision (Francis card, relayed by coordinator)

- **Headline AI figure is dense FP4. INT4 stays in the spec table.** Recorded in `gpu/architecture/elementalist/README.md` and `headlines.md`. Exact wording: not recorded in the relay.

- **Follow-up (Francis, Dec 16 23:15 PH): the third memory controller is one fixed unit on every SKU, unlike the ZAM controllers (two units, the second optional). So every SKU, down to the cheapest, supports up to 2 TB of external RAM; the board and form factor set what is actually fitted.** Francis's words: "considering the third controller is a fixed unit unlike ZAM controller that has 2 units and you can optionally choose to take one... I guess all the units down to the cheapest support 2TB?"

## Dec 16 23:14 PH: XMX5 count (Francis card, relayed by coordinator)

- **16 full-size XMX5 per Xe5 core (3,520 per E1080 tile), run wide-and-slow.** AI figures re-derived at the same XMX power: ~2.65 GHz at ~0.52 V in AI mode, ~305 PF FP4 dense / ~593 PF sparse on four tiles, ~+33-37 mm2 per logic tier (estimates). Recorded in `gpu/architecture/elementalist/ai-pf-target.md`, `headlines.md`, `xve.md`, `tile-area.md`. Exact wording: not recorded in the relay.

## Dec 16 23:33 PH: Arc E- lineup naming (coordinator ruling on Francis's delegation)

- Francis handed this call to the coordinator: "Idk. Both were done with AI help, so I must have missed it...... Youre much smarter than my past AIs, so ill give you a bit of steering wheel here." **Both V1 lineups are real parts.** Overview small dies keep their names (E770 48, E750 22, E580 18, E560 12, E390 10, E380 8, E310 6 cores). The SKU generator's cut-down E1080 tiles are renamed: E880 = 150 cores (was "E580"), E960 = 176 cores (was "E770"), E980 = 200 cores (kept). SKU pages keep V1 core counts; only clashing GPU names change. Recorded in `gpu/architecture/elementalist/sku-pass.md`.

## Dec 16 23:34 PH: Arc E- small dies (Francis cards, relayed by coordinator)

- **Clocks: the small dedicated dies (E770 to E310) keep V1's clocks as their docked base, and a laptop row is added.** Recorded in `gpu/architecture/elementalist/clocks.md`. Exact wording: not recorded in the relay.
- **Stack: the small dedicated dies use one 04A logic tier on the 06E base with a scaled L3. The cut E1080 tiles (E880, E960, E980) keep the two-tier E1080 stack.** Recorded in `gpu/architecture/elementalist/sku-pass.md`. Exact wording: not recorded in the relay.

## Dec 17 ~00:08 PH: Arc E- cut-tile names (Francis card, relayed by coordinator)

- **E1070 = the 176-core cut E1080 tile (U5-555HX); E1060 = the 150-core cut E1080 tile (U3-535HX).** Replaces the coordinator's interim E960/E880 names. Recorded in `gpu/architecture/elementalist/clocks.md`, `sku-pass.md`, `die-plan.md`, `perf-compare.md`. Card: "Name the two cut-down E1080 parts E1070 and E1060?" Francis chose "E1070 and E1060".

## Dec 17 02:27 PH: Elementalist V2 LOCKED (Francis, relayed by coordinator)

- **"Lock elementalist."** Elementalist V2 is locked; any change now needs Francis's explicit go-ahead. Recorded in `gpu/architecture/elementalist/README.md`.

## Dec 17 02:31 PH: Elementalist V2 hero line (Francis, relayed by coordinator)

- **"One GPU, from the thinnest laptop to the most powerful workstation Intel has ever built."** Francis: "Beautiful." Supporting numbers: up to ~30x RTX 5090 raster (~45x peak), ~40x ray tracing, ~305 PF FP4 dense (X9, 4 tiles). Recorded in `gpu/architecture/elementalist/headlines.md`.

## Dec 16 2026: LPE core is Arctic Wolf (KEPT, relayed by coordinator)

- **The Eventide LPE core is Arctic Wolf, rebuilt on Intel 06E, replacing Darkmont.** Francis decided this in the project chat (Dec 16, 18:57 UTC): "LPE is now Arctic Wolf rebuilt on 06E rather than darkmont ig. Unless arctic wolf is somehow worse than darkmont..." Wording as quoted; not a card. V1 Darkmont's identity carries over. Notes: cpu/architecture/darkmont/v2-notes.md (folder name kept; rename note at its top). Prose in other V2 docs updated; V1 quotes unchanged.
- **Caution (Francis, Dec 16 18:55 UTC):** Darkmont-as-rebuilt-on-06E differs from Intel's Darkmont, like 14A-E. Keep the rebin identity; add only things that do not redesign it.

## Dec 16 2026 20:04 UTC: Both-Edge Clocking on the LPE core (KEPT, relayed by coordinator)

- **Both-Edge Clocking kept for the Arctic Wolf LPE core (name TBD).** Francis's message: "Okay keep it then." Flip-flops latch on both edges, so the clock grid runs at half frequency for the same work. Coordinator estimate, not measured: 0.18 W to about 0.155–0.165 W per core, flip-flop area +10–20%. V1's 0.18 W remains the record. Notes: cpu/architecture/darkmont/v2-notes.md.

## Dec 16 2026 20:53 UTC: Arctic Wolf ISA, "Both" (DECIDED, Francis card, relayed by coordinator)

- **APX and AVX10/256 for the Arctic Wolf LPE core.** Francis chose "Both" on a card. APX (32 general-purpose registers, coordinator estimate of fewer compiler spills at almost no power cost). AVX10 at 256-bit width only, power-gated when idle, so it never raises the 0.18 W floor. Intel's ISA reference lists both for Nova Lake; the core is not named there. Notes: cpu/architecture/darkmont/v2-notes.md.

- **Note (Dec 16 2026 21:08 UTC):** Francis has not locked any Arctic Wolf item. Every Arctic Wolf entry above is a current decision, open to change, with much back and forth still to come.

## Dec 17 2026 12:23 UTC: 2-thread SMT for the LPE core (DECLINED, Francis card "Neither", relayed by coordinator)

- **No SMT mode on Arctic Wolf (LPE), and none on Lunar Eclipse either.** Francis picked "Neither" on the card "Give Arctic Wolf or Lunar Eclipse a 2-thread SMT mode?". V1 "SMT None" stands for the LPE core. Notes: cpu/architecture/darkmont/v2-notes.md, X8.

## Dec 17 2026 18:53 UTC: Arctic Wolf proposed items moved to KEPT (Francis chat message, relayed by coordinator)

- **Francis: "🤔 idk what you're talking about. As far as I can tell, I already approved everything there."** Read as approval of every proposed Arctic Wolf item: P1–P4, B1, B2, P7, P8, X1–X7. Recorded as KEPT in cpu/architecture/darkmont/v2-notes.md. The message does not name the items; the coordinator has the record. X8 (SMT) stays DECLINED. Nothing here is locked (Dec 16 21:08 UTC).

## Dec 17 2026 18:54 UTC: card "Mark every listed core technology as approved in the notes?" answered "Yes, approve all" (Francis, relayed by coordinator)

- **Card: "You'd like every Eventide core's technology roster settled. All ~70 items move to Kept. Declined ones stay out."** Francis chose "Yes, approve all", with the note "Unless ofc you deem any of them consequential or massive, which then, yeah send cards." Applied to Arctic Wolf (LPE): every still-proposed item is KEPT (see the Dec 17 18:53 UTC entry). DECLINED stays out (X8, no SMT). Nothing in this batch was judged consequential or massive: all items are docs and estimates, so no extra card was sent. Nothing is locked.

## Dec 17 2026 20:00 UTC: "Hush Loop" favoured by Francis as Arctic Wolf's signature invention (Francis chat message, relayed by coordinator)

- **Francis: "Hush Loops is novel. good idea."** Recorded as PROPOSED, signature, favoured by Francis, polish in progress (not Kept or locked: Francis's standing rule, relayed Dec 18 04:06 PH, is that nothing decided without him gets Kept or locked). Hot loops replay from a loop buffer with fetch, decode, branch prediction and L1i power-gated. Working spec: 128–256 µop buffer, one mispredict at loop exit. Extends the V1 loop stream detector. Notes: cpu/architecture/darkmont/v2-notes.md.
