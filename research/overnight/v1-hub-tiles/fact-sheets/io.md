# I/O Tile: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/IO/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `io`. Dossier: [06-IO](../dossiers/06-IO.md).

## Specs on `Tile/IO` (verbatim)

**Eyebrow / headline** (Tile/IO): "I/O Controller · Intel 14A-E" — "Every Wire. Every Protocol. One Tile."

| Field | V1 value (verbatim) |
|---|---|
| Thunderbolt 6 Symmetric | 160 Gbps |
| Bandwidth Boost Unidirectional | 240 Gbps |
| NVMe 3.0 Sequential Read | 24 GB/s |
| Thunderbolt 6 Ports | 4 × |

| Interface | Speed | Lane Configuration | Max Ports | Primary Protocol |
|---|---|---|---|---|
| Thunderbolt 6 | 160 Gbps (sym) / 240 Gbps (boost) | ×2 physical lanes (PAM4) | 4 | USB4 v2 / DP 2.1 UHBR20 / PCIe Gen 5 |
| PCIe 6.0 | 64 GT/s per lane | ×4 (NVMe) / variable | 2 (independent) | NVMe 3.0 / High-BW Peripherals |
| NVMe 3.0 | ~24 GB/s sequential | PCIe 6.0 ×4 | 2 | M.2 2280 / U.2 Form-Factor |
| USB4 Gen 5 | 80 Gbps | ×2 physical lanes | 2 (shared with TB6) | USB 3.2 Gen 2x2 / Alt Mode |
| Intel 2.5GbE | 2.5 Gbps | ×1 lane (PCIe Gen 3) | 1 | Ethernet 802.3bz |
| DisplayPort (via TB6) | DP 2.1 UHBR20 | 80 Gbps aggregated | 2 (simultaneous) | iDP over TB6 tunnel |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Platform I/O Controller · Intel 14A-E | Thunderbolt | Thunderbolt 6 · 160 Gbps sym · 240 Gbps boost |
| Platform I/O Controller · Intel 14A-E | TB6 Ports | Up to 4× TB6 / USB4 Gen 5 ports |
| Platform I/O Controller · Intel 14A-E | PCIe | PCIe 6.0 root complex (storage / peripherals) |
| Platform I/O Controller · Intel 14A-E | NVMe | NVMe 3.0 · PCIe 6.0 ×4 · ~24 GB/s |
| Platform I/O Controller · Intel 14A-E | USB | USB4 Gen 5 (80 Gbps) · USB 3.2 Gen 2×2 |
| Platform I/O Controller · Intel 14A-E | Ethernet | Intel 2.5GbE on-package |
| Platform I/O Controller · Intel 14A-E | TB6 Compat. | Backward compat. TB4, TB5, USB4, USB-C |
| Platform I/O Controller · Intel 14A-E | Process | Intel 14A-E |
| Platform I/O Controller · Intel 14A-E | Gbps TB6 (sym) | 160 |
| Platform I/O Controller · Intel 14A-E | Gbps TB6 Boost | 240 |
| Platform I/O Controller · Intel 14A-E | GB/s NVMe | 24 |

## Catalog entry `io` (verbatim)

- **Name:** I/O Tile · **Codename:** Platform I/O Controller · **Category:** I/O
- **Node:** Intel 14A-E
- **Tagline:** "Every wire, every protocol, one tile."
- **Short:** "Consolidates PCIe, Thunderbolt, USB4 and storage fan-out into a single controller die."
- "Hosts the platform's PCIe 7.0/6.0 root complex, Thunderbolt 5 controller, and USB4 Gen 4×2 fan-out."
- "Decouples high-speed I/O timing from the compute tiles, letting the CPU tiles power-gate independently of active external links."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Thunderbolt"**.
- NUMBERS-TABLE row **"PCIe"**.
- NUMBERS-TABLE row **"USB"**.
- NUMBERS-TABLE row **"Max display"**.
