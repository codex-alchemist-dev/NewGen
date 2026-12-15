# Display Engine: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/Display/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `display`. Dossier: [07-Display](../dossiers/07-Display.md).

## Specs on `Tile/Display` (verbatim)

**Eyebrow / headline** (Tile/Display): "Unified Display Engine · Intel 14A-E" — "One Controller. Six Displays. No Limits."

| Field | V1 value (verbatim) |
|---|---|
| Simultaneous Displays | 6 |
| Max Resolution (iDP) | 16K@1200Hz |
| Color Depth (MCY) | 96-bit |
| No MUX Required | ∞ |
| LPiGPU Output | GPU A |
| Unified Fabric | PCIe 6.0 ×16×3 |
| HPiGPU Output | GPU B |
| PCIe 6.0 Signalling | PAM4 |
| Per-Lane Speed | 64 GT/s |
| Configuration | ×16×3 |
| Target Resolution | 16K@1200Hz |
| HDR Standards | HDR10+ Ultra |
| Next-Gen HDR | Dolby Vision 2 |
| VRR Standard | Full Adaptive Sync |
| Micro-LED VRR | XCD-LED DIAC |

| Protocol | Max Resolution | Max Refresh | Color Depth | HDR Support | VRR Support | Transport |
|---|---|---|---|---|---|---|
| iDP 1.0 | 16K (16384×9600) | 1200 Hz | 96-bit (RGB+MCY) | HDR10+ Ultra, Dolby Vision 2 | Full VRR + Adaptive Sync | PCIe 6.0 ×16×3 |
| DP 2.1b UHBR20 | 16K (16384×9600) | 480 Hz | 32-bit (RGB) | HDR10+ Ultra | VESA Adaptive Sync | DisplayPort ×2 |
| eDP 1.6 | 8K (7680×4320) | 144 Hz | 32-bit (RGB) | HDR10+ | Adaptive Sync | eDP (Integrated Panel) |
| HDMI 2.2 | 10K (10240×4320) | 120 Hz | 32-bit (RGB) | Dolby Vision, HDR10+ | HDMI VRR | HDMI Connector |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Unified Display Controller · 14A-E | Architecture | Unified — no MUX, no GPU-GPU copy |
| Unified Display Controller · 14A-E | iDP 1.0 | Up to 16K@1200Hz · PCIe 6.0 ×16×3 |
| Unified Display Controller · 14A-E | iDP Color Depth | Up to 96-bit (RGB+MCY) |
| Unified Display Controller · 14A-E | DisplayPort | DP 2.1b UHBR20 |
| Unified Display Controller · 14A-E | eDP | eDP 1.6 |
| Unified Display Controller · 14A-E | HDMI | HDMI 2.2 |
| Unified Display Controller · 14A-E | Max Displays | 6 simultaneous native |
| Unified Display Controller · 14A-E | iDP Count | Up to 2× iDP ports |
| Unified Display Controller · 14A-E | VRR | Full VRR · XCD-LED DIAC · HDR10+ Ultra · Dolby Vision 2 |
| Unified Display Controller · 14A-E | Codec Transport | VRV1 / VRV2 over iDP for >raw bandwidth resolutions |
| Unified Display Controller · 14A-E | Process | Intel 14A-E |
| Unified Display Controller · 14A-E | iDP Max Res | 16K |
| Unified Display Controller · 14A-E | Hz (iDP) | 1200 |
| Unified Display Controller · 14A-E | Simultaneous Displays | 6 |
| Unified Display Controller · 14A-E | Bit Color (iDP) | 96 |

## Catalog entry `display` (verbatim)

- **Name:** Display Tile · **Codename:** Unified Display Engine · **Category:** Display
- **Node:** Intel 14A-E
- **Tagline:** "One controller. Six displays. No limits."
- **Short:** "Decouples rendering from presentation — any GPU tile can output to any display, simultaneously, without MUX switching."
- "A unified display architecture: any Elementalist tile, Arc Druid, or 2DKanvas can drive any output — no MUX switching, no added latency."
- "Drives up to six native displays across eDP 1.5, Intel×Sony eDP 2.0 (over PCIe 7.0), DisplayPort 2.1 UHBR20 and HDMI 2.1 FRL."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Max display"**.
- NUMBERS-TABLE row **"Display count"**.
- NUMBERS-TABLE row **"eDP / HDMI"**.
- NUMBERS-TABLE row **"PCIe"**.
