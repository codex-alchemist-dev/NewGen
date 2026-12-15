# Dossier 03 — GNA 5.0 (Gaussian & Neural Accelerator)

Source: `main` @ e240fba. `Tile_GNA.txt`, `HUB.txt:1167-1182`, catalog `gna`, `Technology_ThreadDirector.txt`.

## 1. What it is
Ultra-low-power always-on audio inference co-processor on **Intel 14A-E**, coupled to the Klangkerne audio tile. Runs noise suppression, wake word, speaker ID, acoustic context. Revived from Intel's GNA line after it "appeared to be deprecated". Also an assist to the Thread Director.

## 2. V1 framing — verbatim
| Where | Exact text |
|---|---|
| Eyebrow | "Audio Intelligence · GNA 5.0 · Intel 14A-E" |
| Headline | "The Engine That Never Sleeps" |
| Lede | "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads. The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware." |
| Badges/stats | "Sub-mW Idle Power" · "GMM + DNN Dual Pipeline" · "HW Offload Zero CPU Cost" · "14A-E Process Node" |
| Section | "What Is GNA?" — "Gaussian Mixture Model (GMM) co-processors have been integral to Intel silicon since Ice Lake (GNA 1.0) through Arrow Lake (GNA 3.5). As the NPU gained prominence, GNA appeared to be deprecated—until Eventide's audio-first architecture revived the concept." |
| Timeline | "1 Ice Lake (2019) GNA 1.0 enters mainstream Intel client" · "2 Meteor Lake (2023) GNA 3.5 refines INT8 inference; NPU emerges" · "3 Eventide (2026) GNA 5.0 revived as dedicated audio co-processor" |
| Pipeline | "Microphone Array → GNA 5.0 → Klangkerne Audio Engine → Speakers / Headphones" — "⚡ Real-time audio AI processing: no CPU in the loop." |
| Footer partner | "Intel (Sole)" |
| Hub (`HUB.txt:1167-1174`) | "GNA 5.0 · Audio AI Path" / "Gaussian & Neural Accelerator · Intel 14A-E" / "The Klangkerne works in tight coupling with the GNA 5.0 to deliver a completely hardware-offloaded audio intelligence pipeline. GNA handles always-on speech recognition, acoustic noise suppression, speaker identification, and wake-word detection — all at sub-milliwatt power, with results fed directly to the Klangkerne for immediate audio response without CPU involvement." |
| Catalog tagline | "The engine that never sleeps." |
| Catalog short | "An ultra-low-power inference block dedicated to always-on audio intelligence — noise suppression, wake word, and voice isolation." |

## 3. Specs
| Spec | Value |
|---|---|
| Precision | INT8, BF16 |
| Ops | GMM, 1D Convolution, 2D Convolution |
| Max active power | 45 mW (sustained audio processing) |
| Idle | <1 mW |
| Process | Intel 14A-E (enhanced for minimum leakage) |
| Integration | "Klangkerne tile (direct coupling on uncore)" |
| Software | OpenVINO 5.0 GNA Plugin |
| Use cases | Neural Noise Cancellation · Wake-Word Detection · Speaker ID & Separation · Acoustic Context Awareness |
| New in 5.0 | BF16 & INT8; "Vision inference for audio-visual context detection"; Klangkerne integration; 14A-E node |
| Hub | Always-On Tasks "Speech · Noise · Wake-Word · Speaker ID"; Coupling "Direct hardware path to Klangkerne"; CPU Overhead "Zero — fully offloaded" |
| Catalog | runs "Intel® Smart Sound Technology's noise suppression and speaker-isolation models continuously at milliwatt-class power"; "Works alongside LPNPU as a co-pilot for Thread Director's audio-aware scheduling decisions." |
| TD page | "The GNA handles continuous, microwatt-class…"; "GNA keeps watch at microwatt cost while tiles sleep"; AFFINITY Supersaver "LPNPU + GNA managed" |

## 4. Connections
Klangkerne (direct path; results fed to it), Thread Director (assist/co-pilot), LPNPU (overlapping wake word), AFFINITY Supersaver, Smart Sound (hub 14A-E list includes "SmartSound, Wake-on-Voice" as separate items, `HUB.txt:88`).

## 5. Lineage (V1's story)
Ice Lake GNA 1.0 → Meteor Lake/Arrow Lake GNA 3.5 → "appeared to be deprecated" → revived in Eventide as GNA 5.0. The skip from 3.5 to 5.0 is unexplained (no GNA 4.0).

## 6. Inconsistencies & errors
1. **Year mismatch**: timeline says "Eventide (2026)"; the hub and all footers say **2028** (`HUB.txt:3,1697`).
2. **Real-world history — V1 is backed** (web check, [TechInsights](https://www.techinsights.com/blog/intel-gna-engine-adds-vision)): GNA 1.0 "officially launched as part of the Ice Lake processor for laptop PCs"; GNA 2.0 with Tiger Lake; GNA 3.0 with Alder Lake; GNA 3.1 in the standalone Clover Falls chip, which "can process inputs from visual sensors". So V1's "Ice Lake (GNA 1.0)" is right, and V1's "vision inference" for GNA 5.0 has a real precedent (GNA 3.1). The 2.0/3.0 steps are just skipped in V1's 3-step timeline; GNA 3.5 for Meteor Lake/Arrow Lake was not checked here.
3. **Power unit drift**: hub "sub-milliwatt power" for the full task list; tile page 45 mW active, <1 mW idle; TD page "microwatt-class"/"microwatt cost"; catalog "milliwatt-class". Four different magnitudes.
4. **Tile or block?** Catalog has a separate GNA tile (14A-E, 3.8×4.6 mm box before density), the tile page says "Integration: Klangkerne tile (direct coupling on uncore)". Hub tile count is "12 Discrete Tile Domains" — see master index for whether GNA is counted.
5. **Wake-word duplication** with LPNPU ("Phoneme extraction & Gaussian Mixture Model keyword detection").
6. **"Vision inference"** on an audio co-processor is introduced once and never used again (it has real precedent in GNA 3.1 / Clover Falls).
7. **Hub 14A-E list** names "SmartSound, Wake-on-Voice" but never "GNA" — the GNA's node is only implied there.

## 7. Derived numbers
- 45 mW active vs LPNPU 1.4 W: GNA is ~31× lower power — the clean argument for keeping both: GNA = first-stage always-listening, LPNPU = second-stage confirmation. V1 never states this split, but it's the reading that removes the duplication.
- Catalog box 3.8×4.6 mm × 1.4² (14A-E density factor) = 7.32 mm × … → 5.32×6.44 mm ≈ **34 mm²** rendered area — very large for a 45 mW audio accelerator (Klangkerne base die is stated at 18 mm²).

## 8. Open questions
1. Separate tile or a block on Klangkerne?
2. Two-stage wake (GNA → LPNPU) — make it explicit?
3. GNA 4.0 — skipped on purpose?
4. Which power magnitude is right (µW idle, mW active)?
5. Keep or drop the "vision inference" capability?
