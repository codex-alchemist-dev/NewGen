# PolarFET (negative-capacitance nanosheet for 06E)

Label: **S**. Name: "PolarFET" (coordinator proposal, pending Francis's OK). Dec 15 2026.

## What it is
A GAA nanosheet with a ferroelectric HfZrO layer in the gate stack. The ferroelectric polarization in the gate adds a negative capacitance in series with the gate oxide. That amplifies the gate voltage at the channel, so the transistor switches more steeply than the 60 mV/dec limit of a plain MOSFET. Target: full switching at about 0.3–0.4 V (coordinator), while keeping drive current for IPC.

## Precedent (G unless marked)
- **Theory:** Salahuddin and Datta proposed negative capacitance as a route below the 60 mV/dec limit (2008).
- **Ferroelectric HZO in production:** HfZrO is in FeRAM and FeFET products, so the material and its process are real (G).
- **Demos:** NC-FinFET and GAA demonstrations with sub-60 mV/dec swing exist in the lab (G for the demo, not production).
- **Open:** hysteresis-free operation at production, capacitance matching between the ferroelectric and the oxide.

## What it buys (06E)
- **Vdd and energy.** Dynamic energy scales with V². Switching at 0.3–0.4 V instead of a higher supply cuts switching energy by the square of the ratio. This is the route to the efficiency point on the energy curve (README section 3, 0.65 × 04A per switch).
- **rIPC.** At a low Vdd, more FO4 fit in each cycle, which is the IPC-focused route (ROUND2 section 9, lines a, b, c, e, f). The PolarFET is one way to keep drive current at that Vdd.
- **Density.** Not a density claim. The device is a transistor change; SRAM density stays with the signature cell.

## Risks, and what must be true
1. **Hysteresis.** A ferroelectric can switch with memory. It must be hysteresis-free at the operating frequency. Must be true: a measured hysteresis window below the logic margin at 0.3–0.4 V.
2. **Capacitance matching.** The negative capacitance must match the oxide capacitance across the operating range. A mismatch gives overshoot or a hysteresis loop. Must be true: a matching window across temperature and process spread.
3. **Frequency response.** The ferroelectric switches on its own time constant. Must be true: the switching time fits the target clock.
4. **Ferroelectric fatigue.** Repeated switching degrades the layer. Must be true: endurance over the product life at the switching rate of logic (far above FeRAM rates).
5. **Integration.** The layer must survive the GAA stack and the backside power process (PowerDirect, row 6 in TECH-STACK.md).

## Status
S. No 06E-specific measurement exists. The V2 page should show the PolarFET as the transistor of record only after rows 1–5 are measured or modelled.
