# Round 14: cross-NewGen borrow pass

Research only. This is not V2, and nothing here is decided: every item is **proposed** until Francis decides. The pages read were the NewGen product pages on `main`, read-only: Sony CRT-VR, Sony XCD-LED, Sony ILCE-0 (α0), NewGen × B&O wH105, ASUS Ceraluminesium and NewGen Aerospace STARSCRAMMER. The numbers come from `borrow_model.py` and are in `borrow_model.out`.

**Method.** I pulled the text of all 137 V1 Eventide pages from `origin/main` (scripts, SVG and style stripped) and grepped each candidate term before calling anything missing. An item is in this file only if another NewGen page **names Eventide or Intel as the provider**, or **needs something on the host side** that V1 Eventide does not name.

## V1 grep summary (zero hits = not in V1 text)

| Term | V1 hits | What V1 says |
|---|---|---|
| Puretone, RGBMCY, CRT-VR, foveat(ion) | 0 | None of these terms appear. Gaze appears once, in BionzXR VRV1: "foveal compression … match gaze tracking data". |
| RGB+MCY / XCDLED | many | Display tile: "96-bit (RGB+MCY)", "Target Devices: Sony XCDLED", "content must deliver discrete cyan and yellow values", "A — Reserved … future spectral plane". |
| eDP 2.5, 125/250 kHz, Meridian | 0 | V1 lists eDP 1.6, and TB6 "supports Intel×Sony eDP 2.0 tunnel". |
| SDR→HDR / inverse tone mapping | 0 | HDR "via BionzXR tone-mapping" (metadata-faithful). |
| Hexa / six-channel RAW, PDAF | 0 | IPU 8.2: "Direct Bayer CFA readout", "Bayer-to-RGB conversion", "201 MP (Bayer CFA, 16-bit RAW)". |
| HRTF personalisation | yes | Sonoral: "Photogrammetry personalization (a delta layer over the base set, first-party tier)". **Covered.** |
| LE Audio / Auracast | yes | **Covered.** |
| Wi-Fi Direct / LLAC / direct audio over Wi-Fi | 0 | Klangkerne has the Sonica™ "hardware-direct audio runtime", which is OS-side, not a radio path. |
| head tracking / listener pose | 0 | VRV2 has "predictive frame interpolation for head motion compensation" (video only). |
| NFC | 0 | Already proposed as B4 / F1 in rounds 1 and 9. |
| Driver excursion / thermal protection | 0 | Already proposed as AUD2 in round 8. |

## Items

### XB1. Puretone + Skip-Scan feeder in the Display Engine (for CRT-VR)
- **Evidence.** The CRT-VR page says: "Intel Eventide brings the link and the scan silicon". Its interface spec is "Intel Eventide iDP, foveated framebuffer + gaze input". Its pipeline is "The GPU renders only what the beam will draw, cutting link bandwidth by about 10–20×". Its open items №5 and №7 are "Real-time 6-channel conversion, metamerism-aware optimization … Lives in the VR render pipeline" and "Vector scan-plan generation per frame: foveal density map → point list → deflection DAC waveform".
- **V1 coverage.** V1 has the 96-bit RGB+MCY transport but names no block that turns RGB content into Puretone drive values, and no block that packs a foveated, visited-dot-only stream. V1 also says "content must deliver discrete cyan and yellow values", so today that work falls on every application.
- **Proposed block.** A small fixed-function stage at the end of the Display Engine. It has three parts:
  1. A **Puretone mapper**: a 3D LUT (33³ × 6 channels × 16-bit = 421 KB SRAM) plus a least-recruitment clamp. It follows the CRT-VR rule exactly: closest pure tone, or the fewest tones; above 100 % luminance it recruits the two hexagon neighbours symmetrically. It fills V1's RGB+MCY planes.
  2. A **Skip-Scan packer**: it takes the gaze point and the foveation preset and emits only the dots the beam will visit, in scan order.
  3. An optional scan-plan precompute (the point list) for the panel's deflection DAC, if Sony wants the host to own №7.
- **Numbers.** At 60 bits per dot (RGBMCY at 10-bit), the 768 Gbps link carries 12.8 G dots/s, or 6.4 G per eye. Against a 24K × 24K field per eye, the visited fraction the link allows is 4.9 % at 226 Hz, 1.4 % at 800 Hz and 0.46 % at 2,400 Hz. That is consistent with the page's 10–20× saving at mild settings and tighter in motion. Compute is ~0.38 Tops at the link's full dot rate. The point of the block is a hard per-pass deadline at 2,400+ Hz, not throughput.
- **Fit.** 06E, ~1–2 mm² (S), beside the Display Engine. It extends round-8 **DSP3** (colour engine) and pairs with **A7** (kHz pose and beam-raced warp): A7 owns the pose, XB1 owns the colour and the dot list.
- **Trade-off, up front.** This could run as a shader pass on Druid or Elementalist instead. A fixed-function block wins on power and guaranteed deadline. The shader route costs no silicon. XCD-LED does not need XB1, because its Meridian controller does the primary selection on the panel.

### XB2. Meridian link mode: display-stream AV2 encode for XCD-LED
- **Evidence.** The XCD-LED page specifies "Maximum Input Signal 16K @ 125 kHz @ 10-bit — AV2 compressed over eDP 2.5 over PCIe 6.0 ×16 ×3". It says Meridian (an "Intel×Sony co-development … Naming follows the celestial themes of the Eventide generation") handles decode, layer-split and BFI/FRC on the panel.
- **V1 coverage.** V1 names XCDLED as the iDP target device and carries VRV1/VRV2 over iDP. It names eDP 1.6 and an "Intel×Sony eDP 2.0 tunnel". BionzXR has AV2 encode, but for media (encode latency "<8 ms"), not as a display-stream mode. Nothing in V1 produces the AV2 stream that XCD-LED expects. The two NewGen pages describe the same panel link from different sides. That is a link-version alignment question for Francis, not a flaw in either page.
- **Numbers.** The raw rate comes from the XCD-LED page's own figures: 15,360 × 9,600 px (its "16K (16:10)" native resolution) × 125,000 Hz (its maximum input refresh) × 10 bits × 3 channels (its 10-bit AV2 input; Meridian splits that into 6 primaries on the panel), which is 5.53 × 10¹⁴ b/s, or 553 Tbps. Against the 768 Gbps link that is ~720:1, but only on average. The link mode is workable only as a temporal-redundancy encoder: it compresses the frames that change and sends the repeats as skip frames:
  - If the renderer delivers new frames at V1's 1,200 Hz ceiling, the changed frames need ~6.9:1, which is visually-lossless class.
  - At 240 Hz they need 1.4:1.
  - Repeat subframes are coded as AV2 skip frames, at ~0.06 Gbps of overhead.
  - The 125 kHz rate is then mostly Meridian's own BFI/FRC subframes.
- **Proposed block.** A low-latency, slice-based AV2 display-stream encoder in the Display Engine. It reuses BionzXR's AV2 tools, and its target is per-slice latency under 100 µs (S). An alternative is a BionzXR mode, but that wakes the media tile for every desktop frame.
- **Question for Francis.** Should iDP 1.0 carry this AV2 payload, or does Eventide add the eDP 2.5 that the XCD-LED page names?

### XB3. Host SDR→HDR layer (no new silicon)
- **Evidence.** The XCD-LED page says: "No auto-tonemapping in hardware. SDR→HDR conversion is a separate software layer (Intel/ASUS collab, host-side)."
- **V1 coverage.** 0 hits.
- **Proposal.** This should run as software on the existing HNPU or LPNPU. That is consistent with the XCD-LED page, so it needs no tile. It is listed so the Eventide side names the Intel half of that collaboration.

### XB4. Hexa RAW path in IPU 8.2 (for α0)
- **Evidence.** The α0 is NewGen's own 201 MP Sony α. Its RAW is 6 discrete channels (R, G, B, M, C, Y), "16-bit native per channel (96-bit raw)", with "Log profiles … Hexa RAW".
- **V1 coverage.** V1's IPU 8.2 promises "201 MP" and "Sony α-series and Cinema Line plug-and-play", but its pipeline is "Direct Bayer CFA readout" and "Bayer-to-RGB conversion". It has no 6-channel or no-demosaic path.
- **Proposed block.** A spectral mode in IPU 8.2:
  - It skips demosaic, because every site has all 6 channels.
  - It runs a 6 × 6 spectral colour matrix (36 MAC per pixel, cheaper than Bayer demosaic).
  - It runs 6-channel denoise.
  - It has a **6-in / 6-out colour-managed path** straight to RGBMCY displays (XCD-LED, CRT-VR) without passing through RGB.
- **The pitch.** Capture in six primaries, edit in six, display in six, all on NewGen hardware.
- **Numbers.** One Hexa RAW frame is 2.42 GB, so 30 fps is 72.5 GB/s. V1's TB6 (20 GB/s, 30 GB/s boost) tethers 8.3 fps uncompressed, 12.4 fps on boost, or ~16.6 fps with ~2:1 lossless compression. Full-rate 30 fps works only from the card, at α0 CFexpress ~14 GB/s, or about 0.17 s of transfer per frame.
- **Fit.** An IPU 8.2 extension at 06E. The area is mostly wider datapaths (S). It does not overlap round-8 CAM1–5, which cover in-chassis phone sensors.

### XB5. Driver-aware speaker DSP: cross-page evidence for AUD2 (no new item)
- **Evidence.** The wH105 page credits Klangkerne with "Driver-Aware DSP — Klangkerne monitors thermal state and excursion of each driver in real time. EQ applied per-driver."
- **V1 coverage.** The V1 Klangkerne tile does not name it.
- **Recommendation.** This is NewGen-page evidence for round-8 **AUD2** (speaker protection). Raise AUD2's confidence; no new block.

### XB6. Wi-Fi 7 direct audio path: Killer S1 ↔ Klangkerne
- **Evidence.** The wH105 page offers "Lossless audio to Eventide devices over Wi-Fi 7 (6 GHz) — 96 kHz / 24-bit at sub-2 ms latency, bypassing Bluetooth", using LLAC.
- **V1 coverage.** 0 hits on the Eventide side.
- **Proposed block.** A hardware queue from the Klangkerne output stage straight into a Killer S1 low-latency Wi-Fi 7 stream (restricted TWT / MLO class), so audio never waits on the OS. It also carries a **head-pose back-channel**: the wH105 has a 6-axis IMU "used for head tracking in spatial audio", and V1 Sonoral names no listener-pose input. The pose would feed the SoRT render.
- **Numbers.** The payload is 4.6 Mbps. The 2 ms budget is ~192 samples per channel, so the cost is scheduling, not bandwidth.
- **Fit.** A Killer S1 + Klangkerne interface with tiny area. It extends **B4** (short-range radios), and wH105's SwiftTap™ NFC 2.0 pairing is further evidence for B4/F1.

### XB7. Chassis-as-thermometer: ruby-lifetime skin sensing (optional, low)
- **Evidence.** Ceraluminesium L5 is doped α-Al₂O₃, and Cr³⁺ makes the ruby colourway.
- **The idea.** Cr³⁺:Al₂O₃ fluorescence lifetime (~3.5 ms near room temperature) falls with temperature. Ruby lifetime thermometry is an established, real technique (G). An LED plus photodiode behind the shell could read the true outer-skin temperature through the chassis itself, as an input to round-12 **TH3** (skin limits).
- **Trade-off.** It only works on Cr³⁺ colourways, not the Ti/Fe blue ones. The accuracy against a plain thermistor is unproven (S). Rank it low.
- **Sources.** [NIST JRES 122.043](https://nvlpubs.nist.gov/nistpubs/jres/122/jres.122.043.pdf), [PMC7570664](https://pmc.ncbi.nlm.nih.gov/articles/PMC7570664).

### Read, nothing for Eventide
- **STARSCRAMMER.** Its closed vapor-chamber loop is already the canon VC-fin dock lineage. MHD "field replaces geometry" and magnetic-bearing shaftless rings are system-level, not tiles. "Any engine generation fits any body generation" is a platform idea (a generation-stable dock and port interface), noted for Francis only.
- **α0 isolated NPU with a hardware interrupt to the lens drive (0.4 ms).** Folded into A7 and the HWTD kHz deadline class; no separate item.
- **α0 Hexa-PDAF / Spectral Phase Contrast.** These are sensor-side. Eventide only needs XB4 to read the depth map.
- **B&O adaptive HRTF.** Covered by V1 Sonoral photogrammetry personalisation.
- **NexusLink, SwiftSwitch, Silent OTA.** These are protocol and software; no silicon.

## Ranking inside round 14
1. **XB1**: the CRT-VR page already names Eventide as the scan silicon.
2. **XB2**: the XCD-LED link-side counterpart. It comes with a link-version question for Francis.
3. **XB4**: NewGen's own camera into NewGen's own ISP.
4. **XB6**.
5. **XB5** (AUD2 evidence).
6. **XB3** (software).
7. **XB7**.

**Precedent.** Sharp Quattron (RGBY) shipped dedicated multi-primary processing silicon, as noted by the CRT-VR page itself; see [Quattron](https://en.wikipedia.org/wiki/Quattron).

> **Update (round 107):** Qualcomm XPAN ships 24-bit/96 kHz lossless Wi-Fi headset audio (P2P or via AP), so the link pattern is grounded. Sub-2 ms stays S (needs a ≤~1 ms R-TWT period plus the OS bypass). XB6 confidence goes from 0.8 to 0.85. See round107/112.
