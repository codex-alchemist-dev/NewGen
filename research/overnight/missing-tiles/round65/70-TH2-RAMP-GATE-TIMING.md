# Round 65: does TH2's ramp gate fit inside the 1 s full-2 kW canon?

This is research only, and everything here is proposed. The script is `ramp_gate.py` and its output is in `.out`. It answers round 61's open point.

## Model (assumptions A)
- **Laptop side:** the pad skin is Cu, 300 cm² × 0.5 mm, about 52 J/K. This follows the coordinator's thin-skin thermal-gate design.
- **Dock side:** the canon VC-fin plate is held at T_v 37.5 °C behind 0.0008 K/W.
- **Contact:** nominal resistance is 0.0023 K/W (the r61 chain). The contact time constant is ~119 ms nominally and ~286 ms at 2.4×.
- **Sensors:** one RTD on each side of the contact, 0.05 K rms noise, read at 1 kHz. The dock-side reading reaches the HWTD over the dock link (A, <10 ms).
- **Power:** known from regulator telemetry to ±1 %.
- **Estimator:** contact R = ΔT / (P − C·dT/dt) over a sliding 20 ms window, smoothed. It accounts for the heat stored in the skin while it is still warming, so it works **during** the ramp without waiting for steady state.

## Results (1 s ramp, 176 W → 2 kW)
| True R | Linear ramp | Three steps (500 / 1,000 / 2,000 W) |
|---|---|---|
| 1.0× | No abort, estimate 1.01× | No abort |
| 1.5× | No abort, estimate 1.47× | No abort |
| 2.4× (abort line) | Abort at 459 ms, at ~1,000 W | Abort at 409 ms, at 1,000 W |
| 3.0× | Abort at 346 ms, at ~800 W | Abort at 385 ms, at 1,000 W |
| 4.0× | Abort at 286 ms, at ~700 W | Abort at 164 ms, at 500 W |

Over 100 noise seeds on the linear ramp:
- 1.0×: 0 false aborts.
- 2.0×: 11 aborts, because 2.0× sits close to the 2.4× line.
- 2.6×: 100 aborts.

## Answer
**It fits.** A **linear ramp with a live estimator** checks the contact inside Francis's 1 s canon. A bad contact is caught at 0.3-0.46 s, while the package is still at 0.7-1.0 kW, well before 2 kW. Separate settle-and-measure steps are not needed. A good contact reaches 2 kW at 1.0 s with no penalty.

## Proposed
- The HWTD ramps linearly from 176 W to 2 kW over 1 s, while TH2 runs the transient estimator.
- An abort means: hold at the current power, flag the dock in the OS, and allow a re-seat. It is not a hard failure.
- The two abort lines stay as in round 61: 2.4× with A4 on package, 3.2× without.

## Trade-off up front
- The estimator needs the dock-side temperature in the HWTD within ~10 ms. That makes the dock link carry one sensor value per millisecond, which is trivial in bandwidth but must be in the dock protocol.
- Contacts that are only slightly degraded (~2×) sometimes abort, at 11 %. That costs a re-seat, never heat.
- This lumped model ignores lateral non-uniformity across the 300 cm² pad. A partial-contact fault, such as a tilted dock, would need ≥4 sensor pairs across the pad (A). That remains open.


**Update (round 67):** real RTD noise at 1 kHz is ~0.1 K, not 0.05 K. Use a 50 ms estimator window: 0/100 false aborts at nominal, 7/100 at 2×, and a 2.4× fault aborts at 425 ms, at ~950 W. See `round67/`.
