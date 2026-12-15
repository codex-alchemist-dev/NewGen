# 13–14 · IPU 8.2, QuickSync BionzXR, MFX QuickSync

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baselines

**IPU 8.2 (Tile/IPU, 14A-E, Intel × Sony)** · "201 Megapixels. Zero Compromise." 8-stage ISP (RAW in, demosaic+AWB, multi-frame HDR, multi-band NR, lens correction, LPNPU scene classification, grading/scaling Rec.2020, encode/output), Sony α tethering over TB5 with **USB 3.2 Gen 2×2 (20 Gbps) tunneling**, <85 ms (24 MP) / <120 ms (201 MP) end to end, sub-40 ms video pipeline, lens profiles learned per lens, 8.5 W active / 0.3 W standby, **256 MB SRAM + 1 GB eSRAM** on-die, 16-bit RAW out, models "burned into the IPU's on-die neural compute fabric".

**BionzXR (Tile/BionzXR, 06E, Intel × Sony)** · "Camera-Grade. Codec-Complete." 8 cores, **world-first AV2 encode**, AV1/AV2 8K240, ProRes 8K120 ("First Non-Apple"), ProRes RAW 6K120, VVC 8K60, VRV1/VRV2 (stereo, foveal compression, <8 / <6 ms encode at 1080p120), lineage BIONZ 2004 → BIONZ X 2014 → BionzXR 2021, 42 mm² on page (floorplan: Francis set 35 mm², 8 full Sony-class cores, never smaller than MFX), 18 W peak, "direct copper connections to the IPU 8.2 L3".

**MFX QuickSync (Tile/MFX, 14A-E)** · "Streaming Without the Tax." Decode-first: H.264/H.265/AV1/AV2/VP9 up to 8K60–120, 0.6–1.2 W, −35% vs PTL QuickSync (1.85 → 1.2 W), limited H.264/H.265 encode.

Wording nits for the page rewrite: IPU lists "RF-mount" (Canon) among Sony-partner lens mounts; IPU stage 8 encodes H.265/VP9 while encode is BionzXR's job.

## Scan
| Item | Status | Link |
|---|---|---|
| AV2 1.0 final spec (AOMedia) | released; ~30% bitrate saving vs AV1 | [AOMedia](https://aomedia.org/press%20releases/Alliance-for-Open-Media-Releases-AV2-Codec/), [implementer notes](https://aomedia.org/blog%20posts/AV2-What-the-Final-Specification-Means-for-Implementers/) |
| JPEG AI (ISO/IEC 6048) | first learned image-coding international standard; mobile implementations shown | [jpeg.org](https://jpeg.org/jpegai/), [ISO](https://www.iso.org/standard/88911.html) |
| Sony stacked event-based vision sensors (with Prophesee) | event pixels report only changes; industry-smallest 4.86 µm pixel | [Sony](https://www.sony.eu/presscentre/sony-to-release-two-types-of-stacked-event-based-vision-sensors-with-the-industrys-smallest1-4-86micrometre-pixel-size-for-detecting-subject-changes-only) |
| Sony IMX500 (intelligent vision sensor) | AI inference on the sensor stack, outputs metadata only | [TechCrunch](https://techcrunch.com/?p=1989010) |
| Sony LYTIA 901 | 200 MP 1/1.12-type mobile sensor | [FoneArena](https://www.fonearena.com/blog/tag/sony-semiconductor-solutions) |

V1's "World-First AV2 encode" now has a finished real spec to point at (G).

## Speculation loops

### IPU
**I1 · Native PCIe tether (G/S).** V1 tunnels the camera as USB 3.2 Gen 2×2 (20 Gbps ≈ 2.5 GB/s) inside TB5. A 201 MP 16-bit RAW frame is ~402 MB → ~6 fps max over the USB tunnel. Using TB5/TB6's PCIe tunnel instead (~64 Gbps usable on TB5) lifts it to ~20 fps and cuts the 24 MP transfer from ~19 ms to ~6 ms, which directly helps V1's <85 ms figure. Sony bodies would need a PCIe-tunnel mode; that is the "must come true".

**I2 · Event lane for always-on vision (S, Sony lineage).** Support a Sony/Prophesee event-based sensor in the laptop bezel as a privacy-preserving always-on input: it reports only pixel changes, no images, at milliwatt power. Feeds the LPNPU's presence and gesture models next to WiFi SONAR. Sony Semiconductor is already the IPU partner, so the lineage is native.

**I3 · Sensor-side AI webcam (S).** IMX500-style stacked sensor for the internal camera: subject framing, background segmentation and presence run on the sensor; the IPU receives metadata until the user opts into video. A "no frames leave the sensor" privacy mode is a product line in its own right.

**I4 · Neural ISP stages (S, grounded direction).** Learned demosaic and denoise on HNPU for stills (V1 uses LPNPU only for classification and keeps classic stages). Quality gain is largest at high ISO; latency cost is acceptable for stills, not for the 40 ms video path, so video keeps the classic pipe.

**Sanity note:** V1's 256 MB SRAM + 1 GB eSRAM on 14A-E is very large. 1.25 GB of SRAM at ~0.02–0.03 µm² per bit-cell equivalent is on the order of 200–300 mm² of array alone. Fine as a stretch, but if area pressure appears, the 1 GB LUT/model store is the natural candidate to move to Kache's IGZO tiers or a stacked IGZO die. Flagged, not proposed.

### BionzXR
**B1 · Learned-codec lane (S).** A JPEG AI decode/encode engine (and later learned video) built on the 8 BionzXR cores' neural blocks: stills 20–30% smaller at equal quality for camera libraries and tethered previews. JPEG AI is a real ISO standard now, so this is "first hardware JPEG AI in a PC", the same kind of claim as world-first AV2.

**B2 · Foveated VRV encode tied to CRT-VR stage maps (S, NewGen cross-product).** VRV1/VRV2 already do "foveal compression" and "dynamic quantization zones to match gaze". Bind them to the same three-stage map CRT-VR scans (06 dossier E2), so the streamed video's quality zones line up exactly with the panel's stage 1/2/3 regions.

**B3 · Multi-camera sync engine (G/S).** V1 promises "Synchronous tethering of 4× α1 cameras". Add a hardware genlock/timecode unit (PTP/IEEE 1588 timestamps on every frame from the Killer/I/O clock) so multi-cam ProRes captures are frame-aligned without post sync.

### MFX
**M1 · Display-direct decode (G).** Decoded frames go straight to a Display-tile overlay plane (V1 already keeps direct-scanout overlay planes) without composition, so full-screen video keeps 2DKR and every GPU asleep. Typical gain on real SoCs is a sizeable share of video-playback platform power.

**M2 · AV2 film-grain and HDR metadata in hardware (G).** AV2 carries film-grain synthesis and HDR metadata; synthesizing grain at decode lets streams ship smaller. Pure codec-completeness item.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| I1 | PCIe tether | G/S | Strong, numbers show 3× |
| I2 | Event lane | S | Strong, Sony lineage |
| I3 | Sensor-side AI webcam | S | Medium-strong |
| I4 | Neural ISP stills | S | Medium |
| B1 | JPEG AI engine | S | Strong ("first" claim) |
| B2 | CRT-VR-aligned VRV | S | Medium |
| B3 | Multi-cam genlock | G/S | Medium |
| M1 | Display-direct decode | G | Strong |
| M2 | AV2 film grain/HDR | G | Medium |
