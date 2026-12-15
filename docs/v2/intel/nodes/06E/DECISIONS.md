# 06E decisions log

Decided items for Intel 06E, with who decided and when. "Francis" is Francis Gabriel D. Robledo. Items relayed from the coordinator are marked (coordinator).

Scope note: this log records discussion and decisions only. It carries no page structure.

## Decided by Francis

- **Headline:** "The world's first node built from the ground up for efficiency," with fine print scoping it to leading-edge nodes. Francis, Dec 15.
- **Efficiency and IPC first, not clock or density:** Francis, Dec 15.
- **Cross-node stacking only:** 06E is not a stacking node. Only the 04A die may sit on a 06E base. Francis, Dec 15 (canon; README §4.7).
- **Transistor name:** Inversa, replacing PolarFET. Francis, Dec 15. Renamed in PR 199.
- **Resonant clock mesh:** tuned for the Lunar Eclipse core's moderate clock range, with per-cluster gating. Francis, Dec 15 (PR 206).
- **Energy figure:** published as a curve, not a single point. Francis chose this option, Dec 15 (ROUND2 §3).
- **Efficiency cells:** replace "Turbo Cells". Francis's ruling, carried in the coordinator's round 2 rulings, Dec 15 (ROUND2 §7).
- **High-NA EUV:** at parity with 14A. Same source as above, Dec 15 (ROUND2 §7).
- **Cross-node Foveros base:** 06E is the SRAM base under another node's logic. Francis, Dec 15 (roster).

## Decided by the coordinator (relayed to this thread)

- **Retention flip-flops and cold-state registers:** both kept, cross-referenced. They are different structures (sequential logic state versus register arrays). Coordinator, Dec 15 (PR 206).
- **Rows for 2DKR and BionzXR:** added to the roster. Coordinator, Dec 15.
- **Clock share for the resonant mesh estimate:** 25 to 35%. Coordinator, Dec 15 (ROUND2 §10).
- **Headline fine print and round 2 rulings:** coordinator, Dec 15 (ROUND2 §6).
- **Carry-over rulings from 14A-E:** coordinator, Dec 15 (ROUND2 §7).
- **rIPC budget lines:** line (e), wide structures at same power, counted as node-enabled; line (f), single-cycle wakeup-select, added. Coordinator, Dec 15 (ROUND2 §9).
- **Signature cell at 9.2× SRAM model:** coordinator OK, Dec 15 (ROUND2 §3).

## Proposed by coordinator, awaiting Francis

These came out of the page-plan round. None of them is decided until Francis confirms.

- Panther Lake IPC baseline: Darkmont on 18A, not 14A. Replaces V1's "14A" mention.
- Backside power named PowerDirect, with one lineage line back to PowerVia. Replaces V1's "PowerVia 1.5" name on 06E.
- FinFlex dropped as a name, since it is TSMC's.
- Performance per watt: +54% vs 14A at node level, consistent with −35% power at equal performance.
- Idle leakage: −61% vs 14A, quoted as a ratio.
- Standby leakage quoted at 0.30 V and 25 °C, plus an 85 °C figure. V1's "under 0.3 nA/µm" is restated in pA/µm at stated conditions (the V1 value equals 300 pA/µm).
- IPC: +22% at equal voltage and frequency, in product voice. The gem5 test continues in internal notes.
- Lunar Eclipse core spec: max turbo 5.0 GHz, matching the top flagship SKU.
- Retention: flip-flops resume in under 10 µs and hold under 1 µW per always-on island.
- Certifications: JEDEC JESD47, AEC-Q100, ENERGY STAR and EPEAT, and Intel Evo. ENERGY STAR wording: "ENERGY STAR certified," with no limit quoted. EPEAT wording: "designed for EPEAT Gold," with no tier numbers.

## Not decided (open)

- Family name: withdrawn by the coordinator. Nothing is decided.
- IPC simulation result: not run yet. The gem5 build was restarted on Dec 15 and has not finished.
- Decode width versus scheduler window: V1 says 6-wide decode, and the roster says a 9-wide scheduling window. Both are kept and labelled. Not yet confirmed by Francis.
