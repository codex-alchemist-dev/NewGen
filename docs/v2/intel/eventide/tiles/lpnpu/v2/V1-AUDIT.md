# LPNPU: verbatim V1 audit

Status: Dec 18 2026. Francis rejected every LPNPU V2 proposal. This file records what V1 says about the LPNPU, quoted word for word with the page it comes from. §8 lists each place the V2 work missed or contradicted V1.

Method: text was pulled from the HTML of every page under `Intel/Eventide/` (scripts and styles stripped, whitespace collapsed) and searched for "LPNPU", "Low Power NPU", "Low-Power NPU" and "Low-Power Neural". Quotes are exact apart from spacing. Lines that a page breaks across tags are joined with " / ". Page paths are relative to `Intel/Eventide/`. Rule applied (Francis, Dec 18): where SKU pages conflict with a family page, the family page wins.

## 1. LPNPU page (`Tile/LPNPU/`)

- Eyebrow: "Always-On Intelligence · LPNPU · Intel 06E"
- Hero: "88 TOPS. / Under One and a Half Watts."
- Intro: "The LPNPU is Eventide's intelligence layer that never sleeps. Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU."
- Badges: "Intel 06E" · "88 TOPS" · "Always-On" · "Wake-on-Voice" · "SONAR"
- Stats: "88 / TOPS Peak" · "<1.4W / Peak Power" · "344 / TOPS Combined" · "<0.3W / Idle"
- "Three Foundational Roles":
  - "01 Always-On Inference": "Continuous, zero-CPU wake-on-voice keyword detection using Gaussian Mixture Model (GMM) phoneme analysis. The LPNPU monitors ambient audio in real-time, detects user intent through keyword confidence thresholds, and routes SONAR presence signals—all without involving the main processor or waking the LPE cluster."
  - "02 Hardware Thread Director Co-Pilot": "Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable. The LPNPU signals the UHP Solar Eclipse cores to pre-stage frequency targets, delivering sub-100ns arbitration advantage over OS scheduler latency."
  - "03 System Intelligence Layer": "Persistent behavioral AI that learns user habits and system patterns. Predicts app pre-staging needs, recommends dynamic power profiles, and orchestrates tile wake sequences. Runs continuously, shaping the system's response before user demand is visible to the OS."
- "Wake-on-Voice Execution Stack":
  - "Audio Input / Ambient audio stream from always-on microphone array"
  - "LPNPU Analysis / Phoneme extraction & Gaussian Mixture Model keyword detection"
  - "Threshold Cross / Confidence score exceeds wake trigger threshold"
  - "Darkmont Wakeup / LPNPU triggers LP E-core cluster; system responsive before user finishes speaking"
- "WiFi SONAR: Presence Sensing" / "Doppler-Shift Presence Detection":
  - "SONAR (Signal Observation and Nearfield Analysis Radar) leverages the LPNPU's always-on compute to analyze WiFi signal reflections in real-time. By measuring Doppler shifts in reflected RF energy, the LPNPU detects human presence within a ~3m radius—without requiring new hardware, external cameras, or privacy intrusions."
  - "When a user approaches the device, SONAR wakes the display from black screen at sub-100ms latency. As the user moves away, the display dims intelligently. The system learns spatial occupancy patterns, enabling predictive wake sequencing and context-aware power state transitions."
  - "This tight coupling between WiFi analog front-end and LPNPU compute creates a new class of ambient awareness— proximity sensing without the power cost of dedicated proximity hardware ."
  - "SONAR Specifications": "Detection Range ~3 meters" · "Wake Latency <100ms" · "Frequency Band WiFi 6 / 6E" · "Detection Method Doppler Analysis" · "Power Draw Negligible" · "Privacy Impact Zero imaging"
- "Power Advantage vs. CPU Inference": "LPNPU / Dedicated NPU (LP Island) / <1.4W / Baseline" · "LPE Cores / Low-Power Execution (Darkmont) / ~8W / 5.7× more power" · "DP Cores / Data Path (UHP Solar Eclipse) / ~22W / 15.7× more power"
- "Primary Use Cases": "Wake-on-Voice" · "SONAR Presence" · "Predictive App Dispatch" · "Background Noise Suppression"

## 2. Hub page (`index.html`)

- 06E node card: "Tiles built on 06E / Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU"
- Tile mosaic: "LP ISLAND / INTEL 06E · UHE+LPE / HNPU + LPNPU / 344 TOPS TOTAL"
- Thread Director section: "A new capability in Eventide: the HW Thread Director now operates in co-pilot mode with the LPNPU . / The always-on Low Power NPU (88 TOPS, Intel 06E) runs a lightweight on-chip AI scheduling model that / predicts workload class in advance — feeding predictive dispatch decisions to the Thread Director / before threads even become runnable. The result: smarter core selection, fewer thermal missteps, / and better sustained performance over time."
- TD feature card: "LPNPU Co-Pilot (AI-Assisted Scheduling) / Always-on LPNPU runs predictive workload classification — pre-routes threads to optimal core class before scheduling window opens"
- TD routing: "AI TASK / → HNPU/LPNPU (silicon offload)"
- TD card: "LPNPU CO-PILOT / The LPNPU (88 TOPS, <1.4W, always-on) runs Intel's on-chip workload prediction model. / It classifies upcoming instruction patterns and feeds pre-routing signals to the Thread Director — / allowing proactive core preparation before threads become runnable." Rows: "Scheduling latency / <100ns hardware"; "Core classes managed / 5 (UHP, DP, SPE, UHE, LPE)"; "Process node / Intel 14A-E (scheduler logic)"; "LPNPU AI assist / Yes — predictive dispatch"; "OS dependency / None — fully hardware-native".
- HNPU card: "… heavy background AI workloads — coordinated with the / LPNPU by the Hardware Thread Director."
- LPNPU card: "Low-Power NPU · Intel 06E / LPNPU / Always-On Neural Processor · Intel 06E · LP Island / Eventide's always-on intelligence layer. Running at under 1.4W peak, the LPNPU never sleeps — / monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director with / predictive AI task dispatch, and running SONAR presence detection from WiFi signal analysis. / Combined system TOPS reach 344 across both NPUs." Specs: "AI Throughput 88 TOPS" · "Peak Power Draw < 1.4W at full TOPS" · "Precision Modes INT4, INT8, FP8, BF16" · "Key Roles Wake-on-Voice · SONAR · TD Co-Pilot" · "Process Intel 06E" · "ALWAYS-ON" · "344 TOPS COMBINED"
- IPU card: "… reduction, and lens distortion correction — all with LPNPU co-processing for / real-time scene classification and computational photography." Spec: "LPNPU real-time scene AI".
- Killer card: "SONAR Presence / WiFi-signal proximity detection · LPNPU-powered"
- Product family: Core 500 "Low Power Island (UHE + LPE) / LPiGPU (Arc Druid) only / LPNPU AI (88 TOPS) / 2DKR, MFX QuickSync / HNPU (low config)"; Core i500 "No Low Power Island / … / No NPU (AI disabled)"; Core Ultra 500 "Full Low Power Island / … / HNPU 256 TOPS + LPNPU"; Core Xeon 500 "Full Low Power Island / … / HNPU 256 T + LPNPU 88T".
- AFFINITY: "Profiles are generated in real-time by the Hardware Thread Director working in tandem / with the system AI (LPNPU co-pilot model); on NewGen's custom OS, users can pin, tailor, or hand-tune any / profile and the HW-TD + LPNPU keep refining it at runtime."
- AFFINITY profiles: SUPERSAVER "LPNPU + GNA managed" (typical TDP 0.5–5W); EFFICIENCY "LPNPU solo managed" (1–12W); BALANCED "HW-TD + LPNPU managed", "HNPU / Shared HNPU + LPNPU" (15–45W); PERFORMANCE "HW-TD + LPNPU managed" (55–95W); UNLEASHED "HW-TD + System AI profile", "LP Island / Active (assist)", "HNPU + LPNPU / Full 344 TOPS".

## 3. Family pages (`Family/*`), which win over SKU pages

- Atom 500: "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU"; "No HNPU — the 04A-node NPU complex has no home on this die"; "LPDDR6X primary memory — no ZAM, no DDR6"; "no Kache Kore".
- Atom Ultra 500: "LPNPU AI, 88 TOPS always-on"; "No HNPU on this line"; "LPDDR6X primary memory, higher capacity than Atom 500"; "no Kache Kore".
- Core 500: "LPNPU AI, 88 TOPS always-on"; "HNPU present in a low-power configuration"; "Z-Angle Memory (ZAM), on-package, fanless".
- Core i500: "No NPU — HNPU and LPNPU both disabled"; "no LP Island".
- Core Ultra 500: "HNPU up to 256 TOPS + LPNPU always-on"; "Compute Tile + full LP Island". No LPNPU TOPS figure is given.
- Core Xeon 500: "HNPU 256 TOPS + LPNPU 88 TOPS".

## 4. SKU pages (`SKU/*`, 107 pages; family pages win where they differ)

- AI — LPNPU section (87 pages): "LPNPU delivers always-on inferencing — wake-on-voice, presence sensing, and Thread Director's predictive co-pilot — within a sub-1.5W envelope, and never powers down." Rows: "Tile LPNPU (Always-On NPU)"; "Process Node Intel 06E"; "Peak Throughput 88 TOPS" (Core Ultra U3/U5/U7/U9: 20/24/28/32 TOPS); "Power Envelope < 1.5W, always-on"; "Function Wake-on-voice, presence sensing, Thread Director predictive co-pilot".
- LP Island (87 pages): "The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down. It bundles efficiency cores, the always-on Arc Druid iGPU, BionzXR media encode, and LPNPU inferencing into a single tile."
- Every SKU page: "Intel® Wake on Voice / Yes (LPNPU-powered; always-on)"; "Supersaver / Efficiency / Balanced / Performance / Unleashed profiles, hardware-enforced by Thread Director and the LPNPU co-pilot."; "LP Island (UHE/LPE + Druid + BionzXR + LPNPU)".
- 49 pages: "LP Island active for everyday light use — MFX/IPU and the LPNPU wake on demand under Thread Director."; "Sustained Max Turbo across all active tiles — UHE cores, Druid iGPU and the LPNPU boosted, thermally gated by Thread Director."; "Package power is derived from tile composition (LP Island core count, Arc Druid class, LPNPU throughput) under Intel's AFFINITY™ power-profile model. Supersaver's 0.05W floor is the assured minimum running power while on battery with the display active; it is not a full system-off state."
- 38 pages (HNPU section): "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines".
- Core i500 SKU pages: "4 TOPS AI (NPU)" and "Not present · no LP Island on Core i500". Overruled by the family page ("No NPU").

## 5. Thread Director page (`Technology/ThreadDirector/`)

- "That's why the Thread Director was designed from day one to work with the / LPNPU (88 TOPS, <1.4W, always-on) and the GNA . The LPNPU / runs Intel's on-chip workload prediction model, classifying upcoming instruction patterns and / feeding pre-routing signals to the Thread Director. The GNA handles continuous, microwatt-class / signal classification — telemetry, audio events, sensor streams — so prediction never sleeps / even when the LPNPU does."
- "The result is proactive core preparation : frequency scaling, voltage / adjustment, and cache pre-warming before threads become runnable — and a model that adapts / to how you use the machine, no tuning required."
- "02 / LPNPU / GNA Prediction / The LPNPU co-pilot runs Intel's on-chip workload prediction model; the GNA continuously / pre-filters low-rate telemetry streams for it at microwatt cost. Together they predict / what's coming before it becomes runnable."
- "Performance Telemetry / Real-time instruction profiling, branch accuracy, and bandwidth monitoring — streamed to the / LPNPU for continuous learning and adaptation."
- "Tile Sleep / Wake Orchestration / Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions."
- "GPU/NPU Escalation / Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, / 2D Kanvas, HNPU, or LPNPU — without a driver round-trip."
- XeAPO: "… dispatch : Kachelraster bin size, VRS 3.0 aggressiveness, SBP / KPA cache-residency policy, and / wavefront occupancy targets. It runs through the same / LPNPU predictive co-pilot that already drives / Thread Director's predictive dispatch — not a separate system, not new hardware."; table "Per-Title GPU Tuning / XeAPO (via LPNPU co-pilot)"; "Co-Pilots / LPNPU (88 TOPS) + GNA".
- AFFINITY: "Profiles are dynamic — generated / and refined in real time by the HW-TD and the LPNPU — and simultaneously / user-choosable on NewGen's custom OS."
- Labels: "LPNPU + GNA Co-Pilots"; "LPNPU Co-Pilot · GNA Assist"; "LPNPU Co-Pilot Mode / Why a scheduler needs an NPU"; comparison row "Predictive AI Co-Pilot (LPNPU + GNA) ✓ ✗".

## 6. Other tile, CPU and GPU pages

- HNPU (`Tile/HNPU/`): "344 / TOPS w/ LPNPU"; "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution."; "Level 1: LPNPU / Always-on, low-power background AI. Transcription, translation, ambient listening, telemetry inference. Power budget: ~0.3–0.5 W continuous."
- IPU (`Tile/IPU/`), Sony lineage: "The IPU 8.2 partners with the APU's LPNPU (Low Power Neural Processing Unit) to perform real-time scene analysis during image capture. Within 40ms of sensor readout, the LPNPU classifies:" (scene recognition, subject and lighting detection, feeding "ISP white balance, saturation, and tone curve engines"); pipeline stage "6 / LPNPU Scene Classification / Real-time AI inference: subject detection, lighting conditions, motion blur risk; feeds back to ISP parameters."; "All LPNPU inference is local—no cloud connectivity. The AI models are burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually based on aggregated (anonymized) professional photography datasets."; "AI Integration / LPNPU real-time scene classification, <40 ms inference"; "On-device LPNPU inference supports quality-control categorization (pass/fail/rework)."; "AI-Assisted / LPNPU Scene AI / Intel × Sony Semiconductor".
- Killer S1 (`Tile/KillerS1/`): "Doppler Analysis: As you move toward the laptop, 5 GHz WiFi signals reflected off your body shift frequency (Doppler effect)."; "Distance Estimation: Signal strength and phase variation allow SONAR to estimate whether you're 0.5m away (close) or 2.5m away (far). Threshold: ~3m effective range."; "Ultra-Low Power: SONAR processing runs on the LPNPU (Low-Power Neural Processing Unit), consuming <10 mW continuously — comparable to a WiFi beacon."; "Privacy by Design: No thermal imaging, no camera, no audio. Only WiFi signal analysis, with all processing local to the device (no cloud upload)."; "Display auto-wakes as you approach (<3m SONAR range). Auto-dims when you step away. / Conference call auto-mutes if room is empty. Anti-theft: alerts on movement while locked. / All powered by <10 mW LPNPU processing."; "SONAR Presence / WiFi Doppler radar · ~3m range · LPNPU-driven"; "SONAR Power / <10 mW continuous".
- GNA (`Tile/GNA/`): "Key Use Cases / Noise cancellation, wake-word detection, speaker ID, acoustic context"; "GNA 5.0 executes noise suppression, speaker ID, and wake-word detection independently,".
- BionzXR (`Tile/BionzXR/`): "Same as LPNPU and LPE island." (node 06E)
- Darkmont (`CPU/Darkmont/`): "Darkmont maintains a dedicated low-latency link to the 88 TOPS always-on LPNPU . Wake-on-voice triggers, predictive app dispatch, and AI-assisted power state management flow through this connection. The LPNPU and Darkmont together form the ambient intelligence layer — the system is aware and responsive even when every other core is powered off ."; "AI-assisted pre-staging of workloads based on usage patterns. Darkmont + LPNPU anticipate user intent before input arrives."; "LPNPU co-pilot monitors ambient audio; Darkmont wakes on confirmed trigger. Presence detection keeps screen state intelligent without polling."
- Lunar Eclipse (`CPU/LunarEclipse/`): "LPNPU Co-Pilot Ready / Deep integration with the 88 TOPS always-on LPNPU. Wake-on-voice, predictive dispatch, and AI-assisted power state management."
- Solar Eclipse (`CPU/SolarEclipse/`): "The LPNPU co-pilot — the always-on 88 TOPS neural inference engine on Intel 06E — runs a lightweight on-chip AI model that continuously classifies inbound thread characteristics and predicts their dispatch class before they become runnable."
- Druid (`GPU/Druid/`): "The LPNPU handles always-on ambient AI — lightweight / neural networks that run continuously at near-zero power even with every other block / powered down."; "Workload split / Background AI → LPNPU, GPU inference → XMX4E, Batch AI → HNPU, Heavy GPU AI → XMX5 (Elementalist configs)"; 06E "Uses / LP Island, Xe4E, LPNPU, UHE, LPE"; "The Xe4E / core, the UHE Lunar Eclipse CPU core, the LPNPU, and the LP Island's supporting / logic are all fabricated on 06E, forming Eventide's always-on efficiency / substrate."
- Elementalist (`GPU/Elementalist/`): XeAPO "… Kachelraster bin size, VRS 3.0 aggressiveness, SBP/KPA / cache residency policy, wavefront occupancy targets — run through the same LPNPU / predictive co-pilot, not a separate system."; "VRS 3.0 varies shading rate from 1×1 to 4×4 per Kachelraster tile, selected by the / LPNPU co-pilot's predictive model — the same silicon that drives Thread / Director's dispatch."

## 7. Partner lineage

- Sony: the IPU's scene models are co-optimized by "Sony and Intel" annually and run as "LPNPU inference" ("Intel × Sony Semiconductor"). This is the only partner-company tie to the LPNPU in V1.
- Intel lineage named in V1: Intel GNA (the LPNPU's co-pilot partner), Intel Wake on Voice, OpenVINO (HNPU and GNA pages; the LPNPU page names no framework).

## 8. Where the V2 work missed or contradicted V1

Contradictions:
1. **Wake-on-voice ownership.** V2 defaulted keyword detection to GNA, with the LPNPU only verifying. V1 LPNPU page: "LPNPU Analysis / Phoneme extraction & Gaussian Mixture Model keyword detection" and "LPNPU triggers LP E-core cluster". Every SKU page says "Yes (LPNPU-powered; always-on)". Darkmont says "LPNPU co-pilot monitors ambient audio".
2. **Background noise suppression.** V2 gave it to GNA. It is one of the LPNPU page's four "Primary Use Cases".
3. **SONAR power.** V2 called V1's "<10 mW" a radio cost and the LPNPU compute µW. Killer S1 says "SONAR processing runs on the LPNPU … consuming <10 mW continuously" and "All powered by <10 mW LPNPU processing".
4. **"Never sleeps" vs the TD page.** V2 resolved this by inventing a µW Sentinel that never sleeps. V1 already resolves it: "The GNA handles continuous, microwatt-class signal classification … so prediction never sleeps even when the LPNPU does", and "the GNA continuously pre-filters low-rate telemetry streams for it at microwatt cost". V2's Sentinel and Delta Sentinel (N1–N4) duplicate GNA's V1 microwatt role.
5. **Peak power.** V2 used "<1.4W" only. The SKU pages say "sub-1.5W envelope" and "< 1.5W, always-on". These are compatible, but V2 never recorded it.
6. **Floor figure.** V2 compared against "a laptop's 0.5 W browsing floor" from project notes. The V1 SKU pages give "Supersaver's 0.05W floor" (49 pages), and the hub gives Supersaver "0.5–5W". V2 cited neither.

Missed V1 roles and facts (V2 treated as new, or left out):
7. **XeAPO and VRS 3.0** run on the LPNPU co-pilot (TD and Elementalist pages: Kachelraster bin size, VRS 3.0 rate "selected by the LPNPU co-pilot's predictive model", SBP/KPA residency, wavefront occupancy). V2 never mentioned this role.
8. **AFFINITY profile generation.** Profiles are "generated and refined in real time by the HW-TD and the LPNPU", and Efficiency is "LPNPU solo managed". V2 did not cover it.
9. **Continuous learning is already V1.** "streamed to the LPNPU for continuous learning and adaptation" and "a model that adapts to how you use the machine, no tuning required". V2's N6 "Learn-in-Place" was presented as new.
10. **Transcription, translation, ambient listening and telemetry inference are already V1 LPNPU work** (HNPU escalation Level 1). V2 pitched an always-on voice assistant as a new "role 5" and drafting as "role 4", without noting what V1 already assigns.
11. **HNPU page power: "~0.3–0.5 W continuous"** for Level 1. V2 called it "the level-1 escalation load" and kept "<0.3W" idle without quoting both lines.
12. **SONAR features already in V1:** distance estimation ("0.5m away (close) or 2.5m away (far)"), auto-dim on leaving, "Conference call auto-mutes if room is empty", "Anti-theft: alerts on movement while locked", and "learns spatial occupancy patterns". V2's N10 "Approach Sense" partly re-proposed these.
13. **Thermal prediction is already V1:** "fewer thermal missteps" and "proactive core preparation : frequency scaling, voltage adjustment, and cache pre-warming". V2's N7 "Thermal Twin" was presented as new.
14. **Tile wake orchestration is already V1:** "orchestrates tile wake sequences" and "proactive wake from LPNPU predictions". V2 did not quote these.
15. **IPU scene classification (Sony lineage).** V1 gives "<40 ms inference", subject, lighting and motion-blur-risk detection, and "Sony and Intel co-optimize these models annually". V2 reduced this to one line and missed the Sony tie.
16. **Boost in Performance/Unleashed:** "the LPNPU boosted, thermally gated by Thread Director" (SKU pages). V2 had no boost behaviour.
17. **Precisions "INT4, INT8, FP8, BF16".** V2's N9 added a ternary/INT2 mode against the stated list.
18. **Core 500 has an HNPU ("HNPU (low config)", "HNPU present in a low-power configuration").** V2's role notes covered Atom (no HNPU) but did not state Core 500's low-config HNPU partner.
19. **Workload split (Druid page):** "Background AI → LPNPU, … Batch AI → HNPU". V2 did not quote it.
20. **TD hardware is "Intel 14A-E (scheduler logic)" on the hub.** V2 assumed HWTD on 06E (from V2 floorplan notes) for its prediction-table read path without flagging the V1 node.
21. **Family sizes.** V2 first used the SKU pages' 20/24/28/32 TOPS for Core Ultra and treated i500 as open. Both were corrected after Francis's family-page rule (PR 769).

## 9. V1 technology roster for the LPNPU (Francis, Dec 18: every V1 technology is written into the docs unless V2 supersedes it)

All V2 proposals are rejected, so no V2 item supersedes anything below. Every entry stands as V1 states it.

| # | V1 technology | V1 words (page) | Status |
|---|---|---|---|
| T1 | Intel 06E process node | "Efficiency-First Node / Ground-up design for Performance Per Watt, not raw clocks"; "0.6nm-class FinFlex GAA, efficiency-biased Vt"; "Ultra-low standby leakage: <0.3nA/µm gate leakage"; "Multi-Vt adaptive body biasing; resonant clock mesh"; "PowerVia 1.5 backside PDN; granular per-cluster DVFS"; "Clockgate + power gate in <1ns; sub-µW idle per cluster"; "+54% PPW vs Intel 14A"; "−61% Idle leakage vs 14A"; "+22% IPC vs 14A node" (hub). The Druid page adds "−35% power per transistor compared to Intel 04A". | V1. The decided 06E V2 node work (FRANCIS-DECISIONS.md) applies on top of it |
| T2 | LP Island placement | "Running on the same LP Island as the LPE cores and 2DKR tile" (LPNPU); "the last domain to power down" (SKU) | V1 |
| T3 | 88 TOPS dedicated neural processor | "88 TOPS"; "< 1.4W at full TOPS"; "<0.3W Idle"; SKU "< 1.5W, always-on" | V1 |
| T4 | Precision modes | "INT4, INT8, FP8, BF16" (hub) | V1 |
| T5 | GMM phoneme keyword detection, wake-on-voice | "Phoneme extraction & Gaussian Mixture Model keyword detection"; "Intel® Wake on Voice / Yes (LPNPU-powered; always-on)" | V1 |
| T6 | Wake-on-Voice Execution Stack to Darkmont | "LPNPU triggers LP E-core cluster; system responsive before user finishes speaking"; Darkmont "dedicated low-latency link" | V1 |
| T7 | SONAR WiFi Doppler presence | "~3 meters", "<100ms", "WiFi 6 / 6E", "Doppler Analysis", "Zero imaging"; Killer S1 "<10 mW continuously", distance estimation, auto-mute, anti-theft | V1 |
| T8 | Hardware Thread Director co-pilot (on-chip workload prediction model) | "forecast task runqueue states"; "pre-stage frequency targets"; "sub-100ns arbitration advantage"; "frequency scaling, voltage adjustment, and cache pre-warming" | V1 |
| T9 | LPNPU + GNA co-pilot pairing | "the GNA continuously pre-filters low-rate telemetry streams for it at microwatt cost"; "prediction never sleeps even when the LPNPU does" | V1 |
| T10 | System Intelligence Layer | "learns user habits and system patterns"; "Predicts app pre-staging needs, recommends dynamic power profiles, and orchestrates tile wake sequences" | V1 |
| T11 | Continuous learning from performance telemetry | "streamed to the LPNPU for continuous learning and adaptation" | V1 |
| T12 | AFFINITY profile generation | "generated and refined in real time by the HW-TD and the LPNPU"; Supersaver "LPNPU + GNA managed"; Efficiency "LPNPU solo managed" | V1 |
| T13 | XeAPO per-title GPU tuning and VRS 3.0 rate selection | "XeAPO (via LPNPU co-pilot)"; "VRS 3.0 … selected by the LPNPU co-pilot's predictive model" | V1 |
| T14 | Background AI tier (escalation Level 1) | "Transcription, translation, ambient listening, telemetry inference. Power budget: ~0.3–0.5 W continuous." (HNPU); "Background AI → LPNPU" (Druid) | V1 |
| T15 | IPU scene classification (Sony lineage) | "<40 ms inference"; "Sony and Intel co-optimize these models annually" | V1 |
| T16 | Background noise suppression | "Primary Use Cases … Background Noise Suppression" | V1 |
| T17 | Boost under AFFINITY | "the LPNPU boosted, thermally gated by Thread Director" (SKU) | V1 |
| T18 | Combined NPU throughput | "344 TOPS Combined" with the HNPU | V1 |
| T19 | FOveros 2.0 photonic fabric (tile link) | "interconnected by the Lightmatter photonic FOveros 2.0 / fabric" (hub) | V1 |

Family availability (family pages): 88 TOPS on Atom 500, Atom Ultra 500, Core 500 and Core Xeon 500; Core Ultra 500 has an LPNPU with no TOPS stated; none on Core i500.

## 10. Restored to V1 (coordinator, Dec 18)

Each point in §8 was a proposal only, so V1 stands on each one. In particular:

- **Wake-on-voice is on the LPNPU.** "Phoneme extraction & Gaussian Mixture Model keyword detection"; "LPNPU triggers LP E-core cluster"; "Intel® Wake on Voice / Yes (LPNPU-powered; always-on)". GNA does not own keyword detection.
- **Background noise suppression is on the LPNPU.** It is one of the four "Primary Use Cases".
- **SONAR processing is on the LPNPU at "<10 mW continuously"** (Killer S1).
- **The always-on floor is V1's:** "<0.3W Idle", "< 1.4W at full TOPS", "sub-1.5W envelope", and the GNA's microwatt pre-filter keeps prediction running "even when the LPNPU does" sleep. There is no Sentinel core.
- **Precisions are INT4, INT8, FP8 and BF16.** There is no ternary or INT2 mode.
- **No V2 additions:** Warm Shelf, Nanowatt Wake Domain, Sleep Bias, Delta Sentinel, Long-Rhythm Forecaster, Learn-in-Place, Thermal Twin, Neuron Cores, the ternary assistant, Approach Sense and Sealed Sentinel are all withdrawn. The V1 roles in §9 (T1–T19) are the LPNPU.

## 11. Where V1 clashes with a decision Francis made himself

These are listed for Francis, without a recommendation.

1. **Wake-on-voice owner.** Francis's pick: he approved the 14A-E roster ("Everything from 04A, 06E, 14A-E, and FOveros 2.0, elementalist, I approve", Dec 15). That roster says: "\"Wake-on-Voice\" maps to GNA 5.0 (\"always-on speech recognition ... wake-word detection\", GNA card)" (`nodes/14A-E/tech-roster.md`). V1 LPNPU page: "Phoneme extraction & Gaussian Mixture Model keyword detection"; SKU pages: "Intel® Wake on Voice / Yes (LPNPU-powered; always-on)".
2. **The LP E-core the LPNPU wakes.** Francis's pick (Dec 16): "LPE is now Arctic Wolf rebuilt on 06E rather than darkmont ig." V1 LPNPU page: "Darkmont Wakeup / LPNPU triggers LP E-core cluster"; Darkmont page: "Darkmont maintains a dedicated low-latency link to the 88 TOPS always-on LPNPU".
3. **NPU on Core i500 and LPNPU size on Core Ultra 500.** Francis's pick (Dec 18): the family page wins over SKU pages. Family page: Core i500 "No NPU (AI disabled)". Core i500 SKU pages: "4 TOPS AI (NPU)". Core Ultra SKU pages give 20/24/28/32 TOPS. LPNPU page: "88 TOPS".
4. **FOveros 2.0 link energy.** Francis's pick (card, Dec 15, D4): "Energy target for the 1 Pbps tier is 10 fJ/bit (0.01 pJ/bit)". V1 Eventide index: "0.08 pJ/bit".
