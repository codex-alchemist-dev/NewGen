# ZAM + memory controller: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/ZAM/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `zam`. Dossier: [10-ZAM](../dossiers/10-ZAM.md).

## Specs on `Tile/ZAM` (verbatim)

**Eyebrow / headline** (Tile/ZAM): "Memory Architecture · Intel Z-Angle Memory · Deep Dive" — "Z-ANGLE MEMORY"

| Field | V1 value (verbatim) |
|---|---|
| per controller bandwidth | 2–3 TB/s |
| vs equivalent GDDR7 | −75% power |
| TSV interconnect topology | Vertical-stack |
| Full name | Intel Z-Angle Memory |
| Architecture | Vertical-stack TSV |
| Die stacking | Multi-die wide I/O |
| Mounting | FOveros 2.0 substrate |
| BW per controller | 2–3 TB/s |
| Total BW (2× ctrl) | 5–6 TB/s effective |
| Max capacity | Up to 1 TB |
| Raw latency vs GDDR7 | +~40% |
| Power vs GDDR7 | −75% |
| ECC | Inline (Xeon 500) |
| Optimisation | Bandwidth + density |
| ZAM controllers (base) | 2× dual-ch |
| efficiency process node | 14A-E |
| FOveros 2.0 substrate | Photonic link |
| Process | Intel 14A-E |
| Base controllers | 2× dual-channel ZAM |
| Higher SKU | +1× dual-ch DDR6 |
| Substrate link | FOveros 2.0 photonic |
| Scheduling | HW priority per tile |
| Power management | Per-channel sleep |
| Write coalescing | Hardware |
| Address space | Unified CPU+GPU+NPU |
| Coherency | HW via FOveros |
| conventional memory speed | DDR6-9600+ |
| additional capacity | Up to 1 TB |
| ZAM + DDR6 unified | 2 TB total |
| Standard | DDR6-9600+ / LPDDR6X-10400 |

*23 more label/value rows on the page; see the dossier.*

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted | TB/s Bandwidth | 6 |
| Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted | TB Max Unified | 2 |
| Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted | GB bLLC Cache | 4 |
| Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted | Inline Error Correction | ECC |

## Catalog entry `zam` (verbatim)

- **Name:** ZAM · **Codename:** Z-Angle Memory · **Category:** Memory
- **Node:** Foveros-mounted
- **Tagline:** "Memory, mounted vertically, on package."
- **Short:** "Intel's on-package, FOveros-stacked memory subsystem — the primary memory for every Eventide SKU, with optional DDR6 expansion."
- "ZAM chips mount directly on the FOveros 2.0 substrate in a vertical stack, dramatically shortening the memory path versus off-package DIMMs."
- "Dual-channel ZAM controllers feed the compute fabric directly; an optional DDR6/LPDDR6X controller allows external capacity expansion."
- "Inline ECC correction runs across both the ZAM and DDR6 paths."
- "Works alongside the Kache Kore™ L4 / bLLC cache pool as a latency-hiding layer for large working sets."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"ZAM max"**.
- NUMBERS-TABLE row **"DDR6 max"**.
- NUMBERS-TABLE row **"Max unified memory"**.
- NUMBERS-TABLE row **"ZAM bandwidth"**.
- NUMBERS-TABLE row **"Tile-to-tile latency"**.
- NUMBERS-TABLE row **"ZAM name"**.
- NUMBERS-TABLE row **"Kache latency"**.
- RESOLUTION-OPTIONS §2
