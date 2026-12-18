# 04A V2: where it stands (Dec 17 2026, evening)

The node has been locked since Dec 16, 20:48 PH. Nothing below changes a locked item. Section 2 lists what is waiting for Francis.

## 1. Decided

- **Hero:** "The world's first process node below half a nanometre." (DECISION.md, HEADLINES.md)
- **Device:** RibbonFET 3 (2D CFET: MoS₂ n over WSe₂ p, three sheets) with a Dirac-source steep slope, Sb contacts and a contact gate. Supporting figures: 85x logic and 0.08 energy per op versus 22 nm. (CFET-2D.md, TECH-ROSTER.md)
- **Voltage:** 0.25 V floor with a Vmin ladder at 0.25, 0.30 and 0.35 V. Dual-Vt (LVT about 0.15 V, HVT about 0.24 V, the latter meeting 1 pA/µm), plus a dynamic back gate capped at a 0.3 V swing. (ELECTRICAL.md)
- **Power delivery:** a regulator under each island, thick backside rails, and fine steps of 1–2 mV, 10 mA slices and a 1 MHz clock.
- **Ratings (Dec 17):**
  - Voltage: 48 V system input, 5.0 V package survival, 1.4 V soft and 2.0 V hard clamps on the intermediate rail, 04A core at 0.25–0.5 V (0.7 V emergency, 1.0 V fused).
  - Current: 1 µA step, about 60 A operating peak per core, 220 A fault survival.
- **Operating range:** self-heating capped at Tj ≤105 °C by HWTD, working across −55 to 125 °C external, with a cold-start rule. (ELECTRICAL.md)
- **Reliability:** 30-year design point at ≤0.1% failures (1.2 FIT for 04A). This rests on idle self-healing, ageing monitors and soft-error handling (ECC, scrub, upset counters, DICE latches at choke points only). There are no spare islands. (RELIABILITY.md)
- **Security:** zero-cost items only: fault detection at 0.25 V, and a side-channel benefit from the regulators. (SECURITY.md)

## 2. REJECTED by Francis, Dec 18 (kept for the record in ELECTRICAL.md and SECURITY.md)

1. **V/f transitions:** voltage leads frequency on the way up and frequency drops first on the way down. Slope is about 10 MHz/mV. Droop detectors with clock stretch.
2. **Unplanned droop ≤5 mV:** 2 µF per core, met by a deep-trench pool of 1.5–4 µF per core, plus on-package capacitors and predictive stretch.
3. **di/dt limiter:** 0.5 A/ns per core. A cold 60 A burst becomes a ramp of at least 120 ns, with about 0.25 mV of droop.
4. **Whole-rail capacitance:** a deep-trench lower bound of 1.5–4 µF per core. The on-package capacitors are not yet sized.
5. **Power-gate loop inductance** (Thread Director): about 0.03–0.4 pH per domain, against a 33 pH bound.
6. **Island power-switch open time** (Thread Director): about 0.1–0.3 ns. The 5 mV L·di/dt bound sets the ramp: 2.4 ns at 0.4 pH.
7. **Security:** dedicated per-island fault sensors. These cost area, so they are parked.

## 3. Open, needs data rather than a decision

- C_q near threshold, which sets the real back-gate swing.
- Measured Vt and α for a 3-sheet 2D stack.
- Per-island regulator load response of about 1 ns (unmeasured). The droop and di/dt results depend on it.
- On-package capacitor value, the 48 V converter topology, and the clamp response time.
- Whether HWTD pre-announces every wake.
- Header linear-region Ron and gate capacitance per µm.
- Reliability inputs: the 2D drift time constant, the idle-recovery effect, and electromigration in vias and narrow M0.
