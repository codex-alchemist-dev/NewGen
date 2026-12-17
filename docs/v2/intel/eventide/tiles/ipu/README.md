# IPU 8.2 (image processing tile) · V2 notes · round 1

Status: DRAFT for coordinator review. Every V2 item below is PROPOSED. Nothing here is decided.
Node: **Intel 06E** (moved from 14A-E by Francis, Dec 15 card; see `docs/v2/intel/nodes/06E/DECISIONS.md`). The V1 page still says 14A-E. The 14A-E README records the move (line 270, "Thread Director and IPU 8.2 move to 06E").
Source page: `Intel/Eventide/Tile/IPU/index.html` (V1). Hub and SKU pages cross-checked.

## 1. V1 framing (verbatim quotes)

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

## 2. V1 framing rules this doc follows

- The IPU is the ISP and the ingest front end. Encode is a BionzXR job (V1 BionzXR: "Sony Camera Integration … the IPU 8.2 and BionzXR tile establish a direct RAW pipeline").
- The LPNPU does the scene AI. The IPU does not run a separate AI block (see §3, item 9).
- HWTD gates every IPU feature. No "envelope gated" wording (Francis rule, Dec 17).
- Scalability through cores: the ISP is built from identical lanes, and the SKU max-MP tier sets the lane count (IP-1).

## 3. V1 conflicts found (for coordinator ruling; V1 pages not edited)

1. **SRAM does not fit the tile.** V1 gives 256 MB frame-buffer SRAM plus 1 GB eSRAM. 256 MB = 2,048 Mb; 1 GB = 8,192 Mb; total 10,240 Mb. On the 06E SRAM model (68 Mb/mm², `docs/v2/intel/nodes/06E/README.md`), the array alone is about 151 mm². At the 3.5× fallback (about 26 Mb/mm²) it is about 395 mm². The IPU is 30 mm² in the 14A-E area table (`docs/v2/intel/nodes/14A-E/README.md`). Even the 256 MB frame SRAM alone (2,048 Mb ÷ 68 = 30 mm²) is the whole tile. Ruling needed; see IP-5 for a fix.
2. **Latency headline vs table.** "Sub-100ms End-to-End" (headline) vs "<120 ms (201 MP full quality)" (table). "Sub-40 ms video pipeline latency" vs "<85 ms (24 MP)". The page does not say which pipeline each figure belongs to.
3. **Raw ingest cannot run over the USB tunnel at 201 MP.** 201 MP at 16 bits = 402 MB per frame. The V1 link is USB 3.2 Gen 2x2 at 20 Gbps = 2.5 GB/s. That caps raw ingest at 2.5 ÷ 0.402 = 6.2 fps. The V1 spec also says "201 MP RAW + processed JPEG/H.265 simultaneously". Those two cannot both hold at a live rate over that link. Proposal IP-3 uses the TB5 link instead.
4. **Encode overlap with BionzXR.** IPU stage 8 says "Hardware video encode (H.265/VP9)" and "native BionzXR codec support". BionzXR is the encode engine in its own V1 page. Two encoders are described. The page should name one owner.
5. **Co-location with LPNPU.** The 14A-E era wording "Intel 14A-E (Lunar Lake / Meteor Lake era)" is retired by the move to 06E (14A-E README, ruling 3). Record that real Lunar Lake and Meteor Lake IPUs were on other nodes; do not repeat the era phrase.
6. **BionzXR page cites an IPU "L3 cache".** The IPU V1 page has no L3; it has 256 MB SRAM and 1 GB eSRAM. See BionzXR §3.1.
7. **Scene AI rate.** "<40 ms inference" per frame cannot run every frame at 30 fps on one context (33.3 ms per frame). The page does not state the cadence.
8. **Camera class and SKU range.** The SKU blocks give IPU max input by tier: 32, 48, 64, 96, 128, 160, 201 MP (Core i500 32–64; Core Ultra 64–160; Atom 48–128; Atom Ultra 64–160; Xeon 201; Core 500 0). This is consistent with the hub's "Up to 201 MP", so no conflict, but the page should show the tier table once.
9. **Which block runs the AI models.** The IPU page says the models are "burned into the IPU's on-die neural compute fabric", and also that the IPU "partners with the APU's LPNPU" for the same scene AI. The IPU has no compute fabric listed in its spec table. Ownership needed.

## 4. V2 proposals (all PROPOSED; product voice; hard figures with basis)

Items marked **[V1 CHANGE]** change a V1 spec and need Francis's explicit approval.

**IP-1. ISP lanes as identical scalable cores, lane count set by the SKU tier.**
- The eight ISP stages run as a repeated lane. Each lane has a pixel rate of 0.6 Gpx/s.
- Lane count = ceiling(max MP × 10 fps ÷ 0.6 Gpx/s). Results: 32 MP → 1 lane; 48 MP → 1; 64 MP → 2; 96 MP → 2; 128 MP → 3; 160 MP → 3; 201 MP → 4 (201 MP × 10 fps = 2.01 Gpx/s, 84% of four lanes).
- The 10 fps design rate is the full-quality rate used for this rule, not a V1 figure. It is stated here so that the lane count can be checked.
- Cost: lane area, to be sized in the floorplan.

**IP-2. Two scene-AI contexts, or every second frame at 30 fps.**
- At 30 fps the frame period is 33.3 ms. A 40 ms inference per frame needs 1.2 concurrent contexts.
- Two LPNPU contexts run in alternation, or the scene AI runs on every second frame (66.7 ms period, about 60% busy).
- Keeps V1's "<40 ms inference" figure and makes the cadence explicit.

**IP-3. Raw ingest over the Thunderbolt 5 PCIe tunnel. [V1 CHANGE: from USB 3.2 tunnel]**
- Raw frames move over the TB5 link at 80 Gbps (10 GB/s) instead of the 20 Gbps USB tunnel.
- At 201 MP, 16-bit: 402 MB per frame. At 10 GB/s raw link rate, that is 24.9 fps; at 80% protocol efficiency, 19.9 fps. V1's USB tunnel caps the same stream at 6.2 fps.
- The 80% efficiency is an assumption to measure. Keep the USB tunnel as the fallback for cameras that do not carry TB5.

**IP-8. Fibre-dock raw ingest for 201 MP at 30 fps or more. [V2 ADDITION; coordinator request, Dec 17]**
- Raw stream at 201 MP, 30 fps:
  - 16-bit packed: 402 MB × 30 = 12.1 GB/s = 96.5 Gbps. Above the 80 Gbps TB5 rate, so TB5 cannot carry it.
  - 12-bit packed: 301.5 MB × 30 = 9.0 GB/s = 72.4 Gbps. Fits TB5 at 90% of its rate, with no room for protocol overhead.
- Fibre-dock path (proposed): four fibre lanes at 32 Gbps each = 128 Gbps raw.
  - 16-bit at 30 fps: 96.5 Gbps on 128 Gbps = 75% utilisation, with 25% headroom for protocol and framing.
  - 12-bit at 30 fps: 72.4 Gbps = 57%.
- The 32 Gbps per lane is an assumption to check against the dock fibre port design. The electrical side (SerDes, drivers, receiver) is not priced here.
- Optical energy only, for scale: the approved FOveros modulator demo is 0.55 fJ/bit. At 96.5 Gbps that is 53 µW of modulator energy. It excludes the electrical side, so it is not a link power figure.
- Cost: a fibre-dock port on the IPU tile edge, and the 16-bit or 12-bit choice is a product decision (12-bit packed is common for camera RAW output; 16-bit keeps V1's "16-bit RAW" line).

**IP-4. Preview lane separate from the full-quality lane.**
- A 1/4-scale ISP path feeds the live tethered preview. At 4K60 a frame is 16.7 ms; a two-frame pipeline gives about 33 ms. Proposed preview latency ≤ 40 ms.
- The full-quality path keeps V1's "<85 ms for 24 MP".
- Cost: one extra scaler path per lane group; no extra stage.

**IP-5. Re-plan the on-die memory so the tile fits. [V1 CHANGE; needs Francis, since it moves area]**
- Frame buffers become stripe-based. A stripe is 256 rows. For a 3:2 sensor at 201 MP (about 17,366 × 11,577 px), one stripe at 16 bits is 8.9 MB. Three stripes in flight (one per pipeline stage group) are about 27 MB.
- Basis: 27 MB = 216 Mb. At 68 Mb/mm² that is 3.2 mm²; at the 3.5× fallback (about 26 Mb/mm²) it is 8.3 mm². The 256 MB figure becomes a 27 MB working set.
- Models and LUTs (V1: "1 GB eSRAM") move to ZAM with a local cache. The local cache is a sizing item (suggested 64 MB) for the floorplan run. Not computed yet.
- The 3:2 aspect is an assumption. The stripe figure changes with the sensor shape.

**IP-6. IPU hands off; BionzXR encodes. [V1 CHANGE: removes the second encoder]**
- IPU stage 8 outputs ISP frames (RAW or processed) to BionzXR over the on-die 06E link. BionzXR does all H.265, VP9, AV1, AV2 and ProRes encode (its V1 job).
- Removes the duplicate encoder in §3.4. Gains: one encoder owner; IPU stays ISP-only.
- Cost: the IPU's own H.265/VP9 path (V1 "Hardware video encode") is retired. BionzXR must be awake for any IPU output that is encoded.

**IP-7. AI weights in ZAM, not on the IPU. [V1 CHANGE: moves the "burned into the on-die fabric" line]**
- Per-camera lens and scene models are loaded from ZAM under the V1 ZAM/TME-MK protection. The IPU holds only the working set (IP-5).
- Basis: the V1 page says models are updated "annually". Annual updates fit a store that can be replaced; they do not need on-die fabric.
- Cost: ZAM read traffic on each scene-model load. Basis not yet computed.

## 5. Open questions for the coordinator (round 1)

1. SRAM sizing (§3.1, IP-5). The 1 GB eSRAM and 256 MB frame SRAM do not fit the 30 mm² tile at the 06E SRAM model. Options: A) stripe-based working set with models in ZAM (IP-5, IP-7); B) keep the V1 sizes and enlarge the tile; C) drop the eSRAM line. Recommendation: A. Needs Francis, since area moves.
2. Raw ingest path (§3.3, IP-3). Confirm TB5 PCIe tunnel as the V2 path, with USB as fallback.
3. Encode owner (§3.4, IP-6). Confirm BionzXR as the only encoder.
4. Latency headline (§3.2). Pick one end-to-end figure for the headline and state which pipeline it covers.
5. Scene AI cadence (§3.7, IP-2). Confirm two contexts vs every second frame.
6. The "Lunar Lake / Meteor Lake era" wording: retired, per the 14A-E ruling. Confirm.

## 6. Sources used this round

- V1: `Intel/Eventide/Tile/IPU/index.html`, `Intel/Eventide/index.html`, `Intel/Eventide/Tile/BionzXR/index.html`, `Intel/Eventide/Tile/MFX/index.html`, `Intel/Eventide/Tile/Display/index.html`, `Intel/Eventide/Tile/IO/index.html`, `Intel/Eventide/Family/*`, `Intel/Eventide/SKU/*` (IPU blocks).
- Decisions and nodes: `docs/v2/intel/nodes/06E/README.md` (SRAM model), `docs/v2/intel/nodes/06E/DECISIONS.md`, `docs/v2/intel/nodes/14A-E/README.md` (IPU 30 mm², move to 06E).
- Arithmetic is shown inline in each item so it can be checked without a tool run.
