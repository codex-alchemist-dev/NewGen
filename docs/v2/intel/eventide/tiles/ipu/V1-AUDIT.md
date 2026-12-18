# IPU 8.2 · V1 audit (verbatim)

Status: written Dec 18 2026 after Francis rejected every unapproved IPU V2 proposal (11:03Z: "imma reject ALL of your proposals for now. this does not inspire confidence that ANY of your threads ever even analyzed their V1s"). Francis's own decision stands: the IPU moves from 14A-E to **Intel 06E** (Dec 15). Everything below is quoted word for word from the V1 pages in this repo. Line numbers are the text lines of each page after tags are stripped (`L`), or the file path where a grep is quicker.

The V1 technology roster (what V2 writes in, and the one item superseded) is §0 of `v2/IPU-V2.md`.

## 1. IPU page · `Intel/Eventide/Tile/IPU/index.html`
- L3 "Image Processing Unit · IPU 8.2 · Intel × Sony · Intel 14A-E"
- L4 "201 Megapixels. Zero Compromise." · L5 "Professional image acquisition, AI-assisted scene classification, and native Sony integration in a single tile."
- L6–13 badges: "201 MP / Max Resolution", "Thunderbolt 5 / Native Sony TB5", "8 Stages / ISP Pipeline Depth", "AI-Assisted / LPNPU Scene AI"
- L14 "Intel × Sony Semiconductor"
- L17 "Each stage is hardware-accelerated and designed to preserve maximum color information and dynamic range while preparing images for professional post-processing or direct distribution."
- L20 "Direct Bayer CFA readout from Sony α imaging array; up to 201 MP untouched sensor data stream."
- L23 "Bayer-to-RGB conversion with context-aware interpolation; AWB calibration against Sony FCI metadata."
- L26 "Alignment and fusion of exposure brackets; local and global tone operators preserve shadow and highlight detail."
- L29 "Wavelet and frequency-domain denoising; spatial-spectral filtering tuned per Sony sensor profile."
- L32 "Geometric rectification from lens LUT; supports Sony FE, RF, and third-party mount profiles."
- L35 "Real-time AI inference: subject detection, lighting conditions, motion blur risk; feeds back to ISP parameters."
- L38 "Rec. 2020 color space preparation; scaling to user-selected resolution for display or archival."
- L41 "Hardware video encode (H.265/VP9) or lossless frame output to RAM/SSD; native BionzXR codec support."
- L42 "Each stage operates in parallel where possible, with intermediate results cached for rapid scene re-analysis. The pipeline is fully configurable: photographers can lock specific stages (e.g., white balance) while letting others adapt to scene conditions in real time."
- L44 "Plug-and-play tethering with α7 IV, α1 II, FX3/FX6 MK II, and all Sony TB5-enabled cameras."
- L47 "IPU 8.2 enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode. Sony α-series cameras recognize the IPU as a subordinate processor; metadata (focal length, ISO, aperture) flows bidirectionally."
- L50 "Raw frame ingestion to processed output: <85 ms for 24 MP at full quality. Enables live view preview on external monitors with minimal lag; critical for focus peaking and exposure check workflows."
- L53 "Traditional USB3 capture cards are passive bridges. IPU 8.2 is an active processor: it applies real-time ISP correction, AI-assisted framing hints, and BionzXR compression before transmission. Dramatically lower CPU load on host."
- L56 "Backward compatible with Sony α7 IV (via USB-C hub adapter); native Thunderbolt 5 support in α1 II, FX3, FX6 MK II. Single USIC (Universal Serial Interface Controller) negotiates all framing, pipeline tuning, and metadata exchange."
- L57 "Sony's proprietary FCI (Fast Compact Interface) metadata protocol is natively supported. The IPU learns lens correction profiles on first connection to a new lens; these profiles persist locally on the APU and are automatically applied to future captures with that lens+camera combo."
- L60 "Within 40ms of sensor readout, the LPNPU classifies:" · L63 Scene Recognition · L66 Noise Modeling ("high-ISO portraits receive gentler denoising to preserve texture") · L69 Blur Risk ("encoder bit budget reallocation to favor edges") · L72 Color Grading Hints ("vivid outdoors", "skin-tone neutral", "cinematic warm")
- L73 "All LPNPU inference is local—no cloud connectivity. The AI models are burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually based on aggregated (anonymized) professional photography datasets."
- Spec table L78–100: "201 MP (Bayer CFA, 16-bit RAW)" · "10-bit, 12-bit, or 16-bit per component (user selectable)" · "8 (demosaic, HDR, denoise, distortion, AI, grading, encode, output)" · "LPNPU real-time scene classification, <40 ms inference" · "Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling" · "<85 ms (24 MP) → <120 ms (201 MP full quality)" · "H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate" · "α7 IV+ (USB-C), α1 II, α1R, FX3, FX6 MK II, α8R (Thunderbolt 5)" · "Sony E-mount, RF-mount, PL-mount via LUT; 200+ factory profiles included" · "8.5 W (active processing) / 0.3 W (standby)" · "256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)" · "Intel 14A-E (Lunar Lake / Meteor Lake era)"
- L102 "Optimized workflows for photography, videography, and machine vision."
- L105–109 Photography: "Live tethered 4K preview (<85 ms latency)", "Multi-frame HDR assembly on-device", "Auto lens profile learning", "201 MP RAW + processed JPEG/H.265 simultaneously"
- L112–116 Video: "Ultra-low-latency video feed to Atomos, Blackmagic, or Sony external recorders", "Sub-40 ms video pipeline latency", "ProRes/H.265 dual-encoding support", "Metadata overlay (ISO, shutter, f-stop live)", "AI motion blur risk alerts"
- L119–123 Machine vision: "Full 16-bit RAW output for medical imaging, aerial survey, and spectral analysis", "quality-control categorization (pass/fail/rework)", "Unprocessed 16-bit RAW + metadata", "Custom demosaic and color space options", "Real-time defect detection via AI", "Geometric rectification for 3D reconstruction"

## 2. Hub · `Intel/Eventide/index.html`
- L37 package map: "BIONZXR | QS CORES | DISPLAY | 6 OUT | IPU 8.2"
- L115–116 "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"
- L185–188 FOveros 2.0 link: "MEDIA + I/O · BIONZXR + IPU · PAM-8 ring modulators · 1310 nm wavelength · Copper hybrid fallback for low-latency control paths"
- L1186–1203 IPU card: "201MP Camera Pipeline · Intel 14A-E · Sony Native Integration" · "supports up to 201 megapixel camera input, with Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5" · "RAW demosaic, multi-frame HDR tone mapping, multi-band noise reduction, and lens distortion correction — all with LPNPU co-processing for real-time scene classification and computational photography." · "Max Input: Up to 201 MP" · "AI Co-processing: LPNPU real-time scene AI"
- L1151 BionzXR card: "Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead." · L1164 "Camera Integration: Sony USB-C / TB5 plug-and-play RAW ISP"
- L1476 Core i: "No NPU (AI disabled)" · "2DKR, MFX QuickSync, IPU" · "No BionzXR"
- L1537 Atom 500: "No HNPU, no Kache Kore, no BionzXR" · "LPDDR6X primary memory (8-24 GB)" · "QuickSync MFX camera pipeline (2 cores, compact)"
- L1551 Atom Ultra 500: "Single BionzXR core (tiny) + QuickSync MFX"

## 3. Family pages (win over SKU pages, Francis Dec 18) · `Intel/Eventide/Family/`
- CoreI500: chip "IPU Tile" (links /Intel/Eventide/Tile/IPU) · "2DKanvas, MFX QuickSync, IPU camera pipeline" · "No NPU — HNPU and LPNPU both disabled" · "Conventional DDR6 — no Z-Angle Memory"
- Atom500 and AtomUltra500: "BionzXR + QuickSync ISP camera pipeline" (the IPU is not named)
- Core500, CoreUltra500, CoreXeon500: the IPU is not named on the family page. Core Ultra and Xeon carry it through the hub tile list.

## 4. SKU pages (generated, partly wrong) · `Intel/Eventide/SKU/`
- Every IPU SKU: "Intel IPU 8.2 (Intel 14A-E)" and "Max Camera Input: N MP — native USB-C / Thunderbolt sensor ingestion"
- Max input by family: Atom 48/64/96/128 MP · Atom Ultra 64/96/128/160 MP · Core i500 32/48/64 MP · Core Ultra 64/96/128/160 MP · Xeon 201 MP (6 SKUs)
- Core 500: "Not present · no camera pipeline on Core 500"

## 5. Neighbouring V1 pages
- **BionzXR** (`Tile/BionzXR`): "When a Sony α-series camera is tethered via USB-C or Thunderbolt 5, the IPU 8.2 and BionzXR tile establish a direct RAW pipeline. Uncompressed sensor frames arrive to the media engine with full ISP parameters — white balance, color matrices, lens distortion correction — inherited from the camera body." · "Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm." · "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups — critical for real-time ProRes RAW @ 6K120 workflows where buffer underruns are fatal." · "ProRes 8K@120fps recording", "ProRes RAW 6K@120fps" · lineage "BIONZ X 2014 — Standard ISP in α7 III–α7R IV era", "14-stop dynamic range"
- **ThreadDirector** (`Technology/ThreadDirector`): "Video call + notes / UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio. Still no compute tile." · "imaging on IPU and BionzXR, audio on Klangkerne"
- **Sony α0 / ILCE-0** (`Sony/ILCE-0/index.html`), the Sony partner lineage: "201MP · 16,384 × 12,288 px" · "hexa-stacked BSI CMOS architecture captures six discrete spectral channels — Red, Green, Blue, Magenta, Cyan, Yellow — simultaneously in a single exposure. Every photon is measured, not estimated. The result is a color accuracy and a dynamic range that no Bayer-pattern sensor, regardless of size or resolution, can approach." · "16-bit native per channel (96-bit raw)" · "≥16.4 stops measured (ISO 64)" · "30fps lossless · 60fps compressed" · "32GB stacked Intel ZAM · 512 GB/s" ("enabling zero-compression frame buffering at 30fps full resolution") · "QuickSync Bionz-XR" · "2× AIBOOST NPU · 48 TOPS each" / "AIBOOST NPU COMPLEX · 2 CORES · 96 TOPS" · "Intel 06E · 0.6nm · exclusive co-development" · interfaces "USB4 · Wi-Fi 7 · Bluetooth 5.4"
  - Arithmetic from those figures: 16,384 × 12,288 × 6 ch × 2 B = 2.416 GB per frame; 30 fps = 72.5 GB/s = 580 Gbps; a 40 Gbps USB4 link carries ≈2.07 fps; one 200 G wavelength ≈10.3 fps; pixel rate 6.04 Gpx/s × 6 ch = 36.2 G samples/s.

## 6. Where the V2 work missed or contradicted V1 (all REJECTED now)
1. **The Sony α0 was missed entirely.** It is V1's own 201 MP Sony camera: 6-channel stacked, no mosaic, 16-bit/channel, ≥16.4 stops, 30 fps RAW. V2 sized everything for a 201 MP Bayer sensor and never read the α0 page.
2. **IP-14 lineage claim was wrong.** V2 framed 201 MP as reachable by super-res from 50 MP bodies ("4× α1"). V1 already has a native 201 MP body (α0).
3. **IP-15 Puretone Capture was redundant and wrong.** It proposed an RGBCMY *mosaic* worth +0.58 stop. The α0 already captures RGBMCY with every channel at every pixel, which is stronger than any mosaic.
4. **IP-12 HDR "18 stops from a 14-stop sensor"** ignored the α0's ≥16.4 stops native. The 14-stop figure is BIONZ X 2014 lineage, not the current sensor.
5. **IP-3/IP-8 ingest and IP-5 stripe math** used 402 MB/frame Bayer and a 3:2 frame. The α0 frame is 2.416 GB at 4:3, 580 Gbps at 30 fps: six times the data V2 planned for.
6. **IP-3 replaced V1's interface.** V1: "USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode". V2 swapped it for TB5 PCIe without writing V1's in. (The α0 itself lists USB4.)
7. **IP-5/IP-7 removed V1's on-die memory** ("256 MB SRAM + 1 GB eSRAM") and moved models to main memory. That contradicts V1 L73: models "burned into the IPU's on-die neural compute fabric at manufacture".
8. **IP-6 "IPU is ISP only, one encoder"** contradicted V1 stage 8 "Hardware video encode (H.265/VP9)", "ProRes/H.265 dual-encoding support", and the BionzXR page's "single IPU 8.2 transcode farm".
9. **Multi-camera was never sized**: BionzXR page "Synchronous tethering of 4× α1 cameras".
10. **Video ingest was never sized**: "ProRes 8K@120fps recording", "ProRes RAW 6K@120fps", the Atomos/Blackmagic feed.
11. **The IPU's L3 cache was missed** (BionzXR page: "direct copper connections to the IPU 8.2 L3 cache").
12. **V1 features never developed**: subordinate-processor mode, USIC, FCI metadata, lens-profile learning on the APU, "200+ factory profiles", stage locking, "201 MP RAW + processed JPEG/H.265 simultaneously", metadata overlay, and the machine-vision items (custom demosaic, defect detection pass/fail/rework, geometric rectification).
13. **Scope drift**: V1's IPU is for tethered Sony cameras ("native USB-C / Thunderbolt sensor ingestion"; photography, video, machine vision). V2 spent rounds on webcam call paths (OV02C, 38.3 mW Core i500 call) and XR passthrough (IP-13 event late warp, IP-16 foveated ISP), which V1 never assigns to the IPU.
14. **The call path went beyond V1.** ThreadDirector says only "IPU cleans up the camera feed". V2 added a BionzXR/MFX encode and an LPNPU mask. Core 500 SKU: "no camera pipeline on Core 500".
15. **V1 output options were dropped**: "10-bit, 12-bit, or 16-bit per component (user selectable)", VP9, and "lossless frame output to RAM/SSD" were not in the V2 spec sheet.
16. **V1 latencies were replaced, not written in**: "<85 ms (24 MP) → <120 ms (201 MP full quality)", "Sub-40 ms video".
17. **V1 power was replaced**: "8.5 W (active processing) / 0.3 W (standby)" became pJ/px budgets without keeping V1's figures.
18. **The Sony camera roster was never checked against the α0**: V1's list (α7 IV+, α1 II, α1R, FX3, FX6 MK II, α8R) omits the α0.

## 7. V1-internal conflicts (for Francis; no change made)
- A1. The IPU page says "201 MP (Bayer CFA, 16-bit RAW)" and "Direct Bayer CFA readout", but V1's own 201 MP Sony body, the α0, is a 6-channel stacked sensor with no Bayer pattern.
- A2. The IPU page's camera list omits the α0.
- A3. Atom: the hub says "QuickSync MFX camera pipeline (2 cores, compact)" / "Single BionzXR core (tiny) + QuickSync MFX"; the family pages say "BionzXR + QuickSync ISP camera pipeline"; the SKU pages list "Intel IPU 8.2". Family pages win, so Atom's IPU is not named.
- A4. The ThreadDirector call scenario has the IPU cleaning the camera feed on any family, while Core 500 has "no camera pipeline".
- A5. The hub and SKU pages place the IPU on 14A-E; the BionzXR page speaks of its "06E placement" next to the IPU L3. Francis's Dec 15 decision puts the IPU on 06E.
