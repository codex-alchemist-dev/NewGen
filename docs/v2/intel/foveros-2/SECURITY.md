# FOveros 2.0: device-level security notes (Dec 16)

Status: go-ahead from Francis (Dec 16, 20:07 PH, relayed by the coordinator), limited to items with zero cost to performance, efficiency or area. Logged as DECISIONS N8 and in eventide/FRANCIS-DECISIONS.md. Nothing else in the FOveros 2.0 design changes.

## 1. Optical tapping

- Light stays confined in on-package waveguides. The fabric carries no signal outside the package except through the fibre attach.
- The receiver is a coherent 16-QAM self-homodyne design (DECISIONS N5). Its local-oscillator line comes from the same on-package comb, so decoding needs that phase reference. A passive tap on a waveguide sees amplitude and phase mixed with no reference, so it gets no clean constellation.
- No new hardware.

Limits (not checked):
- The argument covers on-package waveguides. The off-package fibre attach is not analysed here. The LO line stays on-package, so an exit fibre needs its own check.
- Data leaving the package: V1 lists TME-MK on SKU pages. TME-MK is memory encryption. V1 does not state that it covers the photonic link, so the coordinator's reading that it covers data leaving the package is an assumption until V1 says so.
- No tap-detection or link-security precedent has been read.

## 2. Tamper sensing

- The receivers' existing power and BER monitors already report to HWTD (sensing is shared telemetry; see the Dec 16 19:08 PH note in FRANCIS-DECISIONS).
- A tap shows as a sudden loss or BER rise. HWTD raises an alert to the security tile.
- No new hardware. The alert logic is firmware on existing telemetry.

Limits (not checked):
- The size of a passive tap's loss, and whether it sits above the normal drift of the monitors, is not measured.
- Thresholds are not set.

## REJECTED (Dec 18, not Francis's pick; not added)

These would need area or cost, so they are not part of this change:
- A dedicated tap-detect photodiode per waveguide, to get a sharper signal than the shared monitors give.
- Continuous phase-reference checks on the LO line, which need extra detection circuitry.
- Link encryption over the photonic fabric, if V1's TME-MK reading turns out not to cover it.
