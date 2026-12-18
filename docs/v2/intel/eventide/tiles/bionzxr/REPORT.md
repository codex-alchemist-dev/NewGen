REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# QuickSync BionzXR · V2 report

Status: **complete V2 report, PROPOSED throughout.** Everything here is a proposal until Francis rules. Questions that are not node decisions are settled with a default, marked "default (proposed)", and listed for his morning review. Working rounds and arithmetic: `README.md` (round 1), `ROUND3-QUALITY-PER-BIT.md`, `ROUND5-CALL-ENCODE-CUT.md`, `../ipu/ROUND5-XR-PASSTHROUGH.md`, `../ipu/ROUND8-CALL-PATH-30MW.md`.

## 1. V1 identity and framing (verbatim, kept)

Read in full: `Tile/BionzXR`. Read in context: hub (`Intel/Eventide/index.html`, "Media & Codec Tiles" and "Tile Mosaic"), `Family/CoreUltra500`, `Family/CoreXeon500`, `Family/Core500`, `Family/CoreI500`, `Family/Atom500`, `Family/AtomUltra500`, `SKU/*` (media blocks in all 107 SKU pages), `Tile/MFX`, `Tile/IPU`, `Tile/Display`, `Tile/IO`, `Sony/CRT-VR`.

Headline and identity (keep these words on any future page):
- "Camera-Grade. Codec-Complete."
- "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team."
- Hub: "The world's first camera-grade media engine integrated in a consumer mobile processor."
- Hub: "the BionzXR Cores bring broadcast-grade transcoding directly to the APU package."

Lineage: "BIONZ in 2004 camcorders" → "BIONZ X 2014" → "BionzXR 2021–present". Lineage is the Sony heritage line that the page carries.

Codec claims (V1):
- "AV2 Encode (World-First)" / "Zero prior hardware implementations."
- Matrix: AV2 enc/dec 8K240; AV1 8K240; VRV1 8K120 stereo; VRV2 8K120 stereo; H.266/VVC 8K60; H.265 8K60; H.264 4K120; ProRes 8K120 ("First Non-Apple"); ProRes RAW 6K120; VP9 4K120; VP8 decode 4K60; MPEG-4 AVC decode 1080p60; VC-1 decode 1080p60.
- VRV1: "Encode latency: <8ms @ 1080p120". VRV2: "Encode latency: <6ms @ 1080p120". VRV2 adds "predictive motion compensation".
- Hub: "Encode Peak 8K120 ProRes · 8K240 AV1"; "Encode Codecs AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2"; "Decode Codecs All encode + VP8, MPEG-4, VC-1".

Silicon and power (V1):
- "Cores (X500): 8× BionzXR cores".
- "Die Size & TDP: 42 mm²" / "BionzXR occupies ~3.2% of total AP die area. Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode. Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader."
- "Process Node: Intel 06E … video encode workloads exhibit memory bandwidth patterns and thermal headroom characteristics that scale better on 06E than on 04A".
- "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups".

SKU counts (V1 SKU media blocks, verified this round):
- Xeon 500 (X7/X9): 8 cores. Core Ultra 500: U3 2, U5 3, U7 4, U9 4 (family text: "BionzXR media cores (up to 4)"). Atom Ultra 500 (P-series): 1 core on every P-series block (family text: "BionzXR + QuickSync ISP camera pipeline").
- Core i500 and Core 500: 0 cores. Atom 500 (A-series): 0 cores per block.

Tile-to-tile fabric (V1 hub): "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper."

Hub, IPU and MFX placement: BionzXR on 06E. IPU 8.2 moved to 06E by Francis (Dec 15 card; see `docs/v2/intel/nodes/06E/DECISIONS.md`). MFX stays on 14A-E.

## 2. What V2 does to the tile

V2 keeps BionzXR as Eventide's encode owner and camera-grade transcoder, on 06E, with the Sony BIONZ lineage. It adds four things:
- per-pixel energy figures that hold from a 1080p call to the 8K240 peak;
- latency figures for VR that the pipeline can show;
- quality-per-bit figures for AV2;
- a call path that encodes at tens of milliwatts.

HWTD gates every feature, and True Tile Power-Cut is the V1 baseline.

## 3. V2 spec sheet (V1 vs V2)

| Spec | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Cores | 8 (X500); U3 2, U5 3, U7/U9 4; Atom Ultra 1 | Same counts; identical cores, count-only scaling (BX-1) | 7.96 Gpx/s ÷ 8 = 1.0 Gpx/s per core |
| Peak | AV1 8K240, 18 W | Same | V1 |
| Encode energy | "1.2 mW/MHz during 1080p120 AV2 encode" | **2.3 nJ/px** at the 8K240 peak (2.26 exact); 0.71 nJ/px for one core at 0.25 V; 0.45 nJ/px at 0.20 V (BX-3, B1) | 18 W ÷ 7.96 Gpx/s; E ∝ V² from an assumed 0.45 V peak rail |
| Sustained | ">30 s" burst at 18 W | **4.5 W** at 8K60 AV2 (BX-6) | 1.99 Gpx/s × 2.26 nJ/px |
| VRV2 encode latency, 1080p120 | <6 ms | **≤2 ms** (BX-2); one 64-row band, about 0.18 ms, in the VRV2 Transport profile (XP-2) | 3-stage slices, 0.26 ms per stage + 1 ms DMA |
| VRV1 encode latency, 1080p120 | <8 ms | **≤3 ms** (BX-2) | as above |
| AV2 quality per bit | "World-First" AV2 | **−22.8% (PSNR-YUV) / −27.2% (VMAF)** BD-rate vs AV1, quality preset (BX-7) | AVM v13 vs AV1 −29.81% / −33.79% (arXiv 2605.15800), with a 10% hardware gap |
| VRV2 vs VRV1 | "further" lower latency | about 22.8% fewer bits at equal PSNR (BX-9) | BX-7 carried over; random-access source |
| 1080p30 call encode | — | **12.4 mW** at 0.25 V (7.9 mW at 0.20 V), ROI on | B1 + B2 + C4 |
| IPU link | "direct copper connections to the IPU 8.2 L3 cache" | Shared table store on 06E, 4 MB, about 0.5 mm² (BX-5) | 32 Mb at 68 Mb/mm² |
| Die area | 42 mm², "~3.2% of total AP die area" | 42 mm²; share line dropped (default) | 3.2% implies 1,312 mm² of AP silicon |

## 4. V2 technologies (all PROPOSED)

| ID | Technology | Figures | Status |
|---|---|---|---|
| BX-1 | Identical encode cores, count-only SKU scaling | 1.0 Gpx/s per core; SKUs change the count only | Default (proposed) |
| BX-2 | Frame-sliced pipeline for VRV | ≤2 ms VRV2, ≤3 ms VRV1 at 1080p120 | Default (proposed); tighter than V1 |
| BX-3 | Energy per pixel, clock stated | 2.3 nJ/px peak; published per codec | Default (proposed); replaces mW/MHz |
| BX-4 | ProRes 4444 XQ 12-bit 8K60 | 1.99 Gpx/s, 25% of the engine rate, no extra block | Default (proposed): kept as a product claim, the same as the "First Non-Apple" ruling |
| BX-5 | Shared entropy and motion-table store with the IPU | 4 MB, ≈0.5 mm² (1.2 mm² at the fallback density) | Default (proposed); table size still to compute |
| BX-6 | Sustained-session figure | 4.5 W at 8K60 | Default (proposed) |
| BX-7 | AV2 quality preset within 10% of AVM | −22.8% / −27.2% vs AV1; within 5% gives −26.3% / −30.5% | 10% is a design figure. Hardware AV1 sits within about ±5% of real-time software presets (arXiv 2511.18686) |
| BX-8 | Preset ladder | Quality preset to 8K60, Speed preset to 8K240, Call preset | Default (proposed) |
| BX-9 | VRV2 over VRV1 | ≈22.8% fewer bits | Low-delay gain to measure |
| B1 | Call core on the 06E Vmin Ladder | 0.25 V: 0.71 nJ/px; 0.20 V: 0.45 nJ/px; clock 0.30 / 0.16 Gpx/s, against 62 Mpx/s needed | Default (proposed): 0.25 V |
| B2 | Call preset (one reference, low delay, narrow search) | −30% encode energy (assumption) | To measure |
| C4 | ROI encode from the LPNPU person mask | Face and shoulders 25% at full cost, background 20%: factor 0.40 | To measure |
| XP-2 | VRV2 Transport profile (intra, 64-row bands, DSC class) | 20 pJ/px; 3.54 Gpx/s headset link = 71 mW + 71 mW link, against 8.1 W for a full encode | New; keeps the V1 "Codec Transport" line affordable |

## 5. Power sheet

| Case | Pixel rate | Power | Note |
|---|---|---|---|
| 8K240 AV1 peak, 8 cores | 7.96 Gpx/s | 18 W | V1 |
| 8K60 AV2 sustained | 1.99 Gpx/s | 4.5 W | BX-6 |
| 1080p30 call, one core, 0.25 V, call preset | 62.2 Mpx/s | 31 mW | Round 5 |
| Same with ROI | 62.2 Mpx/s | **12.4 mW** | Round 8 |
| Same at 0.20 V with ROI | 62.2 Mpx/s | 7.9 mW | Round 8 |
| Encode memory traffic, 1080p30 | — | 2.9 mW ZAM, 1.0 mW Kache | 4.8 B/px |
| XR headset link, Transport profile, 2 × 3,840² at 120 Hz | 3.54 Gpx/s | 71 mW encode | XP-2 |

Families ledger effect (round 4e, 16", 70 Wh): call encode 143 → 12.4 mW. Together with the IPU round 8 path and the sourced 82 mW camera, call runtime goes from 56 h to 85 h.

## 6. V1 conflicts and the defaults taken

| # | Conflict | Default (proposed) |
|---|---|---|
| 1 | Copper IPU link vs the hub's "Every tile-to-tile data path ... silicon photonic waveguides" | BX-5 shared table store on 06E; no copper line |
| 2 | 0-core SKUs list "AV2 (hardware encode)" | Line applies to SKUs with BionzXR cores; 0-core SKUs list AV2 decode on MFX. SKU pages are not edited here |
| 3 | Core 500 family "No BionzXR media cores" vs its SKU block | Family text wins (0 cores) |
| 4 | "World-First" AV2 | Kept as a product claim (coordinator ruling) |
| 5 | mW/MHz with no clock | BX-3 nJ/px |
| 6 | 3.2% die share | Share line dropped; 42 mm² kept |
| 7 | ProRes "First Non-Apple" | Kept as a product claim (coordinator ruling) |
| 8 | Decode overlap with MFX (AV1 8K240 vs 8K120) | Stated as a partition: BionzXR for bursts and capture, MFX for sustained playback |

## 7. Morning list for Francis (work continues on the defaults)

1. BX-2: tighter VRV latency figures in place of V1's <6 / <8 ms.
2. BX-3: nJ/px in place of mW/MHz, and dropping the 3.2% share.
3. BX-5: the copper line resolved as a shared table store.
4. 0-core SKUs and the "AV2 (hardware encode)" line.
5. XP-2: the VRV2 Transport profile as the headset-link codec.

No node decision is open for BionzXR.

## 8. Open figures
- The 0.45 V peak rail behind E ∝ V².
- The call-preset −30% and the ROI background cost of 20%.
- The BX-7 10% hardware gap to AVM.
- The low-delay VRV2 gain.
- The BX-5 table size.
- The 20 pJ/px Transport codec.

## Sources
- V1: `Intel/Eventide/Tile/BionzXR`, hub, families, SKU media blocks.
- [arXiv 2605.15800](https://arxiv.org/abs/2605.15800) (AV2 vs AV1); [arXiv 2511.18686](https://arxiv.org/abs/2511.18686) (hardware vs software AV1); ISSCC 2015 "A 0.5 nJ/Pixel 4K H.265/HEVC Codec LSI for Multi-Format Smartphone Applications".
- V2: 06E ELECTRICAL.md and DECISIONS.md (Vmin Ladder, Ion vs V); families ACTIVE-LEDGER.md.
