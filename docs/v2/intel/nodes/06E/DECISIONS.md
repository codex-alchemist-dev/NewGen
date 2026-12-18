# 06E decisions log

**Reopened Dec 18 for V1 carry-in** (Francis, Dec 18 11:04 UTC; locked Dec 16 2026 20:48 PH). Francis's decisions stand; other V2 proposals are rejected for now. See V1-AUDIT.md.

**Status: reopened Dec 18 for V1 carry-in.** Francis locked the nodes on a card on Dec 16, then reopened them on Dec 18 so every V1 technology is written into the V2 docs.

Decided items for Intel 06E, with who decided and when. "Francis" is Francis Gabriel D. Robledo. Items are listed under who made the decision. Coordinator rulings are proposals until Francis confirms them.

Scope note: this log records discussion and decisions only. It carries no page structure.

## Decided by Francis

- **Headline:** "The world's first node built from the ground up for efficiency," with fine print scoping it to leading-edge nodes. Francis, Dec 15.
- **Efficiency and IPC first, not clock or density:** Francis, Dec 15.
- **Cross-node stacking only:** 06E is not a stacking node. Only the 04A die may sit on a 06E base. Francis, Dec 15 (canon; README §4.7).
- **Transistor name:** Inversa, replacing PolarFET. Francis, Dec 15. Renamed in PR 199.
- **Resonant clock mesh:** tuned for the Lunar Eclipse core's moderate clock range, with per-cluster gating. Francis, Dec 15 (PR 206).
- **Thread Director cores (eight) and IPU 8.2 on 06E:** moved to 06E. Francis, Dec 15, on a card (relayed by the coordinator). The card is not in the repo. The V1 IPU page still lists 14A-E.
- **Energy figure:** published as a curve, not a single point. Francis chose this option, Dec 15 (ROUND2 §3).

## Approved by Francis (Dec 16 02:31 PH)

Francis approved everything in 06E. These items came out of the coordinator's rounds and are now decided.

- **Round 2 rulings:** headline fine print kept; leakage written as standby Ioff in pA/µm at a stated Vdd and temperature; SRAM 9.2× kept as the model figure, with 3.5× as the fallback (ROUND2 §6).
- **Carry-over rulings:** High-NA EUV at parity with 14A; "efficiency cells" replace "Turbo Cells" (ROUND2 §7).
- **rIPC budget lines:** line (e), wide structures at same power, counted as node-enabled; line (f), single-cycle wakeup-select, added (ROUND2 §9).
- **Signature cell:** 0.010 µm² per bit, from the 9.2× SRAM model (ROUND2 §3).
- **Clock share for the resonant mesh estimate:** 25 to 35% (ROUND2 §10).
- **Retention flip-flops and cold-state registers:** both kept, cross-referenced, since they are different structures (sequential logic state versus register arrays) (PR 206).
- **Roster rows:** an Arctic Wolf row and a BionzXR row are added. No 2DKR row is added to 06E, since V1 places 2DKR on 14A-E.
- **Panther Lake IPC baseline:** Panther Lake's Darkmont E-core on 18A, not 14A. Replaces V1's "14A" mention.
- **Backside power:** named PowerDirect, with one lineage line back to PowerVia. Replaces V1's "PowerVia 1.5" name on 06E.
- **Family name:** FinFlex dropped, since it is TSMC's name. No replacement is decided.
- **Idle leakage:** −61% vs 14A, quoted as a ratio.
- **Standby leakage:** quoted at 0.30 V and 25 °C, plus an 85 °C figure. V1's "under 0.3 nA/µm" is restated in pA/µm at stated conditions (the V1 value equals 300 pA/µm).
- **IPC:** +22% at equal voltage and frequency, in product voice. The gem5 test continues in internal notes.
- **Lunar Eclipse clocks:** the V2 max turbo is 5.0 GHz, matching the top flagship SKU. V1's 1.6 GHz base and 4.8 GHz max turbo remain the V1 record.
- **Retention:** flip-flops resume in under 10 µs and hold under 1 µW per always-on island. The temperature for the 1 µW hold figure is not yet stated and needs adding before any page uses it.
- **Certifications:** JEDEC JESD47, AEC-Q100, ENERGY STAR and EPEAT, and Intel Evo. ENERGY STAR wording: "ENERGY STAR certified," with no limit quoted. EPEAT wording: "designed for EPEAT Gold," with no tier numbers.

## Open (conflicts, not yet decided)

- **Performance per watt:** +54% vs 14A at node level, from −35% power at equal performance (1/(1−0.35) ≈ 1.54). The coordinator's check shows the 04A and 14A baselines are mixed in V1. If 04A is −48% vs 14A and 06E is −35% vs 04A, then 06E is about 0.34× of 14A, which is about +195% vs 14A. Francis to choose the baseline and the figure.
- **Voltage floor:** Inversa switches at 0.3 to 0.4 V. If 04A drops to 0.25 V, the efficiency node has the higher floor, and per-switch energy favours 04A by about 2×. Hold 04A at V1's 0.35 V until settled.

## Post-lock change (Francis, card, Dec 16 19:08 PH)

- **Per-island regulators (post-lock, Francis card Dec 16 19:33 PH):** on-package regulators per island for the 04A and 06E low-voltage domains, based on the Intel C2VR (>90% efficiency, 10 A/mm², Aug 2026 foundry white paper, p. 7). Thick backside rails kept as margin. IR droop now applies from regulator to island (ELECTRICAL.md §7b).
- **Inversa operating mode (Francis, card, Dec 16 19:43 PH):** Inversa runs in the matched negative-capacitance mode. The polarisation leans around the matched point each transition and never fully reverses, with the same steep switching at 0.2 V. INVERSA.md wording aligned. Reliability risk is drift of the C_fe/C_ox match, covered by margin, idle recovery and the Island Sense Mesh ageing monitor.
- **30-year reliability target (Francis, card, Dec 16 19:46 PH):** 30 years at use conditions, floor 20 years, ≤0.1% cumulative failure (3.8 FIT chip-wide; 06E share 1.2 FIT). Margin designed in, idle self-healing, ageing monitors feeding HWTD and the ladders. Fixes: in-poor IGZO channel for 2T0C tiers; Vmin-drift ladder step. Detail: RELIABILITY.md.
- **Aged-island fix (Francis, card, Dec 16 20:05 PH, "Both"):** back-bias re-tune is the first fix, a thin buried bias layer under each island like 04A's dynamic back gate. The Vmin Ladder step-up is the fallback, used only when re-tuning runs out. Detail: RELIABILITY.md fix 0; ELECTRICAL.md §7c.
- **Device-level security, zero-cost items only (Francis go-ahead, Dec 16 20:07 PH):** disturb weak in isolated-node gain cells (IGZO 2T0C, ZAM 06E-M), with the planned scrub and ECC as mitigation; fault-injection detection uses the HWTD telemetry sensors, with no new area; per-island regulators hide each island's current from the pins. Costed items are listed in SECURITY.md under 'Proposed, awaiting Francis'. Detail: SECURITY.md.
- **Soft errors (Francis card pick, Dec 16 20:36 PH):** free fixes everywhere (ECC and scrub on IGZO, ZAM and SRAM; upset counters to HWTD telemetry; NV flops as decided or approved, with their limits stated). Hardened DICE-style latches only at HWTD director state, regulator control and clock/PLL control. Detail: RELIABILITY.md, Soft errors section.
- **Operating range (Francis card, Dec 16 20:42 PH, refined 12:43 UTC):** external environment −55 to 125 °C, auto and space grade, all four nodes. Self-heating limit Tj ≤ 105 °C, enforced by HWTD thermal control. The 30-year life is quoted on the mission profile. Cold: forward bias from the buried bias layer compensates the threshold rise (about 80 mV at −55 °C). Hot: reverse bias plus the Vmin Ladder; the IGZO refresh ladder rises when hot. Detail: ELECTRICAL.md §7d.
- **Voltage rating ladder (Francis-approved card, Dec 17 17:56 UTC):** system input up to 48 V; intermediate rail soft clamp 1.4 V, hard clamp 2.0 V, upstream of the per-island regulators; package survives 5.0 V on any internal rail. Core rails: 0.20 to 0.45 V normal, 0.65 V HWTD emergency ceiling, about 0.9 V hardware-fused absolute max (estimate). Open items in ELECTRICAL.md §7f: the 48 V to 1.4 V stage is not covered by the cited C2VR part, and regulator output clamping is not stated.
- **Current rating ladder (Francis-approved card, Dec 17 18:08 UTC):** minimum step 1 µA; operating peak about 60 A per core as a ceiling; fault survival 220 A per core rail with the island disconnected. HWTD has two levers: delivery side slides the intermediate rail between about 1.0 and 1.4 V; core side picks wide-and-slow or narrow-and-fast for equal watts. Detail: ELECTRICAL.md §7g.
- **ZAM cell access transistor: IGZO (ZAM M1) (Francis, card, Dec 18 12:29 PH):** the ZAM memory cell on 06E-M takes the IGZO access transistor, a vertical IGZO FET over the storage capacitor (OCTRAM-style), in place of the silicon low-leak access device. It stays a 1T1C DRAM cell. Card figures: ZAM hot idle about 7 mW; hot Xeon idle drops from 27–29 to 11–14 mW. **Measurement still needed:** hot retention, meaning IGZO OFF current and capacitor leakage at 85–105 °C. No hot retention figure is used until it exists. Detail: DEC16.md §5; eventide/memory/ZAM-V2-ROUND8.md §4.
- **Vmin Ladder:** hot 0.2 V assist-cell arrays step 0.20, 0.25, 0.30 V per island, chosen by Island Sense Mesh. Large arrays stay on the 0.45 V rail.
- **Heat-Aware Refresh Ladder:** IGZO refresh set by measured temperature; clean Kache lines re-fetched above a threshold.
- **Sensor cost:** Island Sense Mesh sensors are shared with HWTD telemetry (Francis, Dec 16 11:08 UTC). Booked as HWTD telemetry, not ladder overhead. HWTD is not designed here.
- **Retention citation:** above 10³ s single-device at room temperature; Science Advances 2025 array above 100 s at room temperature. The 85 °C figure is unverified.
- Details: LOW-VOLTAGE-0.2V.md (post-lock section).

## Not decided (open)

- **For Francis, V1 conflict (V1 audit, Dec 18): node PPW vs 14A.** "+54%" (hub, Lunar Eclipse, XCD-LED) vs "+48%" (Darkmont, "Node efficiency (06E vs 14A)"). Which figure stands?
- **For Francis, V1 conflict (V1 audit, Dec 18): 2DKR placement.** The hub puts 2DKR on 14A-E; the LPNPU page says it runs "on the same LP Island as the LPE cores and 2DKR tile". Which is canon?

- Family name: withdrawn by the coordinator. Nothing is decided.
- IPC simulation result: not run yet. The gem5 build was restarted on Dec 15 and has not finished.
- Decode width versus scheduler window: V1 says 6-wide decode, and the roster says a 9-wide scheduling window. Both are kept and labelled. Not yet confirmed by Francis.
