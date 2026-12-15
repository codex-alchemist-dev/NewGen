# GNA 5.0: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/GNA/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `gna`. Dossier: [03-GNA](../dossiers/03-GNA.md).

## Specs on `Tile/GNA` (verbatim)

**Eyebrow / headline** (Tile/GNA): "Audio Intelligence · GNA 5.0 · Intel 14A-E" — "The Engine That Never Sleeps"

| Field | V1 value (verbatim) |
|---|---|
| Idle Power | Sub-mW |
| Dual Pipeline | GMM + DNN |
| Zero CPU Cost | HW Offload |
| Process Node | 14A-E |

| Attribute | Details |
|---|---|
| Precision Support | INT8, BF16 |
| Operation Types | GMM (Gaussian Mixture Model), 1D Convolution, 2D Convolution |
| Max Power (Active) | 45 mW (sustained audio processing) |
| Idle Power | <1 mW (always-on standby) |
| Process Node | Intel 14A-E (enhanced for minimum leakage) |
| Integration | Klangkerne tile (direct coupling on uncore) |
| OpenVINO Support | OpenVINO 5.0 GNA Plugin (optimized kernel library) |
| Key Use Cases | Noise cancellation, wake-word detection, speaker ID, acoustic context |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| GNA 5.0 · Audio AI Path | Always-On Tasks | Speech · Noise · Wake-Word · Speaker ID |
| GNA 5.0 · Audio AI Path | Coupling | Direct hardware path to Klangkerne |
| GNA 5.0 · Audio AI Path | CPU Overhead | Zero — fully offloaded |
| GNA 5.0 · Audio AI Path | Process | Intel 14A-E |

## Catalog entry `gna` (verbatim)

- **Name:** GNA Tile · **Codename:** Gaussian & Neural Accelerator 5.0 · **Category:** AI · Audio
- **Node:** Intel 14A-E
- **Tagline:** "The engine that never sleeps."
- **Short:** "An ultra-low-power inference block dedicated to always-on audio intelligence — noise suppression, wake word, and voice isolation."
- "Runs Intel® Smart Sound Technology's noise suppression and speaker-isolation models continuously at milliwatt-class power."
- "Works alongside LPNPU as a co-pilot for Thread Director's audio-aware scheduling decisions."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"GNA power"**.
- NUMBERS-TABLE row **"NPU combined"**.
- NUMBERS-TABLE row **"Year"**.
- POWER-BUDGET (wake-on-voice: 0.5 W on LPE vs 45 mW on GNA)
