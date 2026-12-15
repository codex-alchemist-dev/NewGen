# FOveros 2.0 photonic interconnect: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub `Intel/Eventide/index.html`. Dossier: [17-FOveros2-and-Process-Nodes](../dossiers/17-FOveros2-and-Process-Nodes.md).

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| FiberOptic-VEROS Photonic Interconnect | Co-developed with | Lightmatter USA (photonic interconnect IP) |
| FiberOptic-VEROS Photonic Interconnect | Interconnect medium | Silicon photonic waveguides; on-package optical mesh |
| FiberOptic-VEROS Photonic Interconnect | Bandwidth (tile-to-tile) | Up to 448 Tbps aggregate photonic bandwidth |
| FiberOptic-VEROS Photonic Interconnect | Latency vs copper | ~70% lower tile-to-tile signaling latency vs Foveros 1.0 copper |
| FiberOptic-VEROS Photonic Interconnect | Signal power | ~0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth |
| FiberOptic-VEROS Photonic Interconnect | Modulation | PAM-8 silicon photonic ring modulators; 1310nm wavelength |
| FiberOptic-VEROS Photonic Interconnect | Electrical fallback | Hybrid copper+photonic; copper used for low-latency control paths |
| FiberOptic-VEROS Photonic Interconnect | GPU multi-tile sync | Enables 4× E1080 tiles to present as single render device via hardware arbitration |
| FiberOptic-VEROS Photonic Interconnect | Tbps photonic BW | 448 |
| FiberOptic-VEROS Photonic Interconnect | Tile-to-tile latency | −70% |
| FiberOptic-VEROS Photonic Interconnect | Signal efficiency vs Cu | ×31 |
| Photonic Tile Interconnect · Co-developed with Lightmatter USA | Tbps aggregate photonic bandwidth | 448 |
| Photonic Tile Interconnect · Co-developed with Lightmatter USA | Tile-to-tile latency vs Cu Foveros 1.0 | −70% |
| Photonic Tile Interconnect · Co-developed with Lightmatter USA | Signal efficiency vs copper at bandwidth | ×31 |
| Photonic Tile Interconnect · Co-developed with Lightmatter USA | pJ/bit (vs ~2.5 pJ/bit electrical) | 0.08 |
| INTEL × LIGHTMATTER | ZAM Controllers | 2× dual-channel (base) · 3× (higher SKU) |
| INTEL × LIGHTMATTER | ZAM Bandwidth | 5–6 TB/s effective |
| INTEL × LIGHTMATTER | ZAM Max Capacity | Up to 1 TB ZAM |
| INTEL × LIGHTMATTER | DDR6 Controller | Dual-channel · DDR6-9600+ / LPDDR6X-10400 |
| INTEL × LIGHTMATTER | DDR6 Max Capacity | Up to 1 TB DDR6 |
| INTEL × LIGHTMATTER | Max Unified Memory | Up to 2 TB (ZAM + DDR6) |
| INTEL × LIGHTMATTER | bLLC (Kache Kore) | 4 GB L4 — masks ZAM latency |
| INTEL × LIGHTMATTER | ECC | Yes — Xeon 500 class inline ECC |
| INTEL × LIGHTMATTER | Interconnect | Lightmatter photonic FOveros 2.0 fabric |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Aggregate bandwidth"**.
- NUMBERS-TABLE row **"Energy per bit"**.
- NUMBERS-TABLE row **"Latency gain"**.
- NUMBERS-TABLE row **"Process nodes"**.
- RESOLUTION-OPTIONS §9; COMPETITOR-CLAIMS row 21 (electrical baseline); TILE-CONNECTIONS. Name: FOveros 2.0 = FiberOptic-VEROS (canon).
