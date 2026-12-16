# Round 12: thermal and mechanical sensing (all proposed)

This is research only, not V2. Francis decides every item. The numbers come from `thermal_model.py` / `.out`. **A** marks my assumption; **G** marks a public, V1 or fp.py figure.

## What V1 already says (verbatim)

**On-die sensors and Thread Director**
- All 107 SKUs: "🌡️ Thermal Monitoring Technologies — Per-core and per-tile digital thermal sensors feeding Thread Director's burst and throttle decisions."
- Thread Director page:
  - The diagram has a "Thermal Monitor Mesh" input.
  - Spec table: "Thermal Monitoring Per-Core Real-Time".
  - "Query per-core thermal headroom and the active AFFINITY™ contract … the check costs nanoseconds".
  - "Near the thermal ceiling, arbitration turns conservative before throttling can happen."
- Solar Eclipse: a wider front-end reduces "the thermal time-integral … without accumulating a thermal debt that would force throttling".

**Cooling, noise and acoustics**
- Darkmont: "thermal silence … no fan activation, no thermal throttling, no audible noise whatsoever".
- SKU cooling lines: "Active laptop cooling, fans audible", "Phone vapor chamber, throttles under sustained load", "T Junction Max 105°C".
- GNA use cases include "acoustic context".

**Already in this research:** A3 (silicon lifecycle / margin monitors) covers droop and aging sensors, so they are not re-proposed here.

**Zero V1 hits** (all page text + 107 SKUs): liquid metal / TIM, heat pipe, skin temperature, fan control or dBA targets, current/power sensors, sensor grid or density, drop / free-fall / hinge sensors.

## Coverage and proposals

| Item | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| **On-die thermal sensor network** | Per-core + per-tile DTS, Thermal Monitor Mesh, ns-scale headroom checks | **Covered** | **TH1. Virtual hotspot sensors** (an addition to V1's mesh). A thermal RC model per tile runs in the HWTD and predicts temperature *between* physical sensors from per-unit activity. At ~2 °C/mm lateral gradient and ~3 mm sensor pitch, a real sensor can miss the peak by ~3 °C; at 4 °C/mm by ~6 °C (A). Recovering ~2-3 °C of guardband is worth ~1-2 % clock at the Tj limit (A). **If tiers stack** (V2 direction: 2-tier E1080, Kache tiers), every buried tier needs its own sensors, because a top-tier sensor can't see the tier under it. Every family. |
| **TIM / vapor-chamber / dock health** | None | **Gap** | **TH2. Online thermal-path resistance**, measured with the sensors V1 already has. Each power step ΔP gives R = ΔT/ΔP. A 50 W step resolves a laptop Tj→ambient path to ~1 % of R, and a liquid-metal TIM layer (~0.02 K/W) to ~10 % (A: 0.1 °C DTS). That is enough to catch LM pump-out or VC dry-out early, and to retune AFFINITY before the user feels it. Averaging 25 steps improves it 5×. **Dock use:** on docking, the ramp from 176 W to 2 kW measures the dock's contact resistance on the way up (a 500 W step resolves 0.008 K/W to ~2.5 %). The HWTD holds the ramp if the coupling is poor, which fits the V2 thermal-gate pad's "<1 s to full power" rule. Every family; dock SKUs first. |
| **Skin temperature** | None (V1 says "Phone vapor chamber, throttles") | **Gap** | **TH3. Skin-temperature AFFINITY limit.** Chassis thermistors enter through the **A2 sensor front-end**. The HWTD caps power against touch-temperature limits (IEC 62368-1 TS1 class), not only Tj. This makes round 7's PH3 predictive skin throttle (~5 W sustainable at 45 °C skin) and round 11's PW3 charge-aware budget measurable instead of modelled. Phones, tablets, laptops. |
| **Fan and acoustic control** | "fans audible" vs LPE "thermal silence"; GNA "acoustic context" | **Partial** | **TH4. Ambient-masked fan control.** GNA's acoustic-context model estimates the room's noise floor, and the fan may run up to just below it. Fan sound power scales ~50·log10(rpm) (fan affinity, G). So +10 dB of allowance in a 40 dBA room versus a fixed 30 dBA cap gives ×1.58 rpm, +58 % airflow and ~+45 % heat removal (A: ∝ airflow^0.8). Add a dBA budget per AFFINITY profile, plus predictive pre-spin from the HWTD's load forecast. Pre-spin barely helps temperature (a ~45 s sink time constant, A), so its value is acoustic: slow ramps instead of surges. Laptops, Xeon. |
| **Current / power telemetry** | PMIC "pre-programmed from predicted load"; no measured-power path named | **Partial** | Fold into **PW5/PH5** (round 11/7): per-rail current sense feeding the brownout loop and TH2's ΔP. No new tile. |
| **Mechanical sensors** | None. Atom Ultra family page names a "P7 (foldable)" | **Gap (small)** | **TH5. Hinge-angle + free-fall inputs on the A2 front-end.** Hinge angle drives foldable display/AFFINITY state. Free-fall parks storage writes and the haptic engine (AUD3). No new silicon beyond A2. Foldables and phones. |

## Short read

- **V1 already has the on-die sensor network**, so it is not re-proposed. TH1 only adds model-based "virtual sensors" between the physical ones, and per-tier sensors if stacking stays in V2.
- **The biggest real gap is TH2.** Nothing in V1 watches the thermal path itself (TIM, VC, dock contact). The sensors V1 already has can measure it from ordinary power steps, and the same method gates the 2 kW dock ramp.
- **The most inventive item is TH4.** It uses GNA's existing "acoustic context" to let the fan hide under room noise, which gives up to ~45 % more cooling in a normal room while the fan stays masked by the room (A).
- **Area:** TH1, TH2 and TH4 are HWTD/GNA firmware plus tiny logic. TH3 and TH5 ride the A2 front-end. No new tile.

> **Update (round 109):** The core idea is prior art (HP US 11,720,154 B2, 2019, and older patents), so TH4 is grounded but no longer "the most inventive". With a 3-6 dB tonality margin, the 40 dBA gain is +16-29 %, not +45 %. Also needs a fan-aware noise estimate. See round109/114.
