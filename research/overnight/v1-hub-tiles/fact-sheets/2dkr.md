# 2D Kanvas Renderer (2DKR): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/GPU/2DKanvas/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `kanvas2d`. Dossier: [18-Hub-Remaining-Sections](../dossiers/18-Hub-Remaining-Sections.md).

## Specs on `GPU/2DKanvas` (verbatim)

**Eyebrow / headline** (GPU/2DKanvas): "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive" — "2D KANVAS RENDERER"

| Field | V1 value (verbatim) |
|---|---|
| Process | Intel 14A-E |
| Architecture | Scanline-based 2D pipeline |
| 3D ALUs | None (0) |
| Shaders | None (0) |
| Z-buffer | None |
| Blitter engine | Modernised, hardware-accelerated |
| Alpha blend units | 8 parallel |
| Overlay layers | 16 hardware layers |
| Max resolution | 8K60 per output |
| Active power | <1W (full desktop load) |
| Idle power | <0.1W (static desktop) |
| Die area | ~4 mm² (Intel 14A-E) |
| Full composition load | <1W |
| Static desktop | <0.1W |
| Overlay during gaming | 0W GPU overhead |
| 120Hz scroll smoothing | <0.5W |
| Peak (all 16 layers, 8K, HDR) | ~0.8W |
| DirectComposition / DWM | 2DKR (all desktop compositing) |
| DXGI overlay surfaces | 2DKR (game overlays, stream widgets) |
| Windows.UI.Composition | 2DKR (UWP/WinUI animations) |
| Direct3D 11/12 | Arc Xe5 / Xe4E (3D rendering) |
| Vulkan | Arc Xe5 / Xe4E (3D rendering) |
| DirectCompute / OpenCL | Arc Xe5 / Xe4E (GPU compute) |
| Video decode (H.266/AV1) | Media Engine (shared) |
| Display scanout | 2DKR (final output compositing) |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| 2D Kanvas Renderer | Architecture | Modernised Blitter Engine · scanline pipeline |
| 2D Kanvas Renderer | 3D capability | None — pure 2D acceleration |
| 2D Kanvas Renderer | Power | <1W active · <0.1W idle · 0W GPU overhead |
| 2D Kanvas Renderer | Process | Intel 14A-E · ~4 mm² |
| 2D Kanvas Renderer | Role | Desktop composition · game overlays · API routing |

## Catalog entry `kanvas2d` (verbatim)

- **Name:** 2DKanvas · **Codename:** 2DKR — 2D Kanvas Renderer · **Category:** GPU · Ancillary
- **Node:** Intel 14A-E
- **Tagline:** "Purpose-built 2D silicon. Zero shaders. Zero waste."
- **Short:** "A dedicated desktop-compositing tile with no 3D ALUs at all — the entire chip exists to draw 2D UI at sub-millisecond latency for under a watt."
- "2DKanvas takes over desktop composition, window management and static-UI rendering so the 3D GPU tiles can power all the way down."
- "A modernised Blitter Engine handles blend, scale and composite operations natively — no shader cores are present on this die at all."
- "Enables true zero-3D-GPU idle states: full desktop responsiveness with every Elementalist tile and Arc Druid completely powered off."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"2DKR area"**.
- GLOSSARY (3 spellings)
