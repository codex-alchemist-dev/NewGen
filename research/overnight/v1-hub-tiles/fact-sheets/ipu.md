# IPU 8.2: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/IPU/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `ipu`. Dossier: [05-IPU](../dossiers/05-IPU.md).

## Specs on `Tile/IPU` (verbatim)

**Eyebrow / headline** (Tile/IPU): "Image Processing Unit · IPU 8.2 · Intel × Sony · Intel 14A-E" — "201 Megapixels. Zero Compromise."

| Field | V1 value (verbatim) |
|---|---|
| Max Resolution | 201 MP |
| Native Sony TB5 | Thunderbolt 5 |
| ISP Pipeline Depth | 8 Stages |
| LPNPU Scene AI | AI-Assisted |

| Parameter | Value / Support |
|---|---|
| Max Sensor Resolution | 201 MP (Bayer CFA, 16-bit RAW) |
| Color Depth (Output) | 10-bit, 12-bit, or 16-bit per component (user selectable) |
| ISP Pipeline Stages | 8 (demosaic, HDR, denoise, distortion, AI, grading, encode, output) |
| AI Integration | LPNPU real-time scene classification, <40 ms inference |
| Interface | Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling |
| Latency (E2E) | <85 ms (24 MP) → <120 ms (201 MP full quality) |
| Video Codec Support | H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate |
| Sony Camera Compatibility | α7 IV+ (USB-C), α1 II, α1R, FX3, FX6 MK II, α8R (Thunderbolt 5) |
| Lens Correction Support | Sony E-mount, RF-mount, PL-mount via LUT; 200+ factory profiles included |
| Power Consumption | 8.5 W (active processing) / 0.3 W (standby) |
| Memory (On-Die) | 256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models) |
| Manufacturing Node | Intel 14A-E (Lunar Lake / Meteor Lake era) |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| INTEL × SONY SEMICONDUCTOR | Max Input | Up to 201 MP |
| INTEL × SONY SEMICONDUCTOR | Camera Integration | Sony USB-C / TB5 native |
| INTEL × SONY SEMICONDUCTOR | ISP Pipeline | RAW demosaic · HDR · NR · Lens correction |
| INTEL × SONY SEMICONDUCTOR | AI Co-processing | LPNPU real-time scene AI |
| INTEL × SONY SEMICONDUCTOR | Process | Intel 14A-E |

## Catalog entry `ipu` (verbatim)

- **Name:** IPU Tile · **Codename:** Image Processing Unit 8.2 · **Category:** Imaging
- **Node:** Intel 14A-E
- **Tagline:** "201 megapixels. Zero compromise."
- **Short:** "Intel × Sony co-engineered camera pipeline tile, native to USB-C/Thunderbolt sensor input."
- "Supports up to 201MP sensor input with native USB-C/Thunderbolt camera ingestion — no external ISP required."
- "Feeds directly into BionzXR for hardware encode of camera pipelines without round-tripping through system memory."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Thunderbolt"**.
