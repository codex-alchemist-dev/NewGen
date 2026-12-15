# MFX QuickSync: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/MFX/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `mfx`. Dossier: [04-MFX](../dossiers/04-MFX.md).

## Specs on `Tile/MFX` (verbatim)

**Eyebrow / headline** (Tile/MFX): "LP Media Engine · MFX QuickSync · Intel 14A-E" — "Streaming Without the Tax."

| Field | V1 value (verbatim) |
|---|---|
| Power vs PTL | −35% |
| Decode Ready | AV2 |
| Process Node | 14A-E |
| Design Philosophy | Decode-First |

| Property | MFX QuickSync LP |
|---|---|
| Process Node | Intel 14A-E |
| Tile Class | Media Decode Engine |
| Primary Decode | H.264, H.265, AV1, AV2 |
| Encode (Fallback) | H.264, H.265 (Limited) |
| Max Resolution | 8K @ 60fps |
| Typical Power | 0.8–1.2W (streaming) |
| Thermal Design | Low-power, passive-friendly |
| Integration | Lunar Lake, Panther Lake |

| Codec | Max Resolution | Max Framerate | Power (Typical) | Use Case |
|---|---|---|---|---|
| H.264 (AVC) | 4K (3840×2160) | 60 fps | 0.6W | Legacy streaming, video calls |
| H.265 (HEVC) | 8K (7680×4320) | 60 fps | 0.8W | Modern streaming (Netflix, YouTube) |
| AV1 | 8K (7680×4320) | 120 fps | 1.0W | Next-gen streaming, premium content |
| AV2 | 8K (7680×4320) | 120 fps | 1.2W | Future codec, advanced compression |
| VP9 | 4K (3840×2160) | 60 fps | 0.7W | YouTube legacy content |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| LP Media Engine · Intel 14A-E | Decode Codecs | AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8 |
| LP Media Engine · Intel 14A-E | Encode (limited) | H.265, AV1, H.264 |
| LP Media Engine · Intel 14A-E | Power Uplift | −35% vs PTL QuickSync |
| LP Media Engine · Intel 14A-E | Process | Intel 14A-E |

## Catalog entry `mfx` (verbatim)

- **Name:** MFX Tile · **Codename:** MFX QuickSync (Low-Power) · **Category:** Media · LP
- **Node:** Intel 14A-E
- **Tagline:** "Streaming, without the power tax."
- **Short:** "A low-power decode-focused media tile that keeps video playback off the Compute and LP Island power budget."
- "Handles AV2, AV1, H.266/VVC, H.265, H.264 and VP9 decode at roughly 35% lower power than prior-generation QuickSync blocks."
- "Purpose-built for sustained video playback and conferencing without waking BionzXR or any Compute Tile."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"MFX max"**.
- NUMBERS-TABLE row **"MFX streaming power"**.
- NUMBERS-TABLE row **"AV1 8K240"**.
