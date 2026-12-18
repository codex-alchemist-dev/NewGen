# LPNPU V2: V1 framing (verbatim)

Per-tile V2 thread, Dec 18 2026. Every quote below is copied from the V1 pages in the repo (text extracted from the HTML; only spacing differs). This is reference for what the tile is for; V2 headlines and wording are Francis's to set.

## 1. LPNPU page (`Intel/Eventide/Tile/LPNPU/`)

Eyebrow and hero:
- "Always-On Intelligence · LPNPU · Intel 06E"
- "88 TOPS. Under One and a Half Watts."

Identity paragraph:
- "The LPNPU is Eventide's intelligence layer that never sleeps. Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU."

Badges: "Intel 06E", "88 TOPS", "Always-On", "Wake-on-Voice", "SONAR".

Stat strip: "88" "TOPS Peak"; "<1.4W" "Peak Power"; "344" "TOPS Combined"; "<0.3W" "Idle".

"Three Foundational Roles":
1. "Always-On Inference": "Continuous, zero-CPU wake-on-voice keyword detection using Gaussian Mixture Model (GMM) phoneme analysis. The LPNPU monitors ambient audio in real-time, detects user intent through keyword confidence thresholds, and routes SONAR presence signals—all without involving the main processor or waking the LPE cluster."
2. "Hardware Thread Director Co-Pilot": "Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable. The LPNPU signals the UHP Solar Eclipse cores to pre-stage frequency targets, delivering sub-100ns arbitration advantage over OS scheduler latency."
3. "System Intelligence Layer": "Persistent behavioral AI that learns user habits and system patterns. Predicts app pre-staging needs, recommends dynamic power profiles, and orchestrates tile wake sequences. Runs continuously, shaping the system's response before user demand is visible to the OS."

"Wake-on-Voice Execution Stack": "Audio Input" ("Ambient audio stream from always-on microphone array") → "LPNPU Analysis" ("Phoneme extraction & Gaussian Mixture Model keyword detection") → "Threshold Cross" ("Confidence score exceeds wake trigger threshold") → "Darkmont Wakeup" ("LPNPU triggers LP E-core cluster; system responsive before user finishes speaking").

"WiFi SONAR: Presence Sensing" / "Doppler-Shift Presence Detection":
- "SONAR (Signal Observation and Nearfield Analysis Radar) leverages the LPNPU's always-on compute to analyze WiFi signal reflections in real-time. By measuring Doppler shifts in reflected RF energy, the LPNPU detects human presence within a ~3m radius—without requiring new hardware, external cameras, or privacy intrusions."
- "When a user approaches the device, SONAR wakes the display from black screen at sub-100ms latency. As the user moves away, the display dims intelligently. The system learns spatial occupancy patterns, enabling predictive wake sequencing and context-aware power state transitions."
- "This tight coupling between WiFi analog front-end and LPNPU compute creates a new class of ambient awareness— proximity sensing without the power cost of dedicated proximity hardware ."
- SONAR Specifications: "Detection Range ~3 meters", "Wake Latency <100ms", "Frequency Band WiFi 6 / 6E", "Detection Method Doppler Analysis", "Power Draw Negligible", "Privacy Impact Zero imaging".

"Power Advantage vs. CPU Inference": LPNPU "Dedicated NPU (LP Island)" "<1.4W" "Baseline"; LPE Cores "Low-Power Execution (Darkmont)" "~8W" "5.7× more power"; DP Cores "Data Path (UHP Solar Eclipse)" "~22W" "15.7× more power".

"Primary Use Cases": "Wake-on-Voice", "SONAR Presence", "Predictive App Dispatch", "Background Noise Suppression".

## 2. Eventide overview page (`Intel/Eventide/`)

NPU card:
- "Low-Power NPU · Intel 06E" / "Always-On Neural Processor · Intel 06E · LP Island"
- "Eventide's always-on intelligence layer. Running at under 1.4W peak, the LPNPU never sleeps — monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director with predictive AI task dispatch, and running SONAR presence detection from WiFi signal analysis. Combined system TOPS reach 344 across both NPUs."
- "AI Throughput 88 TOPS"; "Peak Power Draw < 1.4W at full TOPS"; "Precision Modes INT4, INT8, FP8, BF16"; "Key Roles Wake-on-Voice · SONAR · TD Co-Pilot"; "ALWAYS-ON"; "344 TOPS COMBINED".

Thread Director section:
- "A new capability in Eventide: the HW Thread Director now operates in co-pilot mode with the LPNPU . The always-on Low Power NPU (88 TOPS, Intel 06E) runs a lightweight on-chip AI scheduling model that predicts workload class in advance — feeding predictive dispatch decisions to the Thread Director before threads even become runnable. The result: smarter core selection, fewer thermal missteps, and better sustained performance over time."
- "LPNPU Co-Pilot (AI-Assisted Scheduling)": "Always-on LPNPU runs predictive workload classification — pre-routes threads to optimal core class before scheduling window opens"
- "LPNPU CO-PILOT": "The LPNPU (88 TOPS, <1.4W, always-on) runs Intel's on-chip workload prediction model. It classifies upcoming instruction patterns and feeds pre-routing signals to the Thread Director — allowing proactive core preparation before threads become runnable." "Scheduling latency <100ns hardware".

AFFINITY section:
- "Profiles are generated in real-time by the Hardware Thread Director working in tandem with the system AI (LPNPU co-pilot model); on NewGen's custom OS, users can pin, tailor, or hand-tune any profile and the HW-TD + LPNPU keep refining it at runtime."
- Profile rows: SUPERSAVER "LPNPU + GNA managed"; EFFICIENCY "LPNPU solo managed"; further rows "HW-TD + LPNPU managed" and "Shared HNPU + LPNPU".

## 3. Other V1 pages that name the LPNPU

- HNPU: "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution." Escalation "Level 1: LPNPU".
- IPU: "The IPU 8.2 partners with the APU's LPNPU (Low Power Neural Processing Unit) to perform real-time scene analysis during image capture. Within 40ms of sensor readout, the LPNPU classifies:" and "LPNPU real-time scene classification, <40 ms inference".
- Killer S1: "Ultra-Low Power: SONAR processing runs on the LPNPU (Low-Power Neural Processing Unit), consuming <10 mW continuously — comparable to a WiFi beacon." and "WiFi Doppler radar · ~3m range · LPNPU-driven".
- Darkmont: "Darkmont maintains a dedicated low-latency link to the 88 TOPS always-on LPNPU . Wake-on-voice triggers, predictive app dispatch, and AI-assisted power state management flow through this connection. The LPNPU and Darkmont together form the ambient intelligence layer — the system is aware and responsive even when every other core is powered off ."
- Solar Eclipse: "The LPNPU co-pilot — the always-on 88 TOPS neural inference engine on Intel 06E — runs a lightweight on-chip AI model that continuously classifies inbound thread characteristics and predicts their dispatch class before they become runnable."
- Thread Director: "LPNPU + GNA Co-Pilots", "Predictive AI Co-Pilot (LPNPU + GNA)", "Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions.", "LPNPU for continuous learning and adaptation."
- Families: Atom 500 "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU"; Atom Ultra 500 and Core 500 "LPNPU AI, 88 TOPS always-on"; Core Ultra 500 "HNPU up to 256 TOPS + LPNPU always-on"; Core Xeon 500 "HNPU 256 TOPS + LPNPU 88 TOPS"; Core i500 "No NPU — HNPU and LPNPU both disabled".
- SKU pages list 20/24/28/32 TOPS on Core Ultra U3/U5/U7/U9 and an LPNPU on some i500 parts. Francis (Dec 18): the family page wins where SKU pages conflict, so these are not used.

## 4. What the V2 work takes from this

- The tile's purpose: an always-on neural processor on the 06E LP Island, 88 TOPS, under 1.4 W peak.
- The three V1 roles set the scope of the technology work; any extra role is a question for Francis.
- SONAR is Doppler presence, ~3 m, <100 ms, with no imaging.
