# Dossier 02 — LPNPU (Low-Power / Always-On NPU)

Source: `main` @ e240fba. `Tile_LPNPU.txt`, `HUB.txt`, `Technology_ThreadDirector.txt`, catalog (LPNPU has **no catalog entry of its own**; it is referenced inside `lpisland`, `hnpu`, `gna`, `threaddirector`).

## 1. What it is
Eventide's always-on neural processor on **Intel 06E**, sitting in the LP power cluster. Three jobs: always-on inference (wake-on-voice, SONAR), Hardware Thread Director co-pilot (predictive dispatch), and a "System Intelligence Layer" that learns user habits. Also the AI engine behind AFFINITY profile generation and IPU scene classification.

## 2. V1 framing — verbatim
| Where | Exact text |
|---|---|
| Eyebrow (`Tile_LPNPU.txt:3`) | "Always-On Intelligence · LPNPU · Intel 06E" |
| Headline (`:4-5`) | "88 TOPS." / "Under One and a Half Watts." |
| Lede (`:6`) | "The LPNPU is Eventide's intelligence layer that never sleeps. Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU." |
| Badges | "Intel 06E" · "88 TOPS" · "Always-On" · "Wake-on-Voice" · "SONAR" |
| Stats | "88 TOPS Peak" · "<1.4W Peak Power" · "344 TOPS Combined" · "<0.3W Idle" |
| Section | "Three Foundational Roles": 01 Always-On Inference · 02 Hardware Thread Director Co-Pilot · 03 System Intelligence Layer |
| Hub card (`HUB.txt:1049-1055`) | "Low-Power NPU · Intel 06E" / "LPNPU" / "Always-On Neural Processor · Intel 06E · LP Island" / "Eventide's always-on intelligence layer. Running at under 1.4W peak, the LPNPU never sleeps — monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director with predictive AI task dispatch, and running SONAR presence detection from WiFi signal analysis. Combined system TOPS reach 344 across both NPUs." |
| Hub chips | "ALWAYS-ON" · "344 TOPS COMBINED" |
| Hub TD section (`HUB.txt:506-512`) | "A new capability in Eventide: the HW Thread Director now operates in co-pilot mode with the LPNPU. The always-on Low Power NPU (88 TOPS, Intel 06E) runs a lightweight on-chip AI scheduling model that predicts workload class in advance…" |
| SONAR expansion (`Tile_LPNPU.txt`) | "SONAR (Signal Observation and Nearfield Analysis Radar)" |
| SONAR tagline | "proximity sensing without the power cost of dedicated proximity hardware" |

## 3. Every spec
| Spec | Value | Where |
|---|---|---|
| Throughput | 88 TOPS (precision not stated) | tile, hub |
| Peak power | <1.4 W at full TOPS | tile, hub |
| Idle | <0.3 W | tile |
| Level-1 budget | ~0.3–0.5 W continuous | HNPU page |
| Precisions | INT4, INT8, FP8, BF16 | hub |
| Roles | Wake-on-Voice · SONAR · TD Co-Pilot | hub |
| Process | Intel 06E | tile, hub `HUB.txt:69` |
| Wake stack | Audio Input → LPNPU Analysis ("Phoneme extraction & Gaussian Mixture Model keyword detection") → Threshold Cross → "Darkmont Wakeup — LPNPU triggers LP E-core cluster; system responsive before user finishes speaking" | tile |
| SONAR range | ~3 m | tile |
| SONAR wake latency | <100 ms ("wakes the display from black screen at sub-100ms latency") | tile |
| SONAR band | WiFi 6 / 6E | tile |
| SONAR method | Doppler analysis; "Power Draw: Negligible"; "Privacy Impact: Zero imaging" | tile |
| Power comparison table | LPNPU <1.4 W "Baseline"; "LPE Cores — Low-Power Execution (Darkmont) ~8W 5.7× more power"; "DP Cores — Data Path (UHP Solar Eclipse) ~22W 15.7× more power" | tile |
| Use cases | Wake-on-Voice · SONAR Presence · Predictive App Dispatch · Background Noise Suppression | tile |
| Families | every family incl. Core 500 ("LPNPU AI (88 TOPS)"), Atom/Atom Ultra ("LPNPU AI (88 TOPS, always-on)"); **Core i500: "No NPU (AI disabled)"** | hub family cards |

## 4. Connections
- **Thread Director**: co-pilot; "pre-routing signals"; TD page pairs "LPNPU + GNA Co-Pilots".
- **HNPU**: Level 1 of the escalation ladder; 88 + 256 = 344.
- **Killer S1**: SONAR analyses Wi-Fi reflections; Killer page and catalog also claim SONAR ("Powers SONAR — Wake-on-Wi-Fi presence sensing").
- **GNA / Klangkerne**: wake-on-voice and noise suppression overlap with GNA's charter.
- **IPU**: "LPNPU Scene Classification" is stage 6 of the IPU pipeline, <40 ms.
- **AFFINITY**: Supersaver "LPNPU + GNA managed"; Efficiency "LPNPU solo managed"; Balanced/Performance "HW-TD + LPNPU managed".
- **Display**: SONAR wakes the display.
- **LP cluster**: catalog says LPNPU is a separate tile that "happen[s] to share the LP power cluster" with LP Island, Druid and BionzXR.

## 5. Lineage
No lineage paragraph. Implicitly descended from Intel's always-on sensing (Lunar Lake/Meteor Lake LP E-cores + NPU). SONAR is new, Wi-Fi sensing (IEEE 802.11bf) is the real-world precedent but V1 never names it.

## 6. Inconsistencies & errors
1. **"Same LP Island as the LPE cores and 2DKR tile"** — 2DKR is on **14A-E** (`HUB.txt:88`, catalog `kanvas2d.node`), not on the 06E LP Island. Catalog also says LP Island carries only UHE+LPE.
2. **"DP Cores — Data Path (UHP Solar Eclipse)"** — DP is "Dense Performance", the core is **Sunset Cove**; UHP is Solar Eclipse. Two errors in one cell.
3. **"LPE Cores … Low-Power Execution"** — elsewhere LPE = "Low Power Efficiency". Darkmont at "~8W" for inference contradicts Darkmont "Min operating power 0.18W/core" and "System draw (LPE only) 1–5W active" (`HUB.txt:338-341`).
4. **Wake-on-voice ownership is triple-claimed**: LPNPU (GMM phoneme detection), GNA 5.0 ("wake-word detection… GMM"), and Klangkerne. GMM is GNA's namesake; the LPNPU page describes GNA's mechanism.
5. **SONAR on "WiFi 6 / 6E"** while the only radio is Killer S1, **Wi-Fi 7** quad-band. Also SONAR is claimed by Killer (catalog: "Powers SONAR") and LPNPU ("running SONAR"). Which tile owns it?
6. **TD co-pilot timing muddle**: "signals the UHP Solar Eclipse cores to pre-stage frequency targets, delivering sub-100ns arbitration advantage over OS scheduler latency" — sub-100 ns is the TD's own decision latency, not an "advantage" the LPNPU delivers.
7. **"Never sleeps"** vs "<0.3W Idle" stat — implies an idle state exists. Fine, but the HNPU page budgets 0.3–0.5 W continuous.
8. **88 TOPS at <1.4 W = ≥63 TOPS/W**, nearly 2× the HNPU's quoted ~35 TOPS/W on the "more advanced" 04A node. Defensible only if LPNPU's 88 is INT4/low-precision and HNPU's 35 is at a different precision — V1 doesn't say.
9. **Core i500 "No NPU (AI disabled)"** — but the Thread Director co-pilot, AFFINITY profile generation and IPU scene-AI all depend on LPNPU. Core i500 also has "No Low Power Island". What does TD co-pilot on i500?

## 7. Derived numbers
- 88 TOPS / 1.4 W = 62.9 TOPS/W; HNPU 256 / 7 W ≈ 36.6 TOPS/W. LPNPU is the more efficient NPU per V1 numbers.
- 344 / 256 = LPNPU adds 34 % to HNPU.
- SONAR Doppler at 5.5 GHz: walking speed 1 m/s gives a round-trip Doppler shift of 2v/λ ≈ 37 Hz — trivially detectable; supports "negligible" power.

## 8. Open questions
1. Who owns wake-on-voice: LPNPU or GNA? (And is GNA a separate tile or part of Klangkerne?)
2. Who owns SONAR: Killer S1's radio front-end + LPNPU compute (most consistent reading) — and should the band be Wi-Fi 7?
3. Is LPNPU on the LP Island die or its own die in the LP cluster (hub says "LP Island", catalog says separate tile)?
4. What precision is 88 TOPS?
5. What runs TD co-pilot on Core i500, which has no LPNPU?
6. Fix the DP/UHP and LPE naming in the power table?
