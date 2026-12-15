# Dossier: Arc Elementalist (Xe5), V1

Source: `Intel/Eventide/GPU/Elementalist/index.html` (main e240fba), verbatim `../verbatim/GPU_Elementalist.txt` (L###). Overview "Graphics Architecture" + "Arc 1000 Series" + "GPU Lineup" sections in `../verbatim/Overview.txt`. The V2 Elementalist thread has already redesigned much of this (memory `elementalist-v2.md`); this file records **V1 only**.

## 1. V1 framing (verbatim)

- Eyebrow "Arc Elementalist · Xe5 · RTU5"; title "ELEMENTALIST / Xe5".
- Lede: "Arc Elementalist is Intel's Xe5 flagship GPU architecture. It scales as a single coherent render device — from one tile in a thin-and-light to four E1080 tiles in a 2,000 W workstation — joined over FOveros 2.0 photonic fabric and built on Intel 04A. 512-shader Xe5 cores with out-of-order wave dispatch and the XeAVX-2048 vector ISA. XMX5 matrix acceleration with native FP64. RTU5 hardware ray tracing. Across four tiles it delivers up to 20× the raster performance of the RTX 5090 and ~27× the ray tracing."
- Section titles: 01 "Xe5 Core" · 02 "5× per tile is no longer an assertion." · "Four more multipliers." · "Where the 5× comes from." · "2DKR Contribution · Minor, Honest Multiplier" · 03 "XMX5" ("XMX5 makes a discrete AI accelerator unnecessary.") · 04 "RTU5" · "Traversal stays on RTU5. The rest runs on dedicated silicon." · "Closed-form math, moved to dedicated silicon." · 05 "Unified Memory" · "Two new tiers. Two bumps." · 06 "Intel 04A + FOveros 2.0" ("This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics.") · "E1080 ×4, to scale." · "A real-time GPU, next to an offline accelerator."
- Overview: "Three GPU architectures. One for everything." Elementalist card: "Intel® Arc · 1000 Series / Elementalist / Xe5 Architecture · Intel 04A · Performance iGPU … the first iGPU to decisively surpass dedicated desktop flagships." Tier: "The Arc 1000 Series. A new tier is born." "The 1000 Series is the first tier to leave dedicated desktop flagships behind — in every metric."

## 2. Xe5 core (L17–L80)

Spec table "XE5 CORE SPECIFICATIONS": Execution width 32-wide wavefronts · Wave dispatch Out-of-order · ROB depth 512 entries · Vector ISA XeAVX-2048 (2048-bit) · XeAVX precisions FP8/INT8/FP16 packed → FP64 · FP64 rate 1/2 FP32 native (via XeAVX) · L0 data / L0 instr 16 KB private / per cluster · L1 per core 192 KB · ISA compat Xe4E backwards · Process Intel 04A.
Prose: "Each Xe5-core contains 512 unified shaders — double the 256-shader Xe4E"; "decodes up to 4 instructions per clock per wavefront"; "per-16-core-cluster L0 instruction cache"; XeAVX-2048 "packs FP8 / INT8 / FP16 at 2×/4× rate per lane"; "Against the Xe2 generation in Battlemage, the Xe5 core retires 2.2× the instructions per clock."
Stats: "2.2× IPC vs Xe2 generation" · "512 shaders/core vs 256 in Xe2/Xe4E" · "XeAVX-2048" · "native FP64 1/2 FP32 rate".
Gen-on-gen vs Xe2 (Battlemage): Shader IPC +120% · Shaders per core +100% · FP32 throughput/W +85%.

## 3. Raster: five engines and the compounding table (L81–L193)

- Kachelraster Engine (tile-based binning): "64×64px bin size", "2 MB bin buffer / raster cluster (shared w/ L2)", "~40% overdraw reduction", "~35% bandwidth savings"; immediate-mode "4 shaded layers" vs "1 shaded layer".
- Feingeometrie Engine: "~128 tris per micro-cluster", "cluster hierarchy in 4 GB bLLC", "shared PHR".
- VRS 3.0 "1×1 → 4×4" per Kachelraster tile, "selected by the LPNPU co-pilot's predictive model".
- Sampler Feedback Streaming into Kache Kore.
- XeAVX-2048 raster path "2×/4× per lane".
- XeAPO "A GPU extension of Intel Application Optimization": bin size, VRS 3.0 aggressiveness, "SBP/KPA cache residency policy, wavefront occupancy targets".
- Compounding (verbatim): Raw shader / ROP / clock scale 2.1× · Kachelraster 1.35× · Kache Kore bandwidth absorption 1.25× · VRS 3.0 + SFS 1.3× · 2DKR offload 1.04× · Compounded ~4.8–5×. Math check: 2.1×1.35×1.25×1.3×1.04 = **4.79×**. Consistent with "~4.8–5×".
- "2DKR … +3–5% effective 3D throughput — the 1.04× term".

## 4. XMX5 (L194–L241)

"Each unit delivers 2× the per-clock throughput of XMX4E at equal precision, and adds native INT2 and FP4"; "512 KB L1 AI SRAM per cluster"; "sparse-activation skipping … up to 1.8× on the 40–60% sparsity". Stats: "2× TOPS/unit vs XMX2 per clock" · "INT2 / FP4 native" · "512 KB". Gen-on-gen vs XMX2: AI TOPS per unit +340% · New precision fmts +3 · AI SRAM 512KB. Precision table: INT2, FP4, INT4, INT8, FP8 (E4M3/E5M2), BF16, TF32, FP16 native; FP32 accumulate; Sparse activation 1.8× effective; Framework DirectML, OneAPI, ONNX.

## 5. RTU5 (L242–L419)

- "performs only ray–AABB and ray–triangle intersection — it never builds trees"; "BVH4 … four children per node instead of the industry-standard two"; hardware ReSTIR; stereo BVH caching for VR.
- RT vs RTX 5090 (DXR 1.2 / Vulkan RT 1.4): single tile **4.2× raw / 6.7× effective**; ×4 tiles **16.8× raw / ~27× effective**. "Raw is RTU5 silicon only … Effective adds SBP / KPA / PHR eliminating BVH build and refit overhead … neither collapses into a single headline number."
- Spec table: BVH4 · intersection only · build/refit "offloaded to SBP" · ray culling "KPA (near-memory)" · static residency "PHR (Kache Kore 4 GB)" · multi-tile "Photonic Ray Mesh" · ReSTIR hardware · fixed resolvers "motion / SH-GI / silhouette / proxy" · stereo BVH · DXR 1.2, Vulkan RT 1.4.
- Symbiotic BVH Pipeline (SBP): Stage 1 top-tree rebuild on **DP Sunset Cove** (Performance/Unleashed) or **UHE Lunar Eclipse** fallback (Balanced/Efficiency); Stage 2 leaf refit on **SPE Venusmont**, fallback **LPE Darkmont**; "FOveros 2.0 zero-copy · <8 ns"; nodes stream to Kache Kore.
- KPA: "low-precision ray–AABB pruning ALUs directly in Kache Kore's SRAM bitlines … discarded in-cache at the tile-level L3, ahead of an L4 miss".
- PHR pins static BVH; Photonic Ray Mesh = "one coherent RT engine"; "448 Tbps, −70% latency vs copper, 0.08 pJ/bit".
- Fixed resolvers: Free Motion Vectors (from hit-distance derivative), SH Probe Resolver, Silhouette Fixed Resolver, GI-Proxy Decimated BLAS.

## 6. Memory (L420–L536)

- "Six tiers — L0 through the Kache Kore L4 and out to terabyte-class ZAM"; "Kache Kore: a 4 GB bLLC (bandwidthLLC)"; L2 "12 MB/tile, 48 MB total"; "a new 24 MB tile-level L3"; "~8 ns" Kache Kore latency, "comparable to dedicated GDDR7"; "Intel Z-Angle Memory (ZAM) … 2–3 TB/s per controller and an effective 5–6 TB/s across both dual-channel ZAM controllers"; Smart Memory Tiling.
- ZAM vs GDDR7: Peak bandwidth +~3× · Cache-miss latency (raw ZAM) +~40% · Memory power −75%.
- Hierarchy table: L0d 16 KB (new) · L1 192 KB · L2 12 MB/tile · L3 24 MB/tile (new) · L3 total 96 MB · L4 4 GB · ~8 ns · 2× dual-channel · 2–3 TB/s/ctrl · 5–6 TB/s total · unified CPU+GPU.
- Prior gen (stated): "L0-instruction only, 128 KB L1, 8 MB L2 and the Kache Kore L4".

## 7. Fabric (L537–L578)

"sub-2-nanosecond tile-to-tile latency at over 3.2 TB/s aggregate bisection bandwidth"; vs EMIB (prior gen): latency −65%, bisection +4×, max tile count +2×; spec table: silicon photonic, up to 4 tiles, <2 ns, 3.2 TB/s, hardware coherency and work distribution, single PCIe device, zero driver overhead, "Compatible tiles: Xe5 GPU only".

## 8. Cross-reference table (L579–end, verbatim values)

| Metric | RTX 5090 | RX 9070 XT | Bolt Zeus | Adreno X2-90 |
|---|---|---|---|---|
| Raster vs E1080 ×4 | baseline → 20× | ~44× derived | not a raster-first part | not comparable tier |
| RT vs RTX 5090 | 1× | ~0.45× derived | ~10× PT offline · claim | not comparable |
| E1080 ×4 RT vs part | 16.8× raw / ~27× eff | ~37× raw / ~59× eff derived | different workload | not comparable |
| FP32 | ~105 TFLOPS | mid-range tier | rendering/HPC-class · native FP64 | LP tier |
| Process | TSMC 4N-class | TSMC N4 | TSMC (announced) | TSMC 3nm |
| Memory | 32 GB GDDR7 · ~1.8 TB/s | 16 GB GDDR6 | up to 2.25 TB LPDDR5X claim | 228 GB/s LPDDR5X |
JS constants: `PER = { raster: 5.0, rtraw: 4.2, rteff: 6.7 }`, `COMP9070 = 0.4545` ("~1 / 2.2 tier gap below the RTX 5090"). "There is no flagship-tier RX part … AMD has not fielded one, by choice."
Bolt Zeus block: "its unified memory reaches up to **4 TB (2 TB on-package ZAM plus up to 2 TB DDR6)**".

## 9. E1080 + Arc lineup (overview; see `00-arc-lineup.md` for full table)

E1080 per tile: 220 Xe5-cores · 112,640 shaders · 1,760 XMX5 (~16,958 TOPS/tile) · ×4: 7,040 units ~67,830 TOPS · 880 RTU5 · 320 ROPs · 880 TMUs (4/core) · 800 GPix/s/tile (3.2 TPix/s ×4) · 2,200 GT/s/tile (8.8 TT/s ×4) · 2.5 GHz · ×4 single render device · Memory "Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)" · VR "VRV1 / VRV2 · stereo BVH caching" · API "DirectX 13, Vulkan 1.4, OpenCL 3.1". "A single E1080 tile delivers ~5× the raster performance of the RTX 5090 desktop."

## 10. Internal inconsistencies

1. **Shader width history**: "512 … double the 256-shader Xe4E" and "vs 256 in Xe2/Xe4E". Druid page/lineup: Xe4E = 256/core (3,584/14) ✓. But Xe2 is not 256 (see real-world).
2. **XMX5 baseline**: "2× the per-clock throughput of XMX4E" (prose) vs stat "2× TOPS/unit vs XMX2 per clock" vs gen-on-gen "+340% vs XMX2". 2× ≠ 4.4×.
3. **Memory capacity**: Elementalist says top platform = 2 TB ZAM + 2 TB DDR6 = 4 TB. Overview ZAM tile: "ZAM Max Capacity Up to 1 TB ZAM … DDR6 Max Capacity Up to 1 TB DDR6 … Max Unified Memory Up to 2 TB". SKU generator X9: 2 TB ZAM + 1 TB DDR6 = 3 TB. **Three different maxima (2 / 3 / 4 TB).**
4. **ZAM name**: "Intel Z-Angle Memory (ZAM)" here and in family pages vs overview "Zettascale Attached Memory".
5. **"bLLC" expansion**: "bandwidthLLC" here vs "beyond-Last-Level Cache" on overview.
6. **Fabric numbers**: GPU fabric "3.2 TB/s bisection, <2 ns" vs platform "448 Tbps aggregate" (= 56 TB/s) and "−70% latency vs Foveros 1.0 copper" vs here "−65% vs EMIB". Different metrics, not wrong, but the page uses both in adjacent sections. V2 floorplan inputs (16 TB/s GPU bisection) are V2.
7. **"Compatible tiles: Xe5 GPU only"** vs the platform-wide fabric that connects every tile.
8. **Lineup TOPS vs clock**: TOPS per XMX5 unit is a flat ~9.6 in every SKU (E1080 at 2.5 GHz, E770 at 3.3 GHz both ≈9.64). TOPS should scale with clock.
9. **E-model core counts disagree between overview lineup and SKU generator** (E580 18 vs 150, E770 48 vs 176; E980 exists only in the generator). See Arc lineup dossier.
10. **Raster "~5× per tile" vs lineup**: E770 (48 cores, 3.3 GHz) "rivals RTX 5090". E1080 has 4.58× the cores at 0.76× the clock = 3.5× E770 raw. That is close to the compounding table's "2.1× raw" times the 1.35/1.25/1.3/1.04 multipliers only if the 2.1× raw is measured vs 5090 and E770 ≈ 0.6× of 5090 raw. The two framings aren't reconciled.
11. **RTU5 per core**: lineup gives 4 RTU5 per Xe5-core (880/220). Page silent on per-core count.
12. **Overview AI bar chart is not to scale**: "AI TOPS (×4 tiles)": RTX 5090 bar 19%, PRO 6000 25%, E1080 100% (67,830). Real RTX 5090 is ~3,352 AI TOPS (5% of 67,830).

## 11. Real-world statements to check

- **Xe2 Xe-core = 128 lanes** (8 XVEs × SIMD16), not 256. Already found by the V2 Elementalist thread (memory). The "+100% shaders per core vs Xe2" claim is therefore really +300%.
- **"BVH4 … instead of the industry-standard two"**: Intel Xe2's RTU is reported as BVH6/"6-wide"; AMD RDNA uses BVH4, NVIDIA undisclosed (wide). "Industry-standard two" is wrong (memory notes the V2 thread already caught it).
- RTX 5090: ~105 TFLOPS FP32, 32 GB GDDR7, ~1.79 TB/s, TSMC 4N: consistent with public specs.
- RX 9070 XT: 16 GB GDDR6, TSMC N4P: ✓. "~2.2× below RTX 5090" is generous to the 5090 (typical 4K raster gap is ~1.6–1.8×); V1 labels it derived.
- Bolt Zeus: up to 2.25 TB memory (LPDDR5X + DDR5 SO-DIMMs) and "~10× path tracing vs 5090" are Bolt's own claims; V1 labels them as claims. ✓
- Adreno X2-90: 228 GB/s, TSMC 3nm ✓.
- "DirectX 13" doesn't exist today (fine as future spec).
- Real Intel ZAM = Z-Angle Memory, an HBM-class stacked DRAM co-developed with SoftBank's Saimemory, targeted for market ~2029 (Tom's Hardware, TechPowerUp, Feb 2026). So V1's "Z-Angle Memory" naming is the real one; "Zettascale Attached Memory" on the overview is the odd one out.

Sources: [Tom's Hardware ZAM](https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-is-co-developing-new-z-angle-memory-to-compete-with-hbm-used-in-ai-data-centers-vertically-stacked-memory-touts-2-to-3x-more-capacity-greater-bandwidth-and-half-the-power-consumption), [TechPowerUp ZAM/Saimemory](https://www.techpowerup.com/345929/intel-and-softbank-subsidiary-saimemory-partner-on-next-gen-z-angle-memory), [AnandTech Lunar Lake Xe2](https://at-web1.www.anandtech.com/show/21425/intel-lunar-lake-architecture-deep-dive-lion-cove-xe2-and-npu4/2).

## 12. Open questions

- Which memory maximum is canon for X9: 2 TB unified (overview), 3 TB (SKU sheet), or 4 TB (Elementalist)?
- ZAM: "Z-Angle Memory" (real Intel name, used on Elementalist and family pages) or "Zettascale Attached Memory" (overview)?
- XMX5 per-unit uplift: 2× vs XMX4E, or 4.4× vs XMX2, or both (states the chain)?
- Should lineup TOPS scale with boost clock?
