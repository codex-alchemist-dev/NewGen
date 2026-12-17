# IPU fibre-dock: camera-side transmitter ledger (round 3) · PROPOSED

Status: PROPOSED. Companion to IP-8 in `README.md`. Covers the camera-side transmitter that IP-8 did not price. The IPU-side receiver and serialiser are in IP-8; the comb light is a dock-side source.

## Scope and assumptions

- Stream: 201 MP, 30 fps. 16-bit packed = 96.5 Gbps; 12-bit packed = 72.4 Gbps (IP-8).
- Lane: one 200 Gb/s wavelength, 16-QAM, same format as IP-8 (DECISIONS N5, P4).
- The camera has no 04A logic stage, so the driverless segmented drive from the IPU side does not apply here. The camera-side modulator needs a conventional driver.
- Light: the camera side has no fabric comb. Two sources are priced: (A) dock-side comb light sent down the dock fibre, the camera modulates and returns it; (B) a camera-side laser. Option B has no sourced energy figure in the docs and is left open.
- Serialiser: the ledger serialiser line, read as pJ (coordinator ruling, Dec 17). Best electrical short-reach anchor 0.3 pJ/bit used as the low bracket.

## Camera-side transmitter, per bit (sourced where marked)

| Line | Value | Source |
|---|---|---|
| Modulator and driver, measured silicon IQ 16-QAM | 10 fJ/bit | arXiv 2509.20584 abstract; includes a conventional driver (LEDGER.md) |
| Serialiser, ledger line read as pJ | 2.4 pJ/bit | LEDGER.md, 200 G column |
| Serialiser, best short-reach electrical anchor | 0.3 pJ/bit | Coordinator ruling (Dec 17), 0.1–0.3 pJ/bit range; low bracket |
| Laser (option A, dock comb) | 0 on camera side | Light supplied from dock |

## Camera-side power at ingest rate

| Line | 16-bit, 96.5 Gbps | 12-bit, 72.4 Gbps |
|---|---|---|
| Modulator + driver (10 fJ/bit) | 0.97 mW | 0.72 mW |
| Serialiser at 2.4 pJ/bit | 0.23 W | 0.17 W |
| Serialiser at 0.3 pJ/bit | 0.03 W | 0.02 W |
| **Camera Tx, 2.4 pJ serialiser** | **0.23 W** | **0.18 W** |
| **Camera Tx, 0.3 pJ serialiser** | **0.03 W** | **0.02 W** |

## Full link (IPU Rx from IP-8, shared fabric comb, plus camera Tx)

| Case | 16-bit | 12-bit |
|---|---|---|
| IPU side (IP-8, pJ reading) | 0.27 W | 0.20 W |
| Camera Tx, 2.4 pJ | 0.23 W | 0.18 W |
| Camera Tx, 0.3 pJ | 0.03 W | 0.02 W |
| **Link, excluding dock comb, 2.4 pJ camera** | **0.50 W** | **0.38 W** |
| **Link, excluding dock comb, 0.3 pJ camera** | **0.30 W** | **0.22 W** |

## Dock comb (option A): where the big number is

- The dock comb is outside the package, so it cannot use the fabric comb. It is a dedicated comb pair at the dock: 2 × 0.4 W = 0.8 W (ledger ceiling per comb, assumed to carry over to a dock comb).
- With the dock comb: 16-bit link 1.30 W (2.4 pJ) or 1.10 W (0.3 pJ); 12-bit 1.18 W or 1.02 W.
- Upper bracket (both dock combs at 1.3 W): add 1.8 W more, giving 3.1 W (16-bit, 2.4 pJ).
- The 0.4 W per comb is an assumption for a dock comb (not sourced). Flagged.

## Open items

1. Option B (camera-side laser): no energy figure in the docs. Needed before option B can be compared.
2. Dock comb per-comb power is assumed equal to the package comb (0.4 W). Not sourced for the dock.
3. The 10 fJ/bit modulator figure includes a conventional driver but is a measured silicon 16-QAM result, not a camera-side part.
4. The camera's own ISP and sensor power are outside the tile and not priced.
