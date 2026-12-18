# SoRT V2 round 2: where the energy goes per ray-step

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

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
| Rest of the BLAS | bLLC (Kache Kore) | bLLC; on-package LPDDR6X on Atom (no Kache Kore, no ZAM) | V1 Sonoral; V2 Kache sizes |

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

## 5. Joint SoRT + Klangkerne power table (fixes conflict #3). Proposed; numbers agreed with the Klangkerne thread via the coordinator, Dec 17

Klangkerne thread's figures: idle ≤1.8 mW; raw mode 31 mW (25 mW digital + 6 mW analog); full RT at 64 sources about 40–60 mW digital on the base die. Headphone output drive (V1: "200mW @ 32Ω") is stated **separately**, so the amplifier never eats SoRT's budget. A gated second SoRT die adds leakage only.

Keeping V1's "412 mW Peak combined" for Core 500, with the Klangkerne base at its full-RT upper bound (60 digital + 6 analog = 66 mW), the **SoRT die peak is 412 − 66 = 346 mW**: TE 210 mW, plus DU, BDU and IRA together 136 mW. Proposal: each die keeps 346 mW and V2 spends its efficiency on rays, not on a higher peak.

| Tier | Klangkerne base, full RT | SoRT dies × 346 mW | Peak combined (excl. headphone drive) | Idle (tile) |
|---|---|---|---|---|
| Core 500 | 66 mW | 1 × 346 | **412 mW** (= V1) | ≤1.8 mW |
| A / P / I / U | 66 mW | 2 × 346 | **758 mW** | ≤1.8 mW + second-die leakage |
| Xeon / X9 | 66 mW | 4 × 346 | **1,450 mW** | ≤1.8 mW + three dies' leakage |

Headphone drive: up to 200 mW at 32 Ω, on top of the table.
HWTD wakes dies and cores only as needed (S2), so most titles never reach these peaks.

V1's benchmark scene (6,144 paths, 64 sources) in V2, case E: TE ≈ 96.6 M steps/s × 26 pJ ≈ **2.5 mW**. If DU, BDU and IRA keep V1's share (118 × 136/346 ≈ 46 mW), the SoRT side of the benchmark costs about **49 mW instead of 118 mW** (conservative, because only the traversal energy was improved).

## 6. Short-block mode (S8): traversal time inside the 1.33 ms block

The Klangkerne thread's short-block waterfall is 3.7 ms full-RT motion-to-ear and gives traversal ≤1.05 ms.

| Workload per die | Steps | V1 rate (96 M/s) | V2 case B (0.64 G/s) | V2 case E (8.23 G/s) |
|---|---|---|---|---|
| V1 benchmark (6,144 paths × 42 steps) | 258 k | 2.69 ms (does not fit) | 0.40 ms | **0.03 ms** |
| Largest budget that fits in 1.05 ms | — | — | 16,000 paths (2.6× V1) | **206,000 paths (33× V1)** |

**Confirmed: traversal fits in ≤1.05 ms in both V2 cases.** In short-block mode (opt-in through listener.h; 2.67 ms stays the default), HWTD caps each die's ray budget at the 1.05 ms figure (206 k paths with S5, 16 k without). The full 2.67 ms budgets in section 3 apply to normal blocks only. V1's own rate could not run short blocks at all.

## 7. Logic cap: lanes needed for the ~85× (case E)

Case E needs 210 mW ÷ 26 pJ ≈ **8.1–8.2 G steps/s** per die. V1's "22 steps per 9 ns" implies one traversal pipeline at about **2.44 G steps/s** (one step per clock at the 0.4 ns / 2.5 GHz LUT cycle). With one V1-style pipeline, the gain is capped by logic, not energy.

| For Francis's report | Steps/s per die | Ray-paths per 2.67 ms block per die | × V1 | TE power |
|---|---|---|---|---|
| Logic-capped: S5 + compressed nodes, one V1-rate pipeline | 2.44 G | 155,000 | **~25×** | ~63 mW (2.44 G × 26 pJ) |
| With extra lanes: S5 + compressed + S4 sound cores | 8.2 G | 522,000 | **~85×** | ~210 mW (V1's TE peak) |

**Sizing the extra lanes.** The target needs ~3.4× one V1 pipeline. Two ways to get it:
- **4 fast lanes at ~2.5 GHz.** Smallest area, but 2.5 GHz needs a higher voltage than 04A's 0.25–0.30 V floor. Logic energy rises roughly with V² (estimate ~4× at 0.5 V), so the step cost goes to ~44 pJ and the gain drops to ~50×. Not recommended.
- **32 slow lanes at ~0.26 G steps/s each (~260 MHz, near the 0.25–0.30 V floor).** This is S4 (sound cores). It keeps the 6 pJ logic figure, and HWTD gates lanes the scene doesn't need. **Recommended.**

**Area of 32 lanes (estimate).** One lane is 8 reduced-precision box testers, a triangle tester, a ray stack and control. That is roughly 1–2 M transistors, taken as 2–20 M with a 10× margin for wiring and pipeline state. At 04A's ~1,400 MTr/mm² (85× Intel 22 nm's ~16.5 MTr/mm²), 32 lanes ≈ **0.05–0.45 mm²**. Each lane's 32 KB L0 is already counted in the 0.55 mm² of SRAM. **Total added: about 0.6–1.0 mm², 8–14% of the 7.2 mm² die.**

**Power check against the 346 mW die peak.** TE at 8.2 G steps/s × 26 pJ ≈ 214 mW, about V1's 210 mW TE share. DU, BDU and IRA stay within 136 mW. **Die peak stays at ~346 mW.** Leakage from the extra lanes is gated by HWTD when they're idle (04A HVT leakage ~1 pA/µm; not computed per lane).

**Must come true (flagged):**
1. **The 80 / 19 / 1% hit rates (L0 / S5 / bLLC) are assumptions.** They need a locality trace of acoustic BLAS traversal on real scenes, with and without coherence sorting. Every × figure with S5 depends on them.
2. A lane's step costs ~6 pJ of logic at ~0.25–0.30 V (estimate, not synthesized).
3. Box testers on 8-bit quantized boxes stay conservative (no missed hits); the HPG 2016 method shows this is possible.

**Node check (Dec 17).** V1 puts the SoRT die on **Intel 04A** in every place it names a node: the Klangkerne page ("7.2 mm² SoRT die · Intel 04A"), the Sonoral badge ("Intel 04A · 7.2 mm²"), `tile-catalog.js` (`node: "Intel 04A"`) and the SKU generator ("Process Node: Intel 04A"). The Klangkerne base die is 14A-E. So §7's 04A voltage floor (0.25 V, Vmin Ladder 0.25/0.30/0.35 V) and density (85× logic, 12.3× SRAM vs Intel 22 nm) are the right ones. No change.

## 8. Exact figures for the Kache route and for Atom (`tools/kache_route.py`, output in `tools/kache_route.out`)

Inputs: Kache Kore at 0.4 pJ/bit (coordinator figure), 80 B compressed BVH8 node, 6 pJ quantized-box logic, per-core L0 at 0.02 pJ/bit, 210 mW TE per die, 42 steps per ray-path. All estimates.

**Does a 32 KB per-core L0 count against "One cache. One exception."?** Yes. V1: "SoRT owns almost no memory ... The design duplicates nothing — except one 8 KB table, on purpose" and "The Material Coefficient LUT is the single deliberately local structure ... nothing else made that case." An L0 holds copies of BLAS nodes that also live in bLLC, so it duplicates data. It is a cache, not traversal-register state. (Ray stacks and the IRA's 2,048-tap staging buffer are working state, which V1 does not count.) So the L0, like S5, is a Francis call.

| Route | pJ/step | Steps/s per die | Ray-paths per block per die | × V1 |
|---|---|---|---|---|
| **1. Kache only, no L0** (keeps "One cache. One exception.") | **262** (256 fetch + 6 logic) | 0.80 G | 50,900 | **8.3×** (confirmed) |
| 2a. L0 32 KB at 80% hit + Kache, one V1-rate pipeline | 67 | 2.44 G (logic cap) | 155,000 | **25×** |
| 2b. Same, 32 slow lanes (S4) | 67 | 3.11 G | 198,000 | **32×** |
| (Round 2 case E: S5 4 MB + L0 + sorting, 32 lanes) | 26 | 8.2 G | 522,000 | ~85× |

**Logic cap:** every figure above ~25× relies on S4's 32 slow lanes. One V1-rate pipeline stops at 2.44 G steps/s, which is ~25×.

### Atom (no Kache Kore; BLAS in LPDDR at ~4 pJ/bit)

| Atom option | pJ/step | Ray-paths per block per die | × V1 | Added area per die |
|---|---|---|---|---|
| 3a. As V1 (nothing local) | 2,566 | 5,200 | **0.8×** (worse than V1's stated rate) | — |
| Proxy simplification alone (1,000:1 instead of 250:1) | ~2,566 | ~5,200–6,500 | ~0.8–1.0× (still memory-bound; fewer steps per path, estimate) | — |
| **3b. 1 MB node store, Atom only, 95% hit** | 152 | 87,600 | **14×** | ~0.10 mm² |
| **3c. 1 MB store + 1,000:1 proxy (4× smaller, 98% hit), 1 pipeline** | 76 | 155,000 | **25×** (logic cap) | ~0.10 mm² |
| 3c′. Same with 2 lanes | 76 | 175,000 | 28× | ~0.10 mm² + one lane |

Sizing: one room's 8,400-triangle proxy is about 1,200 compressed nodes (~96 KB) plus about 300 KB of quantized triangles, so 1 MB holds the listener's room and its neighbours (3b). With a 4× coarser proxy, it holds about 4× more (3c). 1 MB of 04A SRAM is ≈0.063 mm² of cells, ~0.10 mm² with periphery.

The Atom store is also a local cache, so it breaks "One cache. One exception." on Atom too. It belongs in Francis's report with the others.

Must come true for Atom: a 1,000:1 acoustic proxy sounds acceptable (V1 already uses 250:1), and the 95/98% hit rates hold. Both need the same locality trace as case E.

## 9a. Francis's pick (Dec 17, 20:55 UTC card): "Go to ~85×"

Francis chose "Go to ~85×" on the card asking whether to allow SoRT a second local cache. Recorded as **favoured by Francis, still proposed** (nothing is locked):
- **R4:** S5 4 MB treelet cache + 32 KB L0 per lane + 32 slow lanes (S4) + ray coherence sorting, ~85× V1 rays per die at V1's 210 mW TE share, ~0.6–1.0 mm² per die.
- **Atom A:** 1 MB node store on Atom (no Kache Kore), ~14×, ~0.10 mm² per die. Atom B (1,000:1 proxy) is not covered by the pick; it stays a separate Francis call.
- **Locality trace done (locality-trace.md):** measured R4 hits 80.4 / 19.3 / 0.24% (better than assumed). Counting ~9.5 leaf fetches per path that round 2 left out, R4 is **~76×**, not ~85×. Atom A is **~33×** with ray sorting (6.4–8.5× without). R1 Kache-only is ~6.4×.

**V2 rewording of V1's "One cache. One exception." (proposed):** "The world stays in Kache Kore. The neighbourhood stays on the die." Plain meaning: the full acoustic BLAS lives in Kache Kore (or memory on Atom); each SoRT die keeps the listener's surrounding treelets in its own node caches, next to V1's material LUT.

## 9. Route summary for Francis's slide (one row per route; per die; × V1's stated 6,144 ray-paths per block)

| Route | Gain | Added area per die (estimate) | V1 rule it breaks |
|---|---|---|---|
| V1 as stated | 1× | — | — |
| **R1. Kache only:** compressed BVH8 nodes + quantized box tests, nodes fetched from Kache Kore | **8.3×** | ~0 (node decode in existing logic) | **None** |
| R2. R1 + one 32 KB node L0, one V1-rate pipeline | 25× | ~0.005 mm² | "One cache. One exception." |
| R3. R1 + 32 KB L0 per lane, 32 slow lanes (S4) | 32× | 0.21–0.61 mm² | "One cache. One exception." |
| R4. R3 + 4 MB treelet cache (S5) + ray sorting | **~76× (measured locality, locality-trace.md)**; round-2 estimate was ~85× | 0.6–1.0 mm² | "One cache. One exception." |
| R4+. R4 + compressed leaves co-fetched with nodes + 64 KB L0 + 36 lanes | ~87× | ~0.8–1.2 mm² | "One cache. One exception." |
| Atom A. 1 MB node store + 2 × 32 KB L0 (Atom only); **ray sorting mandatory** | **~33× sorted (measured)**; ~8.5× unsorted | ~0.10 mm² | "One cache. One exception." |
| Atom B. 1 MB store + 1,000:1 acoustic proxy | 25× (28× with 2 lanes) | ~0.10 mm² (+1 lane) | "One cache. One exception." **and** V1's "decimates the graphics mesh 250:1" |

Every gain above ~25× relies on S4's 32 slow lanes. Every route with local node storage needs the locality trace to confirm its hit rate.

**SRAM area basis (re-derived Dec 17, Lumen check).** The 04A bitcell is 0.0075 µm² (0.092 µm² Intel 22 nm HD cell ÷ the 12.3× SRAM density in NODE-COMPARISON; nodes/04A/README.md flags it as beyond any roadmap). 32 KB = 262,144 bits → 0.0020 mm² of raw array. Small arrays carry heavy periphery (×2–2.5) → **~0.004–0.005 mm² per 32 KB** (my earlier 0.003 used a large-array factor and was low). 32 × 32 KB = 0.063 mm² raw → ~0.16 mm². 4 MB S5 = 0.25 mm² raw → ~0.40 mm² (large-array ×1.6). Atom's 1 MB store = 0.063 raw → ~0.10 mm². If the 0.0075 µm² cell is not met and the cell stays at today's N2 0.0175 µm², every SRAM figure is ×2.3 (32 KB ≈ 0.01 mm², matching Lumen's estimate).

**V1-vs-V1 conflict, for its own line in the report: Atom's ray budget.** V1 states 6,144 ray-paths per cluster on Atom (×2 clusters) and also places the acoustic BLAS in Kache Kore, which Atom does not have. V1's own design on Atom's LPDDR gives ~0.8× of the stated figure.

**Francis's call:** Atom B changes V1's "decimates the graphics mesh 250:1" to 1,000:1 on Atom.

**Atom's 0.8× is a V1 shortfall, not a V2 regression.** V1 states 6,144 ray-paths per cluster on every tier, Atom included (×2 clusters). But V1 also puts the BLAS in Kache Kore, which Atom does not have (v1-conflicts #10). Applying V1's own memory design to Atom's LPDDR gives about 0.8× of V1's stated budget. So V1's Atom figure is not supported by V1's own architecture. No V2 route makes Atom worse than V1. R1 cannot help Atom because it needs Kache; Atom A or B is needed to reach or beat V1's stated number on Atom.
