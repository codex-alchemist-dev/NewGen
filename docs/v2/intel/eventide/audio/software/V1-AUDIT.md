# Sonoral™ and AcoustX™: V1 audit, verbatim

**Dec 18 2026.** Francis rejected every V2 proposal for now. This audit re-reads every V1 page that mentions Sonoral or AcoustX. Every V1 fact is quoted word for word from `origin/main`, with the page it comes from. Part C lists where the V2 work missed V1 or contradicted it. Part D checks that every V1 technology is written into V2, or names what replaces it.

## Pages read

| Ref | Page (repo path on `main`) | Mentions |
|---|---|---|
| **[S]** | `Intel/Eventide/Technology/Sonoral/index.html` | whole page |
| **[A]** | `Intel/Eventide/Technology/AcoustX/index.html` | whole page |
| **[K]** | `Intel/Eventide/Tile/Klangkerne/index.html` | whole page (host tile, Intel × Bang & Olufsen) |
| **[H]** | `Intel/Eventide/index.html` (hub) | Sonoral and AcoustX cards; Klangkerne and GNA 5.0 sections |
| **[G]** | `scripts/eventide-glossary.js` (line 20); the same entry appears in `tile-catalog.js` line 363 | glossary entry |
| **[T]** | `Intel/Eventide/assets/tile-catalog.js` (SoRT entry, lines 175–189) | tile card |
| **[M]** | `scripts/eventide-sku-model.js` (lines 387–392) | SoRT cluster rule |
| **[Q]** | `scripts/generate-eventide-skus.js` (lines 355–378, 635, 852) | SKU audio sections; *generated* |
| **[Q1]** | the 107 `Intel/Eventide/SKU/*/index.html` pages, sample `SKU/A3-533U` | generated output of [Q] |
| **[F]** | `Intel/Eventide/Family/{Atom500, AtomUltra500, Core500, CoreI500, CoreUltra500, CoreXeon500}` | **none of the six mentions audio, Klangkerne, SoRT, Sonoral or AcoustX** |
| [E] | `Intel/Eventide/GPU/Elementalist/index.html` line 307 | CSS comment only: "Sonoral-style plainly-stated design constraint note" (a style reference, not a fact) |
| [N] | `assets/nav.js`, `NAVIGATION.md`, `sitemap.xml` | nav entries only |

**Precedence (Francis, Dec 18):** "SKU pages were generated, so some of them didn't follow the intended thing. Follow the family page." By the same rule, the dedicated pages [S], [A], [K] and [H] outrank the generated text in [Q], [Q1] and the short catalog lines in [G] and [T].

---

## A. What V1 says Sonoral and AcoustX are

| Ref | Verbatim |
|---|---|
| [S] | "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide. The relationship is exactly the one you already know: AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine. Same architecture of trust, applied to sound." |
| [S] | Eyebrow "Intel Technology · Acoustic Compute"; badges "SoRT · Sound Ray Tracing", "AcoustX Conformant"; footer "Intel · Eventide · Sonoral™ Acoustic Compute" |
| [A] | Eyebrow "Open Industry Specification · v1.2"; "The open, royalty-free API for hardware acoustic ray tracing. AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it. Titles link one binary, target one header pair, and run on any conformant implementation. Intel's Sonoral™ is the first; the specification exists so it will not be the last." |
| [A] | "The layering you already trust: DirectX Raytracing defines the contract, RTX implements it. AcoustX defines source registration, traversal semantics, resolver behavior and IR delivery; each vendor supplies the machine underneath. A title written against acx.dll is written against all of them." |
| [A] | Footer "AcoustX Working Group · Specification v1.2" |
| [A] | Sonoral card: "Reference Implementation · Intel" · "The first conformant implementation: SoRT microarchitecture, the seven fixed resolvers, memory hierarchy, and the full benchmark methodology." |
| [H] | Sonoral: "Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile. Hardware BVH traversal, UTD diffraction and binaural rendering at 0.0% frame cost — 118mW for what costs a CPU 1.8W." |
| [H] | AcoustX: "The open, royalty-free acoustic ray-tracing API (acx.dll / libacx.so). listener.h for native listener-out rendering; compat.h recompiles Steam-Audio-era titles at 94% lower power. Sonoral is the first conformant implementation." |
| [K] | "Open Specification · AcoustX" · "The API the industry can keep" · "Royalty-free acoustic ray-tracing specification. listener.h for native listener-out rendering, compat.h for one-recompile migration of Steam-Audio-era titles. Sonoral is Intel's implementation." |
| [K] | "Sonoral™ · Intel's implementation · SoRT microarchitecture, fixed resolvers, memory hierarchy, deep benchmarks." · "AcoustX · The open specification" |
| [G] | "Sonoral": "Intel's audio ray-tracing platform brand — the software/driver layer that programs the SoRT die." |
| [T] | "Every acoustic block is computed at a hard 2.67ms real-time deadline (the Sonoral™ runtime's scheduling contract)" · "Programmed by the Sonoral™ runtime and marketed under the AcoustX™ platform brand alongside Klangkerne." |
| [Q] | "Sonoral™ Runtime": "The software/driver layer that programs the SoRT die — enforces the 2.67ms real-time acoustic block deadline and hands parametric impulse responses to Klangkerne." |
| [Q] | "AcoustX™ Platform": "Intel's acoustic ray-tracing platform brand, covering SoRT hardware and the Sonoral runtime together — the marketed name for Eventide's spatial audio stack." |
| [Q] | "Klangkerne, SoRT, Sonoral and AcoustX are trademarks used under the Eventide co-engineering program." |

The four dedicated pages ([S], [A], [K], [H]) agree with each other: **AcoustX is the open, royalty-free, vendor-neutral spec run by a Working Group. Sonoral is Intel's implementation of it**, covering silicon, firmware and driver. The glossary, the tile catalog and the generated SKU text describe it differently.

## B. Every V1 fact, by page

### B1. Sonoral page [S]

**Header stats**
- "Intel 04A · 7.2 mm²"
- "Foveros 2.0 on Klangkerne" (V1 audio pages spell it this way)
- "Core 500 · Laptop · Xeon 500"
- "96M ray-steps/s · Traversal Engine, per cluster"
- "2.67 ms · Audio-block deadline · 128 smp @ 48 kHz"
- "1–4 clusters · Feature-uniform · quantity-scaled"
- "118 mW · Benchmark scene, audio workload"

**"Five blocks. One deadline."**
- "an impulse-response update is due every 2.67 ms , and it is never allowed to be late. No shader cores, no occupancy games — every block exists because a closed-form acoustic quantity wanted silicon."

**Block table**

| Block | Function (verbatim) | Key metric (verbatim) |
|---|---|---|
| Traversal Engine TE | "BVH walk, ray-box / ray-tri intersect, 8-octave-band payload per ray, high-precision path length (the delay tap is the geometry)" | "96M ray-steps/s @ 210 mW peak" |
| Diffraction Unit DU | "UTD edge-diffraction coefficients per band; edges flagged at bake, evaluated only where flagged" | "2.4M edge evaluations/s" |
| Binaural Divergence Unit BDU | "Woodworth ITD, frequency-dependent ILD head shadow, creeping-wave LF shelf; forks direct + first-order early reflections only; head radius is a runtime parameter" | "512 paths/frame forked · 1.08× ray overhead" |
| IR Assembler IRA | "Delay-tap + per-band gain collection; temporal accumulation with exponential decay; dirty-flag flush on TLAS refit" | "8-frame history · 2,048-tap staging buffer" |
| Material LUT LUT | "Local SRAM — the only non-centralized data in the design" | "64 × 8 bands × 16-bit = 8 KB · 1-cycle" |

**Tier table**

| Tier | Clusters | Ray budget / audio block | Max concurrent sources |
|---|---|---|---|
| Core 500 | ×1 | 6,144 ray-paths | 64 |
| Laptop-class | ×2 | 12,288 ray-paths | 128 |
| Xeon 500 | ×4 | 24,576 ray-paths | 256 |

- "Scaling is feature-uniform and quantity-scaled : a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays. A title tuned against one tier behaves identically on every other. That determinism is the point."
- Pipeline figure: "Cyan is SoRT's domain; the line turns amber at the hybrid-bond handoff — from there on, the parametric IR belongs to Klangkerne's FDN/convolution engines and the Hallraum output stage. That color seam is the architecture boundary."

**"Seven resolvers. Zero shaders."**
- "Graphics needed programmable shading because surface appearance is open-ended. Acoustic propagation is not: every quantity below is closed-form or low-dimensional , which is precisely the argument for casting it as fixed-function silicon. Per core, per ray, per block — these run in lockstep with traversal."
- Distance Attenuation: "Spherical spreading (1/r) plus ISO 9613 per-band atmospheric absorption, held in ROM. Two table lookups and a multiply — there is nothing to program, so nothing programmable was built."
- Doppler: "The TE already computes high-precision path length per frame; Doppler is its time derivative mapped to a resample ratio. One subtraction, one divide — the resolver is nearly free because the traversal payload was designed for it."
- Material Coefficient Fetch: "6-bit material index into the local 8 KB LUT: 8 absorption bands × 16-bit, single-cycle. Sits inside the innermost intersection loop, which is why it is the one deliberately local memory in the design."
- UTD Edge Diffraction: "The Uniform Theory of Diffraction reduces an edge to a closed-form coefficient per band, given geometry the bake already flagged. Low-dimensional inputs, deterministic output — a textbook fixed-function candidate, and the feature software ray tracers habitually fake."
- Woodworth ITD / Head-Shadow ILD: "Interaural time from the Woodworth model, level from a frequency-dependent head-shadow fit, plus a creeping-wave LF shelf. Head radius is a runtime parameter, not a bake constant. Feeds the BDU's per-ear fork."
- Source Directivity: "Spherical-harmonic cardioid-family polar patterns evaluated per band. A handful of SH coefficients per source covers loudspeakers, voices and engines — low-dimensional by construction."
- Ambisonic / HOA Encode: "Direction to spherical-harmonic weights: a fixed matrix multiply. Emits scene-agnostic soundfield components for downstream mixers and the codec bridge without a render-to-channels detour."

**"One cache. One exception."**
- "SoRT owns almost no memory. The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth. The design duplicates nothing — except one 8 KB table, on purpose."
- "The Material Coefficient LUT is the single deliberately local structure: it sits inside the intersection loop, where a 9 ns bLLC round-trip would cost ~22 potential ray-steps per fetch at TE rates. Latency merit earned its 8 KB of SRAM; nothing else made that case."
- Acoustic BLAS: "14–60 MB/scene — versus 400 MB–1.2 GB for the graphics BLAS of the same scene (typical decimation 2.1M tris → 8,400-tri proxy, 250:1)"
- bLLC (Kache Kore): "Shared with CPU/GPU; up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns"
- Material LUT: "Local SRAM · 0.4 ns (1-cycle) · 64 entries × 8 bands × 16-bit = 8 KB"
- HRTF set: "720 directions × 2 ears × 256-tap FIR @ 24-bit ≈ 1.1 MB/profile · ZAM load <0.2 ms"
- Transducer profiles: "64–256 KB , signed, loaded on device handshake"

**Deep benchmarks.** "Reference scene: 64 sources × 32 rays × 3 bounces , 48 kHz / 128-sample blocks, identical acoustic content on all four paths."

| | CPU software | GPU compute | GPU RTU-shared | SoRT |
|---|---|---|---|---|
| Power (audio workload) | 1,840 mW | 1,120 mW | 640 mW | 118 mW |
| Motion-to-ear latency | 62 ms | 41 ms | 18 ms | 6.4 ms |
| Frame-render impact | −4.1% fps | −7.8% fps | −11.2% fps | 0.0% |
| Diffraction fidelity | none / faked | none | none | full UTD |
| Max sources @ deadline | 24 | 48 | 96 | 64 / 128 / 256 by tier |

- Methodology: "All four paths consume the same .ablx acoustic BLAS and the same source set. CPU software is a SIMD-optimized geometric tracer on 4 P-cores; GPU compute runs the same kernel via compute queues; RTU-shared time-slices the Druid GPU's RTU4 ray units between frame rendering and audio batches; SoRT is a single Core 500 cluster. Power figures are the marginal draw attributable to the audio workload, measured at the package rails over a 10-minute traversal-heavy loop. Latency is motion event to transducer drive signal, including output-stage cost on the identical Hallraum path."
- "The scheduling-domain argument": "Audio deadlines and render deadlines are different clocks. A frame is due every 8–16 ms and may slip a frame under load; an audio block is due every 2.67 ms and a miss is an audible glitch, not a dropped frame. Any shared-hardware scheme must arbitrate between these domains — and under combined load, one of them loses. SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- "Counterargument, kept on record": "On dual-GPU systems — an Elementalist dGPU rendering while the Druid iGPU idles — the idle GPU's RTU4 units could absorb the acoustic workload at zero frame cost, and the 640 mW figure would drop meaningfully. We ran it; it works. It ships nowhere. Two reasons: deterministic cross-tier behavior — a feature that exists only when a second GPU is present is a feature titles cannot depend on, and the handhelds that need acoustic offload most are exactly the single-GPU machines it abandons; and clock-domain mismatch — the iGPU's power-management ramps are tuned for burst rendering, not a hard 2.67 ms heartbeat, and holding it awake at audio cadence erases most of the power win. The dedicated block is smaller, always present, and always the same."

**Design debts.** "Every architecture carries debts. These are Sonoral's, stated plainly — with what we did about each."
- 01 "Geometric acoustics fails below ~200 Hz": "In small rooms, sub-200 Hz wavelengths reach room scale and standing-wave modes dominate — no ray count fixes a wrong physical model. The answer is architectural, not incremental: Tiefton , Klangkerne's FEM-baked modal-correction subsystem, owns everything below the 180 Hz crossover. SoRT does not pretend to trace where rays are not physics."
- 02 "The acoustic BLAS is a bake-time cost": "Decimation, material assignment and edge flagging run offline in the NewGen bake tool — roughly 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine, plus the proxy build itself. Fully dynamic geometry (destruction beyond TLAS refit granularity) inherits stale acoustic proxies until the next bake. Runtime refit covers transforms and visibility; it does not re-decimate."
- 03 "The HRTF individualization ceiling": "With a generic 720-direction HRTF set, front/back confusion remains the realism ceiling — a property of human hearing, not of the silicon. The hardware renders its transfer function faithfully; the function worth rendering is per-human. Photogrammetry personalization (a delta layer over the base set, first-party tier) is the mitigation, not a cure."

### B2. AcoustX page [A]

- Badges: "Open Specification" · "acx.dll / libacx.so" · "Royalty-free" · "acoustx/listener.h" · "acoustx/compat.h"
- "Two headers. One contract.": "acoustx/listener.h is the native surface: listener-out rendering, where the implementation traces, assembles the impulse response, and delivers ear-ready audio. acoustx/compat.h is the migration shim: source-out semantics matching the Steam-Audio-era model, where the title still owns its mix and the hardware accelerates what it can. Both link the same binary. Both hit the same Traversal Engine."

**Feature matrix**

| Capability (verbatim) | listener.h | compat.h |
|---|---|---|
| "Hardware BVH traversal TE — 8-band ray payloads, path-length delay taps" | ✓ | ✓ |
| "Distance / air absorption & Doppler resolvers" | ✓ | ✓ |
| "Material coefficient fetch .ablx 48-preset library" | ✓ | ✓ |
| "Hardware UTD edge diffraction DU" | ✓ | — |
| "Binaural divergence BDU — Woodworth ITD / head-shadow ILD per-ear fork" | ✓ | — |
| "Codec bridge Atmos / DTS:X objects from the parametric domain" | ✓ | — |
| "Occlusion query callbacks" | ✓ | — |
| "Parametric reverb-zone hints" | ✓ | — |

- "The split is principled, not promotional: everything listener-only exists downstream of the impulse response — and in the source-out model, the title, not the implementation, owns that stage. The moment an engine hands over the listener, the rest of the pipeline lights up."

**V1 code samples (C11, links acx.dll / libacx.so).** These are the v1.2 API names:
- listener.h: `acxSceneCreate(ACX_SCENE_FROM_TLAS)`, `acxListenerCreate(scene, &(acxListenerDesc){ .headRadiusM = 0.0875f /* BDU runtime parameter */, .hrtfProfile = ACX_HRTF_DEVICE_DEFAULT })`, `acxSourceRegister(scene, &(acxSourceDesc){ .position, .directivity = ACX_DIRECTIVITY_CARDIOID_SH, .bands = ACX_BANDS_OCTAVE_8 })`, `acxSourceSetPosition`, `acxListenerSetPose`, `acxSceneCommit(scene); /* IR lands within one audio block */`
- compat.h: `acxCompatInit(NULL)`, `acxCompatAddSource(ctx, &(acxCompatSourceDesc){ .position, .falloff = ACX_COMPAT_FALLOFF_INVERSE, .occlusion = ACX_COMPAT_OCCLUSION_RAYCAST })`, `acxCompatSetSourcePos`, `acxCompatSetListener`, `acxCompatProcess(ctx, inBufs, outBufs, frames)`. The comment reads "source-out: the title mixes. Hardware traversal, distance, air absorption and materials are already in the buffers."

**"Recompile first. Believe later."** "AcoustX was specified so that adoption never requires an audio-engine rewrite. The path is a cascade, and every stage ships."
- 01 "Recompile against compat.h": "The shim mirrors source-out middleware semantics — sources, a listener, per-source processed buffers. For a Steam-Audio-era title this is a header swap and a link change, not a redesign. Raycast occlusion and falloff calls map one-to-one."
- 02 "Ship it": "Identical audible output to the software path at 94% lower power — traversal, distance resolution and material filtering have left the CPU. No new content, no new bake, no gameplay risk. This is the stage most catalogs stay at, and that is fine."
- 03 "Adopt listener.h per feature": "Native adoption is not all-or-nothing. Hand over the listener for cutscenes first; enable UTD diffraction on the levels that were baked for it; light up the codec bridge when the Atmos mix is ready. Both headers coexist in one process against one scene."
- 04 "Full native": "Listener-out end to end: hardware UTD, binaural divergence, occlusion callbacks, reverb-zone hints, objects encoded straight from the parametric domain. +9% power over compat — the entire physical acoustics feature set for nine percent."
- "Zero watts, from the API's side of the fence": "There is no "AcoustX off" setting, because none is needed: a title that never links acx.dll never issues a source registration, the driver never maps the queues, and the traversal silicon's power domain never ungates . Absence of a caller is the power switch. Competitive titles that want the 2.9 ms raw path simply don't make the call."

**"Compat vs. native, measured."** "The same content ported both ways through the same implementation (Sonoral, Core 500 tier). This comparison is a property of the API split, not of any one vendor's silicon — which is why it lives on this page."

| Path | Audible result | Power vs. software baseline | Feature ceiling |
|---|---|---|---|
| Software baseline (middleware, CPU) | Reference mix | 100% | Faked diffraction, per-source occlusion rays |
| compat.h (source-out shim) | Matches software output | −94% | Hardware traversal, distance, materials |
| listener.h (native listener-out) | Full physical acoustics | −94%, then +9% over compat | + UTD diffraction, binaural divergence, codec bridge |

- "Read the second row twice: the shim isn't a degraded mode, it's the same output for a twentieth of the power . The native premium buys physics the software path never had at any power."

### B3. Klangkerne page [K] (host tile; owned by the Klangkerne thread, quoted for what touches Sonoral and AcoustX)

- "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A" · "Ray traced. In silicon."
- "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- Badges: "Intel × Bang & Olufsen" · "SoRT — Sound Ray Tracing" · "Foveros 2.0 · ASSI 2.0" · "Dolby Atmos" · "DTS:X" · "B&O Beosonic" · "Hallraum Output Stage" · "Tiefton Modal Correction" · "AcoustX Native" · "No External Codec"
- Stats: "18 mm² Base die · Intel 14A-E" · "7.2 mm² SoRT die · Intel 04A" · "+38 µm Stack height · Foveros 2.0" · "412 mW Peak combined power" · "31 mW Raw mode" · "1.8 mW Idle leakage"
- "SoRT walks the same BVH the GPU uses for light, carries an 8-octave-band payload per ray, and hands a parametric impulse response across the hybrid bond into Klangkerne's FDN and convolution engines."
- Power domains: "4 — mixer/DSP · TE+DU · BDU+IRA · Hallraum"
- Direct path: "App → Sonica™ Hardware-Direct API → Hardware-Direct (Alloy OS) → Klangkerne Tile → Analog Output" · "Windows mode: App → WinAPI / DirectSound → compatibility header → Klangkerne (same hardware, additional OS layer)"
- B&O: "Beosonic 2D Sound Space … Warm, Energetic, Bright, and Relaxed" · "Spatial Audio Engine: B&O's interaural crosstalk correction algorithm optimized for headphone reproduction" · "Acoustic Tuning … developed by B&O's acoustic engineering team in Copenhagen" · "The Ford × Bang & Olufsen × Intel Triangle"
- Tiefton: "an offline FEM solve runs per reverb zone and reduces each one to a modal LUT — up to 48 modes , each stored as frequency, Q, and per-band coupling gain. 288 bytes per zone. About four seconds of bake per zone on a Core 500 development machine." · "48 biquad resonators … 0.9 mW . The crossover to geometric ray tracing sits at 180 Hz , blended at 24 dB/oct across the 140–220 Hz region."
- Asset pipeline: "The NewGen bake tool decimates the graphics mesh 250:1 into an acoustic proxy, flags every diffracting edge, and encodes materials the way a wavefront actually meets them." · "The bake emits .ablx — an acoustic BLAS the Traversal Engine walks directly. Each surface carries a 6-bit material index , per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient, and a diffraction-edge flag set wherever the Diffraction Unit should evaluate UTD coefficients at runtime. A standard library ships 48 material presets — concrete, glass, carpet, foliage, the human body — extendable to 64. A full scene lands at 14–60 MB , against 400 MB–1.2 GB for its graphics counterpart, and lives in shared bLLC beside it." · demo "Concrete · Material ID 0x02 · scattering s = 0.12"
- Formats: "Klangkerne implements the full Atmos renderer in dedicated silicon" · DTS:X "Headphone virtualization with custom HRTF profiles" · "Object audio passthrough (up to 32 discrete audio objects)" · spec "Dolby Atmos (up to 7.1.4) · DTS:X object-based"
- Hallraum: "First-party devices — Sony, Bang & Olufsen, OPPO, Asus — ship signed transducer profiles, handshaken over the OPPO networking tile's BT/USB negotiiation and loaded from ZAM in under 0.2 ms." The tiers are: First-party full "Full 1,024-tap FIR inversion + phase correction + individualized HRTF slot" 1.9 ms; First-party legacy "Magnitude-only 256-tap correction" 1.1 ms; Third-party known "Harman target curve fit" 0.8 ms; Unknown "Diffuse-field EQ only" 0.6 ms.
- "The HRTF stage ships a 720-direction set — 2 ears × 256-tap FIR at 24-bit, about 1.1 MB per profile — with bilinear interpolation between the nearest four directions. Photogrammetry personalization applies as a delta layer over the base set. And the codec bridge encodes Dolby Atmos and DTS:X objects directly from SoRT's parametric domain : no render-to-channels-then-reanalyze double loss."
- "That is why the individualized HRTF slot exists in the first-party tier."
- Sonica: "Sonica™ is Intel and Bang & Olufsen's hardware-direct audio runtime … Spatial acoustics — ray-traced propagation, occlusion, binaural divergence — enters through AcoustX , which Sonica hosts natively."
- "Zero watts. By absence.": "A title that never links AcoustX never addresses the Traversal Engine. Its power domain never ungates — not switched off, simply never woken. There is no mode. Unaddressed silicon draws nothing but leakage: 1.8 mW."
- Latency: "6.5 milliseconds, accounted for." · "Raw mode — for titles that never invoke SoRT — closes the same distance in 2.9 ms." · "The hybrid-bond handoff … is 0.02 ms."
- Specs: "Ray budget (Core 500) 6,144 ray-paths per 128-sample block 2.67 ms deadline" · "Motion-to-ear latency 6.5 ms full-RT · 2.9 ms raw" · "Driver APIs: Sonica™ native · AcoustX · WASAPI / DirectSound adapter"
- Use case: "Spatial Gaming Audio: Ray-traced propagation, hardware UTD diffraction and binaural rendering at 0.0% frame cost. Atmos and DTS:X objects encoded directly from the parametric domain — no CPU tax, no GPU tax."

### B4. Hub [H]

- The Sonoral and AcoustX cards are quoted in Part A.
- Klangkerne: "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen" · "the Klangkerne implements the Intel × B&O Sound API — a purpose-built audio runtime exposing hardware-direct pathways to the Eventide OS, with WinAPI and DirectSound compatibility headers for Windows installations." · "Driver Stack: Intel × B&O Sound API (native OS)"
- GNA 5.0: "The Klangkerne works in tight coupling with the GNA 5.0 to deliver a completely hardware-offloaded audio intelligence pipeline."

### B5. Generated and short sources [T], [M], [Q], [Q1]

- [T]: "the world's first shipping consumer sound-ray-tracing silicon" · "roughly 118mW typical — versus 1.8W+ for a CPU-software approximation of the same field."
- [M]: "SoRT (Tile/Klangkerne + Technology/Sonoral): fixed-function cluster count and ray budget scale by tier class — "Core 500" tiers run 1 cluster, "Laptop-class" (Core i-/Ultra-) run 2, "Xeon 500" runs 4." The code is `tier.line === "C" ? 1 : tier.line === "X" ? 4 : 2`, so **Atom falls into the 2-cluster branch**. That gives Atom more SoRT than Core 500.
- [Q]: "Material LUT (per cluster): 64 × 8 bands × 16-bit SRAM · 1-cycle access" (this is 1 KB, while [S] says 8 KB) · "Programmed By: Sonoral™ runtime, under the AcoustX™ platform brand"
- [Q1] A3-533U: "Klangkerne (Audio DSP Base Die)" in its tile list · "SoRT Clusters ×2" · "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line"

### B6. Family pages [F]

- Atom 500: "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory — no ZAM, no DDR6"
- Atom Ultra 500: "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory, higher capacity than Atom 500"
- Core 500: "Z-Angle Memory (ZAM), on-package, fanless"
- **None of the six family pages lists Klangkerne, SoRT or any audio tile.** The only places V1 says Atom carries SoRT are the generated SKU pages. The [S] tier table names only Core 500, Laptop-class and Xeon 500.

---

## C. Where the V2 work missed V1 or contradicted it

**Fixed in the docs (Dec 18):** C4 (the ear-photo HRTF is now credited as V1's photogrammetry personalization, in the first-party tier), C8/C9 (the invented V1 values were replaced with V1 quotes in sonoral-model.md), C14 (B&O lineage added to README.md and v1-framing.md), C13 (Sonica wording). Bands: V1's 8 octave bands stand. Still open for Francis: C1 roles and C15 Atom.

| # | V2 doc says | V1 says | Kind |
|---|---|---|---|
| C1 | Sonoral = "the open-source sound ray-tracing **model**"; AcoustX = "Intel's **driver and API**. Intel owns it" (README, open-items Q1 default "Intel owns the name, the spec and the badge … Intel chairs the working group") | [S] [A] [K] [H]: AcoustX is "the open specification", "Open Industry Specification · v1.2", "AcoustX Working Group", vendor-neutral ("so it will not be the last"). Sonoral is "Intel's implementation … the silicon, firmware and driver stack", "the vendor implementation", "DXR is the spec; RTX is the machine". | **Contradiction (roles inverted).** I followed Francis's chat description plus the glossary. This is Francis's call; both sides are quoted in E1, with no recommendation. |
| C2 | v1-framing: "Docs follow the glossary + Francis" | The glossary [G], the tile catalog [T] and the SKU card [Q] are short or generated; [Q] even calls AcoustX "Intel's … platform brand, covering SoRT hardware and the Sonoral runtime". | **Wrong source ranking.** I chose the generated text over the dedicated pages. |
| C3 | All hardware was stripped out of the Sonoral docs | [S] *is* the SoRT microarchitecture page: blocks, tiers, memory, benchmarks, debts. | **Missed V1 content.** Francis's new rule says V1 technologies must be written in. Part D now lists every one of them with an owner. |
| C4 | H10 / X38 "Personal HRTF from ear photos" pitched as a new big idea | [S] debt 03 and [K]: "Photogrammetry personalization (a delta layer over the base set, first-party tier)" · "individualized HRTF slot in the first-party tier" | **Re-proposed V1 content.** heights.md quoted debt 03 but still counted it as new. |
| C5 | X17: SOFA personal HRTF import "open to all titles" | [K]: the individualized HRTF slot sits in the first-party tier | **Contradiction** (it removes V1's first-party gating) |
| C6 | H6 Fair Hearing and M8 Tier-Invariant pitched as new ideas | [S]: "A title tuned against one tier behaves identically on every other. That determinism is the point." | **Partly re-proposed.** Only bit-exactness and a hash proof go beyond V1. |
| C7 | M14 Fork-to-Field "option: the title can take the HOA field" | [S] HOA: "Emits scene-agnostic soundfield components for downstream mixers and the codec bridge" | **Partly re-proposed** |
| C8 | sonoral-model V1 column: "Diffraction: UTD, first order" | [S] never says first order. Only the BDU fork is "direct + first-order early reflections only". | **Invented V1 value** |
| C9 | V1 column: "Listeners per scene: 1" · "Delay-tap resolution: sample" · "Big scenes: whole scene loaded" | V1 says none of these. [S] says "high-precision path length (the delay tap is the geometry)". | **Invented V1 values** |
| C10 | Material table: "86 library" materials (X12, heights, header `ACX_MATERIAL_LIBRARY_COUNT 86`) | [A] ".ablx 48-preset library"; [K] "48 material presets … extendable to 64" | **Missed.** The 48 → 86 change never cited V1's 48. The 128 × 16 table stands because Francis chose 8 KB, but the library count is a separate, rejected proposal. |
| C11 | `.ablx` V2 "keeps every V1 field" with a 7-bit index and 16 bands | [K]: "6-bit material index , per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient, and a diffraction-edge flag" | **Under-documented.** V1's byte layout is never quoted. The 8-bit α in the file versus the 16-bit LUT is not addressed. |
| C12 | X13 / X24: codec bridge "up to 128 objects" | [K]: DTS:X "Object audio passthrough (up to 32 discrete audio objects)"; Atmos "up to 7.1.4" | **Contradiction not raised** |
| C13 | open-items Q7: "Sonica stacks on AcoustX" | [K]: "enters through AcoustX , which Sonica hosts natively" (acoustx-driver.md gets this right) | **Wording reversed** in open-items |
| C14 | Lineage: the software docs never mention Bang & Olufsen, Beosonic, the Intel × B&O Sound API, Alloy OS (except one driver-diagram line), the Sony / B&O / OPPO / Asus signed transducer profiles, the Ford × B&O × Intel triangle, or the DXR / RTX framing | [K] [H] [S] [A] all carry them | **Missed partner lineage** |
| C15 | "Atom through X9" (Fair Hearing); the Tier-Invariant budget pinned to Atom as "the lowest tier"; Atom SoRT quantities | [S] tiers are Core 500, Laptop-class and Xeon 500 only. "SoRT is a single Core 500 cluster" in the benchmark. The family pages do not list SoRT or Klangkerne on Atom. Generated [M] gives Atom ×2, more than Core 500. | **Unverified premise.** Whether Atom carries SoRT at all comes only from generated pages. |
| C16 | M12 portal openness / H7 Live Bake "answers V1 Design Debt 02" | [S] debt 02: "Runtime refit covers transforms and visibility; it does not re-decimate." | Changes a debt V1 states plainly. Allowed only as an addition, and Francis decides. |
| C17 | X2 `blockSamples` 64 opt-in | [S] "2.67 ms · Audio-block deadline · 128 smp @ 48 kHz" | V1 fixed this value (SoRT already holds 2.67 ms as the default) |
| C18 | Fit-from-Sweep: "below ~250 Hz low-confidence" | [S] "fails below ~200 Hz"; [K] Tiefton crossover "180 Hz", blend "140–220 Hz" | **Inconsistent threshold.** It should follow V1's 180 Hz / 140–220 Hz. |
| C19 | acoustx-driver CTS: "There are 13 families", then 15 are listed | — | Internal error |
| C20 | Not written in: V1's 9-row feature matrix, the 4-stage migration cascade text (only "X8 unchanged"), the −94% / +9% API benchmark, the v1.2 call names, HRTF bilinear interpolation over the nearest four directions, the transducer-profile tiers, and the scheduling-domain argument with its dual-GPU counterargument | [A] [S] [K] | **V1 technology missing from V2 docs** (Part D) |
| C21 | v1-framing quoted only parts of [S] and [A], and quoted [G], [T] and one SKU page | — | **Audit was partial.** This file replaces it. |

---

## D. Every V1 technology and where V2 stands

A V1 technology remains in V2 unless V2 explicitly supersedes it. "Rejected" means the V2 proposal was rejected, so the V1 entry stands as written. Hardware rows belong to the SoRT thread, and their V1 values are written here so the software docs no longer leave them out.

| V1 technology (source) | V1 value | Owner | V2 status |
|---|---|---|---|
| AcoustX open specification [A] | "Open Industry Specification · v1.2", royalty-free, Working Group | AcoustX | **Stands as V1** (the V2 ownership change in C1 is rejected) |
| Sonoral = Intel's implementation [S] | "silicon, firmware and driver stack" | Sonoral | **Stands as V1** (V2 "open-source model" is rejected; awaiting Francis, C1) |
| acx.dll / libacx.so, C11 [A] | one binary | AcoustX | Stands |
| listener.h, listener-out [A] | native surface | AcoustX | Stands |
| compat.h, source-out shim [A] | Steam-Audio-era semantics | AcoustX | Stands (M18 transmission rejected) |
| Feature matrix, 8 rows [A] | see B2 | AcoustX | Stands |
| v1.2 calls [A] | see B2 | AcoustX | Stands (v1.3 additions X1–X39 rejected) |
| `ACX_BANDS_OCTAVE_8` [A] | 8 octave bands | AcoustX | **Stands: V1's 8 octave bands hold for `.ablx`, the API and the IR** (coordinator, Dec 18) |
| Migration cascade [A] | 01 recompile → 02 ship → 03 per feature → 04 full native | AcoustX | Stands |
| API benchmark [A] | −94% compat; +9% native | AcoustX | Stands |
| Zero watts by absence [A] [K] | no "AcoustX off"; 1.8 mW leakage | AcoustX / Klangkerne | Stands |
| Raw path [A] [K] | 2.9 ms | Klangkerne | Stands |
| Codec bridge [A] [K] | Atmos (up to 7.1.4) / DTS:X (32 objects) from the parametric domain | AcoustX / Klangkerne | Stands (128 objects rejected) |
| Occlusion query callbacks [A] | listener.h only | AcoustX | Stands (X26 batching rejected) |
| Parametric reverb-zone hints [A] | listener.h only | AcoustX | Stands (X25 rejected) |
| AcoustX Conformant badge [S] | badge | AcoustX | Stands (CTS 1.3 families rejected) |
| Seven fixed resolvers [S] | Distance + ISO 9613 ROM, Doppler, Material Fetch, UTD, Woodworth ITD / ILD + LF shelf, SH directivity, HOA encode | Sonoral | Stands |
| Head radius runtime parameter [S] [A] | `.headRadiusM = 0.0875f` | Sonoral | Stands |
| SoRT die [S] [K] | Intel 04A · 7.2 mm² · Foveros 2.0 hybrid bond on Klangkerne, 0.4 µm pitch, +38 µm | SoRT | Stands (node locked) |
| Traversal Engine [S] | 96M ray-steps/s @ 210 mW peak; 8-octave payload; path-length delay tap | SoRT | Stands |
| Diffraction Unit [S] | 2.4M edge evaluations/s; only where flagged | SoRT | Stands |
| Binaural Divergence Unit [S] | 512 paths/frame; 1.08×; direct + first-order only | SoRT | Stands |
| IR Assembler [S] | 8-frame history; 2,048-tap staging; dirty-flag flush on TLAS refit | SoRT | Stands (8,192 taps rejected) |
| Material LUT [S] | "64 × 8 bands × 16-bit = 8 KB · 1-cycle" (the arithmetic gives 1 KB) | SoRT | **Superseded by Francis's choice: 8 KB = 128 entries × 16 half-octave bands × 32 b, 32 custom slots per game** (`../sort/round-10-lut.md`) |
| 6-bit material index [S] [K] | 6 bits | SoRT / bake | Follows the LUT: 128 entries need 7 bits (consequence of Francis's choice, to confirm) |
| Tiers [S] | Core 500 ×1 / 6,144 / 64 · Laptop-class ×2 / 12,288 / 128 · Xeon 500 ×4 / 24,576 / 256 | SoRT | Stands (Atom: not in V1's table, see C15) |
| Feature-uniform, quantity-scaled [S] | "behaves identically on every other" | Sonoral | Stands |
| 2.67 ms deadline [S] | 128 smp @ 48 kHz | SoRT / Sonoral | Stands |
| Memory hierarchy [S] | BLAS in bLLC (Kache Kore) 9 ns; HRTF, profiles and IR history via memory controller + ZAM; only local structure is the LUT | SoRT | Stands for Kache tiers. Atom has no Kache or ZAM ([F]); SoRT owns that case. |
| Acoustic BLAS size [S] | 14–60 MB; 250:1 | Sonoral bake | Stands (6.1–26 MB rejected) |
| HRTF set [S] [K] | 720 dirs × 2 × 256-tap @ 24-bit ≈ 1.1 MB; bilinear over the nearest 4 | Klangkerne | Stands |
| Photogrammetry personalization [S] [K] | delta layer, first-party tier, individualized HRTF slot | Klangkerne / AcoustX | Stands (X38 rejected as a duplicate, C4) |
| Transducer profiles [S] [K] | 64–256 KB signed; Sony / B&O / OPPO / Asus; 4 tiers 1.9 / 1.1 / 0.8 / 0.6 ms | Klangkerne | Stands |
| Benchmark table [S] | 1,840 / 1,120 / 640 / 118 mW; 62 / 41 / 18 / 6.4 ms; fps impacts; 24 / 48 / 96 / by tier | SoRT | Stands |
| Scheduling-domain argument [S] | "SoRT never arbitrates" | SoRT | Stands |
| Dual-GPU counterargument [S] | "We ran it; it works. It ships nowhere." | SoRT | Stands |
| Debt 01 + Tiefton [S] [K] | < 180 Hz crossover; 140–220 Hz blend; 48 modes; 288 B/zone; ~4 s/zone | Klangkerne | Stands |
| Debt 02, bake-time BLAS [S] | NewGen bake tool; stale proxies; refit does not re-decimate | Sonoral bake | Stands (portal openness and Live Bake rejected) |
| Debt 03, HRTF ceiling [S] | generic front/back confusion | Klangkerne | Stands |
| .ablx [K] | 6-bit index; 8 × 8-bit α; 8-bit scattering; edge flag; 48 presets extendable to 64 | Sonoral bake | Stands (.ablx V2 rejected) |
| Sonica hosts AcoustX [K] | "enters through AcoustX , which Sonica hosts natively" | Klangkerne | Stands |
| Intel × B&O Sound API, Alloy OS [H] [K] | native OS driver stack; WinAPI / DirectSound headers | Klangkerne | Stands |
| B&O lineage [K] [H] | Copenhagen co-engineering; Beosonic; Ford × B&O × Intel triangle | Klangkerne | Stands |

## E. Open for Francis (through the coordinator)

1. **C1, roles (Francis's call, no recommendation).**
   - V1 Sonoral page: "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide. … AcoustX is the open specification, Sonoral is the vendor implementation."
   - V1 AcoustX page: "Open Industry Specification · v1.2" · "The open, royalty-free API for hardware acoustic ray tracing." · "AcoustX Working Group · Specification v1.2"
   - Francis, Dec 18: "Sonoral and AcoustX can be a combined thread, but that's because they're just the open sourced model and intel-prioprietary (but open sourced) drivers for sound rt"
2. **C15:** Does Atom carry SoRT and Klangkerne? Only the generated SKU pages say so (×2 clusters). The family pages and the Sonoral tier table do not.
*(Resolved, coordinator Dec 18: V1's 8 octave bands stand in `.ablx`, the API and the IR.)*
