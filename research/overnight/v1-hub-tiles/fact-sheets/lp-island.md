# LP Island (Lunar Eclipse UHE + Darkmont LPE): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub `Intel/Eventide/index.html`, `tile-catalog.js` → `lpisland`. Dossier: [16-LPIsland](../dossiers/16-LPIsland.md).

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| LUNAR ECLIPSE | Base Clock | 1.6 GHz |
| LUNAR ECLIPSE | Max Turbo | 4.8 GHz |
| LUNAR ECLIPSE | Performance target | ≥ PTL P-core (ST) |
| LUNAR ECLIPSE | TDP operating range | 1.2W – 8W |
| LUNAR ECLIPSE | SMT | None |
| LUNAR ECLIPSE | L2 cache | 3 MB/core |
| LUNAR ECLIPSE | Shared with | Kache Kore™ L4 |
| LUNAR ECLIPSE | Process | Intel 06E |
| LUNAR ECLIPSE | Pipeline width | 6-wide decode |
| LUNAR ECLIPSE | Idle power | <0.2W (gate off) |
| DARKMONT | Base Clock | 0.8 GHz |
| DARKMONT | Max Turbo | 3.0 GHz |
| DARKMONT | Min operating power | 0.18W / core |
| DARKMONT | System draw (LPE only) | 1–5W active |
| DARKMONT | Architecture base | PTL E-core, 06E rebin |
| DARKMONT | L2 (shared cluster) | 1 MB / 4-core cluster |
| DARKMONT | Primary use case | BG tasks, video, calls |
| DARKMONT | Undervolt certified | −80mV bin |

## Catalog entry `lpisland` (verbatim)

- **Name:** LP Island · **Codename:** Lunar Eclipse + Darkmont · **Category:** CPU · Efficiency
- **Node:** Intel 06E (0.6nm-class FinFlex GAA)
- **Tagline:** "Always-on. Always present. The tile that never sleeps."
- **Short:** "A self-contained low-power core tile — UHE + LPE cores only. Sits in a cluster of independent 06E/14A-E tiles (Arc Druid, BionzXR, LPNPU) that power up and down together but are physically separate dies."
- "The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down."
- "Lunar Eclipse (UHE — Ultra High Efficiency) cores handle background and idle-adjacent work at a fraction of Compute Tile power."
- "Darkmont (LPE — Low Power Efficiency) cores run in 4-core clusters for the deepest idle states, waking the rest of the package on demand."
- "The LP Island tile itself carries only these two core types — Arc® Druid (LP iGPU), QuickSync BionzXR (media) and LPNPU are separate, independently-clickable tiles that happen to share the LP power cluster."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"LP Island L3"**.
- NUMBERS-TABLE row **"Node PPW gain"**.
- NUMBERS-TABLE row **"Node IPC gain"**.
- NUMBERS-TABLE row **"Atom memory"**.
- Core specs in CPU/LunarEclipse and CPU/Darkmont (covered by the sibling v1-cpu-gpu-sku folder, cpu/); first-assignment class = sibling H3.
