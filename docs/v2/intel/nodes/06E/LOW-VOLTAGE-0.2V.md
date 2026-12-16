# 06E at 0.2 V: what operation needs

Scope: the 0.2 V Inversa floor (DEC16.md, call 1). Docs only. Every item below is a requirement to check, not a result.

## Energy
- Energy per switch scales with V². 06E at 0.2 V is 36% below 04A at 0.25 V, and 67% below 04A at V1's 0.35 V minimum.

## Transistor
- **Inversa gain at 0.2 V:** not shown in the repo. The 0.3 to 0.4 V full swing was the earlier figure, and it needs its own measurement or model run at 0.2 V.
- **Subthreshold leakage:** lower drain bias should lower leakage, so standby at 0.2 V is expected to be better than at 0.30 V. Needs the number.
- **Standby Ioff:** ≤1 pA/µm at 0.30 V and 25 °C is the stated figure. A 0.2 V figure has to be added, along with 85 °C.

## SRAM
- **Signature cell at 0.2 V:** the large arrays hold on the rail, and the small hot arrays hold through Inversa assist (see below). This is the largest open risk. Precedent: 3 nm nanosheet SRAM with a 0.45 V cell supply, and assists (IEEE OJSSCS, Jan 2025). 0.2 V is well below that.
- **Retention:** the retention flip-flops and Vault Ferro write at 0.2 V needs a switching check.

## Timing
- **Frequency curve:** the 4.8 GHz V1 turbo cannot be reached at 0.2 V. A frequency-voltage curve from 0.2 V to the turbo point is needed.
- **Timing margin:** Edge Verify (TECH-PROPOSALS entry 2) is designed for near-threshold error detection. It is the proposed mechanism for this margin. Its replay cost is the open item there.

## Clocks and power delivery
- **Resonant clock mesh:** the mesh works at lower voltage, but the recovery figure (9 to 16%) is a 0.30 V-era estimate, so it needs re-running at 0.2 V.
- **On-die regulator per island:** must hold 0.2 V with its own loss figure.

## SRAM at 0.2 V: decided (Francis, card, Dec 16)
- **Assist cells:** small, hot arrays (L0, register files and similar) get Inversa read and write assist. They run down to 0.2 V with logic as a per-island target, set by the Vmin Ladder below, not as a cell-level promise.
- **Separate rail:** the large arrays sit on a dynamic rail that parks around 0.45 V and scales with load.
- **Both rails are fully dynamic.** The rail-to-logic level shifting is the new cost.
- **Closed (Dec 16, pending a layout):** the cells are fixed as two stated sizes. See section below.

## Post-lock change: Vmin Ladder and Heat-Aware Refresh Ladder (Francis, card, Dec 16 19:08 PH)

Approved on a card by Francis after the 06E lock. Logged in DECISIONS.md and FRANCIS-DECISIONS.md.

- **Vmin Ladder.** Hot arrays on the 0.2 V assist cells step through 0.20, 0.25 and 0.30 V per island. Island Sense Mesh's variation sensors choose the step. Large arrays stay on the 0.45 V rail as decided. 0.2 V becomes a per-island target, not a cell-level promise.
- **Gate (internal):** a Monte Carlo Vmin run at ±3σ on the 06E corners, with the assist cell, before any page states 0.2 V for SRAM.
- **Heat-Aware Refresh Ladder.** The IGZO refresh interval is set from measured temperature. Clean Kache lines are dropped and re-fetched above a threshold. Dirty lines get a shorter refresh. Cross-reference: the overnight temperature-binned refresh and correcting scrub (tile-tech research).
- **Sensor cost (shared with HWTD telemetry, Francis Dec 16 11:08 UTC):** the Island Sense Mesh sensors that feed both ladders also feed HWTD. Francis wants dense sensing everywhere for HWTD regardless, so the sensor cost is booked as shared HWTD telemetry, not as ladder overhead. Cross-reference for the future HWTD topic. HWTD is not designed here.
- **Gate (internal):** a retention measurement at 85 to 105 °C must exist before any hot retention figure is used.
- **Retention figures for citation.** (a) imec IGZO 2T0C single device: above 10³ s at room temperature. (b) Science Advances, May 2025 (DOI 10.1126/sciadv.adu4323): an 8×8 3D-stacked IGZO 2T0C array, 3-bit, above 100 s at room temperature, about 3% attenuation, gate lengths 270 nm (read) and 180 nm (write). (c) An 85 °C figure from an optimized-IGZO abstract (10 ks at RT, 7 ks at 85 °C) is **unverified**: the paper could not be opened, so it is not cited as fact.

## SRAM cell sizes (closed, pending a layout)

Two cells, both stated (Francis, card, Dec 16):

| Cell | Use | Rail | Area | Density | Basis |
|---|---|---|---|---|---|
| Signature cell | Large arrays | 0.45 V dynamic rail | 0.010 µm² per bit (planning number 0.0102 to 0.0105 µm² with per-column assist) | about 9.2× vs 04A model | ROUND2 §3 model; per-column assist estimate by device count |
| Assist cell (8T-style) | Small hot arrays (L0, register files) | 0.2 V per-island target (Vmin Ladder) with logic | about 0.013 to 0.014 µm² per bit | about 6.6× to 7.1× | 6T plus two devices, about +33% devices, about +30% to +40% area |

- The signature cell's 0.010 µm² is the density figure from the 9.2× model. The assist figure is an estimate by device count. The numbers are pending a layout.
- Density against the 3.5× fallback: the assist cell still sits above it.

## Open
- The four items above need numbers. None of them has one yet.
- The IPC claim (+22%) is at equal voltage and frequency. Its operating point needs to be stated.
