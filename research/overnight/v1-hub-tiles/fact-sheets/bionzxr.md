# BionzXR: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/BionzXR/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `bionzxr`. Dossier: [09-BionzXR](../dossiers/09-BionzXR.md).

## Specs on `Tile/BionzXR` (verbatim)

**Eyebrow / headline** (Tile/BionzXR): "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E" — "Camera-Grade. Codec-Complete."

| Field | V1 value (verbatim) |
|---|---|
| BionzXR Cores | 8× |
| ProRes Encode | 8K120 |
| AV1 Encode | 8K240 |
| AV2 Hardware | 1st |
| RAW Sensor Feed | ① |
| BionzXR ISP | ② |
| Hardware Encode | ③ |
| Storage / Stream | ④ |

| Codec | Encode | Decode | Max Resolution / Framerate | Status & Notes |
|---|---|---|---|---|
| AV2 | ✓ | ✓ | 8K240 | World-First |
| AV1 | ✓ | ✓ | 8K240 | Full profile suite |
| VRV1 | ✓ | ✓ | 8K120 stereo | VR-optimized AV1 |
| VRV2 | ✓ | ✓ | 8K120 stereo | VR-optimized AV2 |
| H.266/VVC | ✓ | ✓ | 8K60 | Main 10 profile |
| H.265/HEVC | ✓ | ✓ | 8K60 | 10-bit native |
| H.264/AVC | ✓ | ✓ | 4K120 | Baseline → High |
| ProRes | ✓ | ✓ | 8K120 | First Non-Apple |
| ProRes RAW | ✓ | ✓ | 6K120 | Sony camera direct |
| VP9 | ✓ | ✓ | 4K120 | Profile 0 & 2 |
| VP8 | — | ✓ | 4K60 | Legacy support |
| MPEG-4 AVC | ✓ | ✓ | 1080p60 | Part 2 simple |

*Table continues (1 more rows).*

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| INTEL × SONY SEMICONDUCTOR | Cores (X500) | 8× BionzXR cores |
| INTEL × SONY SEMICONDUCTOR | World-First | AV2 hardware encode |
| INTEL × SONY SEMICONDUCTOR | Encode Peak | 8K120 ProRes · 8K240 AV1 |
| INTEL × SONY SEMICONDUCTOR | Encode Codecs | AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2 |
| INTEL × SONY SEMICONDUCTOR | Decode Codecs | All encode + VP8, MPEG-4, VC-1 |
| INTEL × SONY SEMICONDUCTOR | Camera Integration | Sony USB-C / TB5 plug-and-play RAW ISP |
| INTEL × SONY SEMICONDUCTOR | Process | Intel 06E |

## Catalog entry `bionzxr` (verbatim)

- **Name:** BionzXR · **Codename:** QuickSync BionzXR · Intel × Sony · **Category:** Media · Efficiency
- **Node:** Intel 06E (0.6nm-class FinFlex GAA)
- **Tagline:** "The flagship media engine. AV2, first to ship."
- **Short:** "The primary hardware media encode/decode tile, co-developed with Sony Semiconductor — the industry's first shipping AV2 hardware encoder."
- "A physically separate 06E tile from LP Island and Arc Druid, in the same low-power cluster — not merged silicon."
- "Handles the platform's flagship encode workloads: AV2, AV1, H.266/VVC, H.265, H.264, plus VRV1/VRV2 for VR codec transport."
- "Feeds directly from the IPU tile for camera pipelines, and works alongside the lower-power MFX tile, which handles sustained decode-only playback without waking BionzXR."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"BionzXR area"**.
- NUMBERS-TABLE row **"AV1 8K240"**.
- NUMBERS-TABLE row **"Thunderbolt"**.
- SUPERLATIVES (ProRes RAW first, AV2 world-first)
