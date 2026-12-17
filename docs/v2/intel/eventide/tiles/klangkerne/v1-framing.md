# Klangkerne V1 framing (verbatim)

Source: `main` branch, read Dec 17 2026. Quotes are copied as written, including spelling and casing. Framing and exact words matter as much as specs.

## 0. V1 pages read (re-read in full Dec 17 20:47 UTC, Francis's read-V1-first rule)
- Read end to end: `Intel/Eventide/Tile/Klangkerne/index.html` (incl. chart scripts), `Intel/Eventide/Technology/Sonoral/index.html`, `Intel/Eventide/Technology/AcoustX/index.html`, `Intel/Eventide/Tile/GNA/index.html`.
- Read for every Klangkerne/SoRT/audio passage: `Intel/Eventide/index.html` (hub: Klangkerne, GNA, Sonoral, AcoustX cards), `Intel/Eventide/assets/tile-catalog.js` (klangkerne, sort), `Intel/Eventide/assets/tile-sizes.js`, `scripts/generate-eventide-skus.js` + `scripts/eventide-sku-model.js` (audio sections, SoRT clusters, hasZam), generated SKU pages (X9-599HKX, C5-555V checked), `scripts/eventide-glossary.js`, `Intel/Eventide/Technology/ThreadDirector/index.html`, `Intel/Eventide/Tile/IO/index.html`, `BangOlufsen/wH105/index.html`, `data/quotes.json`, `data/divisions.json`, homepage `index.html`.
- Overnight research used as reference only: tile-tech dossier 19, missing-tiles AUD1/AUD2/B6/XB6, v1-hub-tiles (AREA-AUDIT, RADIO-AUDIO-POWER, V1-FRAMING-QUOTES).

## 1. Tile page — `Intel/Eventide/Tile/Klangkerne/index.html`

### Header and hero
- Eyebrow: "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A"
- Name: "Klangkerne ™"
- Tagline: **"Ray traced. In silicon."**
- Lede: "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- Badges: "Intel × Bang & Olufsen" · "SoRT — Sound Ray Tracing" · "Foveros 2.0 · ASSI 2.0" · "Dolby Atmos" · "DTS:X" · "B&O Beosonic" · "Hallraum Output Stage" · "Tiefton Modal Correction" · "AcoustX Native" · "No External Codec"
- Hero stats: "18 mm² Base die · Intel 14A-E" · "7.2 mm² SoRT die · Intel 04A" · "+38 µm Stack height · Foveros 2.0" · "412 mW Peak combined power" · "31 mW Raw mode" · "1.8 mW Idle leakage"

### Architecture Overview
- Heading: "One tile. Two dies. Four power domains."
- "An 18 mm² Klangkerne base die on Intel 14A-E, and a 7.2 mm² SoRT ray-tracing die on Intel 04A, joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch. Total height added to the package: thirty-eight microns."
- "Klangkerne began as the codec that ended codecs — mixer, DSP grid, Beosonic tuning and analog output on one tile. The second generation stacks a dedicated acoustic ray tracer directly above it. SoRT walks the same BVH the GPU uses for light, carries an 8-octave-band payload per ray, and hands a parametric impulse response across the hybrid bond into Klangkerne's FDN and convolution engines. The output stage — Hallraum — then renders that field faithfully to whatever transducer is actually on your head."
- "Every subsystem sits in one of four independently gated power domains. Nothing shares a rail it doesn't need, and nothing wakes unless it is addressed."
- Diagram note: "Foveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch. The SoRT die (bronze) carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler; the base die carries the mixer/DSP grid, Tiefton resonator bank and the Hallraum output stage."
- Modes: "Full acoustic — 412 mW" · "Raw mode — 31 mW" · "Idle — 1.8 mW" · "All four domains ungated. Full ray-traced acoustics, binaural divergence, and Hallraum output."

### Signal Path
- Heading: "The shortest distance between app and ear."
- "Legacy PC audio crosses three to five component hops before a single sample leaves the machine. Klangkerne is one."
- Legacy chain: "App · DirectSound / WinAPI · OS Layer (~30–80ms) · Intel Smart Sound Tech · Intel HD Audio (HDA) Bus · External Codec (Realtek/Cirrus) · Analog Output" — "Total: 3–5 component hops, shared bus, vendor firmware stacks, external noise floor, audio latency hits 100ms+"
- Klangkerne chain: "App · Sonica™ Hardware-Direct API · Hardware-Direct (Alloy OS) · Klangkerne Tile · Analog Output" — "Total: Single hop, hardware-native latency, B&O-tuned signal path, sub-10ms end-to-end"
- "Windows mode: App → WinAPI / DirectSound → compatibility header → Klangkerne (same hardware, additional OS layer)"

### Bang & Olufsen's Contribution
- Heading: "Copenhagen tuning. Silicon fidelity."
- Beosonic 2D Sound Space: "B&O's proprietary audio EQ paradigm enabling spatial sound shaping across four acoustic axes: Warm, Energetic, Bright, and Relaxed — plus fully custom parameter control. Now exposed in hardware DSP."
- Spatial Audio Engine: "B&O's interaural crosstalk correction algorithm optimized for headphone reproduction. Reduces crosstalk artifacts and improves stereo imaging precision from ear-level positioning in real-world acoustics."
- Acoustic Tuning: "Frequency response target curves, fatigue-reduction DSP filters, and multi-zone audio routing developed by B&O's acoustic engineering team in Copenhagen. Signature B&O warmth meets precision."
- "The Ford × Bang & Olufsen × Intel Triangle": "Bang & Olufsen already ships Beosonic audio tuning in Ford vehicles — Mustang Mach-E and F-150 among others. … Klangkerne represents the next evolution of that partnership: moving proven automotive audio DSP and tuning philosophy directly into silicon on a consumer APU."

### Tiefton — Modal Correction
- Heading: "Rays above. Waves below."
- "Geometric acoustics fails below roughly 200 Hz in small rooms — wavelengths grow to room scale, and rays stop being an honest model of sound. Tiefton is the named architectural answer."
- "At bake time, an offline FEM solve runs per reverb zone and reduces each one to a modal LUT — up to 48 modes , each stored as frequency, Q, and per-band coupling gain. 288 bytes per zone. About four seconds of bake per zone on a Core 500 development machine."
- "At runtime, those modes drive 48 biquad resonators in Klangkerne's DSP grid, drawing 0.9 mW . The crossover to geometric ray tracing sits at 180 Hz , blended at 24 dB/oct across the 140–220 Hz region. Where the ray model fails, Klangkerne doesn't paper over the physics — it names the limit and builds for it: a debt, promoted to a subsystem."

### Acoustic Asset Pipeline (SoRT-side data, hosted on this page)
- Heading: "2.1 million triangles in. 8,400 out."
- ".ablx — an acoustic BLAS … 6-bit material index , per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient, and a diffraction-edge flag … 48 material presets … extendable to 64. A full scene lands at 14–60 MB , against 400 MB–1.2 GB for its graphics counterpart, and lives in shared bLLC beside it."

### Spatial Formats
- Heading: "Dolby Atmos & DTS:X. Rendered, not routed."
- "Klangkerne implements the full Atmos renderer in dedicated silicon, offloading the compute burden entirely from the CPU. The result: object-based spatial audio at cinema quality without CPU throttling, and with latency under 10ms — a massive improvement over software rendering (typically 50–150ms)."
- DTS:X list: "Dynamic height channel upmixing for stereo-to-immersive conversion · Headphone virtualization with custom HRTF profiles · Object audio passthrough (up to 32 discrete audio objects) · Real-time mix monitoring and object inspector · Full DTS:X creative metadata support"
- "Alloy OS also ships with a significantly enhanced Dolby Vision 2 implementation"

### Hallraum — Output Fidelity Stage
- Heading: "The field is computed. Hallraum makes it true."
- "Ray tracing in, DSP out. At ear-canal and pinna scale, sound is wave-dominated — so the output stage is not a second ray tracer. It is measured-transfer-function DSP: transducer inversion, HRTF convolution, and a codec bridge, applied to the field SoRT computed."
- "Hallraum knows what is on your head. First-party devices — Sony, Bang & Olufsen, OPPO, Asus — ship signed transducer profiles, handshaken over the OPPO networking tile's BT/USB negotiiation and loaded from ZAM in under 0.2 ms."
- Tiers: First-party full — "Full 1,024-tap FIR inversion + phase correction + individualized HRTF slot" — 1.9 ms · First-party legacy — "Magnitude-only 256-tap correction" — 1.1 ms · Third-party known — "Harman target curve fit" — 0.8 ms · Unknown — "Diffuse-field EQ only" — 0.6 ms
- "The HRTF stage ships a 720-direction set — 2 ears × 256-tap FIR at 24-bit, about 1.1 MB per profile — with bilinear interpolation between the nearest four directions. Photogrammetry personalization applies as a delta layer over the base set. And the codec bridge encodes Dolby Atmos and DTS:X objects directly from SoRT's parametric domain : no render-to-channels-then-reanalyze double loss."
- "The honest limit: a non-individualized HRTF is the realism ceiling. … That is why the individualized HRTF slot exists in the first-party tier."

### Sonica™ Audio Interface
- Heading: "Hardware-direct. By design."
- "Sonica™ is Intel and Bang & Olufsen's hardware-direct audio runtime … enabling sub-10ms latency audio I/O, spatial parameter control, and real-time DSP injection without any OS scheduling overhead or external codec intermediation. Spatial acoustics … enters through AcoustX , which Sonica hosts natively."
- Feature cards: Device Enumeration · Spatial Renderer Control · DSP Parameter Injection ("<1ms latency") · Low-Latency PCM Streams ("44.1kHz–384kHz/8–32-bit … zero-copy ring-buffer") · Compressed Audio Support ("AAC, FLAC, LDAC, aptX Lossless, LC3, and more") · Beosonic Parameter API · Hardware Attenuation Control ("0.1 dB granularity") · Multi-Zone Audio Routing
- Windows: "Sonica presents itself as a WinAPI-compatible audio driver with full WASAPI, DirectSound, and legacy MME support … zero OS scheduling intervention, zero external codec coloration."

### Measured
- Heading: "Four ways to trace a room. One draws 118 milliwatts."
- "Zero watts. By absence. A title that never links AcoustX never addresses the Traversal Engine. Its power domain never ungates — not switched off, simply never woken. There is no mode. Unaddressed silicon draws nothing but leakage: 1.8 mW."

### Latency Budget
- Heading: "6.5 milliseconds, accounted for."
- "Motion-to-ear, full ray-traced mode. Raw mode — for titles that never invoke SoRT — closes the same distance in 2.9 ms."
- Waterfall (page script): TLAS refit visibility 0.8 · TE/DU/BDU traversal 2.1 · IRA assembly 0.3 · Hybrid-bond handoff 0.02 · FDN/convolution 1.4 · Hallraum output 1.9 = 6.5 ms. Raw: Mixer/DSP path 1.0 · Hallraum output 1.9 = 2.9 ms.
- "The hybrid-bond handoff … is 0.02 ms. Foveros 2.0 at 0.4 µm pitch makes the two dies, for scheduling purposes, one."

### Full Specifications
- Heading: "Every number justified."
- Silicon & Stack: "Base die 18 mm² · Intel 14A-E 2.1B transistors" · "SoRT die 7.2 mm² · Intel 04A" · "Bond Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch" · "+38 µm" · "Power domains 4 — mixer/DSP · TE+DU · BDU+IRA · Hallraum" · 412 mW · 31 mW · 1.8 mW
- SoRT: TE "96M ray-steps/s 210 mW peak" · DU "2.4M UTD edge evaluations/s" · BDU "512 paths/frame forked 1.08× ray overhead" · IRA "8-frame history · 2,048-tap staging buffer" · "Ray budget (Core 500) 6,144 ray-paths per 128-sample block 2.67 ms deadline" · "Motion-to-ear latency 6.5 ms full-RT · 2.9 ms raw" · "Tiefton 48 biquad resonators · 0.9 mW crossover 180 Hz"
- Audio Engine — Klangkerne Base: "PCM sample rates 44.1kHz – 384kHz · up to 32-bit" · "Spatial audio formats Dolby Atmos (up to 7.1.4) · DTS:X object-based" · "Codec support PCM, AAC, FLAC, ALAC, LDAC, aptX Lossless, Opus, Vorbis, MP3" · "Signal-to-noise ratio >125 dB A-weighted · 1 kHz ref" · "Total harmonic distortion <0.005% THD+N @ 1kHz, −3dBFS" · "Dynamic range 125 dB (32-bit PCM)" · "End-to-end latency <10 ms hardware-direct · Alloy OS" · "Output impedance <100Ω line-level analog" · "Headphone drive 200mW @ 32Ω, both channels" · "Beosonic axes Warm / Energetic / Bright / Relaxed + custom matrix" · "Driver APIs Sonica™ native · AcoustX · WASAPI / DirectSound adapter"

### Designed For
- Heading: "Where it matters." Cards: Audiophile Playback ("vinyl simulation … signature B&O warmth") · Studio Monitoring ("zero external codec coloration") · Spatial Gaming Audio ("0.0% frame cost … no CPU tax, no GPU tax") · Video Production Monitoring ("Dolby Vision 2 + Atmos content audition")
- Footer: "Intel × Bang & Olufsen · Klangkerne™ · Eventide"

## 2. Hub — `Intel/Eventide/index.html` (Audio card)
- "Audio Engine · Intel × Bang & Olufsen · 14A-E"
- "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen"
- "The first fully vertically integrated audio stack on a consumer APU. Where every prior PC audio solution stacked Intel silicon → Realtek codec → WinAPI/DirectSound with multiplying latency at each handoff, the Klangkerne collapses that chain to a single in-package tile, co-engineered with Bang & Olufsen's acoustic DSP and tuning teams."
- "Built on Intel 14A-E, the Klangkerne implements the Intel × B&O Sound API — a purpose-built audio runtime exposing hardware-direct pathways to the Eventide OS, with WinAPI and DirectSound compatibility headers for Windows installations."
- Spec rows: "Architecture Vertically integrated — no external codec" · "Driver Stack Intel × B&O Sound API (native OS)" · "Compat. Headers WinAPI · DirectSound (Windows mode)" · "Key Design Goals Latency · Efficiency · Sound Excellence"
- GNA card: "The Klangkerne works in tight coupling with the GNA 5.0 … results fed directly to the Klangkerne for immediate audio response without CPU involvement." · "Coupling Direct hardware path to Klangkerne"
- Sonoral card: "SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile … 118mW for what costs a CPU 1.8W."

## 3. Tile catalog — `Intel/Eventide/assets/tile-catalog.js`
- codename "Audio DSP Base Die"; tagline **"The base of Eventide's audio stack — DSP first, ray tracing bonded on top."**
- "Klangkerne owns the full classical audio pipeline: mixing, the Tiefton resonator bank (physical-modeling resonance synthesis), and the Hallraum output stage (final transducer-matched rendering)."
- "SoRT … the two are physically stacked but function as independent tiles with independent specs."
- "Klangkerne also hosts the codec bridge and transducer inversion stage, applying measured-transfer-function DSP to whichever acoustic field it receives — from SoRT, from software, or from a static preset."

## 4. SKU pages (generator `scripts/generate-eventide-skus.js`, same on every SKU)
- "Klangkerne is the base die of Eventide's audio stack — an 18mm² DSP die carrying the mixer/DSP grid, the Tiefton resonator bank and the Hallraum output stage, co-engineered with Bang & Olufsen's acoustic engineering group in Copenhagen."
- Rows: "Mixer / DSP Grid — Multi-channel real-time mixing and effects DSP" · "Tiefton Resonator Bank — Physical-modeling resonance synthesis for spatial reverb" · "Hallraum Output Stage — Final transducer-matched rendering + codec bridge" · "Intel® Smart Sound Technology — Yes — accelerated by the GNA tile" · "Intel® High Definition Audio — Yes"
- Lithography row: "Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA"
- Model: SoRT clusters 1 (Core 500) / 2 (laptop class) / 4 (Xeon 500); the Klangkerne section does not scale by tier.

## 4b. Sonoral and AcoustX lines that bind Klangkerne
- Sonoral: "Five blocks. One deadline." — "an impulse-response update is due every 2.67 ms , and it is never allowed to be late."
- Sonoral: "the line turns amber at the hybrid-bond handoff — from there on, the parametric IR belongs to Klangkerne's FDN/convolution engines and the Hallraum output stage. That color seam is the architecture boundary."
- Sonoral: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- Sonoral resolver: "Ambisonic / HOA Encode … Emits scene-agnostic soundfield components for downstream mixers and the codec bridge without a render-to-channels detour."
- Sonoral resolver: Doppler is "mapped to a resample ratio" (the resampling itself is downstream).
- Sonoral memory: "HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth"; "Transducer profiles 64–256 KB , signed, loaded on device handshake"; "Material LUT … 64 entries × 8 bands × 16-bit = 8 KB".
- Sonoral debt 02: "Runtime refit covers transforms and visibility; it does not re-decimate."
- AcoustX: "acxSceneCommit(scene); /* IR lands within one audio block */"; "Absence of a caller is the power switch. Competitive titles that want the 2.9 ms raw path simply don't make the call."; listener.h adds "Codec bridge Atmos / DTS:X objects from the parametric domain", "Parametric reverb-zone hints".
- GNA: "The intelligence backbone of the Klangkerne audio stack"; pipeline "Microphone Array → GNA 5.0 → Klangkerne Audio Engine → Speakers / Headphones"; "Acoustic Context Awareness … tune processing parameters dynamically".

## 5. Other pages that use Klangkerne
- Thread Director: "audio on Klangkerne"; "Video call + notes … Klangkerne owns audio."
- GNA: "The intelligence backbone of the Klangkerne audio stack"; spec "Integration Klangkerne tile (direct coupling on uncore)".
- I/O tile: "Audio Streams (Klangkerne Protocol) Jitter-protected. Zero-dropout guarantee"; "Klangkerne QoS keeps audio latency locked at <1 ms".
- B&O wH105 headphones: "Intel Klangkerne™"; "Intelligence — Klangkerne™ Perf DSP node Intel 04A Efficiency node Intel 06E"; "Driver-Aware DSP — Klangkerne monitors thermal state and excursion of each driver in real time"; "Klangkerne neural voice isolation".
- Homepage B&O quote: "Klangkerne only earns its name if a twenty-year-old somewhere trusts it the way their grandmother trusted a record player." Spearhead remark: "Klangkerne is what happens when you finally give the ear the same dedicated silicon the eye already had."
- Divisions: "wH105 headphones, Klangkerne audio tile (SoRT, Hallraum, Tiefton subsystems)."
