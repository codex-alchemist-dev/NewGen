# Round 8: camera, display and audio tiles from a phone-flagship angle (all proposed)

> **Merge note (consolidation pass):** AUD3 = round 1's **B6** (haptic waveform engine).

> **V1 re-check (after coordinator note).** Every round-8 item was re-grepped across all V1 page text and all 107 SKU pages (scripts stripped). **DSP2 is WITHDRAWN.** V1 already has it. Thread Director page: "🖥️ Refresh On Demand — The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes. A static page costs the display engine nothing at all." Hub page: "the display drops below the industry 1Hz floor to true refresh-on-demand". That also removes DSP1's idle-floor argument: with refresh-on-demand and FOveros 2.0 "True Tile Power-Cut", an idle link isn't the problem. DSP1 is demoted to a low-priority active-power and pin-count note. Confirmed absent from V1 (zero hits): MIPI/CSI/DSI, genlock/timecode/frame-sync, any log curve, APV, speaker protection/excursion/smart amp, haptic/vibration, mic beamforming, per-pixel video denoise, touch sampling, LHDC. Ambisonic encode exists on Sonoral (rendering side only), as already stated.

Research only, not V2. Every "proposed" item is for Francis to decide. V1 quotes are verbatim from the V1 Eventide tile pages and SKU pages. The numbers come from `phone_flagship_model.py` / `.out`. **A** marks my assumption; **G** marks a public or V1 figure.

## Flagship reference points (checked live)

| Phone | Camera | Video | Display | Audio |
|---|---|---|---|---|
| **iPhone 17 Pro** ([Apple spec page](https://support.apple.com/en-mo/125090)) | 3× 48 MP Fusion (Main, Ultra Wide, Telephoto) and an 18 MP front camera | ProRes RAW, Apple Log 2, Genlock support, "Dual Capture up to 4K Dolby Vision at 30 fps", 4K120 Dolby Vision (Main) | ProMotion up to 120 Hz, Always-On, 1,600 nits HDR / 3,000 nits outdoor | "Four studio-quality mics", wind noise reduction, Audio Mix, Spatial Audio recording |
| **Galaxy S26 Ultra** ([Samsung newsroom](https://news.samsung.com/global/samsung-unveils-galaxy-s26-series)) | 200 MP f/1.4 wide, 50 MP UW, 50 MP 5×, 10 MP 3× | "first Galaxy device to support APV", Nightography Video, Super Steady with horizontal lock | 1–120 Hz adaptive, "world's first built-in Privacy Display", ProScaler, mDNIe | Not stated for the phone |
| **Find X9 Pro** ([OPPO spec page](https://www.oppo.com/en/smartphones/series-find-x/find-x9-pro/specs/)) | 50 MP wide, 50 MP UW, 200 MP Hasselblad tele, 2 MP mono | Rear 4K120 | 120 Hz, 1,800 nits HBM | Spec page lists only BT codecs (incl. LHDC 5.0) |

## What V1 already gives the phone families

Taken from the SKU pages (Atom A3/A9 and Atom Ultra P3/P9):

- **IPU 8.2 on 14A-E.** "Max Camera Input" is 48 / 128 / 64 / 160 MP, always worded as "**native USB-C / Thunderbolt sensor ingestion**". The IPU page adds an 8-stage ISP, "Multi-Frame HDR Tone Mapping", "Multi-Band Noise Reduction", LPNPU scene classification "<40 ms", "256 MB SRAM (frame buffers) + 1 GB eSRAM", and "AI models … burned into the IPU's on-die neural compute fabric".
- **BionzXR.** Atom Ultra has 1 core. Atom has "Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only". Atom Ultra's "Max Encode Resolution" is "8K120 ProRes; 8K240 AV1; 4K480 AV2". The tile page also lists "ProRes RAW 6K120" and "Dolby Vision HDR".
- **Display Engine.** "2 simultaneous native iDP … 1.0 Up to 5,120×2,880 @ 240 Hz · in-house eDP derivative over PCIe 6.0 ×16×3", plus "eDP 1.6", "VESA DSC 1.2a", "Full VRR", and HDR "via BionzXR tone-mapping".
- **2DKR.** "<1W (full desktop load)" and "<0.1W (static desktop)".
- **GNA 5.0.** 4–6 TOPS on phones, "noise suppression, wake word, and speaker isolation".
- **LPNPU.** "always-on microphone array".
- **Klangkerne + SoRT.** Present on every phone SKU, with "Max Concurrent Sources 128", Atmos 7.1.4 and DTS:X, LC3 / LDAC / aptX Lossless, "Headphone drive 200mW @ 32Ω".
- **Killer S1.** BT 6.2, LC3 "<20ms".

## Camera

| Flagship feature | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| 3–4 built-in camera modules on short internal links | V1 says sensors arrive by "native USB-C / Thunderbolt sensor ingestion" (all SKUs) and names no internal sensor port | **Partial.** The ISP is there; an in-chassis sensor port isn't named | **CAM1. Native multi-sensor ports on the IPU** (MIPI CSI-2 class, C-PHY, analog → 14A-E per the node rule). Worst case for four streams at once is ~55 Gbps (200 MP burst + 48 MP ZSL + 4K120 + front), which is 3 C-PHY trios and ~82 mW of Rx at 1.5 pJ/b (A). Atom/Atom Ultra first. V1's USB-C/TB path stays for tethered α cameras. |
| Dual Capture (front + rear together) and seamless lens hand-off | BionzXR page: "Synchronous tethering of 4× α1 cameras, all feeding a single IPU 8.2 transcode farm" | **Covered in principle.** Becomes native once CAM1 exists | None |
| Genlock (iPhone 17 Pro) | Not found in V1 | **Gap (small)** | **CAM2. Hardware frame-sync / genlock and timecode input** on the IPU, sharing one timebase with Klangkerne so picture and audio are sample-locked. Tiny area. |
| Log video (Apple Log 2) | IPU stage 7 says "Rec. 2020 color space preparation"; V1 names no log curve | **Partial** | **CAM3. Named Sony log output** (S-Log3 / S-Gamut3.Cine) as an IPU stage-7 preset, in line with the V1 Sony lineage. It is a LUT, so no silicon change. |
| ProRes RAW, Dolby Vision capture | BionzXR: "ProRes RAW 6K120", ProRes 8K120, Dolby Vision | **Covered (exceeds)** | None |
| APV codec (S26 Ultra) | Not in BionzXR's 15-codec matrix | **Gap (small)** | **CAM4. Add APV encode/decode to BionzXR's matrix.** It is an intra-frame mezzanine codec, so this is cheap next to the AV2 pipeline. |
| Zero-shutter-lag frame ring | IPU "256 MB SRAM (frame buffers)": 17 × 12 MP RAW10, 4 × 48 MP, 1 × 200 MP | **Partial at 200 MP** | Fold into C1/Kache-less phones: spill the ZSL ring to LPDDR6X with PASR off only while the camera is open. This is a firmware policy, not a tile. |
| Night video / AI denoise per pixel (Nightography Video) | IPU "on-die neural compute fabric" plus LPNPU scene classification feeding ISP parameters | **Partial.** V1's AI steers parameters; it doesn't say it runs per-pixel on video | **CAM5. Per-pixel neural video denoise stage** at 10–25 TOPS for 4K60 (20–50 kOP/px, A). On Atom Ultra (no HNPU) that is ~0.2–0.4 W on LPNPU-class silicon. Option A: grow the IPU's neural fabric. Option B: stream through the LPNPU. Francis's call. |
| Generative photo edits (Photo Assist) | HNPU / LPNPU | **Covered.** Software only | None |

## Display

| Flagship feature | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| Phone panel link (~13.6 Gbps for 2868×1320 @120 Hz, 30 bpp; ~4.5 Gbps after DSC) | iDP 1.0 "over PCIe 6.0 ×16×3", eDP 1.6, DSC 1.2a; refresh-on-demand + tile power-cut cover idle | **Covered for idle; open for active** | **DSP1 (low priority). One-lane "iDP Lite" profile:** while scrolling it saves ~35 mW (55 vs 20 mW at 13.6 Gbps, A pJ/b) and the pins/area of ×16×3 PHYs on a 12 × 10 mm package. It extends iDP. |
| LTPO 1–120 Hz, Always-On display | **V1: "Refresh On Demand … below the industry's 1Hz floor — to zero"** (Thread Director + hub pages) | **Covered (exceeds)** | ~~DSP2~~ **withdrawn.** |
| Privacy Display (S26 Ultra) | Not in V1 | **Not a tile.** It is panel optics | Note only. It needs per-region control signals from the Display Engine, which V1's per-display independence already implies. |
| ProScaler / mDNIe-class display-side scaling and colour | V1 HDR "via BionzXR tone-mapping"; no display-pipe scaler named | **Partial (small)** | **DSP3. Display-pipe AI scaler + colour engine** in the Display Engine so video and UI scale without waking BionzXR or a GPU. Small; 14A-E is fine. |
| Touch at 240 Hz sampling | Not named | **Partial** | Fold into the **A2 sensor front-end** (raw I/O and batching), with touch-to-photon handled by 2DKR. No new tile. |

## Audio

| Flagship feature | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| Four studio mics, wind noise reduction, Audio Mix (voice isolation) | GNA: "noise suppression, speaker ID, and wake-word"; "Speaker ID & Separation"; LPNPU "always-on microphone array"; Klangkerne "input channels" | **Mostly covered.** The silicon is there; there is no named capture pipeline | **AUD1. Named capture path on Klangkerne:** 4-mic beamform (~49 MMAC/s, ~0.1 mW, A) → GNA wind/voice NN (V1 45 mW active) → first-order ambisonic encode for spatial audio recording, timestamped against CAM2. This is routing plus firmware, with no new area. |
| Spatial Audio recording | Sonoral has "Ambisonic / HOA Encode" for rendering | **Partial** | Covered by AUD1 (reuse Sonoral's encoder on the capture side). |
| Phone loudspeakers pushed hard (smart-amp protection) | Not in V1; Klangkerne lists headphone drive and line out only | **Gap (small)** | **AUD2. Speaker-protection DSP** (excursion + voice-coil thermal model) in the Klangkerne DSP grid, feeding external smart amps over a phone audio bus. Fits the B&O tuning story. |
| Haptics (Taptic-class) | No V1 hit for "haptic" | **Gap (small)** | **AUD3. Audio-haptic waveform engine** on Klangkerne: 8 kHz haptic stream sample-locked to audio (~0 mW, <0.05 mm², A). |
| LE Audio / hi-res BT (LC3, LDAC, LHDC 5.0 on Find X9 Pro) | Killer S1: LC3, LDAC, aptX Lossless, "<20ms" | **Covered.** LHDC isn't named | Optional: add LHDC 5.0 to the codec list. |

## Short read

- **The biggest phone-specific addition is CAM1** (native multi-sensor ports). It doesn't conflict with V1: V1's USB-C/TB tethering is the pro-camera story, and CAM1 adds the in-chassis phone cameras.
- **Display is essentially covered by V1** (refresh-on-demand below 1 Hz, per-display VRR). DSP2 is withdrawn; DSP1 (one-lane iDP) is a low-priority pin and active-power note.
- **Audio needs almost no silicon.** V1's GNA, Klangkerne and Sonoral already hold the pieces. AUD1 names the capture path; AUD2 and AUD3 are small DSP additions.
- **Not tiles:** Privacy Display (panel), generative edits (NPU software), ZSL at 200 MP (memory policy).
- **Area:** everything here fits inside existing tiles (IPU, Display, Klangkerne, BionzXR) except the CAM1 PHY, which is ~1–2 mm² of 14A-E (A). On Atom's 12 × 10 mm package that still needs a fit check; it is not done yet.

> **Update (round 111):** For AUD2, "feeding external smart amps" becomes "I/V sense from simple Class-D amps with the model in Klangkerne" (the Apple TAS2764 + CoreAudio pattern), so speakers are protected whatever OS runs. This is the lesson of Asahi's speakersafetyd. See round111/116.

> **Update (round 113):** CAM4: V1 already has hardware ProRes, so APV's value is Android interchange (Android 16, Galaxy S26) plus royalty-free licensing, not a new capability. CAM3: make it a preset pair S-Log3 + S-Cinetone; Sony's Xperia 1 VI page names S-Cinetone but not S-Log3. See round113/118.
