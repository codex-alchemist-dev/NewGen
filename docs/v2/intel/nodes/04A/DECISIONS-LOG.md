# 04A decisions log (Dec 15 2026)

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

## Proposed by coordinator, awaiting Francis

These are coordinator rulings and figures. None is decided until Francis confirms.

### Transistor and device
- **2 monolithic logic tiers:** coordinator ruling Q4, 13:19. Reading B (each tier is a 2D CFET layer pair), coordinator, 13:35.
- **Sub-10 nm gate:** kept as a target, citing Desai et al., Science 2016 (coordinator, 13:35).
- **Per-sheet work-function tuning:** on the roster, coordinator-approved in PR 193.
- **Negative-capacitance gate:** removed from 04A, since it belongs to 06E's Inversa (coordinator, 13:38).

### Power, interconnect and patterning
- **Backside power name:** PowerVia 2.0 top level, PowerDirect 2 as the direct source-drain variant (coordinator naming pick, 13:38).
- **Ru local interconnect and MoSi₂ contact:** kept from V1 (coordinator, 13:19 Q-ruling set).
- **Graphene interconnect:** on the roster, proposed from the Francis brief.

### Stacking, packaging and thermal
- **Bond pitch:** 0.4 µm as the canon stretch, with 1 µm beside it in the docs only (coordinator, 13:19 Q5).
- **Composite spreader:** bonded diamond (CVD poly-diamond, bonded), with 3× Si as the grounded route (coordinator, 09:11 and later).
- **Bonded-diamond composite figure:** an effective 850 W/m·K, stated in composite wording (17:32).
- **Inter-tier heat channels:** exploration, numbers from the stacking study (round 11a). The 1-D cross-check of 1.1 K per 1 µm bond at k = 5 is the coordinator's (14:34).
- **Voltage floor 0.25 V:** derived from the 40 mV/dec steep slope (coordinator check, 14:34). Leakage at that voltage is set at 1.0× the baseline off-state current (iso-leakage). Voltage floor and Kache SRAM placement are unchanged and go to Francis.
- **Kache location:** the Kache Kore die is 04A-built, with control logic and hot SRAM tier on 04A. Its capacity tiers are 06E SRAM and IGZO gain-cell, stacked through FOveros 2.0 (17:33).

### Clocks and performance
- **Recovered-Energy Clock Mesh (name approved; 06E keeps "Resonant clock mesh"):** coordinator, 14:34.
- **Frame-Time Lanes (name approved):** coordinator, 14:34.
- **10 GHz V8 burst:** a Solar Eclipse feature; 04A provides headroom only (17:32 and 17:34).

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

## Sources and assets (index)

- Roster: `TECH-ROSTER.md` (items 1–35). Comparison: `docs/v2/intel/nodes/NODE-COMPARISON.md`.
- Round 2 ledger and rulings: `ROUND2-LEDGER-SURPASS-QUESTIONS.md` (§§1–9).
- CFET and 85× split: `CFET-2D.md`. Estimates for items 33–35: `NEW-ITEMS-ESTIMATES.md`.
- Spreader and rulings: `RULINGS-AND-SPREADER.md`. Stacking: `STACKING.md`. V1 framing: `V1-FRAMING.md`, `V1-FRAMING-DEEP.md`.
- Kache framing: `KACHE-FRAMING.md`. Headline decision: `DECISION.md`.
