# Klangkerne V2 · Round 13 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides. This round applies rules Francis has **already decided** (FRANCIS-DECISIONS.md) to Klangkerne's own blocks, the analog parts most of all. It adds no new rule.

**Decided rules used (quoted or summarised from FRANCIS-DECISIONS.md):**
- 30 years at use conditions, floor 20, ≤0.1% cumulative, about 3.8 FIT chip-wide, **14A-E share 0.8 FIT**. Nothing may cost performance, efficiency or meaningful area. Margin, idle self-healing and ageing monitors feed HWTD.
- "Regulator phases N+1 on every per-island regulator; a twin reference-clock PLL."
- "ECC and scrub on … SRAM memories; upset counters report to HWTD telemetry." "Hardened latches (DICE-style) only at HWTD director state, regulator control and clock/PLL control."
- "Self-heating limit Tj ≤ 105 °C, enforced by HWTD thermal control. External environment can drive the junction across −55 °C to 125 °C … every node must work across that range."

---

## 1. Output specs across −55 °C to 125 °C

The 130 dB headline is set by thermal noise (rounds 3–4). Thermal noise power scales with absolute temperature T.

| Junction | Noise change vs 25 °C | Design point (135.6 dB at 25 °C) | Headline 130 dB held? |
|---|---|---|---|
| −55 °C (218 K) | −1.4 dB | ≈137.0 dB | yes |
| 105 °C (Tj cap, 378 K) | +1.0 dB | ≈134.6 dB | yes |
| 125 °C (external hot end, 398 K) | +1.3 dB | ≈134.3 dB | yes |

The 5.6 dB margin between the design point and the headline covers the whole range. **No runtime derating is needed.**

Other temperature effects:
- **Offset and 1/f drift:** handled by the auto-zeroed front end and the per-channel auto-zeroed reference (round 4). Auto-zero follows temperature by construction.
- **Gain:** the capacitive feedback divider (round 4) uses matched on-die capacitors. Their ratio, not their absolute value, sets gain, so the tempco largely cancels. Left–right match stays well inside the round 5 crosstalk and imaging budgets (estimate).
- **THD+N at 20 kHz (round 5: ≤−105 dB):** the driver bias tracks temperature through the round 4 volume-tracking bias loop. To be checked at the corners in simulation; flagged as a must-come-true.
- **Cold start at −55 °C:** the class-G charge pump and the audio PLL must start and lock at −55 °C. Both are standard requirements in automotive-grade parts.

## 2. Choke points: twins and N+1 (decided rules applied)

| Klangkerne block | Choke point? | Decided rule applied | Cost |
|---|---|---|---|
| Audio PLL (K12 clock master) | Yes: one failure silences all audio | **Twin PLL**, the second unpowered until HWTD fences the first on real failure. Locks within ~tens of µs (estimate); one audio block is 2.67 ms, so at most one block is muted | <0.01 mm² (estimate); 0 runtime power |
| Class-G charge pump (K10) | Yes: it powers the whole analog output | **N+1 phases**, as for every per-island regulator | one extra phase; 0 runtime cost while the main phases are healthy |
| Analog front end, left and right | Not a single choke point: each channel is separate | Margin only. No spare channel (no spare cores rule) | 0 |
| Stream Lane, Klang Cores | No: HWTD moves jobs between cores (K1) | Fence a failed core on real failure. The other cores take the job | 0 |

## 3. Soft errors in audio memory

An upset in a filter coefficient is audible: a click, or a wrong EQ until the next reload. Decided handling, applied:
- **ECC with scrub** on coefficient memory (HRTF set, Hallraum profiles, Tiefton and K19 banks, K4 IRs) and on Klang Core memories. Most coefficient memory is read-only between loads, so scrubbing is a background read. An uncorrectable word triggers a reload from ZAM (V1: HRTF in under 0.2 ms). Upset counters go to HWTD telemetry.
- **DICE-style latches** only at the class-G pump control and the audio PLL control. Those count as regulator control and clock/PLL control under the decided rule.
- **Audio delay lines (FDN, IR history):** a flipped bit causes one short, decaying artefact and no lasting state. Parity only, with no correction, consistent with "nothing that costs meaningful area" (estimate; for coordinator check).
- **Cost:** ECC is the standard 8 check bits per 64 data bits (12.5%) on the coefficient SRAM. This is the decided "free fix", not a new area item.

## 4. Wear in the output stage over 30 years

- **Electromigration.** 200 mW into 32 Ω is 79 mA rms, 112 mA peak per channel. The output devices, metal and package bumps are sized for that current at 105 °C over 30 years by Black's equation. Plan: two bumps per output pin, and wide metal on the output path (estimate; bump current limits belong to the 14A-E and packaging threads).
- **Device ageing (NBTI/HCI) in the analog front end:** shows up as offset and gain drift. Auto-zero removes offset; gain drift is measured by the calibration below.
- **Ageing monitor at zero runtime cost:** during idle, Klangkerne runs a self-calibration. A loop-back from DAC to the line-in ADC (K24) measures noise floor, THD and gain per channel. It reports to HWTD as ageing telemetry, the same pattern as the decided "ageing monitors feeding HWTD". It runs only when nothing is addressed (in Trickle or idle, and never while audio plays).
- **Idle self-healing:** where the 14A-E notes allow recovery anneals or bias relaxation during idle, the analog stage takes part like any other island. No Klangkerne-specific mechanism is proposed.

## 5. FIT share inside 14A-E's 0.8 FIT
Klangkerne is one of several 14A-E tiles. The planning split is for the coordinator to set across tiles. Klangkerne's analog output (front end, drivers, pump) is the part most exposed to wear, through current density. With the twin PLL, the N+1 pump and the electromigration sizing above, no single Klangkerne failure stops audio for longer than one block. Proposed planning allocation: **≤0.1 FIT for Klangkerne** (estimate, about 12% of 14A-E's 0.8 FIT, for coordinator check).

## 6. Must come true
- THD+N and bias stability at the −55 °C and 125 °C corners (simulation).
- Package bump current limits for 112 mA peak per output pin at 105 °C over 30 years (packaging thread).
- The twin PLL can share the reference input with the chip-wide twin reference-clock PLL (decided). The two should be one design, not two.
