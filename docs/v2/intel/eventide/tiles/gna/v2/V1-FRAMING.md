# GNA 5.0 — V1 framing, read in depth (Dec 18 2026)

Every line below is copied verbatim from the V1 site, as reference. Francis leads the reorientation of V2 headlines and wording, so nothing here is assumed to carry over. Sources: `Intel/Eventide/Tile/GNA/index.html` (tile page), `Intel/Eventide/index.html` (hub), `Intel/Eventide/Technology/ThreadDirector/index.html` (TD page), `Intel/Eventide/assets/tile-catalog.js` (catalogue), `Intel/Eventide/Tile/LPNPU/index.html`, `Intel/Eventide/Tile/Klangkerne/index.html`, SKU pages.

## Tile page: identity
- Eyebrow: "Audio Intelligence · GNA 5.0 · Intel 14A-E"
- Hero: "The Engine That Never Sleeps"
- "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads."
- "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware."
- Badges: "Sub-mW / Idle Power", "GMM + DNN / Dual Pipeline", "HW Offload / Zero CPU Cost", "14A-E / Process Node"

## Tile page: story
- "Gaussian Mixture Model (GMM) co-processors have been integral to Intel silicon since Ice Lake (GNA 1.0) through Arrow Lake (GNA 3.5)."
- "As the NPU gained prominence, GNA appeared to be deprecated—until Eventide's audio-first architecture revived the concept."
- "Where GNA 3.5 focused purely on audio inference with INT8 precision, GNA 5.0 expands the charter:" "BF16 & INT8 support for wider model compatibility" · "Vision inference for audio-visual context detection" · "Klangkerne integration for seamless audio processing" · "14A-E process node for minimum leakage power and always-on viability"
- Timeline: "Ice Lake (2019) GNA 1.0 enters mainstream Intel client" · "Meteor Lake (2023) GNA 3.5 refines INT8 inference; NPU emerges" · "Eventide (2026) GNA 5.0 revived as dedicated audio co-processor"
- Pipeline: "Microphone Array" → "GNA 5.0" → "Klangkerne Audio Engine" → "Speakers / Headphones"
- "⚡ Real-time audio AI processing: no CPU in the loop. GNA 5.0 executes noise suppression, speaker ID, and wake-word detection independently, offloading the system CPU entirely for other workloads."

## Tile page: spec table
| Attribute | V1 |
|---|---|
| Precision Support | INT8, BF16 |
| Operation Types | GMM (Gaussian Mixture Model), 1D Convolution, 2D Convolution |
| Max Power (Active) | 45 mW (sustained audio processing) |
| Idle Power | <1 mW (always-on standby) |
| Process Node | Intel 14A-E (enhanced for minimum leakage) |
| Integration | Klangkerne tile (direct coupling on uncore) |
| OpenVINO Support | OpenVINO 5.0 GNA Plugin (optimized kernel library) |
| Key Use Cases | Noise cancellation, wake-word detection, speaker ID, acoustic context |

Use cards: "Neural Noise Cancellation" ("Real-time suppression of background noise, wind, and environmental interference"); "Wake-Word Detection" ("Always-listening for custom wake phrases … waking the CPU only when activated—critical for low-power always-on assistants"); "Speaker ID & Separation" ("Identify speakers and separate concurrent voices in multi-party conversations. Audio-visual context awareness enables personalization without high power cost."); "Acoustic Context Awareness" ("Classify audio environment (office, car, outdoors, music playback) to tune processing parameters dynamically—all on-device, in real-time, autonomously."). Footer credit: "Intel (Sole)".

## Hub (Klangkerne section)
- "GNA 5.0 · Audio AI Path" / "Gaussian & Neural Accelerator · Intel 14A-E"
- "The Klangkerne works in tight coupling with the GNA 5.0 to deliver a completely hardware-offloaded audio intelligence pipeline. GNA handles always-on speech recognition, acoustic noise suppression, speaker identification, and wake-word detection — all at sub-milliwatt power, with results fed directly to the Klangkerne for immediate audio response without CPU involvement."
- "Always-On Tasks: Speech · Noise · Wake-Word · Speaker ID" · "Coupling: Direct hardware path to Klangkerne" · "CPU Overhead: Zero — fully offloaded"
- AFFINITY SUPERSAVER: "LPNPU + GNA managed"
- 14A-E card: "Tiles built on 14A-E … SmartSound, Wake-on-Voice …"

## Thread Director page (the part the combined thread under-used)
- Hero badge: "LPNPU + GNA Co-Pilots"
- "The GNA handles continuous, microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does."
- "Always-On Supervision: GNA keeps watch at microwatt cost while tiles sleep"
- Loop step 02: "LPNPU / GNA Prediction … the GNA continuously pre-filters low-rate telemetry streams for it at microwatt cost."
- "On NewGen's custom OS, the kernel itself goes fully tickless: between events the system literally stops, with the GNA standing watch. The next input resumes it so fast the pause never existed."
- Diagram: "LPNPU Co-Pilot · GNA Assist"; comparison row "Predictive AI Co-Pilot (LPNPU + GNA)"

## Catalogue (tile-catalog.js)
- name "GNA Tile", codename "Gaussian & Neural Accelerator 5.0", category "AI · Audio", node "Intel 14A-E"
- tagline "The engine that never sleeps."
- "An ultra-low-power inference block dedicated to always-on audio intelligence — noise suppression, wake word, and voice isolation."
- "Runs Intel® Smart Sound Technology's noise suppression and speaker-isolation models continuously at milliwatt-class power." / "Works alongside LPNPU as a co-pilot for Thread Director's audio-aware scheduling decisions."
- Thread Director entry: "Co-pilots with LPNPU and GNA for predictive, AI-assisted task placement …"

## SKU pages (all families)
- "Intel® Smart Sound Technology — Yes — accelerated by the GNA tile"; "Lithography (Ancillary): Intel 14A-E · … GNA"
- SKU pages were generated and are partly wrong; the family page wins (Francis, Dec 18). Core i500 family page: "No NPU — HNPU and LPNPU both disabled", with no GNA in its tile list. So i500 carries no GNA.

## Neighbours (overlaps to respect)
- LPNPU V1 also lists "Wake-on-Voice" via "Gaussian Mixture Model (GMM) phoneme analysis" and "Background Noise Suppression".
- Klangkerne V1: "Single hop, hardware-native latency, B&O-tuned signal path, sub-10ms end-to-end".

## What this means for V2
GNA's point has three legs in V1, not one: (1) always-on audio and speech AI for Klangkerne, (2) the microwatt "standing watch" and telemetry pre-filter that keeps HWTD prediction alive when the LPNPU sleeps, (3) "always-on speech recognition" (hub). V2 deepens all three. The combined-thread report covered leg 1 only.
