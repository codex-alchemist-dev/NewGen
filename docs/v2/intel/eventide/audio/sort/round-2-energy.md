# SoRT V2 round 2: where the energy goes per ray-step

Status: **Proposed, awaiting Francis.** Every number here is an estimate from `tools/energy_model.py` (output in `tools/energy_model.out`). Inputs are listed in the script and below. Nothing is measured.

## 1. The two V1 denominators (conflict #6, restated)

| V1 line | Rate | Energy at V1's 210 mW TE peak |
|---|---|---|
| "96M ray-steps/s @ 210 mW peak" | 96 M steps/s | **2,187 pJ/step** |
| "9 ns bLLC round-trip would cost ~22 potential ray-steps" | 2.44 G steps/s | **86 pJ/step** |

The model below reconciles them. If every BVH node comes from bLLC (V1's memory model, "duplicates nothing"), a step costs about 1 nJ, which gives roughly V1's 96M steps/s at 210 mW. The 2.44 G/s figure is what the traversal logic could do if the node data were already local. So both V1 lines can be true at once: **the logic runs at ~2.4 G/s, and memory holds it to ~0.1–0.2 G/s.** That gap is SoRT V2's headroom.

## 2. Where the data lives per step

One step = one visit to an 8-wide BVH node (8 child-box tests), plus amortized leaf-triangle tests.

| Item | V1 | V2 proposal | Source / precedent |
|---|---|---|---|
| Node format | Not stated ("walks the same BVH the GPU uses"; RTU5 V2 = BVH8 + oriented boxes) | BVH8 with 8-bit quantized child boxes: ~80 B per node instead of ~256 B | Ylitie, Karras, Laine, "Efficient Incoherent Ray Traversal on GPUs Through Compressed Wide BVHs" (HPG 2017) |
| Box test | Not stated | Reduced-precision, conservative (watertight) box tests on the quantized boxes | Vaidyanathan et al., "Watertight Ray Traversal with Reduced Precision" (HPG 2016) |
| Per-core node SRAM ("L0") | None | ~32 KB per sound core for the top of the tree and the current treelet | GPU RT units' private node caches |
| Per-die treelet cache (S5) | None ("One cache. One exception.") | ~4 MB shared per die | Treelet prefetching (MICRO 2023), kept for RTU5 |
| Ray coherence sorting | None | Rays binned by origin and direction before traversal, so neighbouring rays reuse the same treelets | RTU5 ray/hit sorting unit (kept); GPU ray reordering (SER) |
| Rest of the BLAS | bLLC (Kache Kore) | bLLC; ZAM/DRAM on Atom (no Kache Kore) | V1 Sonoral; V2 Kache sizes |

Energy per bit used (mid values; ranges in the script): per-core L0 0.02 pJ/bit, S5 0.05, bLLC 0.5 (range 0.1–1.0), DRAM 4. Logic per step: 20 pJ with FP32 boxes, 6 pJ with quantized boxes.

## 3. pJ per step and rays at V1 power (210 mW TE per die)

| Case | pJ/step | Of which node fetch | Ray-paths per 2.67 ms block per die | × V1 (6,144) |
|---|---|---|---|---|
| A. V1 memory model, raw nodes | 1,044 | 1,024 | 12,800 | 2.1× |
| **B. Without S5:** compressed nodes + quantized boxes, every node from bLLC | 326 | 320 | 40,900 | **6.7×** |
| C. With S5 + L0, raw nodes, unsorted (hits 50 / 45 / 5% bLLC) | 138 | 118 | 96,800 | 15.8× |
| D. With S5 + L0 + coherence sorting, raw nodes (70 / 28 / 2%) | 84 | 78 | 159,000 | 25.9× |
| **E. With S5 + L0 + sorting + compressed nodes** (80 / 19 / 1%) | 26 | 20 | 522,000 | **~85×** |
| Atom without S5 (nodes from DRAM) | 2,566 | 2,560 | 5,200 | 0.8× |

Sensitivity to bLLC energy (0.1 / 0.5 / 1.0 pJ/bit): B = 31× / 6.7× / 3.4×; E = 95× / 85× / 76×. **E barely moves, because almost nothing leaves the die. B depends entirely on the bLLC figure.**

**For Francis's report (S5 touches "One cache. One exception."):**
- Without S5, V1's memory principle stays intact. Compressed nodes and quantized boxes give about **3–30×**, ~7× at mid values. Atom gains nothing, and does worse than V1 if its BLAS sits in DRAM.
- With S5 (plus per-core L0, coherence sorting and compressed nodes), SoRT gets about **75–95× V1's rays at V1's power**. This fixes Atom too, and the answer hardly depends on bLLC energy.

Must come true: the hit rates (80 / 19 / 1% in case E) are assumptions. They need a trace of acoustic BLAS locality on real scenes. A 4 MB S5 holds about 52,000 compressed nodes, enough for the ~1,200-node proxy of one room many times over, but V1 scenes are 14–60 MB in total.

Area (estimate): 4 MB S5 + 32 × 32 KB L0 = 5 MB ≈ 42 Mbit × 0.0075 µm² ≈ 0.31 mm² of cells, ~0.55 mm² with periphery, about 8% of a 7.2 mm² die.

## 4. X9 tier with one cluster per die (Q1, proposed)

| Tier | Dies | V1 ray-paths/block | V2 without S5 (B) | V2 with S5 + compressed (E) | V1 sources | V2 sources (S6, 1,024/die) |
|---|---|---|---|---|---|---|
| Core 500 (C) | 1 | 6,144 | 40,900 | 522,000 | 64 | 1,024 |
| Atom, Atom Ultra, Core i500, Core Ultra (A/P/I/U) | 2 | 12,288 | 81,800 | 1.04 M | 128 | 2,048 |
| Xeon / X9 (X) | 4 (two 2-high stacks, N2) | 24,576 | 164,000 | **2.09 M** | 256 | 4,096 |

X9 SoRT power at full use: 4 × 381 mW = 1.52 W (section 5). The heat is spread across two 2-high stacks of 7.2 mm² each: about 0.76 W per stack, ≈0.11 W/mm². That is trivial next to the compute tiles.

## 5. Joint SoRT + Klangkerne power table (fixes conflict #3; to agree with the Klangkerne thread)

V1 numbers used: "412 mW Peak combined", "31 mW Raw mode" (SoRT never invoked), "1.8 mW Idle", TE "210 mW peak". With one cluster per die, V1 itself implies **SoRT die peak = 412 − 31 = 381 mW**: TE 210 mW, plus DU, BDU and IRA together 171 mW.

Proposal: each SoRT die keeps V1's 381 mW peak, and V2 spends its efficiency on rays, not on a higher peak. Klangkerne base numbers are V1's until the Klangkerne thread changes them.

| Tier | Klangkerne base (raw mode) | SoRT dies × 381 mW | Peak combined | Idle (tile) |
|---|---|---|---|---|
| Core 500 | 31 mW | 1 × 381 | **412 mW** (= V1) | 1.8 mW |
| A / P / I / U | 31 mW | 2 × 381 | **793 mW** | 1.8 mW (if the second die adds only gated leakage; Klangkerne to confirm) |
| Xeon / X9 | 31 mW | 4 × 381 | **1,555 mW** | to confirm |

HWTD wakes dies and cores only as the scene needs (S2), so most titles never reach these peaks.

V1's benchmark scene (6,144 paths, 64 sources) in V2, case E: TE ≈ 96.6 M steps/s × 26 pJ ≈ **2.5 mW**. If DU, BDU and IRA stay at V1's share of the benchmark (118 × 171/381 ≈ 53 mW), the whole V1 benchmark costs about **56 mW instead of 118 mW**. That is conservative, because only the traversal energy was improved.
