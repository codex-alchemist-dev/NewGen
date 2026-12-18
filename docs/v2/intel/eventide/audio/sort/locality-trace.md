# SoRT V2: locality trace (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Owed since round 2: the hit rates behind R4 (favoured by Francis, "Go to ~85×") and Atom A were assumptions. This trace measures them. Status: **measured on a synthetic scene in a simple simulator**; it is evidence, not silicon. Tool: `tools/locality/trace.c` (build `cc -O2 -o trace trace.c -lm`); raw output `tools/locality/matrix.out`.

## Setup
- **Scene:** 192 rooms (16 × 12 grid, 6 × 5 × 3 m each), tessellated walls with doorways, floors, ceilings, 10 furniture boxes per room: 2.22 M triangles, ~11,600 per room (V1's proxy is 8,400 per scene region). BVH8 of 203,221 nodes = **15.5 MB at 80 B per node**, inside V1's 14–60 MB scene range, and 4× larger than S5, so S5 cannot just hold everything.
- **Rays:** half listener-rooted, half from 64 sources within ±1.5 rooms; 3 bounces, specular with 30% diffuse scatter. Listener walks at 1.5 m/s (real 2.67 ms blocks); also 300 m/s and 5,000 m/s (≈13 m per block, a teleport every block) as stress cases. First block is warm-up and is not counted.
- **Caches:** per-lane L0 32 KB × 32 lanes → shared S5 4 MB → bLLC (R4). Atom: 2 lanes × 32 KB L0 → 1 MB store → DRAM. Second-chance (clock) replacement. Each node and each leaf triangle block is one 80 B entry.
- **Sorting:** rays binned by origin room, direction octant and 16 azimuth bins, then split into contiguous chunks per lane. Unsorted: round-robin.

## Results (hit share of all fetches: nodes + leaf blocks)

| Paths per block | Sorted | L0 | S5 | bLLC | Atom: L0 / store / DRAM |
|---|---|---|---|---|---|
| 6,144 (V1) | no | 65.6% | 32.8% | 1.58% | 59.7 / 33.5 / 6.8% |
| 6,144 | yes | 77.5% | 20.9% | 1.56% | 77.5 / 16.0 / 6.5% |
| 198,000 | no | 65.9% | 33.8% | 0.29% | 59.8 / 33.4 / 6.8% |
| 198,000 | yes | 80.2% | 19.3% | 0.48% | 80.2 / 18.7 / 1.15% |
| **522,000 (R4)** | **yes** | **80.4%** | **19.3%** | **0.24%** | 80.4 / 18.9 / 0.66% |
| 522,000 | no | 66.2% | 33.6% | 0.28% | 59.6 / 33.5 / 6.9% |
| 198,000, teleport each block (5,000 m/s) | yes | 80.3% | 19.4% | 0.30% | 80.3 / 18.8 / 0.85% |

Walking speed 1.5 vs 300 m/s changed nothing measurable (matrix.out).

**Steps per path measured: 44.3–44.8** (V1's numbers imply ~42). That is a useful cross-check of V1. Plus **~9.5 leaf triangle-block fetches per path**, which the round-2 model left out.

## Assumed vs measured
- R4 assumed L0 80 / S5 19 / bLLC 1%. **Measured 80.4 / 19.3 / 0.24%** (sorted). The bLLC share is 4× better than assumed. Unsorted gives 66 / 34 / 0.3%, so sorting mostly moves hits from S5 into L0.
- Atom A assumed 95% store hit. **Measured, sorted: 0.66–1.15% to DRAM** (L0 + store ≈ 99%). Unsorted: 6.8% to DRAM. **On Atom, ray sorting is essential.**

## Gains re-run with measured rates (energy per path = fetches × mix energy + 6 pJ logic per node visit; 210 mW TE per die)

| Route | nJ per path | Ray-paths per block per die | × V1 | Steps/s needed |
|---|---|---|---|---|
| **R4, measured, sorted** | 1.20 | 468,600 | **~76×** | 7.8 G (32 lanes give 8.3 G: fits) |
| R4, measured, unsorted | 1.35 | 414,700 | ~67× | 6.9 G |
| R4, round-2 assumption (no leaf fetches, 42 steps) | 1.04 | 535,900 | ~87× | 8.4 G |
| R1 Kache only, with measured fetch count | 14.2 | 39,500 | ~6.4× (was 8.3×) | 0.66 G |
| **Atom A, measured, sorted** (1 MB store + 2 × 32 KB L0) | 2.76 | 202,600 | **~33×** (was 14×) | 3.4 G (needs 2 lanes) |
| Atom A, measured, unsorted | 10.8 | 52,000 | ~8.5× | 0.87 G |

**Reading:** R4 lands at **~76×** once leaf fetches are counted (round 2 said ~85× without them). The hit rates are better than assumed; the drop comes from the ~9.5 extra leaf fetches per path. Atom A does much better than estimated (~33×) as long as rays are sorted, and needs 2 lanes. These figures assume Atom A gets the same 2 × 32 KB L0 as the sim.

## Limits (flagged)
- Synthetic box-room scene; real game levels (outdoor, foliage, irregular geometry) may have less locality.
- No real decimated `.ablx` proxy; the scene is tessellated more finely per room than V1's 8,400 triangles.
- Clock replacement, not true LRU; leaf blocks are counted as 80 B.
- Energy per bit and 6 pJ logic are still estimates (round-2 model).

## Pushing back toward 85× (priced Dec 17)

Base is R4 measured: 76×, 1,195 pJ per path (44.6 node fetches + 9.7 leaf fetches, 6 pJ logic per node visit). Energy per bit is weighted by the measured hit mix.

| Option | pJ per path | × V1 | Steps/s needed | Added area per die (04A cell, est.) |
|---|---|---|---|---|
| R4 measured (32 KB L0) | 1,195 | 76× | 7.8 G | — |
| + leaf triangle blocks compressed 2× (40 B: vertices quantized to the leaf box, shared vertices) | 1,112 | 82× | 8.4 G | decode logic only |
| + leaf blocks compressed 4× (20 B) | 1,071 | **85×** | 8.7 G | decode logic only |
| + leaves co-fetched in the parent node's line (40 B leaves) | 1,112 | 82× | 8.4 G | none |
| **L0 64 KB per lane (measured: L0 87.4 / S5 12.2%) + 2× leaf compression** | 1,044 | **87×** | 9.0 G | +0.14 mm² (32 × 32 KB more) |

Notes:
- **Measured:** doubling L0 to 64 KB per lane raised L0 hits from 80.2% to 87.4% (198k paths, sorted; `trace.c` arg 10).
- **Co-fetch vs compression:** both move the same bits, so the energy is the same. Co-fetch also fixes the leaf miss rate: leaves miss S5 ~10× more often than nodes (0.9–1.8% vs 0.09–0.18%), because they are fetched as separate lines. With co-fetch, leaves inherit the node's hit rate and the separate access disappears.
- **Lanes:** anything above ~83× needs more than 32 lanes × 0.26 G steps/s (8.3 G). The 64 KB + compression row needs **36 lanes** (+4 lanes, ~0.01–0.06 mm²).
- **Precedent:** compressed-leaf BVHs (Benthin, Wald, Woop, Áfra, "Compressed-Leaf Bounding Volume Hierarchies", HPG 2018); quantized wide-BVH nodes (Ylitie et al., HPG 2017). Acoustic proxies are already decimated 250:1, so vertex quantization to the leaf box costs no audible accuracy (estimate). The intersection test must stay watertight.
- **Recommended for the slide:** R4 + leaf co-fetch with 2× compressed leaves + 64 KB L0 + 36 lanes ≈ **87×**, about +0.2 mm² over R4. Proposed, not decided.
