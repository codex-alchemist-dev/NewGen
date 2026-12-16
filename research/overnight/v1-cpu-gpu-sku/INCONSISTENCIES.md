# V1 internal inconsistencies: CPU, GPU, families, SKUs (ranked)

Each row: what conflicts, and where each side says it. "Impact" = how much it would confuse a reader or a V2 thread. None of these have been changed anywhere. Details and verbatim quotes are in the dossier named in the last column.

## High impact

| # | Conflict | Side A | Side B | Dossier |
|---|---|---|---|---|
| H1 | GPU model identities | Overview lineup: E580 = 18 Xe5-cores, E770 = 48, no E980; D-series D390/D380/D310 | SKU pages: "E580" 150, "E770" 176, "E980" 200; Druid D330/D360 on 40+ SKUs; D380 on none | gpu/00, skus |
| H2 | Max unified memory (X9) | Overview ZAM tile: 1 TB ZAM + 1 TB DDR6 = 2 TB | X9 SKU: 2 TB ZAM + 1 TB DDR6 = 3 TB; Elementalist: 2 TB + 2 TB = 4 TB | gpu/01, skus |
| H3 | First-assignment core class | Lunar Eclipse: UHE "Class 0 — First Assignment", "Every thread begins its life on the LP Island" (UHE) | Darkmont: "Darkmont handles everything it can before any other core wakes up", escalate LPE → UHE → Compute | cpu/04, cpu/05 |
| H4 | V8 HyperBOOST core count | "all 8 UHP cores", octet, 10 GHz | SKUs print the same text on parts with 2, 4, 6, 16, 32 UHP; HK bins V8 to 9.9 GHz | cpu/01, skus |
| H5 | Atom Ultra foldable | Family page, overview card, overview intro: "P7 7-core foldable (2 UHE + 5 LPE)" | Model: P7 = 2+8 = 10 cores; foldable = P9-599HF 3+6; 7-core part is P3 | families |
| H6 | UHE parity claim | "≥ PTL P-core (ST)", chart crosses 1.0 at 4.8 W | "+52% ST vs PTL LP-E" with LP-E peak ≈ 0.6× P-core → 0.91× | cpu/04 |
| H7 | ZAM name | Overview: "Zettascale Attached Memory" | Elementalist, families, SKU glossary: "Z-Angle Memory" (also the real Intel name) | gpu/01 |
| H8 | Who does scan-out | 2DKR page: "Display scanout → 2DKR (final output compositing)" | Display Engine: one centralised controller for all GPUs incl. 2DKR | gpu/03 |
| H9 | LP Island presence | SKU pages: "The LP Island is present on every Eventide SKU" | Core i500: "No Low Power Island" (yet carries Druid, an 06E LP-Island GPU) | families, skus |
| H10 | Core Ultra NPU | Family: "HNPU up to 256 TOPS + LPNPU always-on" (88 elsewhere) | SKUs: HNPU max 237; LPNPU 20–32 TOPS | families |

## Medium impact

| # | Conflict | Side A | Side B | Dossier |
|---|---|---|---|---|
| M1 | 06E vs 14A node efficiency | Lunar Eclipse, overview: +54% PPW | Darkmont: +48% | cpu/00 |
| M2 | "Widest decode" | Solar Eclipse hero + SVG: 8-wide "widest on compute tile" / "widest on chip" | Sunset Cove 10-wide; Solar Eclipse prose admits it | cpu/01 |
| M3 | TBM 5.0 ownership | Solar Eclipse: exclusive | Sunset Cove SVG "TBM 5.0 · dual-thread"; overview "continuous per-core profiling" | cpu/00 |
| M4 | Kache Kore size/latency | All arch pages: 4 GB, ~8 ns | SKUs: 0.5–4 GB by tier (X7 3 GB), "9 ns typical" (12 ns without Compute Tile) | skus |
| M5 | XMX5 uplift | "2× per clock vs XMX4E" (prose; lineup math agrees: 9.63 vs 4.94 TOPS/unit) | stat "2× TOPS/unit vs XMX2"; gen-on-gen "+340% vs XMX2" | gpu/01 |
| M6 | Atom clock ladder | "2.6–4.0 GHz (A3→A9)"; Atom Ultra "peak 5.0 GHz" | SKUs: A9 ≤3.6, A3 LPE 2.3–2.4; P9 DXL/DXXL 5.1 | families |
| M7 | Atom core counts | "0–2 UHE + 6–8 LPE"; "2× UHE + 5–8 LPE" | A9 3+5; P9 4+6; HF 3+6 | families |
| M8 | Druid floor | "3W sustained active floor", "Min active 3W (single EU)" | D380 2–15 W, D310 1–8 W; SKU Druid "max ~3W active" | gpu/02 |
| M9 | Druid/E1080 clocks | D390 2.4 GHz, E1080 2.5 GHz | SKUs: Druid 1.69–1.87, E1080 2.31–2.46 | gpu/00 |
| M10 | APIs | Overview: DirectX 13, OpenCL 3.1, XeSS 5.0 | SKUs: DX12 Ultimate FL12_2/12_1, OpenCL 3.0, "XeSS 3" | skus |
| M11 | iDP link | Overview: 16K@1200 over PCIe 6.0 ×16×3 | SKU: 15,360×9,600@1200 over PCIe 7.0 ×16×3 | skus |
| M12 | Venusmont AVX-512 | Venusmont: full-width AVX-512, "sized identically to those in the DP core" | SKU ISA row: "AVX-512 (UHP/DP only)" | cpu/03, skus |
| M13 | DP single-thread width | "Both threads … at full execution width", "does not degrade single-thread" | each thread owns 10 of 20 ports (hard split as drawn) | cpu/02 |
| M14 | "+22% IPC from node" | Darkmont: identical pipeline, IPC gain "comes entirely from 06E" | the same comparison table adds a shared L1 and an 8 MB L3 the PTL part lacked | cpu/05 |
| M15 | Unleashed eligibility | AFFINITY Docked = "V8 HyperBOOST, all 4× E1080 tiles" | HK parts on i500/Core Ultra: 300 W Unleashed with no GPU tile and 2–8 UHP | skus |
| M16 | XeSS multipliers | XeFG 3.0 "w/ XeSS combined up to 7×" | Xe-MFG 2.0 "4× (with XeSS 5.0) — the most aggressive" | gpu/04 |
| M17 | XeSS engine | "powered by HNPU XMX5" | Elementalist: XMX5 generates frames; HNPU card: HNPU runs XeSS | gpu/04 |
| M18 | Xeon form factor | "Mobile supercomputer", "mobile chassis", vertical "Mobile (HKX)" | SKU: FCLGA-Eventide-X workstation/server socket, 1S–8S, UPI, datacenter cooling | families, skus |
| M19 | LPE cluster size | "1 MB / 4-core cluster", "128 KB / 4-core cluster" | 57 SKUs carry 2, 3, 5 or 6 LPE | skus |
| M20 | NPU total | Overview: "344 TOPS COMBINED"; hero "256 TOPS NPU" | X9 SKU: "352 TOPS AI (NPU)" (adds GNA 8) | skus |
| M21 | L0 definition | Solar Eclipse prose: L0 "sitting between L1 and the private 4 MB L2"; called "extra-LLC" | cache diagrams put L0 above L1; SKUs split L0 into "96 KB instruction + 64 KB data" | cpu/00, skus |
| M22 | 2DKR resolution | 8K60 per output | platform 16K@1200; Supersaver "2DKR: Sole display renderer" | gpu/03 |
| M23 | Druid PPW bar | label "+58% PPW vs B390" | bar B390 39% vs D390 100% (= +156%) | gpu/00 |

## Low impact (wording, naming, typos)

- L1 "8W Decode Width" / "10W Decode Width" hero stats read as watts.
- L2 SPE expansion: "Spammable Performance E-Core" / "Spammable E-Core" / "SPammable E-Core".
- L3 2D Kanvas naming: "2D Kanvas Renderer", "2DKanvas", "2DKR", "Kanvas".
- L4 bLLC expansion: "beyond-Last-Level Cache" (overview) vs "bandwidthLLC" (Elementalist).
- L5 "X500 SKU" (Venusmont, Sunset Cove) vs family "Core Xeon 500"; no SKU is called X500.
- L6 Overview "Four process nodes. One package." while listing three nodes + FOveros; text says "three distinct in-house Intel process nodes and a photonic tile interconnect".
- L7 Thread Director label mismatch: overview "THROUGHPUT → DP" vs DP page "Class 2 — IPC-Bound MT".
- L8 "−70%" used for four different things (bLLC vs DRAM latency, DRAM round-trips, tile-to-tile vs Foveros 1.0, Elementalist "vs copper"); Elementalist fabric "−65% vs EMIB".
- L9 2DKR hero "14A-E · Intel efficiency node" (14A-E is the mature/cost node).
- L10 Overview suffix reference lists bare "X" (no SKU uses it) and omits "T" (4 SKUs, and the filter lists T).
- L11 Overview AI bar chart for E1080 ×4 vs RTX 5090/PRO 6000 is not to scale.
- L12 Flat ~9.63 TOPS per XMX5 unit at every clock (2.5–3.3 GHz).
- L13 SKU subtitle "48MB Cache" vs hero "~56 MB + 4 GB" on the same X9 page.
- L14 Performance power 176 W (SKU) vs 175 W (model comment / references).
- L15 OS name: "Alloy OS" (SKU security cards) vs "Eventide OS" (overview PSM) vs "NewGen's custom OS" (AFFINITY).
- L16 Wi-Fi: "X1 chips" (SKUs) vs "Killer SignalBoost S1".
- L17 USB: "USB4 Gen 4×2" / "Gen 3×2" (SKUs) vs "USB4 Gen 5 (80 Gbps)" (overview I/O).
- L18 MFX: "~35% lower power than BionzXR" (SKU) vs "−35% vs PTL QuickSync" (overview).
- L19 Generator header says "58-SKU catalog"; there are 107.
- L20 Druid page: D390 "no shutdown" power state vs "GPU-switch Safe (instant on/off)".
- L21 X9-598HK is cheaper and lower-power (Performance 129 W, $8,080) than X9-597HX (146 W, $8,680) though HK is the unlocked tier.

## Thread Director / AFFINITY pass (details in `technology/thread-director-affinity.md`)

- TD-1 (High) X9 core total: TD page "372 CPU Cores Orchestrated" / "All 372 cores" vs its own class list and generator = 376.
- TD-2 (High) MESH/BVH claims to run identically on Core i500, falling back to UHE/LPE; Core i500 has no UHE, LPE or LP Island.
- TD-4 (High) Thread Director node: TD page + tile-catalog "Intel 04A" vs overview "Intel 14A-E (scheduler logic)".
- TD-5 (Medium) LPNPU co-pilot and "every SKU can live" in LP-Island-first battery mode vs Core i500 (no LPNPU, no LP Island).
- TD-6 (Medium) Adapter ceiling 175 W vs generator X9-599HKX Performance 176 W.
- TD-7 (Medium) Performance band: TD page 55–175 W vs overview 55–95 W.
- TD-9 (Medium) GPU tiles per profile: overview "1 tile" (Balanced) / "1–2 tiles" (Performance) vs SKU grid all Idle / all Active.
- TD-10 (Medium) Profile roster: TD page adds "Casual" (battery, 1–12 W) and "Performance+" (dock, 175–300 W); everywhere else five profiles.
- TD-3, TD-8, TD-11, TD-12 (Low): A3 has no UHE for Stage 1 fallback; 344 vs 352 TOPS sums; Supersaver "LPE only" vs "UHE/LPE idle-parked"; overview "Typical TDP" bands miss most per-SKU watts.

## Die-map pass (details in `die-map/die-map.md`)

- DM-1 (High) Atom/Atom Ultra package 12 × 10 mm = 120 mm² vs 404–700 mm² of rendered tiles.
- DM-3 (High) Stated areas vs rendered: Klangkerne 18 → 42.8, BionzXR 42 → 54.0, 2DKanvas ~4 → 72.4 mm².
- DM-2 (Medium) U5/U7/U9 HX fill or exceed the 35 × 30 mm package (0.93–1.05).
- DM-4 (Medium) Thread Director node: a third source (tile-sizes.js comment) says 14A-E.
- DM-5/DM-6 (Medium/Low) Kache Kore and HNPU drawn at one size for every capacity / TOPS.
- DM-7 (Medium) Compute Tile L3 12 MB (CPU pages, model) vs 24 MB (tile-catalog).
- DM-9 (Medium) Class names: DP "Dense Performance" vs "Data Path"; SPE "Spatial Processing Engine" vs "Scalar Parallel Engine".

## Druid model names vs configs (found Dec 15, overnight)

- DR-1 (Medium) A Druid model name doesn't fix its configuration. Cores come from `round(4 + 1.1·tier.n)` and boost from `1.6 + 0.03·tier.n`, not from the model. On Atom Ultra the model is one step up from the tier number, so the same name carries a different config than everywhere else: D330 = 10 cores / 1.75 GHz on C5/I5/U5/A5 but 7 / 1.69 on P3; D360 = 12 / 1.81 on C7/I7/U7/A7 but 10 / 1.75 on P5; D390 = 14 / 1.87 on C9/I9/U9/A9/P9/X9 but 12 / 1.81 on P7 and X7 ("D390 LP").

## Memory pass (Kache / ZAM / DDR6 across CPU, GPU, SKU pages)

Already logged and confirmed: H2 (2 / 3 / 4 TB max memory), M4 (Kache 4 GB / ~8 ns vs 0.5–4 GB / 9 ns), skus.md #8 (DDR6-9600+ vs formula 7,800–9,400). New items:
- ME-1 (Low) The DirectStorage 2.0 capability card, "a staged data path from DDR6 through ZAM to the Kache Kore bLLC", prints on every SKU, including Atom/Atom Ultra (no DDR6, ZAM or Kache Kore; the same page says "no Kache Kore staging tier on this line") and Core i500 (no ZAM).
- ME-2 (Low, matrix caveat) `zamBandwidthGBs` is computed for Atom/Atom Ultra too (3,575–5,088 GB/s), but their pages don't print it. The matrix column "ZAM GB/s" is model-internal for the phone lines and should not be read as LPDDR6X bandwidth.
- ME-3 (Note for DM-7) Elementalist gives each GPU tile "a new 24 MB tile-level L3" (L429–L430, table "L3 per tile 24 MB (new)"). The tile-catalog's "per-tile 24MB L3 slice" on the CPU Compute Tile matches the GPU tile figure, not the CPU pages' 12 MB.
- ME-4 (Medium) ZAM bandwidth: Elementalist "2–3 TB/s per controller · 5–6 TB/s total" and overview "5–6 TB/s effective". Generator: 5,500 × (0.5 + 0.5·tdpMult) GB/s, so every non-HKX SKU sits below 5 TB/s (3,575 on V, 3,713 on U, 4,125 on H, 4,730 on HF, 4,813 on HX, 5,088 on HK and DX). Only HKX reaches 5.5 TB/s.
- DM-11 (Low) X-line prints "2× X1 chips (8 bands total)" but the die-map draws one Killer S1 tile; the model comment calls this deliberate ("X-line's dual-chip claim stays text-only"). See skus/model-intent-notes.md.

## AI TOPS precision (details in `ai/tops-precision.md`)
- AI-1 (Medium) System TOPS totals (344 / 352) add INT2 HNPU TOPS to LPNPU and GNA TOPS of unstated precision.
- AI-2 (Medium) At INT4 the "primary" HNPU (180) is ~3× below the always-on Druid D390 (~553 INT4).
- AI-3 (Low) Elementalist/E-series/D-series TOPS (except D390) have no stated precision.
- AI-4 (Medium) Copilot+ "6.4× minimum 40 TOPS" uses the INT2 figure; at INT8 (the usual NPU convention; Microsoft's text names no precision) the HNPU is 120 TOPS (3×).

## Overview core charts (details in `cpu/06-overview-core-charts.md`)
- CH-1 (Medium) DP frequency curve reaches 7.33 GHz vs 5.2 GHz max turbo.
- CH-2 (Medium) UHP curve is one continuous core curve to 10 GHz at 20 W; V1 defines 10 GHz as an octet V8 burst.
- CH-3/CH-4/CH-5 (Low) SPE curve tops 3.78 vs 3.6; chart IPC DP/UHP 1.06 vs page-implied 1.17; per-core watts on the chart exceed page power facts.

## CPU derived numbers (details in `cpu/07-derived-numbers.md`)
- DN-4 (High) 46 SKUs print a V8 HyperBOOST clock (e.g. "up to 5.7 GHz (9.5 GHz HyperBOOST)") though only the 12 unlocked parts (HK/HKX) can reach Unleashed, where V8 lives.
- DN-2 (High) One DP thread's 10-port half (4 INT, 2 FP) is narrower than Lion Cove (6 INT, 4 SIMD), yet claims +38% IPC over the P-core.
- DN-1 (Medium) By V1's own IPC × clock, DP (1.41× PTL P-core) matches or beats UHP (1.39×) in ST at max turbo.
- DN-3 (Medium) Atom Ultra runs UHE to 5.1 GHz (page max 4.8) and LPE to 3.1 (page max 3.0).
- DN-5, DN-6 (Low) V8 binned 8.6–10 GHz vs "10 GHz" everywhere; Core i500 prints "4 TOPS AI (NPU)" though it has no NPU.

## Prices vs real market (details in `prices/prices.md`)
- PR-6 (Medium) V1 MSRPs sit below the real chips they out-spec: Core 500 $197 vs Wildcat Lake $309; X9-599HKX $9,480 vs Xeon 6980P $12,460 (after cut).
- PR-7 (Medium) Atom Ultra $543–994 vs flagship phone SoCs ~$240–280 (V1 includes on-package LPDDR6X in the price).

## GD: GPU derived numbers (gpu/05-derived-numbers.md)

- **GD-1 (M)** The lineup tier names ("rivals RTX 5090", "5070 Ti tier"...) track raw FP32 (~1.2–1.3×), with pixel fill at ~0.3× from E750 down. The E1080's "~5×" is reached two ways: raw FP32 5.4×, or the page's own 2.1× raw (≈ fill 1.9×) × 2.28× efficiency terms. The smaller cards get no efficiency terms.
- **GD-2 (M)** Every Elementalist SKU boost (2.04–2.45 GHz, generator) is below the lineup boost for the same model name (2.5–3.3 GHz). It reconciles if the SKU figure is read as the sustained in-package / mobile-binned clock and the lineup figure as the tile's rated boost; see gpu/07-sku-clock-readings.md.
- **GD-3 (L)** GPU TOPS per XMX5 unit is 9.6 in the generator vs ~9.635 on the lineup: X9 67,584 vs ~67,830.
- **GD-4 (H, extends H1)** The SKU "E580" has 313 TFLOPS vs the lineup E580's 57.
- **GD-5 (data)** ZAM bandwidth is suffix-driven, so bytes/FLOP falls 6× from U3 (15.4 B/kFLOP) to X9-599HKX (2.5); RTX 5090 ≈ 17.
- **GD-6 (M)** Druid SKU boost tops out at 1.87 GHz vs the lineup/Druid page's 2.4 GHz.
- **GD-7 (L)** D380 is lineup-only; D330/D360 are SKU-only.
- **GD-8 (L)** XMX5 "2×" names XMX4E in the text but XMX2 on the badge; SKU data backs the XMX4E reading (9.635/4.94 = 1.95×). See gpu/09-second-sweep.md SW-2.
- **GD-9 (L)** Overview "AI TOPS/unit +340% vs Xe2" (4.4×) matches no single basis: dense FP4/clk 4.0×, sparse 7.5×, per-unit TOPS 6.6×. Still open (gpu/13): the per-clock chain (XMX4E ~2× XMX2, XMX5 2× XMX4E) gives 4.0× = +300%; clock, per-unit TOPS and sparsity don't supply the extra 10%.
- **GD-10 (L)** Elementalist L1 "192 KB (bumped from 128 KB)": real Alchemist is 192 KB and Xe2 is 256 KB per Xe core (R24), so Xe5 sits below Xe2 and ~5× below it per lane.

## CA: cache ladders (cpu/08-cache-ladders.md)

- **CA-1 (data)** The fixed 12 MB Compute Tile L3 is 1.8–7× smaller than the summed L2 on its tile; the fixed 8 MB LP L3 serves 2 to 32 cores.
- **CA-2 (L)** Kache Kore: X7 3 GB < U9/I9 4 GB; U5 = U7 = 3 GB.
- **CA-3 (L)** Core i500 has 1–4 GB Kache Kore but no ZAM (DDR6 only); extends M4/ME-1.
- **CA-4 (L)** The Darkmont page's PTL LP-E column says L1 none and L2 1 MB; real is 4 MB L2 and per-core L1 (R20).

## DI: display and I/O (gpu/06-display-io.md)

- **DI-1 (M)** The platform's "16K@1200 / 6 displays" holds on only 2 of 107 SKUs. The generator keys display capability to the Elementalist tile count, although the display engine is its own tile.
- **DI-2 (data)** 16K@1200 = 4.25–17 Tbps raw vs 3.07 (PCIe 6.0 ×16×3) / 6.14 (7.0). The headline always needs VRV compression, but the page frames compression as only for modes beyond 16K@1200.
- **DI-3 (L)** The Sony α section says Thunderbolt 5; everywhere else says Thunderbolt 6.
- **DI-4 (L)** USB: Core 500 40 Gbps, all others 80 Gbps; the overview says "Gen 5" (see L17).

## PW: power per tier (power/power-per-tier.md)

- **PW-1 (M)** In Core Ultra, every Elementalist SKU (HX) is locked at 35–53 W and every Unleashed SKU (HK, 300 W) has no Elementalist. X9-597HX runs 4 E1080 tiles locked at 146 W.
- **PW-2 (data)** The Performance formula gives 15 W per Elementalist tile, which implies ~21–37 FP32 TFLOPS/W (RTX 5090 ≈ 0.18). Unleashed's 350 W/tile implies ~1.5–1.6.
- **PW-3 (L)** The Efficiency profile is flat within each family (0.3 / 1.7 / 1.8 W).
- **PW-5 (L)** U3-536HK steps 23 W → 300 W Unleashed (13×).

- AI-5 (Low) The overview's HNPU card says "· Compute Tile", but Core 500 has an HNPU and no Compute Tile; Atom's page says the HNPU "has no home" without one.
- AI-6 (Low, extends H10) The LPNPU is 88 TOPS on Core 500 and phones but 20–32 on Core Ultra.

- **NM-1 (Low, spelling only)** V1 writes the fabric both as "FOveros 2.0" (the canon, FiberOptic-VEROS) and as "Foveros 2.0". The latter appears in the Elementalist page L380 and L523, the SKU SoRT text "Foveros 2.0 hybrid bond · 0.4µm pitch", and the Thread Director page L134. Recorded only as a V1 spelling variant, not as an error in either form.

## MD: media / IPU (media/media-ipu.md)

- **MD-1 (L)** The IPU card relies on LPNPU co-processing, but Core i500 has an IPU and no LPNPU (same pattern as TD-5).
- **MD-2 (L)** The IPU card says Thunderbolt 5 twice; everywhere else says Thunderbolt 6 (extends DI-3).
- **MD-3 (reading)** The 14A-E node card lists Wake-on-Voice, while the LPNPU (06E) does wake-on-voice. This reconciles as a 14A-E mic front end feeding the LPNPU.

## RM: RAM ladder (skus/ram-ladder.md)

- **RM-1 (data)** ZAM capacity scales with tier; bandwidth scales only with suffix (32 GB and 512 GB parts both get 3,713 GB/s).
- **RM-2 (L)** DDR6 is flat per family: i500 256 GB on all tiers, Ultra 1 TB on all tiers (same as Xeon).
- **RM-5 (L)** Atom Ultra's "L" RAM step is 1.57–1.67× depending on tier.

## SS: SKU headline vs own table (skus/sku-story-check.md)

- **SS-1 (M)** Hero "Total Cache" and "Total SRAM Cache" count L3 only and exclude L0–L2, on all 107 SKUs (X9: ~56 vs ~472 MB).
- **SS-2 (L)** Subtitle cache (compute L3) ≠ hero cache (+LP L3) on 26 U/X SKUs (extends L13).
- **SS-3 (L)** HyperBOOST printed in the subtitle of 34 locked SKUs (extends DN-4).
- **SS-4 (L)** i500 headline says "NPU" TOPS, but its 4–5 TOPS is the GNA alone (20 SKUs).

## TC: tile counts (skus/tile-count-check.md)

- **TC-1 (L)** Overview "12 Discrete Tile Domains" vs 12–18 tile types per SKU (18 on U-HX/X).
- **TC-2 (L)** SoRT is labelled "see separate tile" but isn't in the tile list (it is stacked on Klangkerne).
- **TC-3 (L)** The Atom/Atom Ultra LPDDR6X module counts as a package tile ("zam" entry).

## AF: AFFINITY ladder (power/affinity-ladder.md)

- **AF-1 (M)** Performance+ (TD page, dock 175–300 W) is not printed on any of the 107 SKU pages, which list five profiles.
- **AF-2 (L)** All 8 Core i500/Ultra HK SKUs print Unleashed = 300 W, the top of the Performance+ band; 2,000 W Unleashed is Xeon-only.
- **AF-3 (L)** "Casual" (TD page) vs "Efficiency" (overview, SKUs) for the same battery rung (= TD-10).

## CC: per-core cache vs real (cpu/11-cache-vs-real.md)

- **CC-1 (L, Extend)** SPE L2 per core 0.22 MB vs ~1 MB for a real Darkmont E-core.
- **CC-2 (L, Extend)** LPE L2 1 MB per 4-core cluster vs real PTL LP-E 4 MB (ties to CA-4/R20).

## BH: battery hours (power/battery-hours.md)

- **BH-1 (M)** The SKU runtime lines (~370 h phone, ~140 h laptop in Supersaver) are package-only, printed beside "screen dimmed". Screen-on with a sourced panel range (R27): ~11–34 h phone, ~13–23 h laptop.
- **BH-2 (context)** TD page day-in-the-life X9 Supersaver 0.8 W vs SKU floor 0.5 W: an in-rung value vs the assured floor, so not a conflict.

## XC: Xe5 core balance (gpu/11-xe5-core-vs-real.md)

- **XC-1 (M)** TMUs per 128 lanes: Xe5 1 vs Xe2 8 / Blackwell 4 (texture ~1.3× a 5090 per tile vs ~5× raster claim). Settled in V2.
- **XC-2 (M)** ROPs per 128 lanes: Xe5 0.36 vs Xe2 4 / Blackwell 1.04. Settled in V2.
- **XC-3 (L)** L1 per 128 lanes 48 KB vs Xe2 256 KB (= GD-10). Settled in V2.

## IO: I/O per SKU (gpu/12-io-lanes.md)

- **IO-1 (M)** iDP "over PCIe 6.0 ×16×3" (48 lanes) printed on 101 SKUs whose max PCIe lanes are 16 or 28.
- **IO-2 (L)** Xeon "WiFi Chips: 2× X1 chips" vs 1 Killer S1 tile in the tile list; "X1" vs "Killer S1" naming (6 SKUs).
- **IO-3 (L)** Core 500 DirectStorage path stages through DDR6, but Core 500 has no DDR6 (12 SKUs).
- **IO-4 (L)** Phones print "Thunderbolt Ports: Up to 4" (49 SKUs).

- **DC-1 (L)** Druid TMU/ROP counts aren't stated anywhere in V1 (gpu/13).

## FC: firsts (FIRSTS-CHECK.md)

- **FC-1 (M)** "first native-FP64 execution unit Intel has ever shipped" vs real Xe-HPC (Data Center GPU Max) with 1:1 FP64 (R31).
- **FC-2 (L)** Lunar Eclipse "for the first time the efficiency tier is performance-competitive with the prior P-tier": Skymont already claimed ~Raptor Cove IPC (R30); it holds only for full ST performance.

## TS: package power vs chassis (power/tdp-vs-chassis.md)

- **TS-1 (L)** HK vs HX turbo order flips by family: Ultra/Xeon HX > HK on Max Turbo (53 vs 43 W; 146 vs 129 W), i500 HK > HX (130 vs 115 W). Extends L21. Reading: HX carries Elementalist undocked (PW-1).
- **TS-2 (L)** 8 i500 F/T SKUs: Vertical "Desktop" but Use Conditions "Laptop"; only SKUs at Tj 100 °C (matches real desktop parts).
- **TS-3 (L)** "Minimum Assured Power" = Supersaver floor (0.5/0.05 W) in V1 vs lowest OEM PL1 (8/15/45 W) at real Intel. Naming collision.
- **TS-4 (pointer)** Thermal-solution text: 6 Xeon "Datacenter liquid / air", 8 HK "Unleashed dock (liquid-assisted) or OEM cooler", 93 "OEM-specified". Recorded as printed.

## LS: launch landscape (skus/launch-landscape-2028.md)

- **LS-1 (pointer)** Code-name line "successor to Lunar Lake + Panther Lake" sits in the real 2028 Titan Lake slot (leak). Lineage only.
- **LS-2 (L, method)** Most "×" claims anchor on 2025 parts; the 2028 class (Feynman, Zen 7, M7 Ultra) has no public specs yet.

## SM: CPU ST/MT vs real (cpu/12-st-mt-vs-real.md)

- **SM-1 (M)** By V1's own IPC×clock, best ST ≈ 1.41× 388H = CB24 ~180 / GB6 ~4,250: 0.9× M5 (CB24), ~1.0× (GB6). ST lead over Apple rests on V8 bursts (8–40 ms). Relates to DN-1.
- **SM-2 (backed by decided node factors, coordinator Dec 16)** X9 ~161 CB24-eq/W vs 275HX ~12 (~13×); route = 04A Dirac-source + 06E Inversa (~3–4× V²) × 04A ~3× energy × wide-slow cores. Condition: GPU/NPU/ZAM mostly idle; at 176 W full load cores get 29–53 W (hub-tiles POWER-ROLLUPS §1); dock leaves 460–482 W for cores.

## NC: name consistency (skus/name-consistency-check.md)

- **NC-1 (L)** 12 number+suffix strings shared by 28 SKUs across brands (533U = Atom 3, Core 3, Core Ultra 3; 593H = Core i9 and Atom Ultra 9). Codes stay unique via the line letter.
- **NC-2 (L)** Suffix slot digit differs by line (H = 3 on I/P, 4 on C/U; HX = 4/5/7; HK = 5/6/8; V = 4/5/7). The last digit is the suffix slot, not a rank (U9-597V is the cheapest U9).
- **NC-3 (L)** Letter X = High Performance (HX), Xtreme (HKX), extra RAM (UXL/VXL/HXL/DXXL); HL/HXL print the plain H vertical.
- **NC-4 (L)** Core 500 U/H/V within $2 per series; Core i500 H/HX/F/T identical price per series (turbo spans 2×); only HK +$60.

## GX: GPU per SKU vs RTX 50 Laptop (gpu/14-sku-gpu-vs-rtx50-laptop.md)

- **GX-1 (correction, my own)** R29 used a 952–1,455 MHz boost; NVIDIA lists 1,455–2,497 MHz, so the 5060 Laptop spans 9.7–16.6 TFLOPS and D390 is 1.04–1.78× (not a flat 1.78×). The tier claim still holds.
- **GX-2 (M, framing)** SKU GPU FP32/AI is peak (6.9–48.7× 5090 Laptop) and belongs to docked/Unleashed (V2: 4 × ~300–375 W). Undocked 15 W/tile at the Unleashed rate (~1.5–1.6 TFLOPS/W) gives X9 ~90–100 TFLOPS (~2× 5090L), U9 one tile ~23. V1 prints peak next to undocked watts; a per-mode line fixes it. Revises backing-routes §2's undocked reading.

## MV: media/display vs real (media/media-display-vs-real.md)

- **MV-1 (L)** Max encode line identical on 1, 2–4 and 8 BionzXR cores; no stream count printed.
- **MV-3 (L)** IPU ceiling 160 MP (P9/U9) / 201 MP (X) vs real 2026 phone ISP 320 MP capture (R38).
- **MV-4 (pointer)** Non-Elementalist SKUs capped at 2 displays (DI-1 cause); real M5 Max drives 5.

## CN: wireless vs real (skus/connectivity-vs-real.md)

- **CN-1 (M)** 99 SKUs launching 2028 print Wi-Fi 7; real Wi-Fi 8 certification Jan 2028, client chips in products end 2026 (R39). Pairs with missing-tiles C9.
- **CN-2 (L)** Bluetooth Core 6.2 (Nov 2025) already superseded by 6.3 (May 2026).

## SIO: storage/I/O per SKU (skus/storage-io-per-sku.md)

- **SIO-2 (L)** DirectStorage path printed per family differs from the one tooltip ("DDR6 → ZAM → Kache"): Atom UFS → LPDDR6X, i500 no ZAM; only Core 500 is a real mismatch (IO-3).
- **SIO-3 (L)** "TB6 host, optional" only on the 8 i500 F/T; with TS-2 and CN-5 that is three desktop signals on the same 8 SKUs.

## ID lookup: IDs defined only in their dossier

These IDs are strengths, data points, pointers or Backed items. They are defined in the dossier listed, not repeated above (consistency pass, Dec 16 03:55Z).

| IDs | Dossier |
|---|---|
| CH-6, CH-7 | `cpu/06-overview-core-charts.md` |
| DI-5 | `gpu/06-display-io.md` |
| DM-8, DM-10 | `die-map/die-map.md` |
| MD-4 | `media/media-ipu.md` |
| HN-1 | `ai/tops-precision.md` |
| SW-1 (settled in V2) | `gpu/09-second-sweep.md` |
| PR-1 … PR-5 | `prices/prices.md`, `prices/price-per-capability.md` |
| PW-4, PW-6 | `power/power-per-tier.md` |
| RM-3, RM-4 | `skus/ram-ladder.md` |
| TC-4 | `skus/tile-count-check.md` |
| SM-3 | `cpu/12-st-mt-vs-real.md` |
| GX-3, GX-4 | `gpu/14-sku-gpu-vs-rtx50-laptop.md` |
| MV-2, MV-5 | `media/media-display-vs-real.md` |
| CN-3, CN-4, CN-5 | `skus/connectivity-vs-real.md` |
| SIO-1, SIO-4 | `skus/storage-io-per-sku.md` |
| NC-5 | `skus/name-consistency-check.md` |

## DK · Dock context vs SKU tiles (Dec 16 brief pass)

| ID | Conflict | Side 1 | Side 2 | Brief |
|---|---|---|---|---|
| DK-1 | 4-tile part with no dock mode | X9-597HX ships 4× E1080 (SKU model) | overview AFFINITY: only Unleashed (docked) runs "All 4 tiles"; Performance = "1–2 tiles"; X9-597HX has no Unleashed figure | decisions/Q2 |
| DK-2 | Adapter ceiling 175 vs 176 W | overview "On Adapter 15W – 175W envelope"; SKU model comment "175W Performance on-adapter" | X9-599HKX Max Turbo Power 176 W | decisions/Q2 |
| DK-3 | "Workstation" vs laptop in dock | Elementalist page "four E1080 tiles in a 2,000 W workstation" | overview/SKU pages: laptop + cooling/power-delivery dock | decisions/Q2 |
| DK-4 | Unused GPU classes | `GPU_CLASS` 1–4 (E310 64, E390 88, E560 128, E390 96) exported, never used by buildModel; E390 listed twice | overview E310 6, E390 10, E560 12 cores | decisions/H1 |

### NC addendum (Dec 16)

| ID | Conflict | Side 1 | Side 2 | Note |
|---|---|---|---|---|
| NC-6 | "Foveros 2.0" (lower-case o) in V1 | Klangkerne page and SKU rows: "Bond: Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch" (the copper SoRT-on-Klangkerne bond); SKU card "ASSI 2.0 — Advanced Stacked Silicon Interconnect" | overview Thread Director section: "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns" (that is the photonic fabric, elsewhere FOveros 2.0) | names only. Reading: the Klangkerne uses fit the project rule (plain "Foveros" = copper bonding; FOveros 2.0 = photonic FiberOptic-VEROS). Only the overview TD line uses the lower-case form for the photonic fabric |
| NC-7 | i500 HDR via a missing block | i500 SKU "HDR Support: … Dolby Vision 2 (via BionzXR tone-mapping)" | same page "QuickSync BionzXR Cores: Not present" | decisions/Q4 |
| NC-8 | i500 Wake on Voice | i500 SKU "Wake on Voice: Yes (LPNPU-powered; always-on)" | family page "No NPU — HNPU and LPNPU both disabled" | decisions/Q4 |
| NC-9 | BionzXR on Atom 500 | Atom 500 family page "BionzXR + QuickSync ISP camera pipeline" | A SKU pages "QuickSync BionzXR Cores: Not present … Atom Ultra 500 only"; "Integrated Media Engine: QuickSync BionzXR, 0 cores" | decisions/Q7 |
| NC-10 | Druid class by name | Atom Ultra family "Bigger Arc Druid class than Atom 500" | same core count at each tier (P3 D330/7 = A3 D310/7 … A9 = P9 = D390/14) | decisions/Q7, H1 |
| TT-5 | SoRT tooltip bond name | SKU tooltip "stacked on the Klangkerne audio tile via Foveros 2.0" (all 107) | matches the Klangkerne page ("Foveros 2.0 hybrid bond · ASSI 2.0") | consistent; see NC-6 |
| TT-6 | SoRT clusters by family | Core 500 ×1 | Atom/Atom Ultra/i500/Ultra ×2, Xeon ×4 | skus/tooltip-check.md |
| LD-1 | Launch quarters by formula | tiers 5/9: Q2 2028 | tiers 3/7: Q4 2028 (no Q1/Q3); X7 ships two quarters after X9 | skus/launch-landscape-2028.md |
| CC-6 | AMX location | Xeon AMX card: "on DP cores" | DL Boost card "on UHP/DP cores"; Solar Eclipse ISA pill AMX present | skus/capability-cards-check.md |
| CC-7 | TSX scope | TSX card on X only | Solar Eclipse page: TSX-NI present on UHP (also in U and I) | skus/capability-cards-check.md |
| DID-1 | GPU Device IDs | U7-575HX E980 and X7-578HK E1080 both 0xE10701 | single-tile E1080 has two IDs (U9 0xE10901, X7-578HK 0xE10701) | skus/row-coverage.md |
| PS-1 | Undocked GPU boost vs MTP | stated GPU boost on 10 Elementalist SKUs | GPU alone needs 1.9–4.9× MTP at the decided 10–15× node factor | power/physics-sweep.md |
| PS-2 | Base clocks vs PBP | all cores at base on Core Ultra U/V and X9 | 9 SKUs over PBP at 10× (8–54%), 1 at 15× | power/physics-sweep.md |
| PS-3 | D390 range on phones | Druid card "3W – 22W (adaptive)" | ships on A9/P7/P9 phones (MTP 3–12 W) | power/physics-sweep.md |
