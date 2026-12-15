# V1 Eventide: derived-number audit

Overnight research (not V2). This file rebuilds V1's headline numbers from V1's own unit counts and clocks, and checks the hub family cards against `skus.json`.
Sources: `sources/HUB.txt` (GPU lineup, lines ~745–1010; family cards, ~1385–1440), `GPU_Elementalist.txt`, `GPU_Druid.txt`, `Intel/Eventide/SKU/skus.json` on main @ e240fba.
Real-world reference figures are standard public specs: RTX 5090 = 21,760 shaders, 176 ROPs, ~2.41 GHz boost, ~104.8 TFLOPS FP32, ~1.79 TB/s. V1's Elementalist page itself lists the 5090 at "~105 TFLOPS" and "~1.8 TB/s".

## 1. Elementalist E-series (hub GPU lineup)

| SKU | Xe5 cores | Shaders (V1) | Cores × 512 | Clock | FP32 TFLOPS (derived, 2 FLOP/clk) | Pixel fill V1 → derived (ROPs × clk) | Texture fill V1 → derived (TMUs × clk) | XMX5 TOPS V1 | TOPS/unit |
|---|---|---|---|---|---|---|---|---|---|
| E1080 (per tile) | 220 | 112,640 | ✓ | 2.5 GHz | **563** | 800 → 800 ✓ | 2,200 → 2,200 ✓ | 16,958 | 9.635 |
| E770 | 48 | 24,576 | ✓ | 3.3 | 162 | 231 → 231 ✓ | 634 → 634 ✓ | 3,700 | 9.635 |
| E750 | 22 | 11,264 | ✓ | 3.2 | 72 | 102 → 102 ✓ | 282 → 282 ✓ | 1,696 | 9.636 |
| E580 | 18 | 9,216 | ✓ | 3.1 | 57 | 81 → 81 ✓ | 223 → 223 ✓ | 1,387 | 9.632 |
| E560 | 12 | 6,144 | ✓ | 3.0 | 37 | 54 → 54 ✓ | 144 → 144 ✓ | 925 | 9.635 |
| E390 | 10 | 5,120 | ✓ | 2.9 | 30 | 41 → 41 ✓ | 116 → 116 ✓ | 771 | 9.638 |
| E380 | 8 | 4,096 | ✓ | 2.8 | 23 | 34 → 34 ✓ | 90 → 90 ✓ | 617 | 9.641 |
| E310 | 6 | 3,072 | ✓ | 2.7 | 17 | 22 → 22 ✓ | 65 → 65 ✓ | 462 | 9.625 |

**What holds:**
- Shader counts (512 per Xe5 core), pixel fill and texture fill are all exact. V1's GPU table was clearly built from a formula.
- The ROP ratio is steady at about 1.45 per core. TMUs are 4 per core.

**Findings:**
1. **XMX5 TOPS ignore clock.** Every tier gets 9.635 TOPS per XMX unit, whether it runs at 2.5 or 3.3 GHz, even though fill rates in the same cards scale with clock. If TOPS followed clock like the fill rates, E770 would be ~4,884 TOPS (not 3,700), and the E1080 tile would be ~16,958 at 2.5 GHz (as stated). Possible reading: TOPS are quoted at a common 2.5 GHz reference clock. V1 doesn't say so. For V2, either state the reference clock or scale TOPS with clock.
2. **XMX5 rate per unit.** 9.635 TOPS ÷ 2.5 GHz = **3,854 ops/clk per XMX unit**, about 1,927 MACs/clk. For comparison, real Lunar Lake Xe2 gives 67 INT8 TOPS from 8 Xe cores × 8 XMX engines at ~2.05 GHz, which works out to ~512 INT8 ops/clk per engine (Notebookcheck: XMX "adding another 67 TOPS", "eight Xe cores", NPU "48 TOPS", platform "120 TOPS": [source](https://www.notebookcheck.net/Intel-Lunar-Lake-debuts-as-most-efficient-x86-design-with-combined-120-TOPS-AI-performance.843906.0.html); the 8 engines per core and the ~2 GHz clock are from Intel's Xe2 disclosures, not re-fetched here). So V1's XMX5 unit is **~7.5× a real Xe2 engine** per clock, which implies INT4/INT2, sparsity, or a much wider engine. The precision behind "TOPS" isn't stated on the hub (dossier 01 has the same problem for the HNPU).
3. **"A single E1080 tile delivers ~5× the raster performance of the RTX 5090."** FP32 supports it: 563 vs 105 = **5.4×**. Pixel fill does not: 800 vs ~424 GPix/s (176 ROPs × 2.41 GHz) = **1.9×**. "Raster" at 5× needs the Kachelraster overdraw (1.35×) and other multipliers from the Elementalist page's own stack, or the claim should name shader throughput. ×4 = "~20×" assumes perfect 4-tile scaling. Elementalist claims "near-linear" over FOveros 2.0, so this is consistent within V1.
4. **E770 "rivals RTX 5090":** 162 TFLOPS (1.5×) but 231 GPix/s (0.55× the 5090's pixel fill). The tier name fits shader throughput, not ROPs.
5. **FP64:** Elementalist says "native FP64 at ½ FP32 rate". That gives **~281 TFLOPS FP64 per E1080 tile, ~1.13 PFLOPS ×4**. It is never stated as a number in V1. That is supercomputer-node class (a real H100 SXM is ~67 TFLOPS FP64 tensor), and it's a big implicit claim for V2 to own or soften.
6. **Hub vs Elementalist on the E1080's own size:** tile-sizes.js says "E1080 (220 Xe5-cores, GPU_CLASS 8)" with a 15.5×14.5 mm box (~225 mm² at 04A density 1.0). 112,640 FP32 lanes in 225 mm² is ~500 lanes/mm². A real RTX 5090 is ~29 lanes/mm² on 4N (21,760 / 750 mm²), so that's a **~17× density jump**. 04A's "85×" density claim (V2 node work) more than covers it, so this is consistent with the node story. Flag for the floorplan, which now uses a 305–309 mm² E1080.

## 2. Druid D-series

| SKU | Xe4E cores | Shaders | Cores × 256 | Clock | FP32 (derived) | XMX4E TOPS | TOPS/unit | Power |
|---|---|---|---|---|---|---|---|---|
| D390 | 14 | 3,584 | ✓ | 2.4 GHz | **17.2 TFLOPS** | ~553 | 4.94 | 3–22 W (hub), "22W (D390, full load)" (Druid page) ✓ |
| D380 | 10 | 2,560 | ✓ | — | — | ~395 | 4.94 | 2–15 W |
| D310 | 6 | 1,536 | ✓ | — | — | ~237 | 4.94 | 1–8 W |

- D380 and D310 have no clock on the hub, so their FP32 can't be derived. skus.json also names **D330** and **D360**, which appear nowhere on the hub lineup. That's a gap: two Druid SKUs exist only in data.
- "RTX 5060M-class raster at 22 W" at 17.2 TFLOPS is plausible on FP32. A real laptop RTX 5060 is roughly in the low teens of TFLOPS at much higher power.
- **The LP iGPU out-TOPSes the HNPU** (553 vs 256), and the Druid page says so openly ("not the same silicon category"). It's consistent, but V2 messaging should decide which number is the "AI" headline.

## 3. Hub family cards vs skus.json

| Family | Hub card says | skus.json says | Verdict |
|---|---|---|---|
| Core 500 | "No Compute Tile", "Low Power Island (UHE + LPE)", "HNPU (low config)", no mention of Kache or memory | 12 SKUs, 4–9 cores (UHE 2–4, LPE 2–5), **Kache 0.5–3 GB**, **ZAM 32–72 GB, no DDR6**, Druid D310–D390, suffixes H/U/V, $197–409 | Data fills the gaps. **Answers dossier 13 §6.8: Core 500 does have Kache** (as the TD page implied). Hub should say so. |
| Core i500 | "Compute Tile (UHP + DP only)", "No Low Power Island", "No NPU", "LPiGPU only", "F-suffix: no GPU at all" | 20 SKUs, UHP 4–8 + DP 2–8, LP 0, **Kache 1–4 GB**, **DDR6 up to 256 GB, no ZAM**, **V8 on 4 SKUs**, suffixes F/H/HK/HX/**T** | Mostly OK. Two findings: (a) **top i500 has 8 DP**, but one Compute Tile holds 6 DP (tile-sizes 8+6+72), so an 8-DP part needs a different die or two tiles. (b) Kache and V8 on i500 are never mentioned on the hub. |
| Core Ultra 500 | "Single Compute Tile", "Limited SPE cores", "Full Low Power Island", "Up to ×1 Arc E1080", "HNPU 256 TOPS + LPNPU", "BionzXR (up to 4 cores)" | 20 SKUs, 21–56 cores, top = 8 UHP / 4 DP / 36 SPE + 4 UHE / 4 LPE, Kache 2–4 GB, **64–512 GB ZAM + up to 1 TB DDR6**, $271–800 | OK. "Limited SPE" = at most half a tile (36 of 72). "Full LP Island" here = 4+4, while Xeon's = 16+16 (dossier 16 §6.1). |
| Core Xeon 500 | "Up to 4× Compute Tiles", "**288+ SPE cores**", "Up to 4× Arc E1080", "8× BionzXR" | 6 SKUs. X7 = 16 UHP / 12 DP / **144 SPE** + 16/16, 1 TB ZAM, Kache 3 GB. X9 = 32/24/288 + 16/16, 2 TB ZAM, Kache 4 GB. $5,240–9,480 | **CONFLICT:** "288+ SPE" is false for the X7 line (144). It should read "up to 288". X7 = 2 Compute Tiles; X9 = 4. |
| Atom 500 | "0-2× UHE + 6-8× LPE", "LPDDR6X (8-24 GB)" | 24 SKUs, UHE 0–**3**, LPE **5–6**, LPDDR6X 8–**48** GB | CONFLICT (counts and memory) |
| Atom Ultra 500 | "2× UHE + 5-8× LPE", "LPDDR6X (12-28 GB)" | 25 SKUs, UHE 2–**4**, LPE 5–8, LPDDR6X 12–**56** GB | CONFLICT (UHE and memory) |
| Header | "Four tiers. Zero compromise." | 6 families | CONFLICT (also in CROSS-CHECKS §10) |

### Kache Kore by family (from data, never stated on the hub)
Core 500: 0.5–3 GB · Core i500: 1–4 GB · Core Ultra 500: 2–4 GB · Core Xeon 500: 3–4 GB · Atom / Atom Ultra: none.

### ZAM by family (from data)
Core 500: 32–72 GB, ZAM only · Core i500: none (DDR6 ≤256 GB) · Core Ultra: 64–512 GB + DDR6 · Xeon: 1–2 TB + DDR6 · Atoms: none (LPDDR6X).
So the hub's "the base configuration uses no DDR memory at all" (ZAM page) is true for **Core 500 only**. Core i500 is the reverse (DDR only), and Ultra and Xeon are ZAM + DDR6.

## 4. Other derived checks (collected from dossiers, for one place)

| Claim | Derivation | Result |
|---|---|---|
| Display "16K @1200 Hz × 96 bit ≈ 4.7 Tbps" | 16384×9600×1200×96 | **18.1 Tbps** (dossier 07) |
| Display PCIe "×16×3 ≈ 786 Gbps" | PCIe 6.0 ×16 = 1,024 Gbps/dir; ×3 | **3,072 Gbps** |
| IPU 201 MP over 20 Gbps | 201 MP × 16 bit = 3.22 Gbit | **6.2 fps max, 161 ms/frame** vs "<120 ms" (dossier 05) |
| IPU 1 GB eSRAM + 256 MB SRAM | 10.7 Gbit × 0.02 µm² | **~215 mm²** bitcells vs 43 mm² box (dossier 05) |
| Kache 4 GB SRAM | 34.4 Gbit × 0.010–0.021 µm² | **344–722 mm²** vs 126.5 mm² box (dossier 13) |
| Killer S1 5.8 Gbps/chip | 2 ss × 320 MHz × 4K-QAM = 5.76 Gbps | 2×2 per chip, not 8×8 (dossier 11) |
| ZAM 2× (2–3 TB/s) | 4–6 TB/s | V1 says "5–6 effective" (dossier 10) |
| FOveros 448 Tbps vs GPU 3.2 TB/s bisection | 3.2 TB/s = 25.6 Tbps | GPU uses ~6% of the fabric (dossier 17) |
| HNPU 256 TOPS / 6–8 W | 32–43 TOPS/W | Matches "~35 TOPS/W" at sustained power (dossier 01) |
| LPNPU 88 TOPS / <1.4 W | ≥63 TOPS/W | ~2× the HNPU on an "older" node (dossier 02) |
| X9 L1 / L2 / L3 | rebuilt from core pages | 20,992 KB ✓ / 388 MB ✓ / 56 MB ✓; L0 only if SPE L0 is per cluster (CROSS-CHECKS §1) |
| Kache vs x3D "40×" | 4,096 / 96 MB | 42.7× per V-Cache die; ~21× vs the 192 MB 9950X3D2 |

## 5. What this means for a V2 designer (no decisions taken)
- V1's GPU table is formula-driven and self-consistent except for one thing: TOPS that don't follow clock. Rebuilding V2 GPU tables from a formula sheet keeps that quality.
- The biggest *implicit* numbers V1 never prints are E1080 FP64 (~281 TFLOPS/tile, ~1.1 PFLOPS ×4) and E1080 FP32 (563 TFLOPS/tile, 2.25 PFLOPS ×4). Francis should see these before V2 headlines are chosen.
- Family cards trail the data. Kache on Core 500 and i500, memory types per family, the X7 SPE count and the Atom memory ceilings all live only in skus.json.
