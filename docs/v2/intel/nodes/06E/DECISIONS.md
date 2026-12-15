# 06E decisions log

Every decided item for Intel 06E, with who decided it and when. Newest first within each group. "Francis" is Francis Gabriel D. Robledo. Rulings relayed through the coordinator are marked (coordinator).

Scope note: this log records discussion and decisions only. It carries no page structure.

## Canon and framing

- **Headline:** "The world's first node built from the ground up for efficiency," with fine print scoping it to leading-edge nodes. Francis, Dec 15. Coordinator ruling kept the headline with the footnote (ROUND2 §6).
- **Name line:** "0.6 nm-class" is a marketing name only. It is never a length. Coordinator, Dec 15 (ROUND2 §6).
- **Cross-node stacking only:** 06E is not a stacking node. Only the 04A die may sit on a 06E base. Francis, Dec 15 (canon; ROUND2 §7 and README §4.7).
- **Efficiency and IPC first, not clock or density:** Francis, Dec 15.
- **Baseline for the IPC claim:** Darkmont on 18A, not Darkmont on 14A. Coordinator, Dec 15. Panther Lake is on 18A. V1's "14A" mention is wrong and is fixed.

## Numbers

- **Performance per watt:** +54% vs 14A at node level, consistent with −35% power at equal performance (1/(1−0.35) ≈ 1.54). Coordinator, Dec 15.
- **Idle leakage:** −61% vs 14A, quoted as a ratio. Coordinator, Dec 15.
- **Standby leakage:** quoted at 0.30 V and 25 °C, plus an 85 °C figure. Coordinator, Dec 15. The V1 "under 0.3 nA/µm" figure is retired: it is labelled as gate leakage and is 300 pA/µm.
- **IPC:** +22% at equal voltage and frequency, in product voice. Coordinator, Dec 15. Kept under test with gem5 (rIPC budget, ROUND2 §9).
- **Signature cell:** 0.010 µm² per bit, from the 9.2× SRAM model. Coordinator OK, Dec 15 (ROUND2 §3).
- **Energy figure:** published as a curve, not a single point. Francis chose the curve option, Dec 15 (ROUND2 §3).
- **Resonant clock mesh saving:** 9 to 16% of core dynamic power, with the clock share at 25 to 35%. Coordinator, Dec 15 (ROUND2 §10). The coordinator's note gives 25 to 40% as the published range; the 25 to 35% figure is the one to cite.
- **Retention:** flip-flops resume in under 10 µs and hold under 1 µW per always-on island. Derived from V1's sub-µW per-cluster figure, Dec 15.

## Technologies

- **Transistor name:** Inversa (replaces PolarFET). Francis, Dec 15. Renamed in PR 199.
- **Backside power:** PowerDirect, with one lineage line back to PowerVia. Coordinator, Dec 15. V1's "PowerVia 1.5" is retired on 06E.
- **Family name:** FinFlex is dropped, since it is TSMC's name. Coordinator, Dec 15. No replacement name is decided.
- **Efficiency cells:** replace "Turbo Cells". Coordinator, Dec 15 (ROUND2 §7).
- **High-NA EUV:** at parity with 14A. Coordinator, Dec 15 (ROUND2 §7).
- **Retention flip-flops and cold-state registers:** both kept. They are different structures (sequential logic state versus register arrays), and each row cross-references the other. Coordinator, Dec 15 (PR 206).
- **Resonant clock mesh:** tuned for the Lunar Eclipse core's moderate clock range, with per-cluster gating. Francis, Dec 15 (PR 206).
- **Rows for 2DKR and BionzXR:** added. Coordinator, Dec 15.
- **Certifications:** the set is JEDEC JESD47, AEC-Q100, ENERGY STAR and EPEAT, and Intel Evo. Coordinator, Dec 15. ENERGY STAR and EPEAT wording: "ENERGY STAR certified" with no limit quoted, and "designed for EPEAT Gold" with no tier numbers (coordinator, Dec 15, PR 212).
- **Lunar Eclipse core spec:** max turbo 5.0 GHz, matching the top flagship SKU. Coordinator, Dec 15.

## Not decided (open)

- **Stillwater family name:** withdrawn by the coordinator. Nothing is decided.
- **rIPC line (e), wide structures at same power:** counted as node-enabled. Coordinator, Dec 15. Line (f), single-cycle wakeup-select, added. Coordinator, Dec 15.
- **IPC simulation result:** not run yet. The gem5 build was restarted on Dec 15 and has not finished.
- **Decode width versus scheduler window:** V1 says 6-wide decode, and the roster says a 9-wide scheduling window. Both are kept and labelled. Not yet confirmed by Francis.
