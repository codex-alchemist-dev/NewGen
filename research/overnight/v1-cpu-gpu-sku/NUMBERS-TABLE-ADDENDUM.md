# Addendum to the hub thread's NUMBERS-TABLE.md: CPU / GPU / SKU rows it doesn't have

Overnight research, not V2. This is a pick sheet in the same format as `research-overnight/v1-hub-tiles/NUMBERS-TABLE.md` (one row per quantity, every value with its pages, Pick left blank, nothing chosen). Only rows the hub table doesn't already carry are listed, plus three **amend** rows where the hub table marks "agreed" but the SKU generator adds another value. Rows marked **real** carry a web-checked real-world value (REAL-WORLD-CHECKS.md). Short names follow the hub table. **Gen** is `scripts/eventide-sku-model.js`, **Lineup** is the overview GPU lineup cards.

## Amend rows (hub table says "agreed", but SKU values differ)

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| LPNPU TOPS | 88 → Hub, LPNPU, TD, CPU pages, low families · **20 / 24 / 28 / 32** → SKU (Core Ultra U3–U9, Gen `lpnpu`) | differ (H10, AI-6) | |
| UHE / LPE turbo | 4.8 / 3.0 → Hub, CPU pages · **up to 5.1 / 3.1** → SKU (Atom Ultra P9 DX/DXL/DXXL) | differ (DN-3) | |
| V8 HyperBOOST | 10 GHz → pages · **8.6–10.0 binned**, printed on **46 SKUs of which 12 are unlocked** → SKU | differ (DN-4, DN-5) | |

## CPU cores

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| UHP IPC vs PTL P-core | +18% → Solar Eclipse | single page | |
| UHP peak clock vs PTL | "+67%" → Solar Eclipse · **real** PTL P-core 5.1 GHz gives +18% (turbo) / +96% (V8) | differ from real (R4) | |
| DP IPC vs PTL P-core | +38%, "highest IPC in lineup" → Sunset Cove; chart IPC 7.78 (#1) → Hub chart | agreed | |
| DP width / ROB / ports | 10-wide, 720 ROB, 20 ports (10 per thread) → Sunset Cove | single page (DN-2: per-thread ports vs Lion Cove 6 INT / 4 SIMD) | |
| DP MT vs PTL | +92% → Sunset Cove | single page | |
| UHE ST | "+52% vs PTL LP-E" → Lunar Eclipse table · "≥ PTL P-core" → Lunar Eclipse badge/chart (parity at ~4.8 W) | differ (H6: +52% over the chart's 0.6× = 0.91×) | |
| LPE min power | 0.18 W/core, −72% vs PTL E-core 0.65 W → Darkmont | agreed | |
| PTL comparison column (Darkmont page) | PTL E-core turbo 2.8 GHz, LP-E "L1 none", "L2 1 MB / 4-core" → Darkmont · **real** E-core 4.0 / LP-E 3.7 GHz, LP-E L2 4 MB | differ from real (R19, R20) | |
| SPE density / MT | 9 cores per UHP area, +320% density, +280% MT → Venusmont | single page | |
| DP class name | "Dense Performance" → Sunset Cove, Sizes · "Data Path" → elsewhere | differ (DM-9) | |
| SPE class name | "Spammable Performance E-Core" → Venusmont · "Spatial Processing Engine" / "Scalar Parallel Engine" → elsewhere | differ (DM-9) | |
| First-assignment class | every thread starts on UHE → Lunar Eclipse · LPE "handles everything first" → Darkmont | differ (H3) | |
| V8 firing order | 1-4-6-3-8-5-7-2 → Hub · **real** Ford Coyote 1-5-4-8-6-3-7-2 | differ from real (R14) | |

## GPU

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| "E580" Xe5 cores | 18 → Lineup · **150** → SKU (U3-535HX) | differ (H1, GD-4) | |
| "E770" Xe5 cores | 48 → Lineup · **176** → SKU (U5-555HX) | differ (H1) | |
| E980 | not in Lineup · 200 cores → SKU (U7-575HX) | SKU-only | |
| E750 / E560 / E390 / E380 / E310 | 22 / 12 / 10 / 8 / 6 cores → Lineup only | Lineup-only | |
| Elementalist boost | 2.5–3.3 GHz by card → Lineup · **2.04–2.45 GHz** → SKU (Gen `1.9 + 0.045·n + 0.15 unlocked`) | differ (GD-2; reconciles as sustained vs rated, gpu/07) | |
| Druid boost | 2.4 GHz → Lineup D390, Druid ("scales to 2.4 GHz", 32-step ladder from 0.8) · **1.69–1.87 GHz** → SKU | differ (GD-6; reconciles, gpu/07) | |
| Druid cores per name | D310 6 / D380 10 / D390 14 → Lineup · D310 7, D330 7–10, D360 10–12, D390 12–14 → SKU | differ (DR-1, GD-7) | |
| Druid power | 3–22 W (D390) → Lineup · "max ~3W active" → SKU | differ by mode (M8) | |
| Xe5 shaders/core | 512 → Elementalist, Lineup, Gen | agreed | |
| Xe2 shaders/core (baseline) | 256 → Elementalist · **real** 128 | differ from real (R9) | |
| RTU BVH width | BVH4 "instead of the industry-standard two" → Elementalist · **real** Xe2 6-wide, AMD BVH4/8 | differ from real (R10) | |
| Raster vs RTX 5090 | ~5× per tile, 20× ×4 → Hub, Elementalist (compounding 4.79×) | agreed | |
| RT vs RTX 5090 | 4.2× raw / 6.7× eff per tile; 16.8× / ~27× ×4 → Elementalist | agreed | |
| E1080 ROPs / TMUs / fill | 320 / 880 / 800 GPix/s / 2,200 GT/s per tile → Lineup | agreed (unit math holds, gpu/05) | |
| GPU TOPS per XMX5 unit | ~9.635 → Lineup · 9.6 → Gen | differ by 0.4% (GD-3) | |
| DirectX | DirectX 13 → Hub, Lineup · DX12 Ultimate FL 12_2 (Elementalist SKU) / **FL 12_1** (Druid SKU) → SKU · **real** DX12U = FL 12_2 | differ (M10, R17) | |
| OpenCL | 3.1 → Hub, Lineup · 3.0 → SKU | differ (M10) | |
| XeSS version on SKU | XeSS 5.0 → Hub · "XeSS 3 (XMX5-accelerated)" → SKU | differ (M10) | |
| Max display per SKU | 16K@1200 / 6 displays → 2 SKUs (4-tile X9) · 8K@480 / 4 → 8 SKUs · 5K@240 / 2 → 97 SKUs | SKU ladder (DI-1) | |
| iDP link | PCIe 6.0 ×16×3 → Hub · PCIe 7.0 ×16×3 → SKU X9 | differ (M11) | |

## SKUs and families

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| SKU count | 107 → SKU, Gen | agreed | |
| X9 Performance TDP | 175 W → Gen comment, Hub band top · 176 W → SKU | differ (rounding, TD-6) | |
| Unleashed ladder | 300 (i500/Ultra HK) · 750 · 1,100 · 1,300 · 2,000 W → SKU | SKU-only | |
| Core Ultra GPU vs Unleashed | every Elementalist SKU (HX) locked at 35–53 W; every Unleashed SKU (HK) has no Elementalist → SKU · "Full AFFINITY™ … Supersaver → Unleashed" + "Up to ×1 E1080" → Ultra family | differ (PW-1) | |
| HNPU on Core 500 | "HNPU present in a low-power configuration" → Core 500 family · 16–36 TOPS → SKU · HNPU card says "· Compute Tile" → Hub | differ (AI-5) | |
| ZAM bandwidth per SKU | 3,575 (V) · 3,713 (U) · 4,125 (H) · 4,730 (HF) · 4,813 (HX) · 5,088 (HK/DX) · 5,500 (HKX) GB/s → Gen | suffix-only, not capacity (RM-1) | |
| DDR6 expansion | 256 GB all Core i500 · 1 TB all Core Ultra and Xeon → SKU | SKU-only (RM-2) | |
| Kache Kore per tier | 0.5–3 GB (C) · 1–4 (I) · 2/3/3/4 (U) · 3 (X7) · 4 (X9) · none (A/P) → SKU | differ from "4 GB" (CA-2) | |
| USB | 40 Gbps (Core 500) · 80 Gbps (all others) → SKU | SKU-only (DI-4) | |
| MSRP range | C $197–409 · I $246–510 · U $271–800 · X $5,240–9,480 · A $161–348 · P $543–994 → SKU | SKU-only (PR-1…PR-7) | |
| Atom clock ladder | 2.6–4.0 GHz → Atom family · 2.3–3.7 GHz → SKU | differ (families (c)) | |
| Atom core mix | 0–2 UHE + 6–8 LPE → Atom family · A9 3 UHE, LPE 5–6 → SKU | differ (families (a)(b)) | |
| Atom Ultra peak | 5.0 GHz → Atom Ultra family · 5.1 GHz → SKU (P9 DXL/DXXL) | differ (DN-3) | |
| BionzXR on Atom | listed → Atom family page · none → Hub card, Gen | differ (families (d)) | |
| BionzXR / IPU ladder | BionzXR 2/3/4/4 (U), 8 (X), 1 (P); IPU 32–201 MP → SKU; 8 cores, 201 MP → Hub | agreed at the top (MD) | |
