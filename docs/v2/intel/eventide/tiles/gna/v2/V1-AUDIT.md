# GNA 5.0: verbatim V1 audit (Dec 18 2026)

This audit was ordered after Francis rejected every V2 proposal. Every quote is copied word for word from the V1 site in this repo. Page paths are relative to `Intel/Eventide/`.

## A. V1 facts, quoted

### A1. GNA tile page (`Tile/GNA/index.html`)
- Eyebrow: "Audio Intelligence · GNA 5.0 · Intel 14A-E"
- Title: "The Engine That Never Sleeps"
- "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads."
- "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware."
- Stat row: "Sub-mW / Idle Power", "GMM + DNN / Dual Pipeline", "HW Offload / Zero CPU Cost", "14A-E / Process Node"
- History: "Gaussian Mixture Model (GMM) co-processors have been integral to Intel silicon since Ice Lake (GNA 1.0) through Arrow Lake (GNA 3.5)."
- "As the NPU gained prominence, GNA appeared to be deprecated—until Eventide's audio-first architecture revived the concept."
- "Where GNA 3.5 focused purely on audio inference with INT8 precision, GNA 5.0 expands the charter:"
  - "BF16 & INT8 support for wider model compatibility"
  - "Vision inference for audio-visual context detection"
  - "Klangkerne integration for seamless audio processing"
  - "14A-E process node for minimum leakage power and always-on viability"
- Timeline:
  - "Ice Lake (2019) GNA 1.0 enters mainstream Intel client"
  - "Meteor Lake (2023) GNA 3.5 refines INT8 inference; NPU emerges"
  - "Eventide (2026) GNA 5.0 revived as dedicated audio co-processor"
- Pipeline: "Microphone Array → GNA 5.0 → Klangkerne Audio Engine → Speakers / Headphones"
- "Real-time audio AI processing: no CPU in the loop. GNA 5.0 executes noise suppression, speaker ID, and wake-word detection independently, offloading the system CPU entirely for other workloads."
- Spec table:
  - "Precision Support: INT8, BF16"
  - "Operation Types: GMM (Gaussian Mixture Model), 1D Convolution, 2D Convolution"
  - "Max Power (Active): 45 mW (sustained audio processing)"
  - "Idle Power: <1 mW (always-on standby)"
  - "Process Node: Intel 14A-E (enhanced for minimum leakage)"
  - "Integration: Klangkerne tile (direct coupling on uncore)"
  - "OpenVINO Support: OpenVINO 5.0 GNA Plugin (optimized kernel library)"
  - "Key Use Cases: Noise cancellation, wake-word detection, speaker ID, acoustic context"
- Use-case cards:
  - "Neural Noise Cancellation: Real-time suppression of background noise, wind, and environmental interference— powered by trained DNN models executing on GNA 5.0 without CPU overhead."
  - "Wake-Word Detection: Always-listening for custom wake phrases. GNA 5.0 monitors microphone input continuously, waking the CPU only when activated—critical for low-power always-on assistants."
  - "Speaker ID & Separation: Identify speakers and separate concurrent voices in multi-party conversations. Audio-visual context awareness enables personalization without high power cost."
  - "Acoustic Context Awareness: Classify audio environment (office, car, outdoors, music playback) to tune processing parameters dynamically—all on-device, in real-time, autonomously."
- Lineage: "Intel (Sole)". No partner company.

### A2. Hub (`index.html`)
- GNA card: "GNA 5.0 · Audio AI Path", "Gaussian & Neural Accelerator · Intel 14A-E"
- "The Klangkerne works in tight coupling with the GNA 5.0 to deliver a completely hardware-offloaded audio intelligence pipeline. GNA handles always-on speech recognition, acoustic noise suppression, speaker identification, and wake-word detection — all at sub-milliwatt power, with results fed directly to the Klangkerne for immediate audio response without CPU involvement."
- "Always-On Tasks: Speech · Noise · Wake-Word · Speaker ID"; "Coupling: Direct hardware path to Klangkerne"; "CPU Overhead: Zero — fully offloaded"; "Process: Intel 14A-E"
- 14A-E roster: "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic". GNA is not named; it appears as "SmartSound" and "Wake-on-Voice".
- AFFINITY: "SUPERSAVER / Battery · maximum quiescence / LPNPU + GNA managed / Active silicon: LPE cores only / All other tiles: Full power-cut"
- LPNPU card: "the LPNPU never sleeps — monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director …"; "Key Roles: Wake-on-Voice · SONAR · TD Co-Pilot"

### A3. Thread Director (`Technology/ThreadDirector/index.html`)
- Stat: "LPNPU + GNA Co-Pilots"
- Tile diagram inputs: "Thermal Monitor Mesh / LPNPU Co-Pilot · GNA Assist / AFFINITY™ Power Contract / GPU / NPU Escalation"
- Step 02, "LPNPU / GNA Prediction": "The LPNPU co-pilot runs Intel's on-chip workload prediction model; the GNA continuously pre-filters low-rate telemetry streams for it at microwatt cost."
- "The GNA handles continuous, microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does."
- "Always-On Supervision: GNA keeps watch at microwatt cost while tiles sleep"
- "On NewGen's custom OS, the kernel itself goes fully tickless: between events the system literally stops, with the GNA standing watch."
- Table row: "Predictive AI Co-Pilot (LPNPU + GNA)"; spec: "Co-Pilots: LPNPU (88 TOPS) + GNA"
- "Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep"

### A4. Neighbours that claim GNA's jobs
- LPNPU (`Tile/LPNPU/index.html`): "Continuous, zero-CPU wake-on-voice keyword detection using Gaussian Mixture Model (GMM) phoneme analysis."; "Phoneme extraction & Gaussian Mixture Model keyword detection"
- Darkmont (`CPU/Darkmont/index.html`): "LPNPU Wake-on-Voice: Always-on neural processor monitors audio stream. Darkmont wakes only on confirmed voice trigger"
- Lunar Eclipse (`CPU/LunarEclipse/index.html`): "Deep integration with the 88 TOPS always-on LPNPU. Wake-on-voice, predictive dispatch, and AI-assisted power state management."
- Klangkerne (`Tile/Klangkerne/index.html`): the old path it replaces lists "Intel Smart Sound Tech" between the OS layer and the HDA bus. Its own stack is "Single hop, hardware-native latency, B&O-tuned signal path, sub-10ms end-to-end". The Klangkerne page never names GNA.

### A5. Family pages (`Family/*/index.html`)
- None of the six family pages names GNA, Klangkerne or Smart Sound.
- Core i500: "Compute Tile only, no LP Island, no NPU, no ZAM"; "No NPU — HNPU and LPNPU both disabled".
- Atom 500: "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU".

### A6. SKU pages (107, generated; family page wins on conflict)
- Every SKU: "AI — GNA (Audio NPU)"; "GNA is a milliwatt-class always-on inference tile dedicated to audio intelligence — noise suppression, wake word, and speaker isolation."; "GNA 5.0 (Gaussian & Neural Accelerator)"; "Process Node: Intel 14A-E".
- "Peak Throughput", by series:
  - 4 TOPS: A3, A5, C3, C5, I3, I5
  - 5 TOPS: A7, A9, C7, C9, I7, I9, P3, P5, U3
  - 6 TOPS: P7, P9, U5, U7
  - 7 TOPS: U9
  - 8 TOPS: X7, X9
- "Intel® Smart Sound Technology: Yes — accelerated by the GNA tile"; "Intel's always-on audio DSP pipeline, accelerated by the GNA tile for noise suppression and wake-word detection."
- Every SKU, i500 included: "Intel® Wake on Voice: Yes (LPNPU-powered; always-on)"
- "Lithography (Ancillary): Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA". GNA is listed apart from Klangkerne.

## B. Where the V2 work missed or contradicted V1

1. **Peak compute went below V1.** V2 says V1 states no TOPS and proposes ~2 TOPS, and Francis question 7 says "V1 shows none". Every SKU page gives 4–8 TOPS by series. V2 is under all of them. If the 45 mW ceiling holds, 8 TOPS needs ~180 TOPS/W, not V2's ~44.
2. **Wake-on-voice was given to GNA by default.** The weight of V1 runs the other way. The LPNPU page, the hub LPNPU card, the Darkmont and Lunar Eclipse pages and all 107 SKU pages ("LPNPU-powered") give wake-on-voice to the LPNPU. Only the GNA page and the hub GNA card claim wake-word. V2 settled this itself (T3, T10, question 3) when it was Francis's call.
3. **Placement contradicts the GNA page itself.** The tile page says "Integration: Klangkerne tile (direct coupling on uncore)", but V2 defaulted to an "Own 14A-E tile". The SKU lithography line and the hub card support a separate tile, so V1 disagrees with itself. V2 should have asked, not decided.
4. **i500 "no GNA" (PR 784) overreached.** The i500 family page says "No NPU — HNPU and LPNPU both disabled". It names those two and is silent on GNA. V2 read that silence as "no GNA". There is also a knock-on: i500 SKUs list wake on voice as "LPNPU-powered", but the family page says i500 has no LPNPU, so on i500 GNA may be the only path for wake-on-voice. This is open for Francis, not settled.
5. **Vision charter narrowed.** V1 makes "Vision inference for audio-visual context detection" part of what GNA 5.0 expands, and "Audio-visual context awareness enables personalization". V2's T12 limits vision to calls, using the camera only when it is already on. V1 has no such limit, and V2 dropped the personalization role.
6. **"GMM + DNN Dual Pipeline" became a serial cascade.** V1's headline stat names a dual pipeline. V2's T3 turns the GMM into a gate in front of the DNN, which changes V1's architecture rather than adding detail.
7. **Acoustic context purpose changed.** V1 classifies "office, car, outdoors, music playback" in order "to tune processing parameters dynamically". V2's T11 uses a different class list ("meeting, music, quiet, outdoor, car"), drops "office", and sends the result to HWTD as telemetry instead.
8. **Supersaver role missing.** The hub says Supersaver is "LPNPU + GNA managed". V2 never describes GNA's part in managing Supersaver.
9. **"GNA Assist" to the Thermal Monitor Mesh is unaddressed.** V2's Watch core covers prediction and the tickless pause, but nothing on any thermal or Thermal-Monitor role.
10. **Hub "sub-milliwatt" for speech recognition.** V2's captions at ~1.45 mW exceed the hub's "all at sub-milliwatt power". V2 flagged this but still built over it.
11. **The GNA 3.5 timeline was called a conflict.** V1 text says "through Arrow Lake (GNA 3.5)", and its timeline says "Meteor Lake (2023) GNA 3.5". Both can be true. V2 treated them as a conflict without a web check (unverified).
12. **Hub roster names "SmartSound, Wake-on-Voice", not GNA.** V2 cited the roster as "GNA on 14A-E" without quoting it, and without noting that it lists Wake-on-Voice as a 14A-E item, which is not where the LPNPU sits (06E).
13. **"Based on" claim not checked.** T12 cites "GNA 3.1 (Clover Falls)" as real precedent for vision. It was not web-verified.
14. **The idle stat is "Sub-mW".** V2's "36× under V1's <1 mW" framing is fine, but the cover leads with a V2 number in place of V1's identity. Headlines are Francis's.

## C. Francis rulings that still stand
- No change of any kind to 14A-E, so no MRAM (Dec 18).
- On any conflict, the family page wins over the SKU pages (Dec 18).

## D. V1 technologies carried into V2
All V1 GNA technologies, with their V2 status, are now written into `REPORT.md` §1a (Francis, Dec 18: V1 technologies stay in every V2 doc unless superseded).

## E. Fixes applied (Dec 18, coordinator)
Every point in B is set back to V1 in `REPORT.md` §0, the spec table, §7 and §9, and on the deck's cover, spec, conflicts and decisions slides:
- B1: 4–8 TOPS by series.
- B2: wake-on-voice stays on the LPNPU.
- B3: coupled to Klangkerne as the tile page says.
- B4: PR 784 reverted; i500 keeps the GNA.
- B5: full vision scope and personalization restored.
- B6: the dual pipeline runs in parallel.
- B7: V1's context classes and purpose restored.
- B8: Supersaver role restored.
- B9: GNA Assist restored.
- B10: sub-mW restored; captions withdrawn.
- B12: roster quoted verbatim in A2.
- B14: no headline on the cover.

Web checks:
- B11, GNA 3.5: Intel's Core Ultra PS-series datasheet (Meteor Lake) lists "Intel®GNA 3.5 (GMM and Neural Network Accelerator)" (https://cdrdv2-public.intel.com/819636/819636_Intel_Core_Ultra_Proc_PS_Datasheet__Rev001.pdf). Arrow Lake was not confirmed by this check. V1's two lines are compatible.
- B13, GNA 3.1: TechInsights: "Clover Falls is a standalone chip that employs GNA 3.1 for proximity detection and facial recognition" (https://www.techinsights.com/ja/node/37544). The precedent is real.

No new proposals.
