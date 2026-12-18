REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# IPU 8.2 · V2 report

Status: **complete V2 report, PROPOSED throughout.** Questions that are not node decisions are settled with a default, marked "default (proposed)", and listed for Francis's morning review. The IPU's move to 06E is Francis's (Dec 15). Working rounds: `README.md` (rounds 1–2), `CAMERA-TX-LEDGER.md`, `ROUND3-ISP-AI-HDR.md`, `LATENCY-CAMERA-TO-DISPLAY.md`, `ROUND5-XR-PASSTHROUGH.md`, `ROUND8-CALL-PATH-30MW.md`, `round5_calc.py`, `round8_calc.py`.

## 1. V1 identity and framing (verbatim, kept)

Read in full: `Tile/IPU`. Read in context: hub (`Intel/Eventide/index.html`, "Vision & Imaging" and "Tile Mosaic"), `Tile/BionzXR`, `Tile/MFX`, `Tile/Display`, `Tile/IO`, `Tile/GNA`, `Family/CoreI500` (the "IPU Tile →" line), `Family/CoreUltra500`, `Family/CoreXeon500`, all `SKU/*` IPU blocks (107 pages, read this round).

Headline and identity (keep these words on any future page):
- "201 Megapixels. Zero Compromise."
- "Professional image acquisition, AI-assisted scene classification, and native Sony integration in a single tile."
- Hub: "Eventide's Image Processing Unit supports up to 201 megapixel camera input, with Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5."
- "RAW ISP Pipeline Architecture. Eight-stage photographic processing pipeline optimized for Sony α-series native workflows."

Pipeline stages (V1, in order): 1 RAW Sensor Input; 2 Demosaic & White Balance; 3 Multi-Frame HDR Tone Mapping; 4 Multi-Band Noise Reduction; 5 Lens Distortion Correction; 6 LPNPU Scene Classification; 7 Color Grading & Output Scaling; 8 Encode & Output ("Hardware video encode (H.265/VP9) or lossless frame output to RAM/SSD; native BionzXR codec support").

Interface and latency (V1):
- "IPU 8.2 enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode."
- "Sub-100ms End-to-End". "Raw frame ingestion to processed output: <85 ms for 24 MP at full quality."
- Tech spec table: "Latency (E2E): <85 ms (24 MP) → <120 ms (201 MP full quality)". "Power Consumption: 8.5 W (active processing) / 0.3 W (standby)".
- "Sub-40 ms video pipeline latency" (Primary Use Cases, video).

Memory (V1): "Memory (On-Die): 256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models)".

AI (V1): "The IPU 8.2 partners with the APU's LPNPU ... Within 40ms of sensor readout, the LPNPU classifies"; tech spec "LPNPU real-time scene classification, <40 ms inference". Also: "The AI models are burned into the IPU's on-die neural compute fabric at manufacture".

Sony and lenses (V1): "Sony's proprietary FCI (Fast Compact Interface) metadata protocol is natively supported." "200+ factory profiles included." Camera list: α7 IV+ (USB-C), α1 II, α1R, FX3, FX6 MK II, α8R (Thunderbolt 5).

Output: "10-bit, 12-bit, or 16-bit per component (user selectable)". "201 MP (Bayer CFA, 16-bit RAW)".

## 2. What V2 does to the tile

V2 keeps "201 Megapixels. Zero Compromise.", the eight-stage RAW pipeline and Sony α / Cinema Line plug-and-play. It makes the tile fit its 30 mm², moves raw ingest onto links that can carry 201 MP, and adds three paths:
- live view in about 1.3–1.8 ms per row;
- XR passthrough at about 3.4 ms photon-to-photon;
- a video call path under 20 mW.

## 3. V2 spec sheet (V1 vs V2)

| Spec | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Node | 14A-E on the V1 page | **06E** | Francis, Dec 15 |
| ISP lanes | not stated | 0.6 Gpx/s identical lanes, 1–4 by SKU tier (IP-1) | ceil(MP × 10 fps ÷ 0.6) |
| On-die memory | 256 MB SRAM + 1 GB eSRAM (≈151 mm² at 06E density) | 27 MB stripe working set (3.2 mm²); models in ZAM with a local cache (IP-5, IP-7) | 256-row stripes, 3 in flight |
| ISP energy | 8.5 W active (≈4.2 nJ/px all-in) | **600 pJ/px** full pipeline (IP-10); 180 pJ/px in call and XR mode | Stage budget below |
| Raw ingest, 201 MP 16-bit | USB 3.2 Gen 2x2, 20 Gbps (6.2 fps) | TB5 PCIe tunnel 19.9 fps (IP-3); fibre dock **30 fps** at 96.5 Gbps on one 200 G wavelength (IP-8) | 402 MB per frame |
| Live view, camera to display | "Sub-40 ms video" | **1.3 ms** per row phase-locked at 120 Hz; **1.8 ms** with Quick Scan at 1,200 Hz (+ half the exposure) | Round 4 |
| XR passthrough | — | **1.39 ms** row to row at 120 Hz, **≈3.4 ms** photon-to-photon; 433 mW | XP-1, XP-3 |
| HDR | "Multi-Frame HDR Tone Mapping" | **18 stops** merged from a 14-stop sensor with 3 brackets at 2 EV (IP-12) | V1 lineage "14-stop dynamic range" |
| AI RAW denoise | "AI-assisted" | 32 pJ/px on the LPNPU; 23 mW at 24 MP × 30 (IP-11) | 15.9 fJ/op |
| Call path, 1080p30 | — | **19.8 mW** with BionzXR (14.1 mW at 0.20 V) | Round 8 |
| Encode | "Hardware video encode (H.265/VP9)" | BionzXR encodes; IPU is ISP only (IP-6) | One encoder owner |

## 4. Review challenges answered

**Camera-to-display under 5 ms.** Yes, per row, at 4K120 from a 24 MP stacked rolling-shutter sensor:

| Stage | Phase-locked 120 Hz panel | Quick Scan 1,200 Hz panel |
|---|---|---|
| Stripe readout, 256 rows × 2.08 µs | 0.53 ms | 0.53 ms |
| Transport, 24.6 Mb at 200 Gb/s | 0.12 ms | 0.12 ms |
| ISP preview stripe, two lanes | 0.32 ms | 0.32 ms |
| Lens-warp look-ahead, 80 rows | 0.17 ms | 0.17 ms |
| Display tunnel (V1 "<100 μs") | 0.10 ms | 0.10 ms |
| Scan wait | 0 (beam follows the sensor) | 0.42 ms average, 0.83 ms worst |
| Band + panel response | 0.10 ms | 0.11 ms |
| **Total per row** | **1.3 ms** | **1.8 ms average, 2.2 ms worst** |
| + half the exposure at 1/1,000 s | 1.8 ms | 2.3 ms |

Every case clears 5 ms. **The sub-5 ms claim depends on a rolling-shutter stacked sensor read out row by row.** A global-shutter sensor is 6.0 ms average and 10.5 ms worst, because each row waits for its turn in the 8.33 ms readout. Against the 60 ms TI AM62A anchor, that is 33× lower.

**AV2 source.** Lei, Vibhoothi, Hoang, Du, Khsib, "Video Quality Evaluation Methodology and Result of AV2 Compression Performance", arXiv 2605.15800 (May 15, 2026). AV2 v13.0 vs AV1, random access: −29.81% PSNR-YUV and −33.79% VMAF BD-rate. Read this round from the abstract.

**18-stop sensor.**
- V1 itself states the base: "14-stop dynamic range" (BionzXR lineage, α1 era). Three brackets at 2 EV add 4 stops, giving 18 stops (108 dB).
- Shipping precedent for more than that in a single shot: Sony IMX490, "dynamic range over 120dB" (123.6 dB in LUCID's EMVA 1288 table, ≈20.5 stops). It uses two sub-pixels read at two conversion gains, exposed at the same time, with a 24-bit linear output.
- Default (proposed): the 18-stop figure stays, and the merge can also take a simultaneous split-pixel sensor, which removes bracket motion.

**XR 3.4 ms, broken down** (120 Hz, 2 × 9 MP cameras, 64-row bands, phase-locked):

| Stage | ms |
|---|---|
| Half of a 4 ms indoor exposure | 2.00 |
| Stripe readout, 64 rows × 2.78 µs | 0.18 |
| Transport to the package | 0.02 |
| ISP stripe, 4 lanes | 0.16 |
| Warp look-ahead, 300 rows (10% distortion range) | 0.83 |
| Display tunnel + panel response | 0.20 |
| **Photon-to-photon** | **3.39** |

At 90 Hz it is 3.78 ms. Against Apple R1's 12 ms, that is 3.5× lower. Exposure is 59% of the total. A 2 ms exposure in bright rooms gives 2.4 ms.

## 5. V2 technologies (all PROPOSED)

| ID | Technology | Figures | Status |
|---|---|---|---|
| IP-1 | Identical ISP lanes by SKU tier | 0.6 Gpx/s; 32–48 MP 1 lane, 64–96 MP 2, 128–160 MP 3, 201 MP 4 | Default (proposed) |
| IP-2 | Scene-AI cadence | Every second frame at 30 fps (66.7 ms, about 60% busy); two contexts optional | Default (proposed): every second frame (no area) |
| IP-3 | TB5 PCIe raw ingest | 19.9 fps at 201 MP; USB stays as fallback | Default (proposed) |
| IP-4 | Preview lane | ≤40 ms at 4K60, now 1.3–1.8 ms per row with row streaming | Default (proposed) |
| IP-5 | Stripe-based memory | 27 MB, 3.2 mm² | Default (proposed) |
| IP-6 | One encoder (BionzXR) | IPU stage 8 hands off | Default (proposed) |
| IP-7 | Models in ZAM under TME-MK | Annual updates from a replaceable store | Default (proposed) |
| IP-8 | Fibre-dock raw ingest | 96.5 Gbps on one 200 G wavelength; dock comb (option A); camera Tx 0.23 W; warm re-lock 1 ms; warm standby 0.67 W + TEC | Default (proposed): option A, HWTD keeps the comb dark until a camera links |
| IP-10 | ISP stage budget | 20 / 60 / 150 / 150 / 50 / LPNPU / 70 / 100 pJ/px = 600 | Default (proposed) |
| IP-11 | AI RAW denoise on the LPNPU | 32 pJ/px; 0.75 ms per 33 MP frame | Addition |
| IP-12 | HDR merge | 18 stops; 3-exposure 24 MP 30 fps on 4 lanes; 0.25 s per 201 MP bracket | Addition |
| R4 | Row streaming + Quick Scan | 1.3 / 1.8 ms per row | Addition |
| XP-1/XP-3 | XR passthrough | 3.39 ms; 433 mW (ISP at 0.30 V) | Addition |
| C1–C6 | Call path | 19.8 mW with BionzXR | Addition |

## 6. Power sheet

| Case | Power | Note |
|---|---|---|
| V1 active / standby | 8.5 W / 0.3 W | V1 |
| 201 MP × 10 fps full pipeline | 1.21 W | 2.01 Gpx/s × 600 pJ/px |
| 24 MP × 30 fps + AI denoise | 0.43 W + 23 mW | 0.72 Gpx/s |
| XR passthrough, 120 Hz | 433 mW (ISP at 0.30 V) / 649 mW (0.45 V) | XP-3 |
| 1080p30 call (receiver + ISP + segmentation) | 7.4 mW (0.25 V) | Round 8; plus BionzXR 12.4 mW |
| Fibre-dock ingest, package side | 0.27 W shared comb | IP-8 |

## 7. V1 conflicts and the defaults taken

| # | Conflict | Default (proposed) |
|---|---|---|
| 1 | 256 MB + 1 GB does not fit 30 mm² | IP-5 + IP-7 |
| 2 | "Sub-100ms" headline vs "<85 ms" / "<120 ms" / "Sub-40 ms" | Headline keeps "Sub-100ms End-to-End" for full quality (201 MP <120 ms is the one exception to state); live view gets its own line at 1.3–1.8 ms |
| 3 | USB tunnel caps 201 MP at 6.2 fps | IP-3 TB5 + IP-8 fibre dock |
| 4 | Second encoder | IP-6 |
| 5 | "Lunar Lake / Meteor Lake era" wording | Retired (06E move) |
| 6 | BionzXR cites an IPU "L3 cache" | BX-5 shared table store |
| 7 | <40 ms inference at 30 fps | IP-2 |
| 8 | Camera class by SKU tier | Kept as V1; lanes follow IP-1 |
| 9 | Models "burned into" the IPU vs run on the LPNPU | Models run on the LPNPU, stored in ZAM (IP-7) |

## 8. Morning list for Francis (work continues on the defaults)
1. IP-5 + IP-7: memory re-plan (moves area off the tile).
2. IP-3: TB5 in place of the USB 3.2 tunnel.
3. IP-6: one encoder.
4. The latency headline wording.
5. IP-8: fibre-dock ingest with dock-comb option A.

No node decision is open for the IPU; the 06E move is his.

## 9. Open figures
- A stacked readout faster than 8.33 ms; the 2% and 10% warp look-ahead.
- The call and XR stage budgets; the 0.45 V reference.
- The 600 pJ/px node-scaling ratio.
- Warm-standby TEC power.
- The FOveros 2.0 ledger serialiser unit (read as pJ).

## Sources
- V1: `Intel/Eventide/Tile/IPU`, BionzXR lineage ("14-stop dynamic range"), hub, families, SKUs.
- [arXiv 2605.15800](https://arxiv.org/abs/2605.15800); [LUCID tech brief, Sony IMX490](https://thinklucid.com/tech-briefs/sony-imx490-hdr-sensor-and-flicker-mitigation/); [OmniVision OV02C brief](https://www.ovt.com/wp-content/uploads/2022/01/OV02C-PB-v1.0-WEB.pdf); [Apple Vision Pro specifications](https://www.apple.com/apple-vision-pro/specs); arXiv 1705.04352; Nat Commun 2022 s41467-022-35728-x; arXiv 2610.15519; Effect Photonics pITLA-14.
- V2: FOveros 2.0 LEDGER/DECISIONS (P4, N5); Display D12/D17/D22/D27; new-pages PITCHES §9 and XS3; 06E ELECTRICAL.md.
