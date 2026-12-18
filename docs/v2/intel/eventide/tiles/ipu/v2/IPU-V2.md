# Intel IPU 8.2 · V2 (per-tile)

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `../V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: **REJECTED (Dec 18). Was proposed throughout; nothing here is decided.** This is the per-tile V2 for the IPU alone. The combined BionzXR/IPU/MFX pitch was rejected by Francis (Dec 18). Its IPU work is the starting point and is carried over in full (§4). The new V2 technologies are in §5. Questions that are not node decisions take a default marked "default (proposed)". Francis's list is in §8, and it never blocks work.

Report deck: https://claude.ai/artifact/TwWXLzLQUNzVEHEaoyHUoj (source in `deck/`).

Every new figure is printed by `ipu_v2_calc.py` (output: `calc-output.txt`). Basis tags: `[S]` sourced, `[D]` derived from sourced figures, `[A]` estimate made here.

## 0. V1 technologies, all written in (Francis, Dec 18 11:04Z: "all docs need to have their V1 technologies (unless superceded) written in")

Every V1 IPU technology carries into V2 as V1 states it. Only one is superseded, by Francis's own decision. The V2 proposals that would have replaced others (IP-3, IP-5, IP-6, IP-7 and the rest) are REJECTED, so V1 stands in each case. Quotes and line references are in `../V1-AUDIT.md`.

| # | V1 technology (IPU page, verbatim) | V2 status |
|---|---|---|
| T1 | "Intel IPU 8.2" · "Intel × Sony Semiconductor" | Written in |
| T2 | "Intel 14A-E (Lunar Lake / Meteor Lake era)" | **Superseded by Intel 06E** (Francis's decision, Dec 15) |
| T3 | "201 MP (Bayer CFA, 16-bit RAW)" | Written in. Conflicts with the Sony α0 (6-channel, no CFA): see audit A1 |
| T4 | 8-stage ISP: "RAW Sensor Input", "Demosaic & White Balance", "Multi-Frame HDR Tone Mapping", "Multi-Band Noise Reduction", "Lens Distortion Correction", "LPNPU Scene Classification", "Color Grading & Output Scaling", "Encode & Output" | Written in, all 8 stages |
| T5 | "Each stage operates in parallel where possible, with intermediate results cached for rapid scene re-analysis" | Written in |
| T6 | Stage locking: "photographers can lock specific stages (e.g., white balance)" | Written in |
| T7 | "Color Depth (Output) 10-bit, 12-bit, or 16-bit per component (user selectable)" | Written in |
| T8 | "Rec. 2020 color space preparation" | Written in |
| T9 | "Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling" | Written in |
| T10 | "Sony α-series cameras recognize the IPU as a subordinate processor; metadata (focal length, ISO, aperture) flows bidirectionally" | Written in |
| T11 | "Single USIC (Universal Serial Interface Controller)" | Written in |
| T12 | "Sony's proprietary FCI (Fast Compact Interface) metadata protocol" | Written in |
| T13 | Lens profile learning: "profiles persist locally on the APU" | Written in |
| T14 | "Sony E-mount, RF-mount, PL-mount via LUT; 200+ factory profiles included" · "Sony FE, RF, and third-party mount profiles" | Written in |
| T15 | LPNPU scene AI: Scene Recognition, Noise Modeling, Blur Risk Assessment, Color Grading Hints; "<40 ms inference" | Written in, on families with an LPNPU |
| T16 | "AI models are burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually" | Written in |
| T17 | "All LPNPU inference is local—no cloud connectivity" | Written in |
| T18 | Video codecs: "H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate" · "ProRes/H.265 dual-encoding support" | Written in |
| T19 | "201 MP RAW + processed JPEG/H.265 simultaneously" | Written in |
| T20 | "Latency (E2E) <85 ms (24 MP) → <120 ms (201 MP full quality)" · "Sub-40 ms video pipeline latency" | Written in |
| T21 | "Power Consumption 8.5 W (active processing) / 0.3 W (standby)" | Written in |
| T22 | "256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)" | Written in |
| T23 | Active processor: "real-time ISP correction, AI-assisted framing hints, and BionzXR compression before transmission" | Written in |
| T24 | Use-case features: live tethered 4K preview, on-device multi-frame HDR, metadata overlay, AI motion-blur alerts, "Custom demosaic and color space options", "Real-time defect detection via AI", "Geometric rectification for 3D reconstruction" | Written in |
| T25 | From other V1 pages: "IPU 8.2 L3 cache" (BionzXR page), "single IPU 8.2 transcode farm" for 4× α1 (BionzXR page), "BIONZXR + IPU" on FOveros 2.0 "PAM-8 ring modulators · 1310 nm" with "Copper hybrid fallback" (hub) | Written in |

## 0a. V1 restored on all 18 audit points (coordinator-approved, Dec 18)

The sensor basis is the **Sony α0** (`Sony/ILCE-0`): "hexa-stacked BSI CMOS architecture captures six discrete spectral channels — Red, Green, Blue, Magenta, Cyan, Yellow — simultaneously in a single exposure". There are six colour channels at every pixel and no Bayer filter: "201MP · 16,384 × 12,288 px", "16-bit native per channel (96-bit raw)", "≥16.4 stops measured (ISO 64)", "30fps lossless · 60fps compressed". From those figures: 2.416 GB per frame, 580 Gbps at 30 fps. Sections 3–7 below are REJECTED history. Where they differ from this table, this table stands.

| Audit point (V1-AUDIT §6) | What stands now (V1, verbatim) |
|---|---|
| 1 α0 missed | The α0 is the 201 MP sensor basis (above) |
| 2 IP-14 lineage | 201 MP is native on the α0; no super-res lineage claim |
| 3 IP-15 mosaic | No mosaic. The α0's six channels at every pixel |
| 4 IP-12 HDR | "Multi-Frame HDR Tone Mapping" on a "≥16.4 stops measured" sensor |
| 5 ingest/stripe math | α0 frame: 16,384 × 12,288 × 6 ch × 16 bit = 2.416 GB |
| 6 interface | "Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling" |
| 7 memory and models | "256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)"; models "burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually" |
| 8 encode | "Hardware video encode (H.265/VP9) or lossless frame output to RAM/SSD; native BionzXR codec support"; "ProRes/H.265 dual-encoding support"; "single IPU 8.2 transcode farm" |
| 9 multi-camera | "Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm" |
| 10 video ingest | "ProRes 8K@120fps recording", "ProRes RAW 6K@120fps"; "Ultra-low-latency video feed to Atomos, Blackmagic, or Sony external recorders" |
| 11 L3 cache | "direct copper connections to the IPU 8.2 L3 cache" |
| 12 V1 features | USIC, FCI, lens-profile learning ("persist locally on the APU"), "200+ factory profiles", stage locking, "201 MP RAW + processed JPEG/H.265 simultaneously", metadata overlay, custom demosaic, defect detection (pass/fail/rework), geometric rectification |
| 13 scope | "Optimized workflows for photography, videography, and machine vision"; "native USB-C / Thunderbolt sensor ingestion" |
| 14 call path | ThreadDirector: "IPU cleans up the camera feed" (nothing added) |
| 15 output | "10-bit, 12-bit, or 16-bit per component (user selectable)"; Rec. 2020; H.265, VP9, BionzXR, ProRes |
| 16 latency | "<85 ms (24 MP) → <120 ms (201 MP full quality)"; "Sub-40 ms video pipeline latency"; "<40 ms inference" |
| 17 power | "8.5 W (active processing) / 0.3 W (standby)" |
| 18 camera roster | "α7 IV+ (USB-C), α1 II, α1R, FX3, FX6 MK II, α8R (Thunderbolt 5)", plus the α0 as the sensor basis |

Node: Intel 06E (Francis's decision, Dec 15) in place of V1's 14A-E.

## 1. V1 framing (verbatim)

Read in full: `Intel/Eventide/Tile/IPU/index.html`. Read in context: the hub (`Intel/Eventide/index.html`: Tile Mosaic, node table, FOveros fabric, "Vision & Imaging"), `Tile/BionzXR`, `Tile/LPNPU`, and the SKU IPU blocks.

Identity (V1 wording, quoted for reference only; V2 headlines and taglines are Francis's to set):
- Eyebrow: "Image Processing Unit · IPU 8.2 · Intel × Sony · Intel 14A-E"
- Hero: **"201 Megapixels. Zero Compromise."**
- Sub: "Professional image acquisition, AI-assisted scene classification, and native Sony integration in a single tile."
- Stat strip: "201 MP / Max Resolution", "Thunderbolt 5 / Native Sony TB5", "8 Stages / ISP Pipeline Depth", "AI-Assisted / LPNPU Scene AI", "Intel × Sony Semiconductor".
- Hub card: "Intel IPU 8.2 · 201MP Camera Pipeline · Intel 14A-E · Sony Native Integration". "Eventide's Image Processing Unit supports up to 201 megapixel camera input, with Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5." Badges: "INTEL × SONY SEMICONDUCTOR", "α-SERIES NATIVE". Section: "◆ Vision & Imaging".
- Hub fabric: "MEDIA + I/O  BIONZXR + IPU". Node table: "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, …".

Pipeline: "RAW ISP Pipeline Architecture. Eight-stage photographic processing pipeline optimized for Sony α-series native workflows."
1 RAW Sensor Input · 2 Demosaic & White Balance · 3 Multi-Frame HDR Tone Mapping · 4 Multi-Band Noise Reduction · 5 Lens Distortion Correction · 6 LPNPU Scene Classification · 7 Color Grading & Output Scaling · 8 Encode & Output.
"The pipeline is fully configurable: photographers can lock specific stages (e.g., white balance) while letting others adapt to scene conditions in real time."

Sony and Thunderbolt: "Sony Native Integration & Thunderbolt 5". "Plug-and-play tethering with α7 IV, α1 II, FX3/FX6 MK II, and all Sony TB5-enabled cameras." "Sub-100ms End-to-End." "Beyond USB3 Capture Cards … IPU 8.2 is an active processor." "The IPU learns lens correction profiles on first connection to a new lens."

AI: "LPNPU Scene Classification & Adaptive ISP". "Within 40ms of sensor readout, the LPNPU classifies": Subject & Lighting Detection, Per-Scene Denoising, Blur Risk Assessment, Automatic Color Correction. "All LPNPU inference is local—no cloud connectivity."

Spec table (V1): 201 MP (Bayer CFA, 16-bit RAW); output 10/12/16-bit; latency "<85 ms (24 MP) → <120 ms (201 MP full quality)"; "8.5 W (active processing) / 0.3 W (standby)"; "256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)"; codecs H.265, VP9, BionzXR, ProRes intermediate; "200+ factory profiles included".

Use cases: "Professional Photography", "Video Production & Monitoring" ("Sub-40 ms video pipeline latency"), "Machine Vision & Scientific Imaging".

Lineage (BionzXR V1): "14-stop dynamic range, advanced AF/AE, 4K240 & 8K60 native capture."

**The tile's whole point (V1), which V2 builds on:** a camera-grade, Sony-native RAW ISP that takes up to 201 MP, with the LPNPU's scene AI working beside it, in one tile. Every V2 item below either makes that true at higher numbers or widens what "camera input" can be.

## 2. What V2 adds

V2 adds handheld 200.4 MP super-resolution, 0.1 ms event motion, a six-primary colour path and gaze-foveated XR processing, on top of the carried-over fixes. No headline or tagline is proposed here.

## 3. V2 spec sheet (V1 → V2)

| Spec | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Node | 14A-E (V1 page) | **06E** | Francis, Dec 15 |
| ISP lanes | not stated | 0.6 Gpx/s identical lanes, 1–4 by SKU tier | IP-1 |
| On-die memory | 256 MB + 1 GB (≈151 mm² at 06E) | 27 MB stripe set (3.2 mm²); models in the family's main memory (ZAM, DDR6 or LPDDR6X, §4a) | IP-5, IP-7 |
| ISP energy | 8.5 W (≈4.2 nJ/px) | 600 pJ/px full, 180 pJ/px call/XR | IP-10 |
| Max resolution | 201 MP (native sensor) | 201 MP native **and** 200.4 MP handheld from a 50.1 MP camera | **IP-14** |
| Raw ingest at 201 MP | 20 Gbps USB tunnel (6.2 fps) | TB5 19.9 fps; fibre dock 30 fps | IP-3, IP-8 |
| Camera-to-display | "Sub-40 ms video" | 1.3 ms/row rolling; 3.45–4.28 ms global shutter | R4, **IP-17** |
| Motion sensing | — | 10 kHz event frames (0.1 ms) fused with RGB | **IP-13** |
| XR passthrough | — | 3.39 ms photon-to-photon; 0.35 ms motion-to-photon with event late warp | XP-1, **IP-13** |
| XR ISP power | — | 389 → **136 mW** with foveated ISP | **IP-16** |
| Colour | Rec. 2020 output | Rec. 2020 kept, plus a native 6-primary (RGBMCY) path; +0.58 stop from an RGBCMY mosaic | **IP-15** |
| HDR | multi-frame | 18 stops (3 brackets) or single-shot split pixel | IP-12 |
| Call path 1080p30 | — | 19.8 mW with BionzXR | C1–C6 |

## 4. Carried over from the combined work (no regression)

All of it stays PROPOSED, with the same figures. Full working: `../README.md`, `../CAMERA-TX-LEDGER.md`, `../ROUND3-ISP-AI-HDR.md`, `../LATENCY-CAMERA-TO-DISPLAY.md`, `../ROUND5-XR-PASSTHROUGH.md`, `../ROUND8-CALL-PATH-30MW.md`, `../ROUND9-GLOBAL-SHUTTER-DR.md`.

| ID | Item | Figures |
|---|---|---|
| IP-1 | Identical ISP lanes, count set by SKU tier | 0.6 Gpx/s; 32–48 MP 1 lane, 64–96 MP 2, 128–160 MP 3, 201 MP 4 |
| IP-2 | Scene-AI cadence | every second frame at 30 fps (V1 "<40 ms" kept) |
| IP-3 | TB5 PCIe raw ingest [V1 CHANGE] | 19.9 fps at 201 MP 16-bit; USB stays as fallback |
| IP-4 | Preview lane | now 1.3–1.8 ms per row with row streaming |
| IP-5 | Stripe working set [V1 CHANGE] | 27 MB, 3.2 mm² |
| IP-6 | One encoder [V1 CHANGE] | IPU stage 8 hands off to BionzXR on Core Ultra / Xeon, to MFX QuickSync on Core i500 (§4a) |
| IP-7 | Models in main memory under TME-MK [V1 CHANGE] | ZAM on Core Ultra / Xeon; DDR6 on Core i500 (§4a); annual updates from a replaceable store |
| IP-8 | Fibre-dock raw ingest | 96.5 Gbps on one 200 G wavelength; package side 0.27 W |
| IP-10 | Stage energy budget | 20/60/150/150/50/LPNPU/70/100 pJ/px = 600 |
| IP-11 | AI RAW denoise on the LPNPU | 32 pJ/px |
| IP-12 | HDR merge | 18 stops from a 14-stop sensor, 3 brackets at 2 EV |
| R4 | Row streaming + Quick Scan | 1.3 / 1.8 ms per row |
| XP-1/3 | XR passthrough | 3.39 ms, 433 mW |
| C1–C6 | Call path | 19.8 mW with BionzXR (Core Ultra / Xeon); 88 h on 16"/70 Wh, 142 h on 14"/99 Wh (hub ledger 4h). Core i500: 38.3 mW (§4b) |

### 4a. Family fit (V1 family pages; Francis Dec 18: family pages win over the generated SKU pages)

| Family | IPU tile (family page) | Main memory | Scene AI | Encoder after the ISP |
|---|---|---|---|---|
| Core 500 | not named | "Z-Angle Memory (ZAM), on-package, fanless" | LPNPU | MFX ("No BionzXR media cores") |
| Core i500 | **yes**: "2DKanvas, MFX QuickSync, IPU camera pipeline"; Built From "IPU Tile" | "Conventional DDR6 — no Z-Angle Memory" + Kache Kore (V1 1–4 GB; V2 4–12 GB, Francis Dec 17 card: 4× V1, non-X9 capped at 12 GB) | **none**: "No NPU — HNPU and LPNPU both disabled" | MFX ("No BionzXR") |
| Core Ultra 500 | not named on the family page (hub: IPU 8.2 is a package tile) | "Z-Angle Memory + optional DDR6 expansion" | HNPU + LPNPU | BionzXR ("up to 4") |
| Core Xeon 500 | not named on the family page (hub) | ZAM (hub) + Kache Kore (Built From) | HNPU + LPNPU | BionzXR ("8×") |
| Atom 500 | **not named**: "BionzXR + QuickSync ISP camera pipeline" | "LPDDR6X primary memory — no ZAM, no DDR6"; "no Kache Kore" | LPNPU | BionzXR |
| Atom Ultra 500 | **not named**: "BionzXR + QuickSync ISP camera pipeline" | "LPDDR6X primary memory"; "no Kache Kore" | LPNPU | BionzXR |

What this changes:
- **Where the IPU is.** Core i500 is the only family whose page names the IPU tile. Core Ultra and Xeon carry it through the hub's tile list. The Atom pages name a "QuickSync ISP" camera pipeline, not the IPU. The generated SKU pages list "IPU 8.2" on Atom parts, but family pages win. Default (proposed): the IPU V2 figures apply to Core i500, Core Ultra and Xeon. Whether Atom's QuickSync ISP is built from IPU lanes is question 10 for Francis. The phone-tier lines in IP-14 and IP-15 depend on that answer.
- **IP-7.** Models sit in the family's main memory: ZAM on Core Ultra and Xeon, DDR6 on Core i500. Core i500 also has Kache Kore. `caches/kache-kore/SIZES-PROPOSAL.md` (Francis, Dec 17 card): "Rule: V2 = min(4 × V1, 12 GB) for non-X9 SKUs"; table row "Core i500 | 1–4 GB | 4–12 GB". Plain 4× would give 16 GB on I9 parts, and the 12 GB cap applies there, so the hot model and the call reference frames stay in Kache, not DDR6.
- **IP-2, IP-11, scene AI.** These run only where the family has an NPU. On Core i500 the IPU runs its classical stages alone: the eight-stage ISP minus stage 6. This is V1's own "No NPU" line, not a V2 cut.
- **IP-6.** "One encoder" means BionzXR on Core Ultra and Xeon, and MFX QuickSync on Core i500.
- **IP-8 fibre dock.** A laptop and desktop path (Core i500 / Ultra / Xeon).

### 4b. Core i500 call path (no NPU, no BionzXR)

Core i500 has no NPU, so there is no person mask and no ROI encoding (round 8 C3, C4). The Druid iGPU is not used for the mask, because HWTD keeps it off without 3D work. Encode runs on MFX's fallback encoder ("Encode (Fallback): H.264, H.265 (Limited)", V1 MFX page). `ipu_v2_calc.py` prints:

| Line | mW |
|---|---|
| Camera link receiver, 1080p30 10-bit RAW | 3.9 |
| IPU ISP, call mode, 0.25 V | 3.5 |
| Person mask | 0 (no NPU) |
| MFX fallback encode, full frame, 06E Vmin 0.25 V `[A]` | 30.9 |
| **Call path** | **38.3** |

- The encode line reuses BionzXR's call-preset energy (2.3 nJ/px × 0.7 at 0.45 V) for MFX `[A]`. It assumes the encode fallback sits with MFX's decode lanes on 06E (default, proposed).
- If the fallback encoder stays at the 0.45 V reference, the path is 107.5 mW.
- Against 19.8 mW on Core Ultra and Xeon, the gap is the missing mask (×2.5 on encode) and nothing else.
- No runtime hours are given: the hub ledger's call rows are for the Core Ultra laptop.

Correction made in this pass: in ROUND9 §2, the 0.5 ms conversion sensitivity line repeated the 1.0 ms totals. It now reads 2.95 / 3.37 / 3.78 ms.

## 5. New V2 technologies (all PROPOSED)

### IP-13 · Event Fusion: the IPU sees motion in a tenth of a millisecond
- **What it is.** An Event Lane is added beside the ISP lanes as a new kind of core. It takes the event stream from a hybrid RGB + event sensor and fuses it with the RGB frames. It is used for deblur, for slow motion synthesized from events, as the motion trigger for IP-16, and for XR late warp.
- **Precedent `[S]`.**
  - Sony, ISSCC 2023 (Kodama et al.): "1.22µm 35.6Mpixel RGB Hybrid Event-Based Vision Sensor with 4.88µm-Pitch Event Pixels and up to 10K Event Frame Rate". This puts the RGB and event pixels on one sensor.
  - Sony/Prophesee IMX636: 1280×720 event pixels, "HDR beyond 120 dB", "50-70mW typical", and a 1 GEPS peak.
  - Event-based frame interpolation is published work (TimeLens, CVPR 2021).
- **Figures.**
  - Event pixels: 2.23 MP, one per 16 RGB pixels `[D]`.
  - Event frame period: 0.10 ms at 10 kHz `[S]`.
  - Event Lane power at 50 pJ/event `[A]`: 0.5 mW at 10 Mev/s, 5 mW at 100 Mev/s, 50 mW at the 1 GEPS peak.
  - Slow motion: 30 fps RGB to 960 fps synthesized (×32) `[A]`.
- **Crazy height: XR motion-to-photon 0.35 ms.** Scene content still takes 3.39 ms (XP-1). Each displayed band is re-warped with motion from the latest 0.1 ms event frame. The chain is event frame 0.10 + late warp 0.05 `[A]` + display tunnel 0.10 (V1 "<100 μs") + panel 0.10, so motion error reaches the eye 0.35 ms after it happens.
- **What must come true:** a hybrid sensor with this event pitch in a camera module (Sony's ISSCC part is the precedent), and an event-to-warp model that runs inside 0.05 ms on the Event Lane.
- **Name:** "Event Fusion". The default (proposed) is to keep this plain name, since "Eventide" already carries the pun.

### IP-14 · Handheld Super Resolution: 201 MP from a camera held in the hand
- **What it is.** The IPU merges a burst of 16 RAW frames. The natural hand tremor between them gives sub-pixel shifts, so the merge doubles linear resolution with no tripod and no sensor-shift rig.
- **Precedent `[S]`.**
  - Sony Pixel Shift Multi Shooting takes "four or 16 uncompressed RAW images while shifting the image sensor one pixel or 0.5 pixel at a time". It needs a tripod, and the 16-image file is "approximately 2 GB".
  - Wronski et al., "Handheld Multi-Frame Super-Resolution" (SIGGRAPH 2019, Pixel Super Res Zoom) shows hand tremor is enough to supply the shifts.
- **Figures.**
  - 16 sub-pixel-shifted frames resolve 2× linear resolution, which is 4 × 50.1 MP = **200.4 MP** out `[D]`. V1's 201 MP sits right at four times the α1 sensor.
  - Input: 801.6 Mpx, 1.60 GB at 16 bits. This matches Sony's "~2 GB" file `[D]`.
  - On 4 lanes: 0.42 s and 0.32 J (align and merge at 250 pJ/px `[A]`, plus the 600 pJ/px ISP on the output).
  - Capture takes 0.53 s at 30 fps.
  - If the phone ISP uses IPU lanes (question 10): a 32 MP camera gives 128 MP, and 48 MP gives 192 MP.
- **Why it matters:** "201 Megapixels" stops being a spec that only a 201 MP sensor can reach. Every α1-class Sony body tethered to Eventide gets it handheld.
- **Must come true:** an alignment robust enough for subject motion. Wronski's robustness masks are the precedent, and Event Fusion (IP-13) marks the moving regions.

### IP-15 · Puretone Capture: the camera sees the six primaries the panel shows
- **What it is.** NewGen panels (XCD-LED, CRT-VR) are RGBMCY 6-primary and follow the Puretone principle. IPU V2 adds:
  - a demosaic for an RGBCMY mosaic sensor (3 RGB + 3 CMY filters in each 2×3 tile);
  - a colour stage that keeps six channels all the way to a 6-primary panel, so a pure cyan in the scene drives only the C subpixel. Rec. 2020 output stays for everything else (V1).
- **Precedent `[S]`.** Complementary CYGM filters were shipped by Sony (ICX252AK CCD), Canon, Nikon and Panasonic. They pass a broader spectrum than Bayer RGB, which helps luminance. Multispectral mosaic sensors are commercial (imec snapshot mosaics).
- **Figures `[D]`.** The mean filter transmission rises from 0.333 (Bayer) to 0.500, which is 1.5× the light, or **+0.58 stop**. The six measured bands also give a better spectral fit than three.
- **Cost `[A]`.** The demosaic goes from 60 to about 90 pJ/px. That is +5% on the 600 pJ/px pipeline.
- **Default (proposed):** RGBCMY applies to NewGen camera modules (laptop and XR; phones only if question 10 says yes). Tethered Sony α bodies stay Bayer, so the Sony path is unchanged.

### IP-16 · Gaze-Foveated and Motion-Adaptive ISP (borrowed from CRT-VR)
- **What it is.** XR passthrough uses CRT-VR's three foveation stages. The headset's gaze, which the CRT-VR panel already takes, also steers the ISP:
  - stage 1 is full ISP;
  - stage 2 runs on alternate rows;
  - stage 3 runs at 2×2.
  - During fast head motion, the whole frame drops to stage 3 (CRT-VR's Motion-Adaptive Foveated Rendering). Event Fusion (IP-13) is the trigger.
- **Figures.**
  - XR at 2 × 9 MP × 120 Hz is 2.16 Gpx/s. At 180 pJ/px that is 389 mW.
  - The area split is 5% / 25% / 70% `[A]`. That makes the processed fraction 0.35, so the ISP takes **136 mW (−65%)**.
  - In motion mode, the same ISP power carries 4× the frame rate. A 2×2 binned readout halves the rows, giving **240 Hz** passthrough during head turns `[D]`.
- **Must come true:** a gaze signal at frame rate from the headset (it already exists for the panel), and a sensor that switches its binning per frame.

### IP-17 · Global-shutter path under 5 ms
From the handoff ROUND9, checked and corrected.
- Pixel-parallel ADC sensor `[S]`: Sony 25.2 MP, 120 fps, 2.66 e⁻.
- Stripe streaming at 200 Gb/s.
- Quick Scan panel.
- Totals at 4K120 with 1.0 ms conversion: **3.45 / 3.87 / 4.28 ms** (phase-locked / average / worst), and 4.78 ms worst including half of a 1/1,000 s exposure.
- Conversion must stay ≤ 1.22 ms.
- Cost: 12.5 stops per frame against 14.
- Default (proposed): the rolling shutter stays the reference, and global shutter is a supported option.

## 6. Where each core sits (scalability through cores)
- **ISP lanes** (IP-1): 1–4 by tier.
- **Event Lane** (IP-13): 1 per event-capable camera.
- **Super-Res merge** (IP-14): runs on the ISP lanes. It adds no area; it is a mode.
- **6-band demosaic** (IP-15): a per-lane option.
- **Foveation map** (IP-16): a per-lane rate control fed by HWTD.
- HWTD gates every feature. No envelope tiers.

## 7. V1 conflicts (unchanged from the combined work, defaults kept)
1. 256 MB + 1 GB does not fit 30 mm² → IP-5 + IP-7.
2. "Sub-100ms" vs "<85 / <120 / Sub-40 ms" → state which figure belongs to which pipeline (full quality, video, live view). Headline wording is Francis's.
3. The USB tunnel caps 201 MP at 6.2 fps → IP-3 + IP-8.
4. Two encoders → IP-6.
5. "Lunar Lake / Meteor Lake era" → retired with the 06E move.
6. BionzXR cites an IPU "L3 cache" → shared table store.
7. <40 ms inference at 30 fps → IP-2.
8. Models "burned into" the IPU vs run on the LPNPU → LPNPU, stored in the family's main memory (no ZAM on Core i500).

## 8. Francis list: V1 pages that conflict with each other (no recommendation)
1. The IPU page says "201 MP (Bayer CFA, 16-bit RAW)" and "Direct Bayer CFA readout", but the α0, V1's 201 MP Sony body, is six-channel stacked with no Bayer filter.
2. The IPU page's camera list (α7 IV+, α1 II, α1R, FX3, FX6 MK II, α8R) does not include the α0.
3. Atom's camera pipeline: the hub says "QuickSync MFX camera pipeline (2 cores, compact)" and "Single BionzXR core (tiny) + QuickSync MFX"; the family pages say "BionzXR + QuickSync ISP camera pipeline"; the SKU pages list "Intel IPU 8.2".
4. ThreadDirector's call scenario ("IPU cleans up the camera feed") versus the Core 500 SKU line "Not present · no camera pipeline on Core 500".
5. The hub and SKU pages put the IPU on 14A-E; the BionzXR page speaks of the "06E placement" with "direct copper connections to the IPU 8.2 L3 cache".

The earlier list (IP-3 to IP-16, Atom lanes) was withdrawn with the rejected proposals.

## 9. Open figures
- Event Lane 50 pJ/event and the late-warp 0.05 ms.
- Super-Res align cost of 250 pJ/px.
- RGBCMY demosaic at 90 pJ/px.
- The foveation area split.
- Plus the open figures carried from the combined report: stacked readout, warp look-ahead, the 0.45 V reference, TEC power, and the ledger serialiser unit.

## Sources
- [ISSCC 2023 programme, paper 5.2 (Sony hybrid EVS)](https://image-sensors-world.blogspot.com/2022/12/2023-international-solid-state-circuits.html?m=1)
- [Prophesee IMX636 sensor page](https://docs.prophesee.ai/stable/hw/sensors/imx636.html)
- [Sony Pixel Shift Multi Shooting, ILCE-1](https://support.d-imaging.sony.co.jp/support/ilc/psms/ilce1/en/index.html)
- [Wronski et al., Handheld Multi-Frame Super-Resolution, arXiv 1905.03277](https://arxiv.org/abs/1905.03277v2)
- [CYGM filter](https://en.wikipedia.org/wiki/CYGM_filter)
- Earlier sources: `../REPORT.md` and `../ROUND9-GLOBAL-SHUTTER-DR.md`.
