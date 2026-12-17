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

## Round 3b (coordinator ruling, Dec 17): split package and dock watts, wake time, option B bracket

### 1. Package watts and dock watts (split)

The dock is mains-powered, so its comb does not count against the laptop or the IPU budget. The package carries only the IPU-side receiver and serialiser, and the camera-side Tx belongs to the camera.

| Item | Where it draws | 16-bit, 96.5 Gbps | 12-bit, 72.4 Gbps |
|---|---|---|---|
| IPU receiver, serialiser, shared-comb share (IP-8, pJ reading) | Package (IPU) | 0.27 W | 0.20 W |
| Camera Tx, 2.4 pJ serialiser | Camera (not package) | 0.23 W | 0.18 W |
| Camera Tx, 0.3 pJ serialiser (bracket) | Camera (not package) | 0.03 W | 0.02 W |
| Dock comb pair, active (2 × 0.4 W, assumed) | Dock (mains) | 0.80 W | 0.80 W |
| Dock comb upper bracket (2 × 1.3 W) | Dock (mains) | 2.60 W | 2.60 W |

- **Package watts added by the fibre-dock ingest: 0.27 W (16-bit), 0.20 W (12-bit).** Those are the only watts that count against the IPU's 8.5 W active budget. That is 3.2% and 2.4% of 8.5 W.
- **Dock watts: 0.80 W when active** (2.60 W upper bracket). Mains-powered, outside the laptop budget.
- Camera watts are the camera's own budget.

### 2. HWTD keeps the comb dark until a camera links (wake time)

- Standing power with no camera linked: about zero. HWTD gates the comb on link detection, the same way V1 gates tiles (power-cut is a V1 given; this is the dock comb's instance of it).
- Cost is the wake time. Energy per wake = P_comb × t_wake. At 0.8 W for the active pair:

| Wake time | Wake energy (dock, 0.8 W) | Note |
|---|---|---|
| 1 s | 0.8 J | bracket |
| 10 s | 8 J | bracket |
| 60 s | 48 J | bracket |

- **The comb warm-up time is not sourced in the docs.** The table is a bracket to be filled by the comb's measured lock time. The 1 s to 60 s range is an assumption for the purpose of the ledger.
- Per-connection cost is the wake energy once per camera session. Over a 2-hour session, standing cost is zero and wake is 0.8 J to 48 J, which is negligible against the session power (0.8 W × 7,200 s = 5,760 J).

### 3. Option B: camera-side laser, single DFB coherent bracket

- Coordinator bracket: a single DFB coherent laser at about 0.1 to 0.3 W, class figure. This is the coordinator's bracket (Dec 17). No paper was read for it in this round, so it is labelled as a bracket, not a sourced figure.
- Camera-side link with option B (camera laser, one DFB, 2.4 pJ serialiser): camera Tx 0.23 W + laser 0.1 to 0.3 W = 0.33 to 0.53 W (16-bit). Dock comb not needed for option B.
- Option B moves the light into the camera. Its power then sits on the camera budget, and no dock comb wakes.
- Option A (dock comb, 0.8 W dock standing-zero, wake energy) vs option B (camera laser, 0.1–0.3 W always-on while the camera is active): the choice turns on whether the camera's budget can carry a laser. Not decided here.

### Open items (updated)

1. Comb lock or warm-up time: unsourced. Needed to replace the 1–60 s bracket.
2. Dock comb per-comb power (0.4 W): assumed, not sourced for a dock.
3. DFB laser figure (0.1–0.3 W): coordinator bracket, not a read source.
4. The 10 fJ/bit modulator figure is a measured silicon result, not a camera-side part.
