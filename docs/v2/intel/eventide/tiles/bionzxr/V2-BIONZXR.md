**REJECTED (Francis, Dec 18): every unapproved V2 proposal is rejected pending a verbatim V1 audit. See `V1-AUDIT.md`. Decisions Francis picked himself still stand.**

# QuickSync BionzXR · V2 (per-tile report)

Status: **PROPOSED throughout.** Nothing here is decided until Francis rules. Questions that are not node decisions take a default, marked "default (proposed)", and sit on the list in §9. This report covers the BionzXR tile alone. It starts from the earlier combined media report (`REPORT.md`, now marked as a rejected pitch) and keeps every BionzXR item from it, so nothing regresses, then redoes the research for this tile and adds new technology. IPU and MFX items from the combined report are left to their own threads.

Slide-deck report: https://claude.ai/artifact/H5YuWe3hjAXpvkDbtgy2wo (rebuild, 18 slides). The first deck (BawY13kjivazhSxY7J1DMp) was rejected for a filler slide.

Arithmetic: `v2_calc.py` (run it; every figure below comes from it or from the cited round file). Earlier working: `README.md` (round 1), `ROUND3-QUALITY-PER-BIT.md`, `ROUND5-CALL-ENCODE-CUT.md`.

## 1. V1 framing (verbatim)

Read in full: `Intel/Eventide/Tile/BionzXR`. Read in context: hub `Intel/Eventide/index.html` (Tile Mosaic, Media & Codec Tiles, Product Family, Atom), `Tile/MFX`, `Tile/IPU`, `Technology/ThreadDirector`, `Family/*` (all six), every `SKU/*` media block, and the sister product `Sony/ILCE-0` (α0).

Identity (V1 wording, quoted for reference only; V2 headlines and taglines are set by Francis, none are proposed here):
- Eyebrow: "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E"
- Headline: "Camera-Grade. Codec-Complete."
- "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team. Hardware-native support for AV2 encode, ProRes burst recording, and 8K cinema workflows — bridging professional imaging and consumer silicon."
- Badges: "Intel × Sony" · "World-First AV2 Encode" · "8K ProRes" · "Intel 06E" · "VRV1/VRV2 Native"
- Stat row: "8× BionzXR Cores" · "8K120 ProRes Encode" · "8K240 AV1 Encode" · "1st AV2 Hardware"
- Hub: "8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor"; "The world's first camera-grade media engine integrated in a consumer mobile processor."; "the BionzXR Cores bring broadcast-grade transcoding directly to the APU package."; "Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead."

Lineage: "BIONZ 2004 — Native processing engine in pro/semi-pro camcorders." → "BIONZ X 2014 — Standard ISP in α7 III–α7R IV era." → "BionzXR 2021–present — α1, α7S III, Cinema Line FX3." Challenge line: "miniaturize that silicon intelligence into a co-designed tile running inside an Intel APU package without compromising latency or power efficiency."

QuickSync: "A AV2 Encode (World-First) · Zero prior hardware implementations." "B H.266/VVC Hardware". "C ProRes (Apple Exclusive → Intel First)". "The result: a codec-complete media engine that respects both camera ISP intelligence and software transcoding demands."

Matrix (V1): AV2 8K240 "World-First"; AV1 8K240 "Full profile suite"; VRV1 / VRV2 8K120 stereo; H.266/VVC 8K60 "Main 10 profile"; H.265 8K60 "10-bit native"; H.264 4K120; ProRes 8K120 "First Non-Apple"; ProRes RAW 6K120 "Sony camera direct"; VP9 4K120; VP8 decode 4K60; MPEG-4 1080p60; VC-1 decode 1080p60.

Camera pipeline: "① RAW Sensor Feed ② BionzXR ISP ③ Hardware Encode ④ Storage / Stream". "Multi-Camera Setup: Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm."

VR: VRV1 "Intel's latency-optimized variant of AV1 … stereo Basis Vector Hierarchy (BVH) encoding, foveal compression, and dynamic quantization zones", "Encode latency: <8ms @ 1080p120". VRV2 "built on AV2 entropy coding and advanced RDO … predictive frame interpolation for head motion compensation", "Encode latency: <6ms @ 1080p120". "Software stacks cannot guarantee this."

Power and process: "Intel 06E · Same as LPNPU and LPE island" … "(8K240 AV2 sustained for >30 seconds)". "42 mm² · BionzXR occupies ~3.2% of total AP die area. Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode. Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader." "direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups".

Around the tile:
- MFX: "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines." / "BionzXR is a 06E tile with 8 high-performance cores engineered for encode intensity and advanced computational workloads. It excels at the complex: real-time encoding, AI upscaling, and codec complexity." / "It's not a compromise; it's a partition." / chart "1.15W BionzXR (Decode)".
- Thread Director: "media on MFX, imaging on IPU and BionzXR". Hub: "Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility".
- SKU pages: "QuickSync BionzXR — Intel × Sony's flagship media encode/decode engine, including the industry's first shipping AV2 hardware encoder."; "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)"; "Max Encode Resolution 8K120 ProRes; 8K240 AV1; 4K480 AV2".
- Core counts (SKU media blocks): X7/X9 8; U3 2; U5 3; U7 4; U9 4; Atom Ultra (P) 1; Core 500 (C), Core i500 (I), Atom 500 (A) none. **Superseded Dec 18: family pages win over SKU pages; Atom 500 gets one Compact core (BX-27, `FAMILY-PAGES.md`).** Hub Atom Ultra: "Single BionzXR core (tiny) + QuickSync MFX".
- α0 (sister product): "Four QuickSync Bionz-XR cores run in parallel, each assigned to a sensor quadrant." Core figure: "6-CH SPECTRAL DEMOSAIC RGBMCY → unified image space", "ADAPTIVE NR ENGINE", "TONE PIPELINE S-Log4 / Hexa RAW curves", "HDR MERGE", "VIDEO CODEC BLOCK 8K60 XAVC-HS · ProRes RAW", "Single core · 42 TOPS imaging".
- Floorplan (Francis direction, Dec 15 round 7): "Each core is a whole Sony BIONZ XR-class imaging chip": RAW ISP, multi-codec engines, image/AI engines (NR, demosaic, AI subject recognition), 8 MB line buffers per core; 8 cores model at 35.1 mm².

## 2. What V2 does

V2 adds detail to BionzXR, the camera-grade encode engine on 06E, and pushes each V1 line further:
1. Each core is a complete BIONZ XR-class imaging core (ISP + codec + image engines). SKUs change only the count.
2. One number for efficiency at every size of job: energy per pixel, from a 1080p call to the 8K240 peak, with the clock stated.
3. The full engine rate opens new formats with no new silicon: 16K60 and 4K960.
4. Cores team up: on one stream, on many cameras, or on a whole streaming ladder.
5. Sony imaging intelligence inside the encoder: subject-aware bits, super-resolution, film grain, Hexa RAW.
6. VR latency measured in fractions of a millisecond.

HWTD gates every feature (Francis rule). Tile power-cut and on-demand wake are V1.

## 3. Technologies (all PROPOSED)

Kept from the combined report (BionzXR items, unchanged in substance):

| ID | Technology | Figures | Basis |
|---|---|---|---|
| BX-1 | Identical BionzXR cores, count-only scaling | 1.0 Gpx/s per core | V1 8K240 = 7.96 Gpx/s ÷ 8 |
| BX-2 | Frame-sliced pipeline for VRV1/VRV2 | VRV2 ≤2 ms, VRV1 ≤3 ms at 1080p120 (V1 <6 / <8 ms) | 3 stages × 0.26 ms + 1 ms DMA |
| BX-3 | Energy per pixel, clock stated | 2.26 nJ/px at the 8K240 peak | 18 W ÷ 7.96 Gpx/s |
| BX-4 | ProRes 4444 XQ, 12-bit, 8K60 | 1.99 Gpx/s = 25% of the engine | Fits BX-1 |
| BX-5 | Entropy and motion-vector table store | 4 MB, 0.47 mm² | 32 Mb at 68 Mb/mm² (06E signature cell) |
| BX-6 | Sustained figure | 4.5 W at 8K60 AV2 | 1.99 Gpx/s × 2.26 nJ/px |
| BX-7 | AV2 quality preset within 10% of the AVM reference | −22.8% (PSNR-YUV) / −27.2% (VMAF) bits vs AV1 | AVM v13 −29.81% / −33.79% (arXiv 2605.15800) |
| BX-8 | Preset ladder: Quality (to 8K60), Speed (to 8K240), Call | — | — |
| BX-9 | VRV2 over VRV1 | ≈22.8% fewer bits at equal PSNR | BX-7 carried over |
| B1 | One core on the 06E Vmin Ladder | 0.70 nJ/px at 0.25 V, 0.45 at 0.20 V | E ∝ V² from 0.45 V |
| B2 | Call preset (one reference, low delay, narrow search) | −30% energy (to measure) | — |
| XP-2 | VRV2 Transport profile (intra, 64-row bands) | 20 pJ/px design figure; one band ≈0.18 ms | DSC class |

New in this per-tile pass:

| ID | Technology | Figures | Basis / precedent |
|---|---|---|---|
| BX-10 | **V1 clock stated.** V1's 1.2 mW/MHz and 18 W agree at one clock | **1,875 MHz** per core: 8 × 1,875 × 1.2 mW = 18.0 W | Reads V1 as written; no V1 change (replaces the earlier "unit change" idea) |
| BX-11 | **BIONZ XR-class core anatomy.** Each core = RAW ISP + multi-codec engine + image engines (NR, demosaic, AI subject recognition) + 8 MB line buffers | 8 cores 35.1 mm² (floorplan model) inside V1's 42 mm² | Francis floorplan direction (Dec 15); α0 core figure; real BIONZ XR (α1, α7S III) |
| BX-12 | **Equal-rate formats.** The 8-core engine rate also gives 16K60 and 4K960 | 16K60 = 4K960 = 8K240 = 7.96 Gpx/s; X500 only | Same pixel rate, no new block |
| BX-13 | **Core teaming modes**: Gang (one stream sliced over N cores), Fleet (one camera or stream per core), Ladder (one analysis, many rungs) | X9 Fleet: 8 cameras at 8K30 each; Ladder: 8K60 + 4K + 1440p + 1080p + 720p = 1.45× the 8K pixels = 2.89 Gpx/s → 3 cores (fits U5) | Multi-rate encoders that share motion analysis across rungs (industry practice for ABR ladders) |
| BX-14 | **Lookahead core.** One small analysis core per tile scans every stream at low resolution ahead of the encoders (scene cuts, motion, complexity) | 1.2 mm²; two-pass quality at real-time latency; BD-rate gain to measure (design figure 5%) | x264/SVT lookahead; "scalability through cores" (a new core type) |
| BX-15 | **Subject-aware encode.** The core's own AI subject recognition (eyes, faces, animals, vehicles, the α-series Real-Time Recognition lineage) steers bits to the subject | Call case: subject 25% of frame at full cost, background 20%: energy factor 0.40 → **12.2 mW** 1080p30 call encode (B1 0.25 V + B2) | Sony Real-Time Recognition AF; ROI coding. Uses the BionzXR core's own engines, no NPU call |
| BX-16 | **BionzXR Super Resolution.** The "AI upscaling" V1 names, specified: 4K → 8K at 60 fps on two cores' image engines | 8K60 out = 1.99 Gpx/s; 2 MB weights store 0.24 mm² | Sony XR Super Resolution (BRAVIA XR); V1 MFX page "AI upscaling" |
| BX-17 | **Film-grain synthesis** in AV1/AV2 encode: grain is measured, removed, sent as parameters and re-made at decode | Bit saving on grainy film content, to measure | AV1/AV2 film grain tool (in the standards) |
| BX-18 | **Hexa RAW.** The ISP reads α0 six-channel RGBMCY RAW (6-ch spectral demosaic, Hexa RAW curves) as well as Bayer RAW | No new block; part of each core's ISP | Sister product α0; Eventide Display is RGB+MCY |
| BX-19 | **Tether link budget**, stated per V1 use case | ProRes RAW 6K120 12-bit in = 28.7 Gb/s (36% of one TB5 port); α1 8K30 RAW = 11.9 Gb/s (15%) | V1 "Sony USB-C / TB5 plug-and-play RAW ISP" |
| BX-20 | **Per-SKU peak, stated by count** | Atom 500 1 Compact core 4K60 (BX-27); Atom Ultra 1 core 8K30/4K120; U3 8K60; U5 8K90; U7/U9 8K120 = **4K480** (matches the V1 SKU "4K480 AV2"); X500 8K240 | BX-1 |
| BX-21 | **Quality preset matches slow software** (round 2) | Within 5% of AVM: −26.3% / −30.5% vs AV1 reference; −29.8% / −33.8% vs SVT-AV1 preset 4 | 4× cycles per pixel at the 8K60 cap |
| BX-22 | **Call encode to 4.3 mW** (round 2): static-block skip, ISP motion reuse, 0.20 V | 12.2 → 9.1 → 6.8 → 4.3 mW | `ROUND2.md` §2 |
| BX-23 | **Wide cores**: two pixel lanes per core (round 2) | 8K480 = 16K120 at 17.8 W, 1.12 nJ/px; 44.5 mm² (V1 change) | `ROUND2.md` §3 |
| BX-24 | **Stills burst engine** (HEIF, AVIF, JPEG XL) | α1 50 MP × 120 fps = 75% of the 8K240 base, 38% of the 8K480 wide peak | α0 "120fps HEIF 16K hardware" |
| BX-25 | **Multi-view VRV** for volumetric capture | 3 × 8K60 = 5.97 Gpx/s | MV-HEVC precedent |
| BX-26 | **Always-on Replay** | 1440p60, 154 mW, 750 MB per 5 min | one core, any family with BionzXR |
| BX-27 | **Compact core** (Atom 500): half the pixel lanes, 4K-wide line buffers | 1.96 mm², 4K60 at 1.12 W, 4K30 250 mW, call 4.3 mW, Replay 1080p60 87 mW (`FAMILY-PAGES.md`) | V1 Atom 500 family page "BionzXR + QuickSync ISP camera pipeline" |

## 4. Area budget (V1 42 mm²)

| Block | mm² |
|---|---|
| 8 BIONZ XR-class cores (floorplan model) | 35.10 |
| BX-5 table store 4 MB | 0.47 |
| BX-14 lookahead core | 1.20 |
| BX-16 super-resolution weights 2 MB | 0.24 |
| BX-17 film-grain + tone-map engines (8 × 0.15) | 1.20 |
| Spare inside V1's 42 mm² | **3.79** |

V1's 42 mm² holds; the V2 blocks fit with 3.8 mm² left.

## 5. Power sheet

| Case | Pixel rate | Power |
|---|---|---|
| 8K240 / 16K60 / 4K960 peak, 8 cores | 7.96 Gpx/s | 18 W (V1) |
| 8K60 AV2 sustained | 1.99 Gpx/s | 4.5 W |
| 1080p30, one core, 0.45 V | 62.2 Mpx/s | 141 mW |
| 1080p30, 0.25 V | | 43 mW |
| 1080p30, 0.25 V, call preset | | 31 mW |
| 1080p30, 0.25 V, call preset, subject-aware | | 12.2 mW |
| + static skip, ISP motion reuse, 0.20 V (round 2) | | **4.3 mW** |
| VRV2 Transport, 2 × 3,840² at 120 Hz | 3.54 Gpx/s | 71 mW |

Peak power density: 0.43 W/mm².

## 5b. Memory each family gives BionzXR (V1 SKU pages, checked)

| Family | BionzXR cores | Memory behind the tile (V1) | Encode traffic at the family peak (4.8 B/px) |
|---|---|---|---|
| Core X500 (X7/X9) | 8 | Z-Angle Memory + Kache Kore L4 | 7.96 Gpx/s → 38 GB/s |
| Core Ultra 500 (U) | 2–4 | Z-Angle Memory + Kache Kore L4 | 4 cores: 19 GB/s |
| Atom Ultra 500 (P) | 1 | **LPDDR6X only: "no ZAM, no Kache Kore on this line"** | 1.0 Gpx/s → 4.8 GB/s |
| Atom 500 (A) | 1 Compact | **LPDDR6X only: no ZAM, no DDR6** (family page) | 0.5 Gpx/s → 2.4 GB/s |
| Core 500 (ZAM on package), Core i500 (DDR6, no NPU) | 0 | — | — |

Nothing in this report assumes ZAM or Kache on Atom. The 1080p30 call encode moves 0.30 GB/s, which any of these memories carries. The per-family memory energy is left to the memory V2 thread.

## 6. V1 conflicts and defaults taken (V1 pages not edited)

| # | Conflict | Default (proposed) |
|---|---|---|
| 1 | "direct copper connections to the IPU 8.2 L3 cache" vs hub "Every tile-to-tile data path … photonic". IPU V1 lists no L3. | Tables live inside BionzXR (BX-5); frames from IPU ride FOveros 2.0; copper only for control (hub "Copper hybrid fallback for low-latency control paths") |
| 2 | SKU pages print "8K240 AV1" on 2-, 3- and 4-core SKUs | Peak scales with count (BX-20). The SKU "4K480 AV2" already equals the 4-core rate |
| 3 | Tile page AV2 8K240 vs SKU "4K480 AV2" | Tile page (8 cores) 8K240; 4-core SKUs 4K480 |
| 4 | SKU pages: LP Island "bundles … BionzXR media encode … into a single tile" vs hub mosaic / tile page (own 42 mm² tile) | Own tile, beside the IPU (floorplan B6c) |
| 5 | Atom 500 family "BionzXR + QuickSync ISP camera pipeline" vs hub "No … BionzXR" and 0-core SKU blocks | One Compact core (BX-27; family page wins, Dec 18) |
| 6 | Hub Atom Ultra "Single BionzXR core (tiny)" | One standard core; the Compact core (Atom 500) is now the smallest step |
| 7 | "1.2 mW/MHz" with no clock | Clock read from V1: 1,875 MHz (BX-10) |
| 8 | "~3.2% of total AP die area" implies 1,312 mm² | 42 mm² kept; share line dropped |
| 9 | 0-core SKUs list "AV2 (hardware encode)" | AV2 encode only on SKUs with BionzXR cores |

## 7. Precedent and research (this pass)

- AV2 vs AV1: AVM v13 −29.81% PSNR-YUV, −33.79% VMAF, random access ([arXiv 2605.15800](https://arxiv.org/abs/2605.15800)); AV2 transform and entropy coding tools ([arXiv 2601.02712](https://arxiv.org/abs/2601.02712)).
- Hardware vs real-time software AV1 within about ±5% ([arXiv 2511.18686](https://arxiv.org/abs/2511.18686)).
- ISSCC 2015, "A 0.5 nJ/Pixel 4K H.265/HEVC Codec LSI for Multi-Format Smartphone Applications": our 0.25 V figure (0.70 nJ/px) stays above it, so B1 is conservative.
- Sony lineage used: BIONZ XR (α1, α7S III, FX3), Real-Time Recognition AF, XR Super Resolution (BRAVIA XR).
- NewGen borrow: α0 (Hexa RAW, 6-ch demosaic, quad-core sensor split), 06E Vmin Ladder and 0.20 V floor, 06E signature SRAM cell.

## 8. Open figures

0.45 V peak rail behind E ∝ V²; call preset −30%; background cost 20%; 10% AVM gap; lookahead 5% gain; low-delay VRV2 gain; 20 pJ/px Transport; 4 MB table size; super-resolution core budget.

## 9. Questions for Francis (work continues on the defaults)

1. VRV latency tighter than V1 (≤2 / ≤3 ms; 0.18 ms band in Transport).
2. Per-SKU peaks by core count (BX-20) in place of 8K240 on every SKU.
3. 16K60 and 4K960 on X500 (BX-12).
4. Copper line resolved as in-tile tables + photonic frames.
5. Lookahead core as a new BionzXR core type (BX-14).
6. Call encode owner: BionzXR at 4.3 mW (round 2) or MFX's limited encode. Default: HWTD picks the cheaper of the two.
7. Atom Ultra "tiny" core = one standard core; Atom 500 gets one Compact core (half lanes, 4K60, 1.96 mm²).
8. Wide cores (BX-23): 8K480 / 16K120 at 18 W, 44.5 mm² against V1 42 mm².
9. Always-on Replay (BX-26).

No node decision is open for BionzXR.
