# 04A decisions log (Dec 15 2026)

Each entry gives the decision, who decided it, and the time it was relayed to this thread (project time, as relayed). "Francis" is Francis Gabriel D. Robledo, the director. "Coordinator" is the coordinator session ruling on Francis's behalf.

## Scope and process

- **Round 2 mandate:** "hammer down the nodes on impossibility; answer the science behind V1, or surpass it; add technology and credibility." Decided by Francis, relayed 13:16.
- **Thread rule:** every merge goes to the coordinator for approval. Decided by Francis, 13:19 (and standing).
- **Page planning is not part of this thread.** Decided by Francis, 17:54. Any page structure is headed by Francis.

## Transistor and device

- **Option C, stacked SRAM and logic:** chosen by Francis (decision card).
- **2 monolithic logic tiers:** coordinator ruling Q4, 13:19; reading B (each tier is a 2D CFET layer pair), coordinator, 13:35.
- **RibbonFET 3 is a 2D CFET (MoS₂ n over WSe₂ p):** chosen by Francis, 13:34. Name: "RibbonFET 3" as the brand, "2D CFET" as the descriptor (coordinator, 13:35 and later).
- **Sub-10 nm gate:** kept as a target, citing Desai et al., Science 2016 (coordinator, 13:35).
- **Dirac-Source Injection (graphene source on the 2D-CFET channels):** chosen by Francis, card, 14:15. Coordinator approved the entry and the 0.25 V figure, 14:34; merged in PR 203.
- **Per-sheet work-function tuning:** added on the roster, coordinator-approved in PR 193.
- **Negative-capacitance gate:** removed from 04A. It belongs to 06E's Inversa; coordinator, 13:38.

## Power, interconnect and patterning

- **Backside power name:** PowerVia 2.0 is the top-level name, with PowerDirect 2 as the direct source-drain variant (coordinator naming pick, 13:38).
- **Ru local interconnect and MoSi₂ contact:** kept from V1 (coordinator, 13:19 Q-ruling set).
- **Graphene interconnect:** added on the roster (proposed, Francis brief).

## Stacking, packaging and thermal

- **Kache Kore tiers:** SRAM hot tier plus IGZO 2T0C gain-cell tiers, about 3–4× an all-SRAM stack, labelled S. Chosen by Francis, 13:29 (Q3 closed).
- **Bond pitch:** 0.4 µm as the canon stretch, with 1 µm beside it in the docs only (coordinator, 13:19 Q5).
- **Composite spreader:** bonded diamond (CVD poly-diamond, bonded), with 3× Si as the grounded route (coordinator, 09:11 and later).
- **Inter-tier heat channels:** exploration, numbers from the stacking study (round 11a); the 1-D cross-check at 1.1 K per 1 µm bond at k = 5 confirmed by the coordinator (14:34).

## Clocks and performance

- **Solar Eclipse 6.5 GHz max turbo (S):** chosen by Francis, 13:20. Route: backside power, 2-tier short wires, top-bin parts.
- **Recovered-Energy Clock Mesh (name approved; 06E keeps "Resonant clock mesh"):** coordinator, 14:34.
- **Frame-Time Lanes (name approved):** coordinator, 14:34.

## Energy, density and derived figures

- **Logic density 85× vs 22 nm (X9 model), with the 2D CPP term (1.3×) and pitch × DTCO (1.8×) as the key bet:** coordinator ruling on the 85× gap, 13:4x.

## Wording and framing

- **Two names kept:** "Intel 04A" and "Half-Nanometer Performance Node" (coordinator, 13:19).
- **Roster voice:** product voice, no S, speculative or target wording; precedents as "Based on" lines. Francis, 13:37 and 13:57.

## Proposed by coordinator, awaiting Francis

These come from the page-plan round. The coordinator ruled on them, and they are not decided until Francis confirms.

- **Voltage floor 0.25 V:** derived from the 40 mV/dec steep slope (coordinator check, 14:34). Leakage at that voltage is set at 1.0× the baseline off-state current (iso-leakage).
- **Energy per operation 0.08 (1.0×) and 0.36× of 14A-E:** from the X9 model and the 14A-E figure.
- **+38% clock, −48% active power, +62% perf/mm²:** derivations confirmed by the coordinator (17:34): 6.5 ÷ 4.7 GHz; 0.36× energy at iso-clock; core-level perf/mm².
- **Kache comparison:** 32× AMD V-Cache, against the 9950X3D's 128 MB total L3 (17:32).
- **Kache location:** the Kache Kore die is 04A-built, with control logic and hot SRAM tier on 04A. Its capacity tiers are 06E SRAM and IGZO gain-cell, stacked through Foveros 2.0 (17:33).
- **Bonded-diamond composite:** an effective 850 W/m·K, stated in composite wording (17:32).
- **GPU headline figures:** about 12× per tile (compute-bound), about 30× typical and about 45× peak for four tiles; about 187 PF FP4 dense (about 47 PF per tile). Taken from the Elementalist headlines (17:32).
- **HNPU:** 256 TOPS and 32 MB, carried from V1 (17:32).
- **10 GHz V8 burst:** a Solar Eclipse feature; 04A provides headroom only (17:32 and 17:34).
- **Framing claims:** "the most advanced transistor node Intel has ever mass-produced" and "world's most advanced mobile node" kept in product voice (17:32).

## Sources and assets (index)

- Roster: `TECH-ROSTER.md` (items 1–35). Comparison: `docs/v2/intel/nodes/NODE-COMPARISON.md`.
- Round 2 ledger and rulings: `ROUND2-LEDGER-SURPASS-QUESTIONS.md` (§§1–9).
- CFET and 85× split: `CFET-2D.md`. Estimates for items 33–35: `NEW-ITEMS-ESTIMATES.md`.
- Spreader and rulings: `RULINGS-AND-SPREADER.md`. Stacking: `STACKING.md`. V1 framing: `V1-FRAMING.md`, `V1-FRAMING-DEEP.md`.
