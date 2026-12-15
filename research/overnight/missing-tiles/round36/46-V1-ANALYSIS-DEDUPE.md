# Round 36: dedupe against the two V1-analysis research folders

Research only, not V2. Everything is **proposed**; Francis decides.
Checked: every live item in `ranking/rank_all.py` against `research-overnight/v1-hub-tiles/` and `research-overnight/v1-cpu-gpu-sku/`. In v1-hub-tiles that means INDEX, INNOVATION-INVENTORY (196 V1 technologies, with the overnight proposals that extend each), REACH-DOWN (10 proposed routes) and RECONCILIATION. In v1-cpu-gpu-sku it means INDEX, EXTEND-LEDGER and OPEN-QUESTIONS.

## What these folders are
Both folders mostly **analyse V1**: inventories, number checks, framing and family maps. They propose very little silicon. The only proposals are v1-hub-tiles REACH-DOWN's 10 routes (R1-R10) and v1-cpu-gpu-sku EXTEND-LEDGER's openings to restate V1 numbers more strongly. None of the EXTEND-LEDGER openings is a tile, so none duplicates my items. v1-hub-tiles RECONCILIATION already lined itself up with this folder and found no contradictions.

## Proposals vs proposals
| Mine | Theirs | Label |
|---|---|---|
| PW1 dual-EPR input, PW3+PW4 charge-aware AFFINITY | REACH-DOWN R9 "Docked envelope per family" (thermal-gate pad, Francis rule) | complements: input power vs docked thermal envelope |
| B4 UWB + Thread + NFC; G1 GNSS | REACH-DOWN R10 "Dual S1 made physical on X-line" | complements: radios on the S1 vs a second S1 |
| Everything else | REACH-DOWN R1-R8 (Kache Ray Mesh, Island Prune Slice, Druid backport, RTU4 lite, XeAVX at Druid width, small Elementalist rung, heterogeneous unification, family SPE cluster) | distinct: GPU/CPU reach-down; I have no GPU or CPU core items |

## V1 items my proposals extend (from INNOVATION-INVENTORY)
The inventory maps my early IDs to V1 technologies. Four of my items marked **N** actually extend a V1 item, so they are re-labelled **E**:

| Mine | V1 item it extends (inventory wording) | Old → new |
|---|---|---|
| A2 sensor front-end | "LP Island present on every SKU", "Always-on inference NPU" | N → **E** |
| A1 home tile for Xeon accelerators | V1's SKU-page Xeon accelerators (QAT/DSA/IAA/DLB) and "Memory controller tile on 14A-E" | N → **E** |
| C3 photonic external I/O chiplet | "FiberOptic-VEROS photonic interconnect" | N → **E** |
| B5 integrated SIM in the PSM | "5G Sub-6/mmWave on the same tile" | N → **E** |

These were already E and are confirmed: C1 (Kache), C5 (ZAM compute logic, now merged into tile-tech Z3), C7 (tile sleep/wake, true tile power-cut), A3 (Turbo Boost Max 5.0 telemetry), ST1b (DirectStorage 2.0 pipeline) and C2 (PSM, merged into tile-tech P1).

## Questions overlap
The v1-cpu-gpu-sku OPEN-QUESTIONS file has no question on battery gaming power, ZAM idle, hibernate reserve, GNSS or package power delivery, so my brief questions 14-16 don't duplicate it.

## Effect
- No new merges.
- Four N → E re-labels.
- Two complements recorded.
- About 45 distinct items remain: 9 merged into tile-tech, 0 into the V1-analysis folders.
