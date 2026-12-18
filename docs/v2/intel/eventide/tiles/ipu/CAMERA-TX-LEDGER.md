# IPU fibre-dock: camera-side transmitter ledger (round 3) · PROPOSED

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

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
- Option A (dock comb, 0.8 W dock standing-zero, wake energy) vs option B (camera laser, 0.1–0.3 W always-on while the camera is active; superseded in round 4 by the sourced 1.8 W typical): the choice turns on whether the camera's budget can carry a laser. Not decided here.

### Open items (updated)

1. Comb lock or warm-up time: unsourced. Needed to replace the 1–60 s bracket.
2. Dock comb per-comb power (0.4 W): assumed, not sourced for a dock.
3. DFB laser figure (0.1–0.3 W): coordinator bracket, not a read source. Closed in round 4: 1.8 W typical (pITLA-14), which picked option A.
4. The 10 fJ/bit modulator figure is a measured silicon result, not a camera-side part.

## Round 4: sourced figures, and option A vs B (PROPOSED)

The three open figures, sourced from the literature. Four sources were read (abstract or summary only; full text not read). Where a figure is only a bracket, it is labelled.

### 1. Soliton microcomb turn-on and lock time

| Source | What it reports | Bearing |
|---|---|---|
| Nature Communications 2022, s41467-022-35728-x (auxiliary-laser scheme, lab) | Repetition-rate change: "the system responses quickly in 1 ms with maintaining the soliton state"; locking bandwidth "exceeds 1 kHz". Pump about 100 mW optical; auxiliary laser about 380 mW optical. | Warm re-lock is milliseconds. The aux laser is an optical cost (about 0.5 W optical), not priced here. |
| arXiv 2610.15519 (packaged microcomb module, fibre-coupled) | Automated startup: "success rates of 50% within 2 min and 60% within 3 min"; manual 90% success; 18.8 days continuous soliton operation. | Cold start from off is minutes, not milliseconds. |
| arXiv 1810.04983 (thermal control) | Switching time not given; "independent of the tuning speed". | No figure. |

**Reading.** Coordinator hypothesis ("ms-scale deterministic access") holds for a warm, auxiliary-laser-assisted re-lock (1 ms). It does not hold for a cold packaged start, which is 2–3 min. So the wake bracket is: **1 ms (warm) to about 3 min (cold)**. The 1–60 s bracket from round 3b was too narrow at the top; the sourced cold start is longer.

### 2. Per-comb wall-plug power

| Source | Figure | Bearing |
|---|---|---|
| Laser Focus, "Smallest chip-based microcomb consumes just 1 W in a 1 cm³ package" | 1 W electrical, whole comb module, 1 cm³ | Sourced per-module figure. |
| Ledger (LEDGER.md) | 0.4 W per comb ceiling (paper 1.31 W less light) | Lower than the sourced 1 W module figure. |

Dock comb pair at the sourced 1 W per module: **2.0 W active**, against the round 3b assumption of 0.8 W. The dock is mains-powered, so this changes the dock budget, not the camera or IPU budget.

### 3. Narrow-linewidth DFB/ECL coherent source power

| Source | Figure | Bearing |
|---|---|---|
| Effect Photonics pITLA-14 (product page) | Power consumption **1.8 W typical** ("<1.8 W"); output +14 dBm typical; linewidth <500 kHz | Sourced commercial narrow-linewidth source. Far above the 0.1–0.3 W bracket. |
| Lumentum µITLA (product page) | "25% less power consumption than a standard ITLA"; no absolute figure | Relative only. |

**Correction to the round 4 bracket.** The coordinator's 0.1–0.3 W bracket is not supported by the sourced commercial figure. The sourced number is 1.8 W typical for a narrow-linewidth source (pITLA-14). A single DFB at lower linewidth may draw less; that figure is not sourced here.

### 4. Option A vs option B, with sourced figures

| | Option A: dock comb | Option B: camera laser |
|---|---|---|
| Light source | Dock comb pair, 2 × 1 W (sourced per module) | One pITLA-class laser, 1.8 W typical (sourced) |
| Camera-side draw, 16-bit (2.4 pJ Tx) | 0.23 W (Tx only) | 0.23 W + 1.8 W = **2.03 W** |
| Camera-side draw, 16-bit (0.3 pJ Tx) | 0.03 W | 0.03 W + 1.8 W = **1.83 W** |
| Dock/mains draw | 2.0 W active (sourced) | 0 |
| Wake | Warm 1 ms; cold 2–3 min | Laser turn-on not sourced |
| Camera budget impact | +0.23 W (16-bit) | +2.03 W (16-bit) |

**Pick: option A (dock comb).** Reasons: (1) the camera gets 0.23 W (or 0.03 W) instead of 2.0 W, and the camera is battery-limited; (2) the dock is mains-powered, so its 2.0 W does not count against any battery budget; (3) the wake penalty is the only cost: warm 1 ms, or 2–3 min cold. Recommendation: keep the dock comb warm while a camera is linked (2.0 W mains), and accept a 2–3 min cold start only at first connection after power-off.

### Open items (round 4)

1. Warm re-lock is lab data (aux-laser scheme). A packaged warm re-lock figure is not sourced.
2. The 1 W comb figure is for one module, not a pair; the dock pair is assumed to be two modules.
3. A lower-linewidth DFB figure below 1.8 W is not sourced; option B could improve if one is found.
4. The aux laser (about 380 mW optical) in the warm-lock scheme is not priced in the dock budget.

### Sources (read: abstract or product page)

- Nature Communications 2022, https://www.nature.com/articles/s41467-022-35728-x
- arXiv 2610.15519, https://arxiv.org/pdf/2610.15519
- arXiv 1810.04983, https://arxiv.org/pdf/1810.04983
- Laser Focus World, https://www.laserfocusworld.com/test-measurement/test-measurement/article/16556365/optical-frequency-combs-smallest-chip-based-microcomb-consumes-just-1-w-in-a-1-cm3-package
- Effect Photonics pITLA-14, https://effectphotonics.com/products/pitla14/
- Lumentum µITLA, https://www.lumentum.com/en/products/ultra-narrow-linewidth-micro-integrable-tunable-laser-assembly-mitla

## Round 5: dock warm-standby mode (coordinator ruling, Dec 17). PROPOSED

Goal: close the wake gap. On mains, the dock keeps the resonator warm with the pump off or low. A camera link then uses the 1 ms auxiliary-laser re-lock (Round 4). A cold 2–3 min start happens only at the first plug-in.

### Inputs (sourced in Round 4, plus one assumed ratio)

- Full module: 1 W electrical per comb module (Laser Focus). Two modules: 2.0 W active.
- Lab pump: about 100 mW optical; auxiliary laser about 380 mW optical (Nat Commun 2022, s41467-022-35728-x).
- Wall-plug efficiency: 0.3, the ledger's WPE (LEDGER.md, "0.3 WPE"). Assumed for these lasers; the 1 W module figure is the sourced one.
- Thermal hold (TEC to keep the resonator at temperature): **not sourced**. Left as a labelled gap.

### Standby watts (dock, per module and for the pair)

| Standby mode | Per module | Pair (2 modules) | Basis |
|---|---|---|---|
| Full on (no standby saving) | 1.0 W | 2.0 W | Sourced module figure. Upper bound. |
| Pump low, lab level (100 mW optical) | 0.33 W electrical + TEC | 0.67 W + TEC | 100 mW ÷ 0.3 WPE. TEC not sourced. |
| Pump off, TEC hold only | TEC only | TEC only | Not sourced. Gap. |

- The pump-low row is the planning bracket: about 0.67 W for the pair plus the TEC hold, which is unsourced.
- Annual energy at the pump-low bracket: 0.67 W × 8,760 h = 5.9 kWh per dock per year, excluding the TEC. Full-on: 2.0 W × 8,760 h = 17.5 kWh per year.

### Auxiliary laser (wake only, not standing)

- Electrical draw: 380 mW ÷ 0.3 WPE = 1.27 W, while it runs.
- Duration: the 1 ms re-lock (Nat Commun 2022 lab figure). Energy per warm wake: 1.27 W × 1 ms = **1.3 mJ**.
- Standing draw of the aux laser: zero, if it is switched off between links. This is the design assumption for the standby mode.

### Wake energy and time, both modes

| Wake | Time | Energy | Basis |
|---|---|---|---|
| Warm (standby held, aux re-lock) | 1 ms | 1.3 mJ aux + pump ramp (not sourced) | Nat Commun 2022, lab |
| Cold (first plug-in after power off) | 2–3 min | 2.0 W × 120–180 s = 240–360 J | arXiv 2610.15519 (50% at 2 min, 60% at 3 min); 2.0 W dock pair |

The cold start is a one-off per power-off. Warm wake is the normal link path.

### Open items (round 5)

1. TEC hold power for the resonator is not sourced. It decides whether pump-off standby is near zero or near the pump-low bracket.
2. Whether a packaged module can hold lock at the lab pump level (100 mW optical) is not sourced. The 0.33 W pump-low figure assumes it can.
3. The aux laser WPE is assumed at 0.3. Not sourced for that laser.
4. The 1 ms warm re-lock is a lab figure (Nat Commun 2022). A packaged warm re-lock is not sourced.
5. Standby power is mains, outside the camera and IPU budgets. Only the standby draw matters for dock energy, not for the link.
