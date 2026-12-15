# The V1 GPU and family story: pitches and the numbers behind them

This is the companion to `cpu/09-core-story.md`, in the same format. It is research only, not V2, and makes no rulings. Quotes are verbatim (from `FRAMING.md` and `families/families.md`, with line refs in the dossiers). Backing numbers come from `gpu/05`–`07`, `power/`, the generator and REAL-WORLD-CHECKS. The marks are: **Backed**; **Backed with a reading** (true under a stated reading); **Extend** (thin pitch, and a bigger number or a sharper line would carry it).

## 1. Arc Elementalist (Xe5)

Lede: "It scales as a single coherent render device — from one tile in a thin-and-light to four E1080 tiles in a 2,000 W workstation … Across four tiles it delivers up to 20× the raster performance of the RTX 5090 and ~27× the ray tracing." Sections: "5× per tile is no longer an assertion." · "This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics."

| Pitch | Numbers | Status |
|---|---|---|
| ~5× RTX 5090 raster per tile | The page's compounding gives 2.1 × 1.35 × 1.25 × 1.3 × 1.04 = 4.79×. Raw FP32 alone is 563 vs 104.8 TFLOPS = 5.4× (GD-1). | **Backed** two ways |
| 20× across four tiles | 4.79 × 4 = 19.2×; with FP32, 2,253 / 104.8 = 21.5×. | **Backed with a reading**: linear 4-tile scaling, which the "one GPU" fabric section argues for |
| ~27× RT across four | 6.7× effective per tile × 4 = 26.8×; raw 4.2 × 4 = 16.8×. Both are labelled on the page. | **Backed** |
| ~67,830 AI TOPS | 1,760 XMX5/tile × 9.635 × 4 = 67,830 (SKU 67,584 at 9.6/unit, GD-3). | **Backed** |
| Unit math | Fill = ROPs × clock, TMU = 4/core, XMX5 = 8/core: these hold on all 8 lineup cards (gpu/05 §1). | **Backed** |
| "512 shaders/core vs 256 in Xe2" | Real Xe2 is 128 lanes/core (R9), so the real step is 4×, not 2×. | **Extend**: the true baseline makes the claim bigger (+300%). |
| "BVH4 … instead of the industry-standard two" | Real Xe2 RTU is 6-wide; AMD uses BVH4/BVH8 (R10). | **Extend**: anchor the width pitch to a real baseline. |
| Tier names ("rivals RTX 5090", "5070 Ti tier") | Raw FP32 1.2–1.3× the named part; fill ~0.3× from E750 down (GD-1). | **Extend**: apply the same efficiency multipliers to the small cards, or name them on FP32. |
| SKU clocks below lineup clocks | They reconcile as sustained in-package vs rated tile boost (gpu/07). | **Backed with a reading** |

## 2. Arc Druid (Xe4E)

Headline "Efficiency, redefined." Lede: "Xe4E is not a cut-down Xe5 … Xe4E pursues the maximum useful work per milliwatt." D390: "RTX 5060M-class raster at 22W peak. Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles".

| Pitch | Numbers | Status |
|---|---|---|
| RTX 5060M-class at 22 W | D390 3,584 × 2 × 2.4 GHz = 17.2 TFLOPS FP32. The RTX 5060 Laptop is ~3,328 CUDA cores near 2.5 GHz (~16–17 TFLOPS) at up to ~115 W (standard published spec, not re-fetched tonight). | **Backed** on FP32, at roughly 1/5 the power |
| ~553 TOPS INT4 | 112 XMX4E × 4.94 = 553; the per-unit rate is constant across D-series (GD). | **Backed** |
| +280% sustained AI vs PTL LP iGPU | 553 / 3.8 ≈ 145 TOPS implied baseline. The real B390 GPU is quoted at ~120 TOPS (INT8), so the ratio depends on precision (AI-1 pattern). | **Backed with a reading**: same-precision comparison. |
| +58% PPW vs B390 | The lineup bar draws 2.56× (Druid dossier #7). | **Extend**: the chart already shows more than the badge. One number would serve both. |
| HW RT "first time" on LP iGPUs | Real Meteor Lake / Lunar Lake / PTL iGPUs already have HW RT (Druid dossier #4). | **Extend**: re-pitch as "first RT at a 3 W floor" or "+500% rays/s at 10 W", which V1 already states. |
| Always-on 3 W floor vs SKU "max ~3W active" | Lineup peak 22 W vs SKU LP role (M8, GD-6). | **Backed with a reading**: always-on sustained vs peak. |

## 3. 2D Kanvas Renderer (2DKR)

Tagline: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."

| Pitch | Numbers | Status |
|---|---|---|
| <1 W, <0.3 ms, zero 3D ALUs | Consistent across the tile page, overview and SKU ("< 1W sustained desktop composition"). | **Backed** |
| "Minor, Honest Multiplier" (1.04× raster) | It's in the compounding table; V1 says it "should not be folded into the larger multipliers to inflate them". | **Backed**, and a model of honest framing |
| 8K60 per output vs the platform's 16K@1200 | M22. | **Extend**: state the 2DKR output ceiling against the display tile's ladder (DI-1). |
| Tile size | Stated ~4 mm², drawn at 72 mm² (DM-3). | **Extend**: a tiny tile is a strong pitch ("~4 mm² that lets 3D tiles power off"). |

## 4. XeSS suite

"XeSS 5.0 … XeFG 3.0 … Xe-MFG 2.0 … XeLL Pro+". Stats: "Up to 3.5× framerate", "Up to 7× effective fps", "4× (with XeSS 5.0) — the most aggressive frame gen Intel has shipped".

| Pitch | Numbers | Status |
|---|---|---|
| 7× effective fps | 3.5× (XeSS) × 2× (XeFG) = 7×. | **Backed** |
| Xe-MFG 2.0 "4×, most aggressive Intel has shipped" | Real XeSS 3 already ships 4× MFG (web-checked). | **Extend**: a second-gen MFG needs a step past 4× or a quality/latency headline. |
| "powered by HNPU XMX5" | The HNPU (NPU) and XMX5 (GPU) are different blocks (M17). | **Extend**: one named owner makes the pitch land. |

## 5. SKU families

| Family | V1 pitch (verbatim) | Numbers | Status |
|---|---|---|---|
| Core 500 | "Fanless by design. Nothing to spare." | Balanced 3–9 W, Performance 5–15 W, Efficiency 1.7 W; LP Island only. | **Backed with a reading**: fanless at Balanced. |
| | "2 Cores present (UHE + LPE)" | Real counts are 4–9 cores. | **Extend**: "up to 9 cores" is the bigger, true number. |
| Core i500 | "The classic tier. No LP complexity." | UHP+DP only, 6–16 cores, DDR6, HK Unleashed 300 W. | **Backed** |
| Core Ultra 500 | "The everyday Eventide flagship." "Everything, at once" · "Full AFFINITY™ power system, Supersaver → Unleashed" | Every GPU part (HX) is locked; every Unleashed part (HK) has no Elementalist; there is no U-line HKX (PW-1, families (d)). | **Extend**: a Core Ultra HKX (E1080 + Unleashed) would make "everything, at once" literal on one SKU. |
| Core Xeon 500 | "No compromise. Mobile supercomputer." | X9-599HKX: 376 cores / 400 threads, 4 × E1080 (2,208 TFLOPS FP32 at SKU boost), 67,584 GPU TOPS, 2 TB ZAM, 2,000 W. | **Backed** |
| | "288+ SPE cores" | Exactly 288 on X9. | **Backed** |
| Atom 500 | "Eventide, rescaled for your pocket." · "2.6-4.0 GHz clock ladder" · "0.05W Idle floor" | Floor 0.05 W in the generator; SKU clocks are 2.3–3.7 GHz (families (c)). | Floor **Backed**; ladder **Extend** (align to the SKUs). |
| Atom Ultra 500 | "Two radios. One phone." · "5.0 GHz peak (P9 flagship)" · "8 WiFi 7 bands, DX suffix" | DX = 2 Killer S1. P9 SKUs reach 5.1 GHz, matching the real PTL P-core turbo (DN-3). | **Backed**, and exceeded on clock. |

## Top Extend openings (GPU + families)

1. Elementalist: re-anchor "512 vs 256 in Xe2" to the real 128-lane Xe2 core, which makes it a 4× step.
2. Druid: one PPW headline (badge +58% vs chart 2.56×), and RT re-pitched as "first at a 3 W floor".
3. XeSS: Xe-MFG 2.0 needs a step past real XeSS 3's 4×.
4. Core Ultra: one HKX SKU would make "Everything, at once" literal.
5. Core 500 / Atom: lead with the bigger true numbers ("up to 9 cores"; the ladder as the SKUs print it).
