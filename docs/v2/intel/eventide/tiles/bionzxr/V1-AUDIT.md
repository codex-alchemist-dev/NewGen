# QuickSync BionzXR: verbatim V1 audit (Dec 18)

Every V2 proposal is REJECTED (Francis, Dec 18) until this audit is reviewed. Decisions Francis made himself still stand: the locked nodes (06E, 04A, 14A-E, FOveros 2.0) with his approved post-lock changes (06E Vmin Ladder), the floorplan direction "each core is a whole BIONZ XR-class imaging chip", the HWTD-gating rule, and the family-page ruling.

V1 pages were read from `main` (repo root). Quotes are word for word, after stripping the HTML. "Tile" = `Intel/Eventide/Tile/BionzXR/index.html`. "Hub" = `Intel/Eventide/index.html`.

## A. V1 facts, word for word

### A1. Tile page (`Intel/Eventide/Tile/BionzXR`)
- Eyebrow: "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E"
- Headline: "Camera-Grade. Codec-Complete."
- Lede: "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team. Hardware-native support for AV2 encode, ProRes burst recording, and 8K cinema workflows — bridging professional imaging and consumer silicon."
- Badges: "Intel × Sony" · "World-First AV2 Encode" · "8K ProRes" · "Intel 06E" · "VRV1/VRV2 Native"
- Stats: "8× BionzXR Cores" · "8K120 ProRes Encode" · "8K240 AV1 Encode" · "1st AV2 Hardware"
- Heritage: "Sony's imaging processors trace back two decades. What started as BIONZ in 2004 camcorders evolved into the industry standard for α-series cameras."
  - "BIONZ 2004 — Native processing engine in pro/semi-pro camcorders. Tone mapping, color science foundation."
  - "BIONZ X 2014 — Standard ISP in α7 III–α7R IV era. Real-time RAW processing, 12MP/s burst, Real-Time Tracking AF."
  - "BionzXR 2021–present — α1, α7S III, Cinema Line FX3. 14-stop dynamic range, advanced AF/AE, 4K240 & 8K60 native capture."
  - "The engineering challenge : miniaturize that silicon intelligence into a co-designed tile running inside an Intel APU package without compromising latency or power efficiency."
- QuickSync: "Intel's QuickSync video pipeline has delivered fixed-function hardware encode/decode since Sandy Bridge. The BionzXR co-design extends that proven foundation."
  - "A AV2 Encode (World-First) Zero prior hardware implementations. BionzXR & QuickSync jointly implemented entropy coding, RDO, and temporal analysis at full gate count."
  - "B H.266/VVC Hardware Complex entropy coding pipelines — competitive advantage over software-only stacks. Part of Sony cinema IP flow."
  - "C ProRes (Apple Exclusive → Intel First) Traditionally silicon-locked to Apple. BionzXR unlocks 8K ProRes HQ encode for PC & mobile workflows."
  - "The result: a codec-complete media engine that respects both camera ISP intelligence and software transcoding demands."
- Codec matrix (encode / decode / max / note): AV2 ✓ ✓ 8K240 "World-First"; AV1 ✓ ✓ 8K240 "Full profile suite"; VRV1 ✓ ✓ "8K120 stereo" "VR-optimized AV1"; VRV2 ✓ ✓ "8K120 stereo" "VR-optimized AV2"; H.266/VVC ✓ ✓ 8K60 "Main 10 profile"; H.265/HEVC ✓ ✓ 8K60 "10-bit native"; H.264/AVC ✓ ✓ 4K120 "Baseline → High"; ProRes ✓ ✓ 8K120 "First Non-Apple"; ProRes RAW ✓ ✓ 6K120 "Sony camera direct"; VP9 ✓ ✓ 4K120 "Profile 0 & 2"; VP8 — ✓ 4K60 "Legacy support"; MPEG-4 AVC ✓ ✓ 1080p60 "Part 2 simple"; VC-1 — ✓ 1080p60 "Advanced profile".
- Sony camera integration: "When a Sony α-series camera is tethered via USB-C or Thunderbolt 5 , the IPU 8.2 and BionzXR tile establish a direct RAW pipeline. Uncompressed sensor frames arrive to the media engine with full ISP parameters — white balance, color matrices, lens distortion correction — inherited from the camera body. Real-time processing enables cinema-grade workflows that were previously desktop-only."
  - Pipeline: "① RAW Sensor Feed ② BionzXR ISP ③ Hardware Encode ④ Storage / Stream"
  - "Cinema Capture & Edit: ProRes 8K@120fps recording directly to NVMe SSD, bypassing proprietary camera codecs entirely."
  - "Live Streaming: 8K AV1 @ 240fps encoding for Dolby Vision HDR workflows, zero-latency monitoring."
  - "Multi-Camera Setup: Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm."
  - "RAW Archiving: ProRes RAW 6K@120fps native encode for long-term professional archival."
- VRV1: "Intel's latency-optimized variant of AV1, designed specifically for the VR video pipeline. Implements stereo Basis Vector Hierarchy (BVH) encoding, foveal compression, and dynamic quantization zones to match gaze tracking data in real time." Bullets: "Max 8K120 stereo (4K240 per eye)", "Encode latency: <8ms @ 1080p120", "Native Arc GPU interop", "Dolby Vision HDR ready".
- VRV2: "Next-generation VR codec built on AV2 entropy coding and advanced RDO. VRV2 adds predictive frame interpolation for head motion compensation, reducing perceived motion-to-photon latency even further." Bullets: "Max 8K120 stereo (4K240 per eye)", "Encode latency: <6ms @ 1080p120", "Predictive motion compensation", "Arc GPU direct link".
- "Why day-one native hardware support matters: VR content creation pipelines depend on sub-10ms encode latency for interactive streaming and live photogrammetry. Software stacks cannot guarantee this. Day-one hardware support in BionzXR means developers building volumetric capture systems and live XR experiences have a stable target from launch."
- Process: "Intel 06E Same as LPNPU and LPE island. The 06E node was chosen for BionzXR because video encode workloads exhibit memory bandwidth patterns and thermal headroom characteristics that scale better on 06E than on 04A — particularly during burst encode sessions (8K240 AV2 sustained for >30 seconds)."
- Die and power: "42 mm² BionzXR occupies ~3.2% of total AP die area. Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode. Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader."
- "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups — critical for real-time ProRes RAW @ 6K120 workflows where buffer underruns are fatal."
- Use cases: "Cinema Capture & Edit ProRes 8K@120fps directly from Sony α1 or FX3 to SSD. Zero transcoding needed — final delivery codec ready on ingest." / "Live Streaming 8K AV1 @ 240fps with Dolby Vision HDR, enabling ultra-low-latency broadcast and volumetric streaming for sports & concerts." / "VR Content Creation VRV1/VRV2 native encode with <6ms latency — volumetric capture, light field streaming, and real-time photogrammetry." / "Professional Photography Tethering Tethered α7R V RAW workflows with on-the-fly ProRes encoding for color grading preview — monitor on Arc GPU, record to SSD."

### A2. Hub (`Intel/Eventide/index.html`)
- Tile mosaic labels: "BIONZXR" "QS CORES"; "IPU 8.2".
- 06E node: "Intel 06E Efficiency-First Node", "Process generation 0.6nm-class FinFlex GAA, efficiency-biased Vt", "Design philosophy IPC and PPW maximized; frequency ceiling deliberately soft-capped", "Leakage control Ultra-low standby leakage: <0.3nA/µm gate leakage", "Clock network Multi-Vt adaptive body biasing; resonant clock mesh", "Power delivery PowerVia 1.5 backside PDN; granular per-cluster DVFS", "Idle power state Clockgate + power gate in <1ns; sub-µW idle per cluster", "IPC advantage +22% IPC uplift vs 14A at same frequency", "Tiles built on 06E Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU", "+54% PPW vs Intel 14A", "−61% Idle leakage vs 14A".
- FOveros 2.0 ring: "MEDIA + I/O BIONZXR + IPU", "PAM-8 ring modulators · 1310 nm wavelength", "Copper hybrid fallback for low-latency control paths".
- Thread Director: "Tile Sleep / Wake Orchestration Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility".
- Media & Codec Tiles: "QuickSync BionzXR 8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor". "The world's first camera-grade media engine integrated in a consumer mobile processor. Co-engineered between Intel QuickSync and Sony Semiconductor's BionzXR imaging silicon teams — the same BIONZ lineage found in Sony's α-series and Cinema Line cameras — the BionzXR Cores bring broadcast-grade transcoding directly to the APU package. Delivers world-first AV2 hardware encode , full ProRes hardware encode at 8K120, AV1 decode at 8K240, and native VRV1/VRV2 for VR video pipelines. Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead."
  - Spec rows: "Cores (X500) 8× BionzXR cores", "World-First AV2 hardware encode", "Encode Peak 8K120 ProRes · 8K240 AV1", "Encode Codecs AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2", "Decode Codecs All encode + VP8, MPEG-4, VC-1", "Camera Integration Sony USB-C / TB5 plug-and-play RAW ISP", "Process Intel 06E", "INTEL × SONY SEMICONDUCTOR", "BIONZXR LINEAGE", "CAMERA-GRADE".
  - MFX card: "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines."
- Families: Core 500 "No BionzXR cores"; Core i500 "No BionzXR"; Core Ultra 500 "BionzXR (up to 4 cores)"; Core Xeon 500 "8× BionzXR cores"; Atom 500 "No HNPU, no Kache Kore, no BionzXR" and "QuickSync MFX camera pipeline (2 cores, compact)"; Atom Ultra 500 "Single BionzXR core (tiny) + QuickSync MFX".
- Footer: "Sony, BionzXR are trademarks of Sony Group Corporation."

### A3. Family pages (`Intel/Eventide/Family/*`; these win over SKU pages, Francis Dec 18)
- Core Xeon 500: "8× BionzXR media cores"; memory chain "→ Kache Kore →".
- Core Ultra 500: "Everything, at once — Compute Tile, full LP Island, Elementalist GPU, BionzXR, and the complete AFFINITY™ system." / "BionzXR media cores (up to 4)" / "Z-Angle Memory + optional DDR6 expansion" (no Kache Kore named).
- Core 500: "No BionzXR media cores"; "Z-Angle Memory (ZAM), on-package, fanless".
- Core i500: "2DKanvas, MFX QuickSync, IPU camera pipeline" / "No BionzXR" / "Conventional DDR6 — no Z-Angle Memory".
- Atom 500: "BionzXR + QuickSync ISP camera pipeline" / "LPDDR6X primary memory — no ZAM, no DDR6" / "no Kache Kore".
- Atom Ultra 500: "BionzXR + QuickSync ISP camera pipeline" / "LPDDR6X primary memory, higher capacity than Atom 500" / "no Kache Kore".

### A4. SKU pages (`Intel/Eventide/SKU/*`, 107; generated, lose to family pages)
- Every SKU: "QuickSync BionzXR — Intel × Sony's flagship media encode/decode engine, including the industry's first shipping AV2 hardware encoder."; lithography "Intel 06E (0.6nm-class FinFlex GAA) · LP Island cores, Arc Druid, BionzXR, LPNPU"; "The LP Island ... bundles efficiency cores, the always-on Arc Druid iGPU, BionzXR media encode, and LPNPU inferencing into a single tile."; "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)"; "VRV1 / VRV2 over iDP — carries resolutions exceeding raw link bandwidth compressed, without quality loss".
- Core counts: P 1, U3 2, U5 3, U7 4, U9 4, X7/X9 8: "N core(s) (Intel 06E) — co-developed with Sony Semiconductor". A, C, I (56 SKUs): "Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only" plus "QuickSync BionzXR, 0 cores".
- With cores: "BionzXR Encode Codecs AV2 (world-first hardware encoder), AV1, H.266/VVC, H.265, H.264, VRV1, VRV2, ProRes"; "BionzXR Decode Codecs All encode codecs + VP9, VP8, MPEG-4, VC-1"; "Max Encode Resolution 8K120 ProRes; 8K240 AV1; 4K480 AV2" (the same on 1-, 2-, 3-, 4- and 8-core SKUs); "MFX QuickSync ... ~35% lower power than BionzXR for sustained playback".

### A5. Pages around the tile
- MFX: "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary." / "BionzXR is a 06E tile with 8 high-performance cores engineered for encode intensity and advanced computational workloads. It excels at the complex: real-time encoding, AI upscaling, and codec complexity." / "Running Netflix decode on BionzXR all day wastes both power and encode capacity." / "It handles all routine decode (streaming, video calls, background capture review)" / "It's not a compromise; it's a partition: let each tile do what it was built for." / "maintains efficiency parity with BionzXR decode" / chart "1.15W BionzXR (Decode) (Decode-only workload)" / Video Calls: "Teams, Zoom, and WebRTC calls benefit from low-latency, power-efficient decode." "→ Thermal headroom for encoding".
- IPU 8.2: "Hardware video encode (H.265/VP9) or lossless frame output to RAM/SSD; native BionzXR codec support." / "IPU 8.2 is an active processor: it applies real-time ISP correction, AI-assisted framing hints, and BionzXR compression before transmission." / "Video Codec Support H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate" / "BionzXR compression reduces culling time" / "ProRes or BionzXR intermediate encoding with full color grading applied." / "Memory (On-Die) 256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)" / "Power Consumption 8.5 W (active processing) / 0.3 W (standby)".
- Thread Director: "media on MFX, imaging on IPU and BionzXR".

### A6. Partner lineage: Sony α0 (`Sony/ILCE-0`)
- "a three-year joint silicon engineering program between Sony Imaging Products and Intel's Custom Foundry division. Sony contributed the Bionz-XR imaging pipeline architecture — the most advanced ISP Sony has ever designed. Intel contributed the QuickSync hardware encode engine, the AIBOOST NPU architecture, and the 06E process node itself. The result: the QuickSync Bionz-XR".
- "Four QuickSync Bionz-XR cores run in parallel, each assigned to a sensor quadrant."
- Core figure: "6-CH SPECTRAL DEMOSAIC RGBMCY → unified image space", "ADAPTIVE NR ENGINE per-channel 3D processing", "TONE PIPELINE S-Log4 / Hexa RAW curves", "6-CH COLOR SCIENCE ΔE <0.4 · BT.2020 native", "LENS CORR distortion / CA", "HDR MERGE multi-frame align", "RAW ENCODE ENGINE lossless / lossy RAW · 30fps", "HEIF / AVIF ENGINE 120fps HEIF 16K hardware", "VIDEO CODEC BLOCK 8K60 XAVC-HS · ProRes RAW", "THROUGHPUT CTRL ~90 GB/s sustained encode", "STORE MGR CFexpress ctrl", "PCIe 4.0 ×4 lanes", "ZAM INTERFACE · 128 GB/s", "L1/L2 ISP CACHE · 48MB", "L1/L2 ENCODE CACHE · 32MB", "Single core · 42 TOPS imaging · Quad cluster · 168 TOPS total".
- Specs: "4× QuickSync Bionz-XR · 42 TOPS each"; "8K60 XAVC-HS · 4K240 · ProRes RAW"; "120fps full 16K resolution" (HEIF).

## B. V1 technology inventory and where V2 stood

Every V1 technology must be written into the V2 docs unless V2 supersedes it by name. Status of the (rejected) V2 docs:

| V1 technology | In V2 docs? | Note |
|---|---|---|
| Intel 06E node (all A2 rows: FinFlex GAA, PowerVia 1.5, per-cluster DVFS, adaptive body bias, resonant clock mesh, <1 ns power gate, <0.3 nA/µm) | Partly: only "06E", Vmin Ladder and the signature SRAM cell | **Missing**: the V1 06E feature rows themselves |
| QuickSync lineage ("since Sandy Bridge"), jointly implemented entropy coding, RDO, temporal analysis | Quoted only | Not carried as technology |
| BionzXR lineage BIONZ 2004 → BIONZ X 2014 → BionzXR 2021 (14-stop DR, Real-Time Tracking AF, 4K240 & 8K60 capture) | Quoted in part | Missing the feature lines (12MP/s burst, 14-stop, AF/AE) |
| 8 BionzXR cores, 42 mm², 18 W, ~3.2% die share | Yes, except 3.2% | 3.2% **dropped** (contradiction, see C3) |
| Codec matrix (13 codecs, each with its own max) | Quoted | Not carried per codec into V2 tables |
| VRV1: stereo BVH encoding, foveal compression, dynamic quantization zones, gaze-matched; Arc GPU interop; Dolby Vision HDR ready | No | **Missing** as technology |
| VRV2: AV2 entropy + RDO, predictive frame interpolation, head-motion compensation, Arc GPU direct link | No | **Missing** |
| VRV1/VRV2 over iDP display transport | Partly (XP-2 Transport profile) | V1 wording not carried |
| Direct RAW pipeline with inherited ISP parameters (WB, colour matrices, lens distortion) | No | **Missing** |
| 4× α1 synchronous tethering into one IPU 8.2 transcode farm | Replaced by own "Fleet" (8 cameras) | Supersession not stated |
| Direct copper link to IPU 8.2 L3 cache (entropy tables, MV lookups) | Overruled (conflict #1) | **Contradiction** (C2) |
| Dolby Vision 2 tone-mapping, HDR10+ Ultra (SKU), Dolby Vision HDR streaming (tile) | Only a "tone-map engine" area line | **Missing** as technology |
| BionzXR decode (1.15 W decode-only; MFX ~35% lower) | No | **Missing** |
| BionzXR as a Sony-native intermediate codec / compression (IPU page) | No | **Missing** entirely |
| AI upscaling (MFX page) | BX-16 | Carried |
| HWTD on-demand wake below OS visibility | Yes | Carried |
| α0 core blocks: 6-ch demosaic, adaptive NR, S-Log4/Hexa RAW tone, 6-ch colour science ΔE<0.4 BT.2020, lens corr, HDR merge, RAW encode engine, HEIF/AVIF 16K120, XAVC-HS, 42 TOPS/core, 48 MB ISP + 32 MB encode cache, ZAM 128 GB/s | Only Hexa RAW and demosaic (BX-18) | **Missing**: TOPS, caches, XAVC-HS, RAW encode, ΔE/BT.2020, HDR merge |

## C. Where V2 missed or contradicted V1

1. **Clock misread (BX-10).** V1: "Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode." V2 applied the figure to the 18 W, 8-core, 8K240 peak and derived "1,875 MHz". V1 ties it to 1080p120 on one core. The 1,875 MHz clock, the 2.26 nJ/px peak energy and every energy-ladder figure built on them (B1, BX-15, BX-22, BX-27) rest on that misread.
2. **Copper link overruled (conflict #1, question 4).** V1: "direct copper connections to the IPU 8.2 L3 cache". V2 moved tables into the tile and sent frames over FOveros. V2 also wrote "IPU V1 lists no L3"; the IPU page lists "256 MB SRAM (frame buffers) + 1 GB eSRAM". V2 overrode V1 text it should have kept.
3. **Die share dropped (conflict #8).** V1: "BionzXR occupies ~3.2% of total AP die area." V2 dropped it.
4. **Sustained redefined (BX-6).** V1: "8K240 AV2 sustained for >30 seconds" and "Full tile can sustain 18W peak without thermal throttle". V2 called 8K60 at 4.5 W "sustained".
5. **Peak by core count invented (BX-20, conflicts #2 and #3).** V1 SKU pages print "8K120 ProRes; 8K240 AV1; 4K480 AV2" on every SKU with cores, from 1 to 8. V2 said 4K480 was "exactly the 4-core rate" and scaled peaks by count. V1 doesn't say that anywhere. The family pages give no peak.
6. **Atom 500 sizing (BX-27).** The hub says "no BionzXR" and "QuickSync MFX camera pipeline (2 cores, compact)"; the family page says "BionzXR + QuickSync ISP camera pipeline". The family page wins, but V1 never sizes the Atom 500 BionzXR. V2's half-lane "Compact core" is invented, and it borrowed "compact" from the MFX line.
7. **Atom Ultra "tiny" overruled (conflict #6).** Hub: "Single BionzXR core (tiny)". V2 made it a standard core.
8. **Call encode moved onto BionzXR (BX-15, BX-22, round 5, question 6).** The MFX page puts video calls and routine work on MFX, calls the split "a partition", and frames BionzXR for "encode intensity and computational complexity". None of V1's BionzXR use cases is a call: they are cinema capture, live streaming, VR content and tethering. V2 spent three rounds on a 4.3 mW call encode and an always-on Replay (BX-26). Neither is a V1 BionzXR role.
9. **Lookahead re-proposed (BX-14).** V1 already says "temporal analysis at full gate count" was jointly implemented. V2 pitched a lookahead core as new without citing that.
10. **VRV technology ignored.** V1's BVH stereo encoding, foveal compression, gaze-matched quantization zones, predictive frame interpolation and Arc GPU link were quoted but never carried as V2 technology. V2's latency items (BX-2) were built on a generic sliced pipeline instead.
11. **BionzXR as a codec missed.** The IPU page lists "BionzXR (Sony native)" as a video codec and uses "BionzXR compression" and "BionzXR intermediate encoding". V2 never mentions this.
12. **Decode missed.** V1 gives "1.15W BionzXR (Decode)" and "~35% lower power than BionzXR for sustained playback". V2 has no decode figure.
13. **Dolby Vision missed.** "Dolby Vision 2 (via BionzXR tone-mapping)" is on all 107 SKU pages, and the tile page names Dolby Vision HDR streaming. V2 has only a tone-map area line. V2 also did not list the 0-core SKUs carrying BionzXR tone-mapping as a V1 conflict.
14. **α0 core under-used.** The α0 page gives a per-core budget V2 never used: 42 TOPS per core, 48 MB ISP cache + 32 MB encode cache, ZAM 128 GB/s, ~90 GB/s encode, XAVC-HS, a RAW encode engine and HDR merge. V2's "8 MB line buffers per core" conflicts with that lineage without saying so.
15. **Inherited ISP parameters missed.** V1: "full ISP parameters — white balance, color matrices, lens distortion correction — inherited from the camera body". V2 doesn't have it.
16. **Multi-camera changed without stating it.** V1: "4× α1 cameras, all feeding a single IPU 8.2 transcode farm". V2's Fleet mode (8 × 8K30 on BionzXR) replaces this without naming what it supersedes.
17. **Real-world error (BX-24, BX-19).** V2 used "α1 50 MP × 120 fps". The real α1 shoots 50.1 MP at up to 30 fps, and its RAW video leaves over HDMI at 4.3K, 16-bit ([DPReview α1 review](https://www.dpreview.com/reviews/sony-a1-review)). So V2's "α1 8K30 RAW in" tether line is also wrong.
18. **Family naming and memory.** V2 wrote "Core X500"; V1's family is "Core Xeon 500". V2 put "Z-Angle Memory + Kache Kore L4" behind Core Ultra 500. That family page says "Z-Angle Memory + optional DDR6 expansion" and names no Kache Kore.
19. **06E node rows not carried.** V1's 06E feature rows (A2) are not in the V2 doc. Under the Dec 18 rule they must be written in.
20. **Lineage features not carried.** V2 doesn't carry "12MP/s burst, Real-Time Tracking AF" (BIONZ X) or "14-stop dynamic range, advanced AF/AE, 4K240 & 8K60 native capture" (BionzXR).

## D. Next step (after review)

Rebuild the V2 doc in this order: first every V1 technology from B, word for word with its page; then each V2 item, naming the V1 item it supersedes, if any. No new rounds until the coordinator says so.
