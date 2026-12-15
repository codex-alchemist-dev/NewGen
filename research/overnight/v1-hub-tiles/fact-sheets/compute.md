# Compute Tile (Solar Eclipse UHP + Sunset Cove DP + Venusmont SPE): V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** hub `Intel/Eventide/index.html`, `tile-catalog.js` → `compute`.

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| SOLAR ECLIPSE | Base Clock | 2.4 GHz |
| SOLAR ECLIPSE | Max Turbo (TBM 5.0) | 6.0 GHz |
| SOLAR ECLIPSE | V8 HyperBOOST | 10 GHz |
| SOLAR ECLIPSE | Burst Duration | ~8–40ms / cycle |
| SOLAR ECLIPSE | SMT | None |
| SOLAR ECLIPSE | Process | Intel 04A |
| SOLAR ECLIPSE | Pipeline width | 8-wide decode |
| SOLAR ECLIPSE | L0 extra-LL cache | 96 KB/core |
| SOLAR ECLIPSE | L2 cache | 4 MB/core |
| SOLAR ECLIPSE | Octet burst grouping | 8-core V8 firing |
| SOLAR ECLIPSE | HW scheduler use | Pre-distributed |
| SOLAR ECLIPSE | Core size | Large (thermal) |
| SUNSET COVE | Base Clock | 2.1 GHz |
| SUNSET COVE | Max Turbo | 5.2 GHz |
| SUNSET COVE | SMT | 2T / core (P-SMT) |
| SUNSET COVE | Logical threads | 2× core count |
| SUNSET COVE | Pipeline width | 10-wide decode |
| SUNSET COVE | OOO ROB depth | 720 entries |
| SUNSET COVE | L0 extra-LL cache | 128 KB/core |
| SUNSET COVE | L2 cache | 6 MB/core |
| SUNSET COVE | Execution ports | 20 (dual-thread aware) |
| SUNSET COVE | V8 HyperBOOST | Not supported |
| SUNSET COVE | IPC class | Highest on-chip |
| VENUSMONT | Core density | 9× per UHP footprint |
| VENUSMONT | Base Clock | 1.8 GHz |
| VENUSMONT | Max Turbo | 3.6 GHz |
| VENUSMONT | Pipeline width | 4-wide decode |
| VENUSMONT | L0 cache | 24 KB/core shared |
| VENUSMONT | Shared L2 | 2 MB / 9-SPE cluster |
| VENUSMONT | Max in X500 | 288+ cores |
| VENUSMONT | Power state | Per-core fine gate |
| VENUSMONT | ISA extensions | AVX-512, VNNI2 |
| VENUSMONT | Scheduling | HW Thread Director |

## Catalog entry `compute` (verbatim)

- **Name:** Compute Tile · **Codename:** Solar Eclipse + Sunset Cove + Venusmont · **Category:** CPU
- **Node:** Intel 04A (0.4nm-class GaNSi GAA)
- **Tagline:** "The heterogeneous performance core cluster."
- **Short:** "One repeatable performance tile carrying three distinct core micro-architectures side by side."
- "Each Compute Tile is a single reticle carrying three purpose-built core designs: Solar Eclipse (UHP — Ultra High Performance), Sunset Cove (DP — Dense Performance) and Venusmont (SPE — Scalar Parallel Engine)."
- "Solar Eclipse (UHP) is the flagship single-thread core, home to V8 HyperBOOST — all 8 UHP cores firing in a Ford Mustang V8-inspired offset sequence (1-4-6-3-8-5-7-2) to sustain an effective 10 GHz across 8–40ms burst windows. Unleashed AFFINITY™ only; auto-disabled on battery."
- "Sunset Cove (DP) trades a fraction of peak clock for area efficiency, packing more cores per tile for throughput-bound multi-threaded work."
- "Venusmont (SPE) is a scalar-parallel cluster design descended from Intel's E-core lineage, run in 9-wide clusters sharing L1/L2 for extreme core-count density."
- "All three core types share a per-tile 24MB L3 slice and are scheduled as one fabric by the dedicated Thread Director tile."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Total CPU cores"**.
- NUMBERS-TABLE row **"Core mix per Compute Tile"**.
- NUMBERS-TABLE row **"UHP base / turbo"**.
- NUMBERS-TABLE row **"V8 HyperBOOST"**.
- NUMBERS-TABLE row **"CPU L3 per Compute Tile"**.
- NUMBERS-TABLE row **"X9 L0 total"**.
- NUMBERS-TABLE row **"X9 L1 total"**.
- NUMBERS-TABLE row **"X9 L2 total"**.
- Core specs in the three CPU pages (sibling v1-cpu-gpu-sku/cpu/).
