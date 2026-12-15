# Dossier 09 — QuickSync BionzXR (Intel × Sony media engine)

Source: `main` @ e240fba. `Tile_BionzXR.txt`, `HUB.txt:1069-1098`, catalog `bionzxr`, `tile-sizes.js` (`BIONZ_ANCHOR_CORES = 8`).

## 1. What it is
The flagship encode/transcode tile on **Intel 06E**, co-engineered by Intel QuickSync and Sony Semiconductor's BIONZ XR team: up to 8 "BionzXR cores", world-first AV2 hardware encode, ProRes/ProRes RAW encode, VRV1/VRV2 VR codecs, camera-grade RAW pipeline fed by the IPU. In the LP power cluster, physically separate from LP Island and Druid.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E" |
| Headline | "Camera-Grade. / Codec-Complete." |
| Lede | "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team. Hardware-native support for AV2 encode, ProRes burst recording, and 8K cinema workflows — bridging professional imaging and consumer silicon." |
| Badges | "Intel × Sony" · "World-First AV2 Encode" · "8K ProRes" · "Intel 06E" · "VRV1/VRV2 Native" |
| Stats | "8× BionzXR Cores" · "8K120 ProRes Encode" · "8K240 AV1 Encode" · "1st AV2 Hardware" |
| Sections | "BionzXR Heritage" · "QuickSync Reimagined" · "Codec Support Matrix" · "Sony Camera Integration" · "VRV1 & VRV2: Latency-Optimized Codecs" · "Power & Process Technology" · "Core Use Cases" |
| Pillars | "A AV2 Encode (World-First) — Zero prior hardware implementations." · "B H.266/VVC Hardware" · "C ProRes (Apple Exclusive → Intel First) — Traditionally silicon-locked to Apple." |
| Hub title (`HUB.txt:1069-1071`) | "High-Performance Media · Intel × Sony · 06E" / "QuickSync BionzXR" / "8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor" |
| Hub body | "The world's first camera-grade media engine integrated in a consumer mobile processor… the same BIONZ lineage found in Sony's α-series and Cinema Line cameras… Delivers world-first AV2 hardware encode, full ProRes hardware encode at 8K120, AV1 decode at 8K240, and native VRV1/VRV2 for VR video pipelines. Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead." |
| Hub chips | "INTEL × SONY SEMICONDUCTOR" · "BIONZXR LINEAGE" · "CAMERA-GRADE" |
| Hub top badge | "World-First AV2 Encode" |
| Catalog | tagline "The flagship media engine. AV2, first to ship."; "the industry's first shipping AV2 hardware encoder" |

## 3. Specs
| Spec | Value |
|---|---|
| Cores | 8× (X500); Core Ultra "up to 4 cores"; Core 500/i500 none; Atom Ultra "Single BionzXR core (tiny)"; Atom none |
| Codec matrix (enc/dec, max) | AV2 ✓/✓ 8K240 · AV1 ✓/✓ 8K240 · VRV1 ✓/✓ 8K120 stereo · VRV2 ✓/✓ 8K120 stereo · VVC ✓/✓ 8K60 (Main 10) · HEVC ✓/✓ 8K60 · AVC ✓/✓ 4K120 · ProRes ✓/✓ 8K120 · ProRes RAW ✓/✓ 6K120 · VP9 ✓/✓ 4K120 · VP8 —/✓ 4K60 · "MPEG-4 AVC ✓/✓ 1080p60 Part 2 simple" · VC-1 —/✓ 1080p60 |
| Hub encode list | AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2; decode "All encode + VP8, MPEG-4, VC-1" |
| Camera | "Sony USB-C / TB5 plug-and-play RAW ISP" (hub) |
| VRV1 | AV1-based; "stereo Basis Vector Hierarchy (BVH) encoding, foveal compression, dynamic quantization zones… gaze tracking"; 8K120 stereo (4K240/eye); <8 ms @1080p120 |
| VRV2 | AV2-based; predictive frame interpolation for head motion; <6 ms @1080p120 |
| Process | Intel 06E — "Same as LPNPU and LPE island"; chosen because burst encode (8K240 AV2 >30 s) "scale[s] better on 06E than on 04A" |
| Die | **42 mm²**, "~3.2% of total AP die area" |
| Efficiency | 1.2 mW/MHz per core (1080p120 AV2) |
| Peak | 18 W sustained without throttle |
| Memory link | "direct copper connections to the IPU 8.2 L3 cache" |
| Use cases | Cinema Capture (ProRes 8K120 from α1/FX3 to SSD) · Live Streaming (8K AV1 @240, Dolby Vision) · VR Content (<6 ms) · Pro Photography tethering (α7R V) · "Synchronous tethering of 4× α1 cameras" |

## 4. Connections
IPU (RAW feed; "IPU 8.2 and BionzXR tile establish a direct RAW pipeline"), MFX (decode partner), Display/iDP (VRV transport), Elementalist ("Native Arc GPU interop", "Arc GPU direct link"; catalog: VRV blocks also ship on every Elementalist tile), I/O (NVMe recording, TB), LP cluster, PSM (DRM), CRT-VR (VR codecs).

## 5. Lineage (V1's story, verbatim)
"BIONZ 2004 — Native processing engine in pro/semi-pro camcorders." → "BIONZ X 2014 — Standard ISP in α7 III–α7R IV era. Real-time RAW processing, 12MP/s burst, Real-Time Tracking AF." → "BionzXR 2021–present — α1, α7S III, Cinema Line FX3. 14-stop dynamic range… 4K240 & 8K60 native capture." Plus "Intel's QuickSync video pipeline has delivered fixed-function hardware encode/decode since Sandy Bridge."

## 6. Inconsistencies & errors
1. **AV1 8K240: encode or decode?** Hub prose "AV1 decode at 8K240"; hub spec "Encode Peak 8K120 ProRes · 8K240 AV1"; tile stat "8K240 AV1 Encode".
2. **Heritage dates are each off by a year or more** (web check, [Wikipedia: BIONZ](https://en.wikipedia.org/wiki/Bionz)): first BIONZ in the **DSLR-A700, 2007** (V1: 2004, camcorders); BIONZ X introduced **2013** with α7/α7R (V1: 2014); BIONZ XR introduced **2020** with α7S III (V1: 2021). "12MP/s burst" is not a meaningful spec. Sony writes "BIONZ XR"; V1 writes "BionzXR" (keep as the product name if intended).
3. **"MPEG-4 AVC … Part 2 simple"** — AVC is H.264 (MPEG-4 Part 10); Part 2 Simple Profile is MPEG-4 Visual. Should read "MPEG-4 Part 2".
4. **"ProRes — First Non-Apple"** — false in the real world: many cameras/recorders (Atomos, Blackmagic, Panasonic, DJI…) encode ProRes in hardware. Defensible version: "first PC/mobile APU with ProRes hardware encode outside Apple silicon".
5. **"BVH" reused** for "Basis Vector Hierarchy" in VRV1 while BVH means bounding volume hierarchy everywhere else (RTU5, SoRT).
6. **Die area mismatch**: 42 mm² stated vs tile-sizes render 6.0×6.8×1.15² ≈ 54 mm².
7. **"~3.2% of total AP die area"** ⇒ total package silicon ≈ **1,312 mm²**; compare floorplan memory (B3 ≈ 4,179 mm² package) — different quantity but worth reconciling.
8. **"Direct copper connections to the IPU 8.2 L3 cache"**: IPU has no L3 (256 MB SRAM + 1 GB eSRAM), is on 14A-E not 06E, and FOveros 2.0 says "Every tile-to-tile data path… runs on silicon photonic waveguides, not copper" (copper only for control).
9. **Camera link**: "USB-C or Thunderbolt 5" while the platform I/O is TB6.
10. **4× α1 into one IPU** at 50 MP — see IPU bandwidth limits (20 Gbps).
11. MFX page says BionzXR is "a 06E tile with 8 high-performance cores" — true only on X500.

## 7. Derived
- 1.2 mW/MHz × (say) 1.5 GHz = 1.8 W per core; × 8 = 14.4 W — consistent with 18 W peak.
- 8K240 AV2 = 7.96 Gpx/s.

## 8. Open questions
1. AV1 8K240 is encode (tile) or decode (hub)?
2. Correct Sony heritage years and spelling?
3. Who owns RAW ISP from Sony cameras — IPU or BionzXR?
4. VRV blocks: on BionzXR, on every Elementalist tile (catalog), or both?
5. Core counts per family (8 / 4 / 1)?
