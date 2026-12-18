# 04A decisions log (Dec 15 2026)

**Status: LOCKED (Dec 16, Francis card).** Any change to 04A needs Francis's explicit go-ahead.

Each entry gives the decision, who decided it, and the time it was relayed to this thread (project time, as relayed). "Francis" is Francis Gabriel D. Robledo, the director. "Coordinator" is the coordinator session. Only Francis's decisions appear under "Decided". Coordinator rulings are listed under "Proposed by coordinator, awaiting Francis".

## Decided (Francis)

### Scope and process
- **Round 2 mandate:** "hammer down the nodes on impossibility; answer the science behind V1, or surpass it; add technology and credibility." Francis, relayed 13:16.
- **Thread rule:** every merge goes to the coordinator for approval. Francis, 13:19 (and standing).
- **Page planning is not part of this thread.** Francis, 17:54. Any page structure is headed by Francis.
- **Roster voice:** product voice, no S, speculative or target wording; precedents as "Based on" lines. Francis, 13:37 and 13:57.

### Transistor and device
- **Option C, stacked SRAM and logic:** Francis, decision card.
- **RibbonFET 3 is a 2D CFET (MoS₂ n over WSe₂ p):** Francis, 13:34.
- **Dirac-Source Injection (graphene source on the 2D-CFET channels):** Francis, card, 14:15. Roster entry approved by the coordinator, 14:34; merged in PR 203.

### Stacking and clocks
- **Kache Kore tiers:** SRAM hot tier plus IGZO 2T0C gain-cell tiers, about 3–4× an all-SRAM stack, labelled S. Francis, 13:29 (Q3 closed).
- **Solar Eclipse 6.5 GHz max turbo (S):** Francis, 13:20. Route: backside power, 2-tier short wires, top-bin parts.

## Decided (Francis, Dec 16 02:31 PH): all 04A items approved

Francis approved everything below. Entries that were coordinator rulings or figures are now decided. Each keeps its original time as relayed.

### Transistor and device
- **2 monolithic logic tiers:** coordinator ruling Q4, 13:19. Reading B (each tier is a 2D CFET layer pair), coordinator, 13:35.
- **Sub-10 nm gate:** kept as a target, citing Desai et al., Science 2016 (coordinator, 13:35).
- **Per-sheet work-function tuning:** on the roster, coordinator-approved in PR 193.
- **Negative-capacitance gate:** removed from 04A, since it belongs to 06E's Inversa (coordinator, 13:38).

### Power, interconnect and patterning
- **Backside power name:** PowerVia 2.0 top level, PowerDirect 2 as the direct source-drain variant (coordinator naming pick, 13:38).
- **Ru local interconnect and MoSi₂ contact:** kept from V1 (coordinator, 13:19 Q-ruling set).
- **Graphene interconnect:** on the roster, from the Francis brief.
- **Backside signal routing:** extends roster item 11 with backside power. Dual-sided routing precedent: F3D (Flip FET, Peking University, −6.8% area, 5.9% EDP). Round 3 proposal.

### Stacking, packaging and thermal
- **Bond pitch:** 0.4 µm as the canon stretch, with 1 µm beside it in the docs only (coordinator, 13:19 Q5).
- **Composite spreader:** bonded diamond (CVD poly-diamond, bonded), with 3× Si as the grounded route (coordinator, 09:11 and later).
- **GaNSi composite (roster item 1):** GaN device layer bonded to the diamond spreader. Bonded-diamond composite figure: an effective 850 W/m·K, stated in composite wording (17:32).
- **Inter-tier heat channels:** exploration, numbers from the stacking study (round 11a). The 1-D cross-check of 1.1 K per 1 µm bond at k = 5 is the coordinator's (14:34).
- **Kache location:** the Kache Kore die is 04A-built, with control logic and hot SRAM tier on 04A. Its capacity tiers are 06E SRAM and IGZO gain-cell, stacked through FOveros 2.0 (17:33).
- **Low-thermal-budget upper tiers:** 2D channels grown below 300 C can sit above finished logic. Precedent: MIT, 200 mm, about 35.9 cm²/Vs. The transferred-channel case still needs its own number. Round 3 proposal.

### Clocks and performance
- **Recovered-Energy Clock Mesh (name; 06E keeps "Resonant clock mesh"):** coordinator, 14:34.
- **Frame-Time Lanes (name):** coordinator, 14:34.
- **Ageing and droop monitors guarding Frame-Time Lanes:** Razor-style timing-error detection (Ernst et al., MICRO-36, 2003). Round 3 proposal.
- **10 GHz V8 burst:** a Solar Eclipse feature; 04A provides headroom only (17:32 and 17:34).

### Round 3 extras (precedent still to verify)
- **E1. On-die deep-trench capacitance per tier**, for the V8 HyperBOOST burst.
- **E2. Staggered tier wake-up**, so waking a tier does not hit one rail. Fits per-tier gating (item 31).
- **Semimetal (Bi) contacts on 2D channels:** 123 ohm·µm for monolayer MoS₂ (Shen et al., Nature 2021). Round 3 proposal, item 36.

### Energy, density and derived figures
- **Logic density 85× vs 22 nm (X9 model), with the 2D CPP term (1.3×) and pitch × DTCO (1.8×) as the key bet:** coordinator ruling on the 85× gap, 13:4x.
- **Energy per operation 0.08 (1.0×) and 0.36× of 14A-E:** from the X9 model and the 14A-E figure.
- **+38% clock, −48% active power, +62% perf/mm²:** derivations confirmed by the coordinator (17:34): 6.5 ÷ 4.7 GHz; 0.36× energy at iso-clock; core-level perf/mm². Note: 0.36× at iso-clock is −64%. −48% holds only at the higher clock (0.36 × 1.38 ≈ 0.50).
- **Kache comparison:** V1's 40× (4,096 MB against one 96 MB V-Cache die), with V1's 192 MB and 64/96 MB references kept. Coordinator ruling, corrected after audit: AMD shipped the Ryzen 9 9950X3D2 with 192 MB L3 (March 2026). The earlier 32× proposal is dropped.
- **GPU headline figures:** about 12× per tile (compute-bound), about 30× typical and about 45× peak for four tiles; about 187 PF FP4 dense (about 47 PF per tile). From the Elementalist headlines (17:32).
- **HNPU:** 256 TOPS and 32 MB, carried from V1 (17:32).

### Names and framing
- **Two names kept:** "Intel 04A" and "Half-Nanometer Performance Node" (coordinator, 13:19).
- **Framing claims:** "the most advanced transistor node Intel has ever mass-produced" and "world's most advanced mobile node" kept in product voice (17:32).

## Decided (Francis, Dec 16)

- **Sb(01-12) semimetal contacts with a contact gate (roster item 37):** Francis card, Dec 16 19:09 PH, post-lock. Based on Li et al., Nature 2023.
- **Three-sheet 2D stack (roster item 38):** Francis card, Dec 16 19:09 PH, post-lock. Based on single-sheet TSMC GAA MoS₂ and Si nanosheet practice.
- **04A Vmin Ladder (roster item 39):** post-lock change, Francis card, Dec 16 19:20 PH (reposted after a misclick at 19:19; the reposted card stands). Per-island floor steps 0.25 → 0.30 → 0.35 V, chosen by the shared Island Sense Mesh. 0.25 V stays the headline. Cross-reference: 06E Vmin Ladder (06E/LOW-VOLTAGE-0.2V.md). Internal basis: 40 mV/dec is measured only on CNT (Qiu 2018); the 2D version is simulated (IEDM 2024 HGr-DSFET); at 60 mV/dec the floor is about 0.35 V.
- **Ieff 0.75–1.0× target and energy ×1.8 capacitance:** closed as derived, coordinator, Dec 16 11:12 UTC. Internal derivations in CFET-2D.md section 4a.

- **Voltage floor: 04A stays at 0.25 V.** 06E Inversa moves to 0.2 V, so 06E stays the lowest-voltage node. Supersedes the V1 "0.35V min operating" line (V1 not edited). README.md section 3 and G3 still cite 0.35 V and are superseded by this entry.
- **Kache tiers:** the SRAM hot tier is built on 04A. The IGZO capacity tiers are on 06E. Kache stays central. The V2 tiers apply to every family, sized by tier.
- **Power and clocks:** fully dynamic. AFFINITY and the hardware Thread Director (HWTD) adapt to the environment, and every chip idles below 1 W.
- **Not 04A, recorded for the log:** 24 MB L3 per Compute Tile, so X9 has 96 MB. CPU L0 is the instruction-side buffer at V1 sizes (UHP 96 KB, DP 128 KB). L1 is 256 KB on UHP and 512 KB on DP. L2 is unchanged.

## 04A items reopened or open (Dec 16)

- **85× density breakdown:** recorded 5.0–6.0× beyond N2 (Dec 16 card). The post-lock contacts change does not move the density figure, since it is geometry. Ieff (0.75–1.0× target with a ×2.5 stack) and the energy line (×1.8 capacitance) are open. See CFET-2D.md section 4a.

## Proposed by coordinator, awaiting Francis

- (none open for 04A as of Dec 16. The voltage floor is decided, see below.)

## Dropped by Francis

- **Tier repair and redundancy** (round 3 item 38) and spare SRAM rows (E3): dropped, not researched.

## Sources and assets (index)

- Roster: `TECH-ROSTER.md` (items 1–35). Comparison: `docs/v2/intel/nodes/NODE-COMPARISON.md`.
- Round 2 ledger and rulings: `ROUND2-LEDGER-SURPASS-QUESTIONS.md` (§§1–9).
- CFET and 85× split: `CFET-2D.md`. Estimates for items 33–35: `NEW-ITEMS-ESTIMATES.md`.
- Spreader and rulings: `RULINGS-AND-SPREADER.md`. Stacking: `STACKING.md`. V1 framing: `V1-FRAMING.md`, `V1-FRAMING-DEEP.md`.
- Kache framing: `KACHE-FRAMING.md`. Headline decision: `DECISION.md`. Round 3 proposals: `ROUND3-PROPOSALS.md`.

- **Post-lock 04A: dual-Vt plus dynamic back gate (roster item 40).** Francis card, Dec 16 19:27 PH, relayed by the coordinator. Low-Vt flavour (≈0.15 V) for drive; high-Vt flavour (≈0.24 V) for leakage-critical logic, meeting 1 pA/µm. Back-gate bias shifts Vt per island, steered by HWTD via Island Sense Mesh. Headline stays 0.25 V. Numbers and sourcing: `ELECTRICAL.md`. Back-gate swing 0.15 V ideal, 0.32–0.55 V with quantum capacitance 3–12 µF/cm² (computed, C_q assumed). Read precedents: measured lab shift 0.33 V/V (PMC8235638) gives ~0.27 V; C_Q ≈ 84 µF/cm² in accumulation (arXiv 1801.10345) would give ~2.5 V, so C_Q at threshold is the open number.
- **Post-lock 04A: on-package regulators and thick rails (roster item 41).** Francis card, Dec 16 19:33 PH, relayed by the coordinator. Per-island regulator under each island, fed from a higher-voltage low-current rail. Thick backside rails kept as margin. Droop recomputed from regulator to island only: about 2% at 50 µm on thin rails, 1% on thick (computed, ρ assumed). The 2× droop comparison is dropped as a target. Regulator figures cited from the Aug 2026 white paper (not read by this thread).

- **Post-lock 04A: 30-year reliability design point (RELIABILITY.md).** Francis card, Dec 16 19:46 PH, relayed by the coordinator. ≤0.1% cumulative over 30 years (≈3.8 FIT chip-wide; 1.2 FIT allocated to 04A). Margin built in at device, circuit and system level, at no runtime cost: idle self-healing, ageing monitors on Island Sense Mesh feeding HWTD and the ladder, fencing on real failure only. Twins and replaceable tiles apply to edge choke points, not 04A compute tiles. Margins recorded: back-gate swing ≤0.3 V; oxide field ~1.1 MV/cm.

- **Post-lock 04A: device-level security, zero-cost additions (SECURITY.md).** Francis go-ahead, Dec 16 20:07 PH, relayed by the coordinator. Fault detection at 0.25 V uses the approved glitch, laser and EM sensors, with alarms forwarded to the security tile and back-gate re-centring after a glitch. Power side channel is hidden by the on-package regulators and thick rails, recorded as a benefit. Anything needing area is listed as awaiting Francis.

- **Post-lock 04A: soft-error handling (RELIABILITY.md, Soft errors section).** Francis card pick, Dec 16 20:36 PH, relayed by the coordinator. ECC and background scrub on memories; upset counters reporting to HWTD telemetry; DICE-style hardened latches only at director state, regulator control and clock/PLL control, a few percent of area in those blocks. Ferroelectric NV flops are 06E only and not claimed on 04A.

- **Post-lock 04A: operating range −40 to 125 °C Tj, auto grade (ELECTRICAL.md, operating-range section).** Francis card pick, Dec 16 20:42 PH, relayed by the coordinator, applies to all four nodes. Cold (−40 °C): Vt +65 mV, LVT drive ~3.5× slower at 0.25 V; fix is temperature-compensated forward back-gate bias. Hot (125 °C): HVT leakage rises to ~2.4 nA/µm; fix is reverse back-gate bias plus the Vmin ladder. 30-year life quoted on the mission profile, 125 °C as rated maximum. Back-gate swing across the range is 0.28–1.0 V depending on coupling, so the 0.3 V cap holds only in the ideal case. Open until C_q is measured.
- **Refinement (Dec 16 12:43 UTC, Francis): operating range restated.** Self-heating limit Tj ≤105 °C, enforced by HWTD thermal control. External drive −55 to 125 °C (space-grade cold end, auto and space hot end). Cold numbers use −55 °C (Vt +80 mV, LVT drive ~9 µA/µm at 0.25 V). Back-gate swing across the range 0.30–1.1 V depending on coupling; the 0.3 V cap holds only in the ideal case. Open until C_q is measured.
- **Cold-start note (coordinator ruling, Dec 16 12:44 UTC).** Running chip self-heats, so −55 °C junction occurs only at power-on or deep idle. HWTD steps the Vmin ladder to 0.30/0.35 V and uses the back gate within the 0.3 V cap at start, dropping to 0.25 V once self-heating lifts Tj. Net energy cost judged small (qualitative). 0.3 V cap unchanged. C_q open.
- **LOCKED — Dec 16 2026 20:48 PH (Francis).** All four nodes (04A, 06E, 14A-E, FOveros 2.0) are locked. Any change needs Francis's explicit go-ahead.
- **Voltage rating ladder (Francis card, Dec 17 2026; 04A and 06E).** System input up to 48 V; package survives 5.0 V on any internal rail; intermediate rail soft clamp 1.4 V, hard clamp 2.0 V. 04A core: normal 0.25–0.5 V, HWTD emergency ceiling 0.7 V, hardware-fused max 1.0 V. 06E core: normal 0.20–0.45 V, emergency 0.65 V, fused max about 0.9 V (estimate, not characterised). Clamps sit upstream, so cores never see more than the fused max. Recorded in ELECTRICAL.md.
- **Ladder follow-up (coordinator, Dec 17 2026; same approval).** First conversion stage 48 V to the 1.4 V intermediate rail, on the board or package edge, upstream of the per-island regulators (48 V point-of-load precedent). Each per-island regulator has an output clamp and disconnect at 1.0 V, so a regulator failing high cannot pass 1.4 V to a core. Recorded in ELECTRICAL.md.
- **Current rating ladder (Francis card, Dec 17 2026; 04A cores).** Minimum current step 1 µA (Precision Power slices, about 1% of island draw). Operating peak about 60 A per core (Solar Eclipse burst at 0.5 V plus headroom). Fault survival 220 A per core rail (short clamped, island disconnects). Two HWTD levers: delivery side slides the intermediate rail 1.0–1.4 V to minimise loss; core side chooses wide-and-slow or narrow-and-fast for the same watts. Current is set by logic at a given V and clock, not by HWTD independently. FOveros docked tiles at 0 W = power switch open, nA leakage only; no change to FOveros. Recorded in ELECTRICAL.md.

- (Dec 17 2026) Proposed (Thread Director query, pending Francis): power-gate loop inductance per domain ~0.03-0.4 pH from backside-rail + regulator-pillar geometry, vs 33 pH bound for a 5 mV fault cut (and 10 pH at the 0.5 A/ns limiter). ELECTRICAL.md + electrical-loopL.py.

- (Dec 17 2026) Proposed (Thread Director query, pending Francis): island power-switch open time ~0.1-0.3 ns (header ~5 m width, ~6-10 nF gate, staged fingers); the 5 mV L·di/dt bound sets the ramp (2.4 ns at 0.4 pH). ELECTRICAL.md.

- (Dec 17 2026) Added MORNING-SUMMARY.md (decided / proposed-pending-Francis / open-data), coordinator suggestion.

- (Dec 18 2026) V1 audit after Francis reopened the nodes: V1-AUDIT.md (every V1 04A line verbatim with page and V2 status), roster items 42-50 carry missing V1 technologies; 8 conflicts listed for Francis. Not merged.

- (Dec 18 2026) ELECTRICAL.md and SECURITY.md proposals marked REJECTED (Francis, Dec 18), kept for the record; README G3 now 0.25 V floor; roster count fixed to fifty.
