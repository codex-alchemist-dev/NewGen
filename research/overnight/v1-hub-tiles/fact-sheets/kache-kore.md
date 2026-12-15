# Kache Kore™ (bLLC): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub `Intel/Eventide/index.html`, `tile-catalog.js` → `kachekore`. Dossier: [13-KacheKore](../dossiers/13-KacheKore.md).

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Cache Architecture · Intel 04A | bLLC on Intel 04A | 4 GB |
| Cache Architecture · Intel 04A | vs AMD 3D V-Cache size | ×40 |
| Cache Architecture · Intel 04A | APU-unified (CPU + GPU + NPU) | 100% |
| Cache Architecture · Intel 04A | DRAM round-trips for hot worksets | −70% |
| Cache Architecture · Intel 04A | 1% low frametime stability | Near-eliminated stutter |
| Cache Architecture · Intel 04A | Open world streaming | Full zone held in bLLC |
| Cache Architecture · Intel 04A | GPU framebuffer caching | bLLC reduces VRAM pressure |
| Cache Architecture · Intel 04A | AI model inference | Model weights cached in bLLC |

## Catalog entry `kachekore` (verbatim)

- **Name:** Kache Kore™ · **Codename:** L4 / bLLC Shared Cache Interposer · **Category:** Cache · Fabric Hub
- **Node:** Intel 04A / 06E hybrid interposer
- **Tagline:** "Every tile's shortest path to everywhere else."
- **Short:** "The physical and logical center of the package — a shared L4/bLLC cache interposer that every other tile connects through over FOveros 2.0."
- "Kache Kore sits at the physical center of the Eventide package. Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile."
- "Placement on the package is not arbitrary: tiles that are most latency-sensitive to Kache Kore (Compute, LP Island, HNPU, ZAM) sit in the innermost ring around it. Tiles with looser latency budgets (wireless, camera, security, display) sit in the outer ring, furthest from the cache fabric."
- "Acts as a latency-hiding cache layer for ZAM/DDR6 — hot working sets stay resident here instead of round-tripping to package memory."
- "Shared across CPU, GPU and NPU tiles simultaneously, letting a texture written by a GPU tile or an activation written by HNPU be read by a Compute Tile without leaving the cache hierarchy."

## Stated on other pages (verbatim)

| Page | Quote |
|---|---|
| Hub (x3D section) | "Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache" |
| Hub (node card) | "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A." |
| All 5 CPU pages (cache ladder) | "L4 Kache Kore™ bLLC 4 GB · APU-shared" |
| GPU/Elementalist | "Completed nodes stream to Kache Kore 4 GB bLLC · no PCIe round trip"; "<8 ns" |
| Tile/ZAM | "~8 ns Kache Kore Latency" |
| Technology/ThreadDirector | "Kache Kore over Foveros 2.0 — zero-copy, sub-8ns" |
| Technology/Sonoral | "bLLC (Kache Kore) Shared with CPU/GPU; up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns" |
| skus.json | `cache.bllcGB` 0 / 1 / 2 / 3 / 4 by SKU (X9-599HKX = 4) |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Kache Kore size"**.
- NUMBERS-TABLE row **"Kache latency"**.
- NUMBERS-TABLE row **"Kache node"**.
- NUMBERS-TABLE row **"Kache "−70%""**.
- RESOLUTION-OPTIONS §7. No tile page in V1: hub, CPU pages and catalog only.
