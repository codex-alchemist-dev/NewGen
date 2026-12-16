# Strengths ledger: what V1 gets right (CPU, GPU, families, SKUs)

The counterweight to `INCONSISTENCIES.md`. Everything here was checked against the V1 pages, the SKU model, or a web source. Research only; physics judgements stay with the coordinator.

## 1. The SKU system is sound engineering

- **One source of truth.** All 107 SKU pages and `skus.json` regenerate byte-for-byte from `scripts/eventide-sku-model.js` + `generate-eventide-skus.js`. Nothing is hand-edited, and the overview library reads the same manifest ("so the library can never drift").
- **Model invariants hold on all 107 SKUs** (checked on the matrix): cores = UHP + DP + SPE + UHE + LPE; threads = cores + DP (only Sunset Cove has SMT); SPE counts are always whole 9-core clusters; shaders = Xe5 cores × 512 × tiles; system TOPS = HNPU + LPNPU + GNA; Unleashed never exceeds 2,000 W; within each family and suffix, price rises with tier.
- **Design intent is written down** in 28 comment blocks (`skus/model-intent-notes.md`): why Core i500 is "a conventional CPU, not a full NoC", why Atom has no Kache Kore, why "X" is the only thing that changes GPU tile count, why the U9 Kache was raised to keep the ladder monotonic.
- **The flagship is internally consistent across pages**: X9-599HKX's 32 / 24 / 288 / 16 / 16 cores match the Thread Director page's class-by-class list, the overview's "288+" SPE and "4×8-core" UHP, and the 2,000 W / 0.5 W = 4,000× envelope.
- **Rounding, not error**: the one-watt gap (176 vs 175 W) is the formula rounding 175.5 up; the model's stated intent is 175 W.

## 2. Arithmetic that checks out

- Arc lineup: every E-series part is 512 shaders / 8 XMX5 / 4 RTU5 / 4 TMU per Xe5 core; pixel and texture fill = units × clock on every row; TOPS per XMX5 unit is flat (~9.63) across the lineup; Druid is 256 shaders and ~4.94 TOPS per unit; XMX5 at "2× per clock vs XMX4E" matches 9.63 / 4.94.
- Elementalist raster compounding: 2.1 × 1.35 × 1.25 × 1.3 × 1.04 = 4.79×, which V1 rounds to "~5× per tile" and shows its work for.
- Thread Director latency ratios are each right for their own baseline: 1 ms tick / 100 ns–1 µs = 1,000–10,000×; 50 µs OS decision / 100 ns = 500×.
- Kache, L2 and L3 totals on SKU sheets are the per-core / per-cluster sizes multiplied out correctly (`totalL2MB` uses the 9-core and 4-core cluster sharing).
- HNPU "+112% vs 120 TOPS" is the right arithmetic (256 / 120 = 2.13), even though the baseline is the wrong Lunar Lake number (R18).

## 3. Real-world facts V1 states correctly (web-checked)

- Cougar Cove is the Panther Lake P-core; Darkmont is the PTL E-core and LP-E; Arc B390 is the PTL iGPU with 12 Xe3 cores.
- Lion Cove dropped SMT on client parts (Lunar Lake, Arrow Lake), the premise of Sunset Cove's "Why Intel Removed SMT — And Why It's Back".
- Intel ZAM = Z-Angle Memory (Elementalist, families, SKUs use the real name; only the overview says "Zettascale").
- Competitor specs: RTX 5090 (32 GB GDDR7, ~1.8 TB/s, ~105 TFLOPS, TSMC 4N); RX 9070 XT (16 GB GDDR6, N4); Snapdragon X2 Elite Extreme NPU 80 TOPS; Adreno X2-90 228 GB/s on 3 nm; Strix Point XDNA2 ~50 TOPS; Strix Halo 40 CUs.
- 192 MB of L3 on a desktop chip exists (Ryzen 9 9950X3D2), as V1's Kache comparisons assume.
- DirectX 12 Ultimate is FL 12_2 on the Elementalist section (the Druid section is the one that slips to 12_1).

## 4. Honest labelling V1 already does

- Druid AI chart: "These TOPS are not the same silicon category … The bars are not like-for-like"; PPW curve "shape-illustrative and share no measured axis".
- Elementalist: RX 9070 XT gap marked "derived"; Bolt Zeus "~10× PT" and "2.25 TB" marked as vendor "claim"; "2DKR Contribution · Minor, Honest Multiplier".
- Elementalist splits RT into "Raw is RTU5 silicon only … Effective adds SBP / KPA / PHR", so raw and effective are never blurred.
- The comparison table on the TD page gives the OS scheduler a ✓ for core-class awareness instead of claiming every row.

## 5. Product structure that reads as a real lineup

- Six families with clear roles: Core 500 fanless LP-only, Core i500 classic CPU, Core Ultra everyday flagship, Core Xeon mobile supercomputer, Atom and Atom Ultra phones. The suffix system (U/H/HX/HK/HKX/V/F/T + phone RAM tiers, DX dual radio, HF foldable) mirrors how Intel and phone vendors actually bin parts.
- Clock binning by suffix (`clockMult`) follows real practice: a 0.35×-TDP U part gives up turbo, the unlocked HKX is the top bin.
- The core ladder is ordered sensibly by job: turbo UHP 6.0 > DP 5.2 > UHE 4.8 > SPE 3.6 > LPE 3.0; decode DP 10 > UHP 8 > UHE 6 > SPE 4; L2 per core DP 6 > UHP 4 > UHE 3.
- MESH/BVH routing is defined as a dispatch class on existing cores, not a new core, and works as written on Core 500, Core Ultra, Xeon and Atom Ultra (the gap is only Core i500 and A3, TD-2/TD-3).
- AFFINITY is one consistent idea across the TD page, overview and every SKU sheet (battery / adapter / dock contexts, hardware-enforced, smoothness first); the disagreements are in band edges and names, not in the concept.

- **Sub-0.5 nm gate length has real precedent** (R21). The Solar Eclipse line "sub-0.5nm gate lengths" sits next to a demonstrated 0.34 nm graphene-edge-gated MoS2 transistor (Nature 2022).
- **SKU vs lineup GPU clocks reconcile** under V1's own sustained/binned framing (`gpu/07-sku-clock-readings.md`).
- **Sunset Cove's return of Hyper-Threading anticipates real Intel** (R22). Intel has confirmed SMT returns with Coral Rapids (2028).
- **XMX5 per-unit TOPS is internally rebuildable** (SW-2). Start from real B580 XMX2 (512 INT8 ops/clk) and apply V1's own multipliers: 2× per clock, 2× for FP4, 1.8× for sparsity. At 2.5 GHz that gives 9.22 TOPS/unit vs the lineup's 9.635. The text's "2× XMX4E" also holds against the SKU data: 9.635 / 4.94 = 1.95×.
- **Every SKU headline matches its own table on 5 of 5 arithmetic checks, across all 107 pages** (`skus/sku-story-check.md`): max turbo, HyperBOOST, core counts, TOPS badge and subtitle L3. The only mismatches are definitions (what "Total Cache" and "NPU" count, and V8 on locked parts).
- **"Server Farm" holds on any reading** (`cpu/10-spe-avx512-flops.md`). X9's 288 SPE give 16.6–66.4 TFLOPS FP32 AVX-512, i.e. 1–4× a 128-core Xeon 6980P socket.
- **Druid's two PPW numbers are both right** (`gpu/10-druid-ppw.md`, R25). D390 has 2.24× the real Arc B390's FP32, so +58% at full load and 2.56× at the efficiency peak are two operating points, not a conflict.
- **TD's three impact numbers are reachable from V1's own class and timing numbers** (`technology/td-impact-bases.md`): +48% PPW from ~half the work on efficient classes, 97% retention from a ~9% power trim, and −34% Time Below Base from <100 ns migration.
- **The photonic fabric is right-sized for the Ray Mesh** (`efficiency/gpu-backing-routes.md` §1a). 448 Tbps forwards ~1 in 5 of the ×4 E1080's ~5 Trays/s at ~36 W.
- **67,830 TOPS and 26.8× RT rebuild from unit counts** (`efficiency/gpu-backing-routes.md`). The RTU5 count alone gives 5.4× unit-clocks per tile vs the 4.2× claimed, and XMX5 rebuilds from real B580 XMX2 using V1's own multipliers.
- **No dominated or duplicate SKUs** (`prices/price-per-capability.md`). Across 21 capability columns, every pricier SKU beats each cheaper sibling in its family on at least one, and no two SKUs are identical.
- **X9 holds the largest open model of 2026 on-package** (`skus/memory-vs-llm.md`, R33). Kimi K3 (2.8 T, MXFP4) is ~1.48 TB, inside X9's 2 TB ZAM with ~0.5 TB left for KV cache. U9's 512 GB holds a DeepSeek-V3-class model.
