# Klangkerne · Verbatim V1 audit (Dec 18 2026)

**Status:** Francis rejected every V2 proposal for now (Dec 18). Everything in REPORT.md, v2-summary.md, the round files and the decks is **REJECTED** unless Francis picked it himself. This file re-reads V1 word for word, page by page. It proposes nothing.

**Sources read (main branch, rendered text):**
- [T] Intel/Eventide/Tile/Klangkerne/index.html (the tile page)
- [S] Intel/Eventide/Technology/Sonoral/index.html
- [A] Intel/Eventide/Technology/AcoustX/index.html
- [H] Intel/Eventide/index.html (hub)
- [G] Intel/Eventide/Tile/GNA/index.html
- [IO] Intel/Eventide/Tile/IO/index.html
- [TD] Intel/Eventide/Technology/ThreadDirector/index.html
- [F] Intel/Eventide/Family/*, the six family pages. None of them names Klangkerne. Atom: "no Kache Kore". Core i500: "No NPU — HNPU and LPNPU both disabled".
- [SKU] all 107 Intel/Eventide/SKU/* pages. Every SKU carries Klangkerne and SoRT.
- [B] BangOlufsen/wH105/index.html, the B&O headphone that carries Klangkerne.
- [Home] index.html and data/quotes.json, the B&O member entry.
- [Cat] Intel/Eventide/assets/tile-catalog.js and scripts/eventide-glossary.js

---

## 1. V1 facts, verbatim

### 1.1 Identity and lineage
- [T] "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A"
- [T] "Ray traced. In silicon."
- [T] "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- [T] badges: "Intel × Bang & Olufsen", "SoRT — Sound Ray Tracing", "Foveros 2.0 · ASSI 2.0", "Dolby Atmos", "DTS:X", "B&O Beosonic", "Hallraum Output Stage", "Tiefton Modal Correction", "AcoustX Native", "No External Codec"
- [T] "Klangkerne began as the codec that ended codecs — mixer, DSP grid, Beosonic tuning and analog output on one tile. The second generation stacks a dedicated acoustic ray tracer directly above it."
- [H] "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen" · "The first fully vertically integrated audio stack on a consumer APU." · "the Klangkerne implements the Intel × B&O Sound API — a purpose-built audio runtime exposing hardware-direct pathways to the Eventide OS, with WinAPI and DirectSound compatibility headers for Windows installations. Supports Dolby Atmos, DTS:X, B&O Beosonic spatial sound tuning, and multi-zone audio routing." · "Key Design Goals Latency · Efficiency · Sound Excellence"
- [T] "The Ford × Bang & Olufsen × Intel Triangle": "Bang & Olufsen already ships Beosonic audio tuning in Ford vehicles — Mustang Mach-E and F-150 among others. … Klangkerne represents the next evolution of that partnership: moving proven automotive audio DSP and tuning philosophy directly into silicon on a consumer APU." "Alloy OS inherits … a proven track record of B&O's spatial audio and fatigue-reduction techniques deployed across millions of vehicles worldwide."
- [Home] B&O "bringsShort": "wH105 headphones, Klangkerne audio tile (SoRT, Hallraum, Tiefton subsystems)." Spearhead remark: "Klangkerne is what happens when you finally give the ear the same dedicated silicon the eye already had." Subpages "/BO/wH105", "/BO/Klangkerne".
- [Cat] tagline: "The base of Eventide's audio stack — DSP first, ray tracing bonded on top." "SoRT … is hybrid-bonded directly on top of Klangkerne via Foveros 2.0; the two are physically stacked but function as independent tiles with independent specs." "Klangkerne also hosts the codec bridge and transducer inversion stage, applying measured-transfer-function DSP to whichever acoustic field it receives — from SoRT, from software, or from a static preset."

### 1.2 Silicon, stack and power
- [T] "18 mm² · Intel 14A-E 2.1B transistors" (base die) · "7.2 mm² · Intel 04A" (SoRT die)
- [T] "Bond: Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch" · "Stack height increase +38 µm"
- [SKU] Package interconnect, a **different** item: "Intel FOveros 2.0 (FiberOptic-VEROS) — photonic; co-developed with Lightmatter (USA)". SoRT bond: "Foveros 2.0 hybrid bond · 0.4µm pitch · +38µm package height". [SKU] glossary: "ASSI … the 0.4µm-pitch hybrid bond used to stack SoRT on Klangkerne."
- [T] "Power domains 4 — mixer/DSP · TE+DU · BDU+IRA · Hallraum". Script: D1 82/22, D2 238/0, D3 54/0, D4 38/9 mW (full/raw).
- [T] "Peak combined power 412 mW" · "Raw-mode power 31 mW" · "Idle leakage 1.8 mW"
- [T] "Every subsystem sits in one of four independently gated power domains. Nothing shares a rail it doesn't need, and nothing wakes unless it is addressed."
- [T] "Raw mode is not a switch; it is the absence of a caller." · "Unaddressed silicon draws nothing but leakage: 1.8 mW."
- [Cat] tile-sizes: 14A-E is the node for "every ancillary tile — I/O, PSM, Display, GNA, Killer S1, Klangkerne, IPU, MFX, 2DKanvas, Thread Director".

### 1.3 Signal path, OS and API
- [T] Legacy path (the thing Klangkerne replaces): "App → DirectSound / WinAPI → OS Layer (~30–80ms) → Intel Smart Sound Tech → Intel HD Audio (HDA) Bus → External Codec (Realtek/Cirrus) → Analog Output". "audio latency hits 100ms+"
- [T] Direct path: "App → Sonica™ Hardware-Direct API → Hardware-Direct (Alloy OS) → Klangkerne Tile → Analog Output". "Single hop, hardware-native latency, B&O-tuned signal path, sub-10ms end-to-end"
- [T] "Windows mode: App → WinAPI / DirectSound → compatibility header → Klangkerne (same hardware, additional OS layer)"
- [T] Sonica: "Intel and Bang & Olufsen's hardware-direct audio runtime … sub-10ms latency audio I/O, spatial parameter control, and real-time DSP injection … AcoustX, which Sonica hosts natively."
- [T] Sonica features: Device Enumeration; Spatial Renderer Control ("Atmos/DTS:X object positions, velocities, doppler effects"); DSP Parameter Injection ("<1ms latency"); Low-Latency PCM Streams ("44.1kHz–384kHz/8–32-bit … zero-copy ring-buffer management and jitter suppression"); Compressed Audio Support ("AAC, FLAC, LDAC, aptX Lossless, LC3, and more — offloaded from CPU"); Beosonic Parameter API; Hardware Attenuation Control ("0.1 dB granularity — no digital attenuation distortion"); Multi-Zone Audio Routing ("Simultaneous output to speakers, headphones, and external interfaces with per-zone parameter control and DSP chains").
- [T] "Sonica Adapter Driver … full WASAPI, DirectSound, and legacy MME support."
- [T] "Driver APIs: Sonica™ native · AcoustX · WASAPI / DirectSound adapter"
- [SKU] "Intel® Smart Sound Technology: Yes — accelerated by the GNA tile" · "Intel® High Definition Audio: Yes" · "Standard multi-channel HD audio codec interface, layered beneath Klangkerne's DSP pipeline."
- [IO] "Audio Streams (Klangkerne Protocol): Jitter-protected. Zero-dropout guarantee for USB Audio and Thunderbolt audio bridging." "Klangkerne QoS keeps audio latency locked at <1 ms regardless of downstream congestion."
- [TD] "audio on Klangkerne"; "Video call + notes: UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio."

### 1.4 Bang & Olufsen DSP
- [T] "Beosonic 2D Sound Space: … four acoustic axes: Warm, Energetic, Bright, and Relaxed — plus fully custom parameter control. Now exposed in hardware DSP."
- [T] "Spatial Audio Engine: B&O's interaural crosstalk correction algorithm optimized for headphone reproduction."
- [T] "Acoustic Tuning: Frequency response target curves, fatigue-reduction DSP filters, and multi-zone audio routing developed by B&O's acoustic engineering team in Copenhagen."
- [T] "Beosonic axes: Warm / Energetic / Bright / Relaxed + custom matrix"

### 1.5 SoRT (Sonoral and AcoustX facts the tile depends on)
- [T] "SoRT walks the same BVH the GPU uses for light, carries an 8-octave-band payload per ray, and hands a parametric impulse response across the hybrid bond into Klangkerne's FDN and convolution engines."
- [S] blocks: "Traversal Engine … 8-octave-band payload per ray … 96M ray-steps/s @ 210 mW peak"; "Diffraction Unit … 2.4M edge evaluations/s"; "Binaural Divergence Unit … Woodworth ITD, frequency-dependent ILD head shadow, creeping-wave LF shelf … 512 paths/frame forked · 1.08× ray overhead"; "IR Assembler … 8-frame history · 2,048-tap staging buffer"; "Material LUT … 64 × 8 bands × 16-bit = 8 KB · 1-cycle"
- [S] tiers: "Core 500 ×1 · 6,144 ray-paths · 64"; "Laptop-class ×2 · 12,288 ray-paths · 128"; "Xeon 500 ×4 · 24,576 ray-paths · 256". [SKU] Atom (A, P), Core i500 and Core Ultra: "×2 … 12,288 ray-paths per 128-sample audio block … 128". Core 500: ×1, 6,144, 64. Xeon: ×4, 24,576, 256.
- [S] "Scaling is feature-uniform and quantity-scaled … A title tuned against one tier behaves identically on every other. That determinism is the point."
- [S] seven resolvers: Distance Attenuation (ISO 9613); Doppler ("its time derivative mapped to a resample ratio"); Material Coefficient Fetch; UTD Edge Diffraction; Woodworth ITD / Head-Shadow ILD ("Head radius is a runtime parameter"); Source Directivity (SH cardioid); "Ambisonic / HOA Encode … Emits scene-agnostic soundfield components for downstream mixers and the codec bridge".
- [S] memory: "The acoustic BLAS lives in shared bLLC (Kache Kore) …; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth." "bLLC (Kache Kore) Shared with CPU/GPU; up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns"
- [A] `.bands = ACX_BANDS_OCTAVE_8`; "Hardware BVH traversal TE — 8-band ray payloads, path-length delay taps"
- [S] benchmark: "64 sources × 32 rays × 3 bounces, 48 kHz / 128-sample blocks": 1,840 / 1,120 / 640 / 118 mW; latency 62 / 41 / 18 / 6.4 ms; frame impact −4.1 / −7.8 / −11.2 / 0.0%.
- [S] design debts: below ~200 Hz (Tiefton); bake-time BLAS; "The HRTF individualization ceiling".
- [A] "Competitive titles that want the 2.9 ms raw path simply don't make the call."

### 1.6 Tiefton
- [T] "Geometric acoustics fails below roughly 200 Hz in small rooms … Tiefton is the named architectural answer."
- [T] "an offline FEM solve runs per reverb zone and reduces each one to a modal LUT — up to 48 modes, each stored as frequency, Q, and per-band coupling gain. 288 bytes per zone. About four seconds of bake per zone on a Core 500 development machine."
- [T] "48 biquad resonators in Klangkerne's DSP grid, drawing 0.9 mW. The crossover to geometric ray tracing sits at 180 Hz, blended at 24 dB/oct across the 140–220 Hz region."
- [SKU] "Tiefton Resonator Bank: Physical-modeling resonance synthesis for spatial reverb"

### 1.7 Asset pipeline (.ablx)
- [T] "2.1 million triangles in. 8,400 out." "decimates the graphics mesh 250:1" "6-bit material index, per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient, and a diffraction-edge flag" "48 material presets … extendable to 64" "14–60 MB … lives in shared bLLC beside it."

### 1.8 Spatial formats
- [T] "Klangkerne implements the full Atmos renderer in dedicated silicon … latency under 10ms"
- [T] DTS:X: "Dynamic height channel upmixing", "Headphone virtualization with custom HRTF profiles", "Object audio passthrough (up to 32 discrete audio objects)", "Real-time mix monitoring and object inspector", "Full DTS:X creative metadata support"
- [T] "Spatial audio formats: Dolby Atmos (up to 7.1.4) · DTS:X object-based"
- [T] "Alloy OS also ships with a significantly enhanced Dolby Vision 2 implementation"

### 1.9 Hallraum
- [T] "measured-transfer-function DSP: transducer inversion, HRTF convolution, and a codec bridge"
- [T] "First-party devices — Sony, Bang & Olufsen, OPPO, Asus — ship signed transducer profiles, handshaken over the OPPO networking tile's BT/USB negotiiation and loaded from ZAM in under 0.2 ms."
- [T] tiers: First-party full "Full 1,024-tap FIR inversion + phase correction + individualized HRTF slot" 1.9 ms · First-party legacy "Magnitude-only 256-tap correction" 1.1 ms · Third-party known "Harman target curve fit" 0.8 ms · Unknown "Diffuse-field EQ only" 0.6 ms
- [T] "720-direction set — 2 ears × 256-tap FIR at 24-bit, about 1.1 MB per profile — with bilinear interpolation between the nearest four directions. Photogrammetry personalization applies as a delta layer over the base set. And the codec bridge encodes Dolby Atmos and DTS:X objects directly from SoRT's parametric domain"
- [S] "Transducer profiles 64–256 KB, signed, loaded on device handshake"

### 1.10 Analog and formats (tile spec table)
- [T] "PCM sample rates 44.1kHz – 384kHz · up to 32-bit" · "Codec support PCM, AAC, FLAC, ALAC, LDAC, aptX Lossless, Opus, Vorbis, MP3" · "Signal-to-noise ratio >125 dB A-weighted · 1 kHz ref" · "Total harmonic distortion <0.005% THD+N @ 1kHz, −3dBFS" · "Dynamic range 125 dB (32-bit PCM)" · "End-to-end latency <10 ms hardware-direct · Alloy OS" · "Output impedance <100Ω line-level analog" · "Headphone drive 200mW @ 32Ω, both channels"

### 1.11 Latency
- [T] "6.5 milliseconds, accounted for." Waterfall: TLAS refit 0.8 · TE/DU/BDU 2.1 · IRA 0.3 · hybrid-bond handoff 0.02 · FDN/convolution 1.4 · Hallraum 1.9. Raw: "Mixer / DSP path 1.0 · Hallraum output 1.9" = 2.9 ms.
- [T] "The hybrid-bond handoff … is 0.02 ms. Foveros 2.0 at 0.4 µm pitch makes the two dies, for scheduling purposes, one."

### 1.12 GNA
- [H] "The Klangkerne works in tight coupling with the GNA 5.0 … always-on speech recognition, acoustic noise suppression, speaker identification, and wake-word detection — all at sub-milliwatt power, with results fed directly to the Klangkerne" · "Coupling Direct hardware path to Klangkerne"
- [G] "The intelligence backbone of the Klangkerne audio stack" · pipeline "Microphone Array → GNA 5.0 → Klangkerne Audio Engine → Speakers / Headphones" · "Integration: Klangkerne tile (direct coupling on uncore)" · "Max Power (Active) 45 mW" · "Idle Power <1 mW"
- [SKU] "GNA … a milliwatt-class always-on inference tile dedicated to audio intelligence"

### 1.13 wH105 (B&O lineage: Klangkerne in a headphone)
- [B] "Intel Klangkerne™" · "DSP node Intel 04A (0.4 nm)" · "AON node Intel 06E (0.6 nm)" · "B&O voicing: Silicon-level coefficients" · "Crossover type: Active, driver-aware" · "Spatial audio: HRTF personalised" · "Adaptive EQ: Real-time per-driver"
- [B] "Klangkerne monitors thermal state and excursion of each driver in real time. EQ applied per-driver, not to the mixed output."
- [B] "Adaptive HRTF: NewGen OS captures your ear geometry and builds a personal HRTF profile. wH105 loads it over NexusLink."
- [B] "EarSense II™ — Live Fit: … Bass seal quality, ANC optimiser, and HRTF profile are recalibrated in real time as the headphone settles on the ear" · "HRTF drift correction: Spatial audio corrected if position shifts"
- [B] "6-Axis IMU: A 3-axis gyroscope and 3-axis accelerometer track head orientation … Used for head tracking in spatial audio"
- [B] "Wi-Fi 7 Direct: Lossless audio to Eventide devices over Wi-Fi 7 (6 GHz) — 96 kHz / 24-bit at sub-2 ms latency, bypassing Bluetooth." · "BT 6.0 · LDAC · LC3plus · aptX Lossless · LE Audio" · "Auracast … Klangkerne EQ applies." · "USB-C … 24-bit / 192 kHz digital audio with Klangkerne DAC active" · "Klangkerne neural voice isolation" · "Impedance 18 Ω" · "Sensitivity 108 dB SPL/V" · "ANC + Klangkerne 38 h"

---

## 2. Where my V2 work missed or contradicted V1

Each item says what V2 did and which V1 words it missed or contradicted. All of the V2 items are REJECTED.

| # | V2 item | V1 words it missed or contradicted | Kind |
|---|---|---|---|
| 1 | **K11** "Atmos/DTS:X at full object counts" | [T] "implements the full Atmos renderer in dedicated silicon"; "codec bridge encodes Dolby Atmos and DTS:X objects directly from SoRT's parametric domain"; limits "Dolby Atmos (up to 7.1.4)" and "up to 32 discrete audio objects" | Re-proposed V1, and its object-count limits were not quoted |
| 2 | **K6** Speaker Guard (excursion and thermal protection) | [B] "Klangkerne monitors thermal state and excursion of each driver in real time. EQ applied per-driver" | Re-proposed V1 (wH105) |
| 3 | **K17** Ear Fit (mics refine the HRTF delta) | [B] "Adaptive HRTF … builds a personal HRTF profile"; "EarSense II … HRTF profile … recalibrated in real time"; "HRTF drift correction"; [T] photogrammetry delta layer | Largely re-proposed V1 |
| 4 | **Tier-Invariant mode** (rounds 8, 10, 17; D4) | [S] "feature-uniform and quantity-scaled … A title tuned against one tier behaves identically on every other. That determinism is the point." | Presented V1's own premise as a new mode |
| 5 | Path counts taken from the SoRT thread (≈400k / ≈616k / ≈660k per die / ≈800k; earlier 197k / 303k / 393k) | [S]/[SKU] ray budgets "6,144 / 12,288 / 24,576 ray-paths per 128-sample audio block" | Contradicts V1 by 30–130×, written without quoting V1 |
| 6 | **Round 18**: SoRT's 16 half-octave bands adopted | [T] "8-octave-band payload per ray"; [S] "64 × 8 bands × 16-bit = 8 KB"; [T] ".ablx … per-band absorption α as eight 8-bit values"; [A] `ACX_BANDS_OCTAVE_8` | Contradicts V1 in four places |
| 7 | **Q1** "bond naming" question, and the old note that the 14A-E README "misquotes" | V1 is consistent: the SoRT bond is "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch"; the photonic package interconnect is "FOveros 2.0 (FiberOptic-VEROS)" [SKU]. They are two different things. | The question should never have existed |
| 8 | **Q3 default**: GNA on its own tile | [G] "Integration: Klangkerne tile (direct coupling on uncore)"; [H] "Direct hardware path to Klangkerne"; [SKU] "inference tile". V1 says both, and I took a default without quoting [G]. | Missed V1 text |
| 9 | **K24** capture path (8 digital mics into Klangkerne) and **K5** echo tap | [G] pipeline "Microphone Array → GNA 5.0 → Klangkerne Audio Engine"; [H] GNA does "acoustic noise suppression" | Reordered V1's mic path without quoting it |
| 10 | **Rounds 15–16** (Late Pose in the bud, Bluetooth buds 20–35 ms, a 32 kHz IMU requirement) | [B] wH105 already carries Klangkerne (04A DSP, 06E AON), a 6-axis IMU for head tracking, and "Wi-Fi 7 … sub-2 ms latency, bypassing Bluetooth" | Ignored the V1 headset that carries Klangkerne |
| 11 | Analog basis 32 Ω / 2.53 Vrms; "≥130 dB" stated unweighted | [T] "SNR >125 dB A-weighted", "Dynamic range 125 dB (32-bit PCM)", "200mW @ 32Ω"; [B] wH105 "Impedance 18 Ω", "108 dB SPL/V" | Changed V1's measurement basis; missed the V1 B&O headphone load |
| 12 | **K10** named "S-Master Drive" | No V1 page uses "S-Master" | Invented a partner-brand name |
| 13 | **K1** "Klang Cores" | [T] "mixer/DSP grid", "Klangkerne's DSP grid" | Renamed a V1 block |
| 14 | **K7** speaker crosstalk cancellation | [T] B&O "Spatial Audio Engine: … interaural crosstalk correction algorithm optimized for headphone reproduction" | Did not cite the V1 B&O lineage |
| 15 | **K15** ASRC "also applies SoRT's Doppler"; **K16** HOA rotation | [S] Doppler resolver "mapped to a resample ratio"; [S] "Ambisonic / HOA Encode" resolver | Built on V1 without quoting it |
| 16 | **K19** Deep Bank (128/256 resonators) | [T] "48 biquad resonators … 0.9 mW", "288 bytes per zone" | Replaces V1 without saying "supersedes" |
| 17 | Idle ≈0.2 mW; raw ≈7–14 mW; raw path ≈1.3–1.5 ms | [T] "Idle leakage 1.8 mW", "Raw-mode power 31 mW", raw "2.9 ms" (Mixer/DSP 1.0 + Hallraum 1.9) | Supersedes V1 figures without naming them as replaced |
| 18 | REPORT.md leaves out V1 technologies | Missing or barely present: Beosonic (0 mentions), B&O Spatial Audio Engine, Acoustic Tuning / fatigue-reduction filters, multi-zone routing, 0.1 dB hardware attenuation, Sonica feature list, WASAPI/MME adapter, codec list (LDAC, aptX Lossless, LC3…), Hallraum tier table (1,024 / 256-tap, Harman, diffuse-field; 1.9 / 1.1 / 0.8 / 0.6 ms), 720-direction HRTF set, Woodworth BDU, IR Assembler 2,048-tap buffer, Material LUT, 0.02 ms handoff, Ford lineage, Klangkerne Protocol QoS [IO], wH105 | Rule now: every V1 technology is written in unless superseded |
| 19 | Round 17 put "Kache yes" on families from the SKU pages, and PR 789 briefly removed it | [F] family pages state Kache only for Xeon and say Atom has none; per the coordinator, the hub, CPU pages and Kache Kore V2 README give Kache to every family except Atom | Fixed in PR 796 |
| 20 | Atom treated as a full Klangkerne + 2-cluster SoRT part | [SKU] every Atom SKU lists Klangkerne and "SoRT … ×2 … 12,288". [S] names "Core 500 · Laptop · Xeon 500" and "a handheld gets the same … just fewer rays". [F] the Atom family page does not name Klangkerne. | Agrees with the SKU pages; the family page is silent (open question) |
| 21 | Motion-to-ear "6.5 ms" kept as the tile figure | [T] 6.5 ms vs [S] 6.4 ms | V1 internal conflict, already logged |
| 22 | Hallraum profiles "from ZAM" | [T] "loaded from ZAM in under 0.2 ms", but Atom and Core i500 have no ZAM [F] | V1 internal conflict, already logged (#18) |
| 23 | Tiefton wording | [T] "Modal Correction" vs [SKU]/[Cat] "Physical-modeling resonance synthesis for spatial reverb" | V1 internal conflict, already logged |
| 24 | Smart Sound / HDA | [T] lists them as the LEGACY path; [SKU] "Yes" | V1 internal conflict, already logged |
| 25 | API and OS names | [T] "Sonica", "Alloy OS" vs [H] "Intel × B&O Sound API", "Eventide OS" | V1 internal conflict, already logged |
| 26 | Codec list | [T] Sonica list includes "LC3"; the [T] spec "Codec support" list does not | V1 internal conflict, newly noted |

---

## 3. V1 technology roster (must appear in V2 docs unless superseded)

| V1 technology | Source | In current V2 docs? |
|---|---|---|
| Klangkerne base die, Intel 14A-E, 18 mm², 2.1B transistors | T | yes |
| SoRT die, Intel 04A, 7.2 mm² (SoRT thread owns it) | T, S | referenced |
| Foveros 2.0 hybrid bond, ASSI 2.0, 0.4 µm, +38 µm | T, SKU | yes |
| Four power domains D1–D4 (82/22, 238/0, 54/0, 38/9 mW) | T | yes |
| 412 / 31 / 1.8 mW power states | T | yes |
| Mixer/DSP grid | T, SKU | renamed to Klang Cores (item 13) |
| FDN and convolution engines | T | yes |
| Tiefton: FEM bake, 48 modes, 288 B/zone, 48 biquads, 0.9 mW, 180 Hz crossover, 140–220 Hz blend at 24 dB/oct | T | partly; K19 supersedes without saying so |
| Hallraum: transducer inversion, HRTF convolution, codec bridge | T | yes |
| Hallraum tiers (1,024-tap / 256-tap / Harman / diffuse-field; 1.9 / 1.1 / 0.8 / 0.6 ms) | T | **missing from REPORT** |
| Signed transducer profiles (Sony, B&O, OPPO, Asus), 64–256 KB, OPPO networking tile BT/USB handshake | T, S | partly |
| HRTF set: 720 directions, 2 × 256-tap, 24-bit, 1.1 MB, bilinear interpolation over the nearest 4; photogrammetry delta; individualized slot | T, S | partly |
| Codec bridge: Atmos/DTS:X from the parametric domain | T, A | yes (K11 re-proposed it) |
| Dolby Atmos renderer in silicon (up to 7.1.4) | T | **K11 re-proposed** |
| DTS:X feature set (upmix, headphone virtualization, 32 objects, monitor, metadata) | T | **missing** |
| Beosonic 2D Sound Space (Warm / Energetic / Bright / Relaxed + custom) | T, H | **missing** |
| B&O Spatial Audio Engine (headphone crosstalk correction) | T | **missing** |
| B&O Acoustic Tuning (target curves, fatigue-reduction filters, multi-zone) | T | **missing** |
| Sonica hardware-direct API and its 8 features; Alloy OS; Windows adapter (WASAPI / DirectSound / MME) | T | partly |
| PCM 44.1–384 kHz, up to 32-bit; codecs PCM, AAC, FLAC, ALAC, LDAC, aptX Lossless, Opus, Vorbis, MP3 (+LC3) | T | **missing** |
| Analog: SNR >125 dB(A), THD+N <0.005%, DR 125 dB, <100 Ω line out, 200 mW @ 32 Ω | T | changed basis (item 11) |
| Latency: <10 ms end to end, 6.5 ms full RT, 2.9 ms raw, 0.02 ms handoff | T | partly |
| .ablx pipeline (250:1, 6-bit material id, 8 × 8-bit α, scattering, edge flags, 48→64 presets, 14–60 MB in bLLC) | T | partly |
| AcoustX native (listener.h / compat.h) | T, A | referenced |
| GNA 5.0 coupling (noise suppression, wake word, speaker ID, context; 45 mW active, <1 mW idle) | H, G | partly |
| Klangkerne Protocol QoS on the I/O tile (<1 ms) | IO | **missing** |
| Ford × B&O × Intel lineage | T | **missing** |
| wH105: Klangkerne in the headphone (04A DSP + 06E AON), driver-aware DSP, adaptive HRTF, IMU head tracking, Wi-Fi 7 direct | B | **missing** |

---

## 4. What happens next (not done until Francis or the coordinator says)
- V2 docs get every V1 technology in §3 written in, each marked Kept or "superseded by …".
- No new rounds.
