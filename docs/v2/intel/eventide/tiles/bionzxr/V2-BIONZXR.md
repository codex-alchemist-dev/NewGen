# QuickSync BionzXR · V2 report, rebuilt from V1 (Dec 18)

Status: Francis rejected every earlier V2 proposal (Dec 18). This rebuild follows the V1 audit (`V1-AUDIT.md`, PR 818). Section 1 carries **every V1 technology**, word for word, with its page. Section 2 lists the earlier V2 items, corrected, each naming the V1 item it supersedes ("addition" where it supersedes nothing). Section 3 lists the withdrawn items and why. **No new proposals.** Everything in §2 is still rejected until Francis re-reviews it.

Still standing (Francis's own decisions): the locked nodes (06E, 04A, 14A-E, FOveros 2.0) and his post-lock 06E changes (Vmin Ladder 0.20/0.25/0.30 V, signature and assist SRAM cells); the floorplan direction "each core is a whole BIONZ XR-class imaging chip"; HWTD gates every feature; the V1 family page wins over the SKU pages. V2 headlines and taglines are his; none are written here.

Arithmetic: `v2_calc.py` (V1-derived figures only). Page keys: Tile = `Intel/Eventide/Tile/BionzXR`; Hub = `Intel/Eventide/index.html`; Fam = `Intel/Eventide/Family/*`; SKU = `Intel/Eventide/SKU/*`; MFX, IPU = their tile pages; α0 = `Sony/ILCE-0`.

## 1. V1 technologies (carried in full)

### 1.1 Identity and lineage (reference wording; headlines are Francis's)
- Eyebrow (Tile): "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E". Hub: "8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor".
- What it is (Tile): "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team. Hardware-native support for AV2 encode, ProRes burst recording, and 8K cinema workflows". Hub: "the same BIONZ lineage found in Sony's α-series and Cinema Line cameras — the BionzXR Cores bring broadcast-grade transcoding directly to the APU package."
- Sony lineage (Tile):
  - "BIONZ 2004 — Native processing engine in pro/semi-pro camcorders. Tone mapping, color science foundation."
  - "BIONZ X 2014 — Standard ISP in α7 III–α7R IV era. Real-time RAW processing, 12MP/s burst, Real-Time Tracking AF."
  - "BionzXR 2021–present — α1, α7S III, Cinema Line FX3. 14-stop dynamic range, advanced AF/AE, 4K240 & 8K60 native capture."
- Intel lineage (Tile): "Intel's QuickSync video pipeline has delivered fixed-function hardware encode/decode since Sandy Bridge. The BionzXR co-design extends that proven foundation."
- Partner lineage (α0): "Sony contributed the Bionz-XR imaging pipeline architecture — the most advanced ISP Sony has ever designed. Intel contributed the QuickSync hardware encode engine, the AIBOOST NPU architecture, and the 06E process node itself."

### 1.2 Process node: Intel 06E (Hub, Tile)
| V1 row | V1 wording |
|---|---|
| Node | "Intel 06E Efficiency-First Node" · "Process generation 0.6nm-class FinFlex GAA, efficiency-biased Vt" |
| Philosophy | "IPC and PPW maximized; frequency ceiling deliberately soft-capped" |
| Leakage | "Ultra-low standby leakage: <0.3nA/µm gate leakage" · "−61% Idle leakage vs 14A" |
| Clock network | "Multi-Vt adaptive body biasing; resonant clock mesh" |
| Power delivery | "PowerVia 1.5 backside PDN; granular per-cluster DVFS" |
| Idle | "Clockgate + power gate in <1ns; sub-µW idle per cluster" |
| IPC / PPW | "+22% IPC uplift vs 14A at same frequency" · "+54% PPW vs Intel 14A" |
| Tiles on 06E | "Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU" |
| Why 06E (Tile) | "Same as LPNPU and LPE island. The 06E node was chosen for BionzXR because video encode workloads exhibit memory bandwidth patterns and thermal headroom characteristics that scale better on 06E than on 04A — particularly during burst encode sessions (8K240 AV2 sustained for >30 seconds)." |

Francis's post-lock 06E additions also apply to this tile: the Vmin Ladder (0.20 / 0.25 / 0.30 V) and the two SRAM cells.

### 1.3 Tile and cores
| V1 item | V1 wording (page) |
|---|---|
| Cores | "8× BionzXR Cores" (Tile); "Cores (X500) 8× BionzXR cores" (Hub); Hub mosaic "BIONZXR QS CORES" |
| Area | "42 mm² BionzXR occupies ~3.2% of total AP die area." (Tile) |
| Power | "Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader." (Tile) |
| Efficiency | "Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode." (Tile). This applies to 1080p120 AV2 only; V1 gives no clock, so none is derived. |
| Sustained | "8K240 AV2 sustained for >30 seconds" (Tile) |
| Co-designed engine | "BionzXR & QuickSync jointly implemented entropy coding, RDO, and temporal analysis at full gate count." (Tile) |
| Role | "BionzXR is a 06E tile with 8 high-performance cores engineered for encode intensity and advanced computational workloads. It excels at the complex: real-time encoding, AI upscaling, and codec complexity." (MFX) |
| HWTD | "Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility" (Hub); "imaging on IPU and BionzXR" (Thread Director) |
| Core anatomy (lineage, α0) | "6-CH SPECTRAL DEMOSAIC RGBMCY → unified image space" · "ADAPTIVE NR ENGINE per-channel 3D processing" · "TONE PIPELINE S-Log4 / Hexa RAW curves" · "6-CH COLOR SCIENCE ΔE <0.4 · BT.2020 native" · "LENS CORR distortion / CA" · "HDR MERGE multi-frame align" · "RAW ENCODE ENGINE lossless / lossy RAW · 30fps" · "HEIF / AVIF ENGINE 120fps HEIF 16K hardware" · "VIDEO CODEC BLOCK 8K60 XAVC-HS · ProRes RAW" · "THROUGHPUT CTRL ~90 GB/s sustained encode" · "ZAM INTERFACE · 128 GB/s" · "L1/L2 ISP CACHE · 48MB" · "L1/L2 ENCODE CACHE · 32MB" · "Single core · 42 TOPS imaging · Quad cluster · 168 TOPS total" |

Derived from V1 only: 8K240 = 7.96 Gpx/s, so 1.0 Gpx/s per core and 2.26 nJ/px at the 18 W peak. 1080p120 = 0.249 Gpx/s.

### 1.4 Codecs (Tile matrix; Hub and SKU lists agree)
| Codec | Encode | Decode | Max | V1 note |
|---|---|---|---|---|
| AV2 | ✓ | ✓ | 8K240 | "World-First"; "Zero prior hardware implementations" |
| AV1 | ✓ | ✓ | 8K240 | "Full profile suite" |
| VRV1 | ✓ | ✓ | 8K120 stereo | "VR-optimized AV1" |
| VRV2 | ✓ | ✓ | 8K120 stereo | "VR-optimized AV2" |
| H.266/VVC | ✓ | ✓ | 8K60 | "Main 10 profile"; "Part of Sony cinema IP flow" |
| H.265/HEVC | ✓ | ✓ | 8K60 | "10-bit native" |
| H.264/AVC | ✓ | ✓ | 4K120 | "Baseline → High" |
| ProRes | ✓ | ✓ | 8K120 | "First Non-Apple"; "8K ProRes HQ encode" |
| ProRes RAW | ✓ | ✓ | 6K120 | "Sony camera direct" |
| VP9 | ✓ | ✓ | 4K120 | "Profile 0 & 2" |
| VP8 | — | ✓ | 4K60 | "Legacy support" |
| MPEG-4 | ✓ | ✓ | 1080p60 | "Part 2 simple" |
| VC-1 | — | ✓ | 1080p60 | "Advanced profile" |

- Hub peaks: "full ProRes hardware encode at 8K120, AV1 decode at 8K240"; "Encode Peak 8K120 ProRes · 8K240 AV1".
- SKU peaks (as printed on every SKU with cores): "Max Encode Resolution 8K120 ProRes; 8K240 AV1; 4K480 AV2".
- **BionzXR as a Sony-native codec** (IPU): "Video Codec Support H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate"; "native BionzXR codec support"; "BionzXR compression before transmission"; "ProRes or BionzXR intermediate encoding with full color grading applied."
- Lineage codecs (α0): "8K60 XAVC-HS · 4K240 · ProRes RAW"; "120fps full 16K resolution" HEIF.

### 1.5 VR codecs (Tile)
- VRV1: "Intel's latency-optimized variant of AV1, designed specifically for the VR video pipeline. Implements stereo Basis Vector Hierarchy (BVH) encoding, foveal compression, and dynamic quantization zones to match gaze tracking data in real time." · "Max 8K120 stereo (4K240 per eye)" · "Encode latency: <8ms @ 1080p120" · "Native Arc GPU interop" · "Dolby Vision HDR ready".
- VRV2: "built on AV2 entropy coding and advanced RDO. VRV2 adds predictive frame interpolation for head motion compensation, reducing perceived motion-to-photon latency even further." · "Max 8K120 stereo (4K240 per eye)" · "Encode latency: <6ms @ 1080p120" · "Predictive motion compensation" · "Arc GPU direct link".
- Display transport (SKU): "VRV1 / VRV2 over iDP — carries resolutions exceeding raw link bandwidth compressed, without quality loss".
- Why (Tile): "VR content creation pipelines depend on sub-10ms encode latency for interactive streaming and live photogrammetry. Software stacks cannot guarantee this."

### 1.6 HDR (SKU, Tile)
- "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)" (SKU, all 107 pages).
- "8K AV1 @ 240fps encoding for Dolby Vision HDR workflows" (Tile).
- Lineage tone pipeline: "S-Log4 / Hexa RAW curves"; "ΔE <0.4 · BT.2020 native" (α0).

### 1.7 Sony camera integration (Tile, Hub, IPU)
- "When a Sony α-series camera is tethered via USB-C or Thunderbolt 5 , the IPU 8.2 and BionzXR tile establish a direct RAW pipeline. Uncompressed sensor frames arrive to the media engine with full ISP parameters — white balance, color matrices, lens distortion correction — inherited from the camera body."
- Pipeline: "① RAW Sensor Feed ② BionzXR ISP ③ Hardware Encode ④ Storage / Stream".
- Hub: "Camera Integration Sony USB-C / TB5 plug-and-play RAW ISP"; "connect an α-series camera and immediately stream or encode RAW frames with zero software overhead."
- Multi-camera: "Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm."
- Cameras named: α1, α1 II, α1R, α7 IV, α7R V, α7S III, α8R, FX3, FX6 MK II (Tile, IPU).

### 1.8 Interconnect (Tile, Hub)
- **Copper link to IPU** (restored): "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups — critical for real-time ProRes RAW @ 6K120 workflows where buffer underruns are fatal."
- FOveros 2.0 ring (Hub): "MEDIA + I/O BIONZXR + IPU" · "PAM-8 ring modulators · 1310 nm wavelength" · "Copper hybrid fallback for low-latency control paths". Francis's post-lock FOveros changes (comb-fed coherent Rx, 16-QAM primary with PAM-8 fallback, Sb2Se3 trim) apply.
- IPU memory (IPU): "256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)".

### 1.9 Decode and the MFX partition (MFX, Hub, SKU)
- "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines." (Hub)
- **MFX owns routine work, including video calls**: "It handles all routine decode (streaming, video calls, background capture review) with the most power-efficient silicon in the package. It's not a compromise; it's a partition: let each tile do what it was built for." (MFX)
- "Running Netflix decode on BionzXR all day wastes both power and encode capacity." (MFX)
- BionzXR decode power: "1.15W BionzXR (Decode) (Decode-only workload)"; MFX "maintains efficiency parity with BionzXR decode" (MFX); "~35% lower power than BionzXR for sustained playback" (SKU).

### 1.10 Use cases (Tile)
- "Cinema Capture & Edit ProRes 8K@120fps directly from Sony α1 or FX3 to SSD. Zero transcoding needed — final delivery codec ready on ingest."
- "Live Streaming 8K AV1 @ 240fps with Dolby Vision HDR, enabling ultra-low-latency broadcast and volumetric streaming for sports & concerts."
- "VR Content Creation VRV1/VRV2 native encode with <6ms latency — volumetric capture, light field streaming, and real-time photogrammetry."
- "Professional Photography Tethering Tethered α7R V RAW workflows with on-the-fly ProRes encoding for color grading preview — monitor on Arc GPU, record to SSD."
- "RAW Archiving: ProRes RAW 6K@120fps native encode for long-term professional archival."
- AI upscaling (MFX): "real-time encoding, AI upscaling, and codec complexity".

### 1.11 Families (family page wins; Hub and SKU where they agree)
| Family | BionzXR (V1) | Memory (V1 family page) |
|---|---|---|
| Core Xeon 500 | "8× BionzXR media cores" (Fam, Hub); SKU X7/X9 "8 cores" | Kache Kore named in "Built From" |
| Core Ultra 500 | "BionzXR media cores (up to 4)" (Fam); SKU U3 2, U5 3, U7 4, U9 4 | "Z-Angle Memory + optional DDR6 expansion" |
| Atom Ultra 500 | "BionzXR + QuickSync ISP camera pipeline" (Fam); "Single BionzXR core (tiny) + QuickSync MFX" (Hub); SKU "1 core" | "LPDDR6X primary memory, higher capacity than Atom 500"; no Kache Kore, no ZAM |
| Atom 500 | "BionzXR + QuickSync ISP camera pipeline" (Fam, wins). V1 gives no core count or size; the Hub says "no BionzXR" and "QuickSync MFX camera pipeline (2 cores, compact)". | "LPDDR6X primary memory — no ZAM, no DDR6" |
| Core 500 | "No BionzXR media cores" (Fam) | "Z-Angle Memory (ZAM), on-package" |
| Core i500 | "No BionzXR" (Fam); "2DKanvas, MFX QuickSync, IPU camera pipeline" | "Conventional DDR6 — no Z-Angle Memory" |

## 2. Earlier V2 items, corrected (all rejected until Francis re-reviews them)

| ID | Item | Figures (V1-derived) | Supersedes |
|---|---|---|---|
| BX-1 | Identical cores; the core count sets throughput | 1.0 Gpx/s per core | Addition |
| BX-2 | Frame-sliced pipeline under VRV1/VRV2 | 3 stages × 0.26 ms at 1080p120 on the full engine | Addition under V1's "<8ms / <6ms"; V1 BVH, foveal compression, gaze zones and predictive interpolation stay as they are |
| BX-3 | Energy per pixel at the peak | 2.26 nJ/px (18 W ÷ 8K240) | Addition; no clock is stated |
| BX-4 | ProRes 4444 XQ 12-bit to 8K60 | 1.99 Gpx/s = 25% of the engine | Addition under V1 "ProRes HQ" |
| BX-7 / BX-21 | AV2 quality presets near the AVM reference | AVM v13 vs AV1 −29.81% PSNR / −33.79% VMAF (arXiv 2605.15800) | Addition |
| BX-11 | Core anatomy = BIONZ XR-class imaging chip (Francis floorplan) | Floorplan model 35.1 mm² for 8 cores | Addition. Open: the floorplan's 8 MB line buffers per core sit far below α0's 48 MB ISP + 32 MB encode cache; not reconciled |
| BX-12 | Same pixel rate as 8K240 gives 16K60 and 4K960 | 7.96 Gpx/s | Addition |
| BX-13 | Teaming: Gang (one stream over N cores), Ladder (one analysis, many rungs) | — | Addition. Fleet withdrawn: V1's "4× α1 … single IPU 8.2 transcode farm" stays |
| BX-16 | Super Resolution, the V1 "AI upscaling" specified | 4K → 8K60 = 1.99 Gpx/s | Addition under V1 MFX "AI upscaling" |
| BX-17 | Film-grain synthesis in AV1/AV2 | — | Addition |
| BX-18 | Hexa RAW in the ISP | — | Addition from α0 "S-Log4 / Hexa RAW curves", "6-CH SPECTRAL DEMOSAIC" |
| BX-19 | Tether link budget | ProRes RAW 6K120 12-bit in = 28.7 Gb/s (36% of one TB5 port) | Addition. The α1 line is corrected (see §3) |
| BX-23 | Wide cores, two pixel lanes | 8K480 at 17.8 W, 44.5 mm² | V1 change (42 mm²); needs Francis |
| BX-24 | Stills engine (HEIF, AVIF, JPEG XL) | Real α1 burst: 50 MP × 30 fps = 1.49 Gpx/s = 19% of the 8K240 rate | Addition under α0 "HEIF / AVIF ENGINE" |
| BX-25 | Multi-view VRV | 3 × 8K60 = 5.97 Gpx/s | Addition |
| B1 | Vmin Ladder points for the core | 1.00 / 0.70 / 0.45 nJ/px at 0.30 / 0.25 / 0.20 V (E ∝ V² from an assumed 0.45 V peak rail) | Addition on Francis's 06E Vmin Ladder |

Area (V1 42 mm²): 35.1 core model + 0.24 SR weights + 1.20 film-grain/tone-map = 36.5 mm²; V1's "~3.2% of total AP die area" stays.

## 3. Withdrawn (contradicted or re-proposed V1)

| Earlier item | Why withdrawn | V1 restored |
|---|---|---|
| BX-10 clock 1,875 MHz | It applied the 1080p120 figure to the 18 W peak | "1.2 mW/MHz during 1080p120 AV2 encode" only |
| Conflict 1 / BX-5 table store in the tile | It overruled the copper link | "direct copper connections to the IPU 8.2 L3 cache … entropy tables and motion vector lookups" |
| Conflict 8, die share dropped | It contradicted V1 | "~3.2% of total AP die area" |
| BX-6 "8K60 sustained 4.5 W" | V1 defines sustained | "8K240 AV2 sustained for >30 seconds"; "sustain 18W peak without thermal throttle" |
| BX-20 peaks by core count | Not in V1 | SKU "8K120 ProRes; 8K240 AV1; 4K480 AV2" as printed |
| Atom Ultra one standard core | It overruled the hub | "Single BionzXR core (tiny)" |
| BX-27 Atom 500 Compact core | Size invented | Family page "BionzXR + QuickSync ISP camera pipeline", with no size given (question for Francis) |
| BX-15, BX-22, round 5 call encode on BionzXR | MFX owns calls | MFX "routine decode (streaming, video calls …) … a partition" |
| BX-26 Always-on Replay | Not a V1 BionzXR role (routine background work is MFX's) | MFX "Background Processing" |
| BX-14 Lookahead core "new" | V1 already has it | "temporal analysis at full gate count" |
| BX-13 Fleet (8 cameras on BionzXR) | It replaced V1 without saying so | "4× α1 cameras, all feeding a single IPU 8.2 transcode farm" |
| α1 "50 MP × 120 fps", "α1 8K30 RAW in" | Real-world error: the α1 shoots 50.1 MP at up to 30 fps ([Engadget](https://www.engadget.com/sony-a1-full-frame-full-frame-mirrorless-camera-154222241.html)) and sends RAW video over HDMI to external recorders ([IBC](https://ibc.org/create-and-produce/atomos-develops-apple-prores-raw-recording-from-the-sony-alpha-1/7370.article)) | Fixed in BX-24 / BX-19 |
| "Core X500"; Core Ultra on Kache Kore | Wrong name; family memory misread | "Core Xeon 500"; Core Ultra "Z-Angle Memory + optional DDR6 expansion" |

## 4. Questions for Francis
1. Atom 500 BionzXR: the family page includes it, but V1 gives no count or size.
2. Wide cores (BX-23) take the tile past V1's 42 mm². Keep them or drop them?
3. Floorplan core buffers (8 MB) against the α0 core caches (48 + 32 MB): which one sets the Eventide core?
