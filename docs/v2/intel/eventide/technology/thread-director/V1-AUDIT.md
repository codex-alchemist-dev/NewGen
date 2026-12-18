# Thread Director: V1 audit (Dec 18 2026)

All V2 proposals for this product are **REJECTED** (Francis, Dec 18 2026). Francis's own decisions still stand, and they are listed in section 5.

This file has three parts:

- Everything V1 says about the Hardware Thread Director, quoted word for word with the page it comes from.
- Where V1 contradicts itself.
- Every place where the rejected V2 work (`v2-notes.md` sections 3–3k, `REPORT.md`, `SUMMARY.md`, `sim/`, the deck) missed V1 or contradicted it.

Section 6 lists every V1 technology that the V2 docs must carry, unless V2 names a replacement.

The sources are the files on `main`:

| Key | Page | Path |
|---|---|---|
| TD | Thread Director page | `Intel/Eventide/Technology/ThreadDirector/index.html` |
| HUB | Eventide hub | `Intel/Eventide/index.html` |
| ROOT | Root index | `index.html`, plus `data/cards.json`, `data/quotes.json`, `data/divisions.json` |
| GLOSS | Glossary | `scripts/eventide-glossary.js` |
| FAM/* | Family pages | `Intel/Eventide/Family/*/index.html` |
| CPU/* | CPU core pages | `Intel/Eventide/CPU/*/index.html` |
| GPU/* | GPU pages | `Intel/Eventide/GPU/*/index.html` |
| TILE/* | Tile pages | `Intel/Eventide/Tile/*/index.html` |
| SKU | SKU pages | the 107 pages under `Intel/Eventide/SKU/` (the count is how many of them carry the line) |

The V1 quotes in sections 1–2 were checked by `audit_check.py` (226 V1 quotes, 0 misses), which matches each one against the page text with whitespace normalised. The "Francis picked" column in section 2b quotes `FRANCIS-DECISIONS.md`, and section 3 quotes the V2 docs.

Where a SKU page conflicts with a family page, the **family page wins** (Francis, Dec 18).

---

## 1. What V1 says the Thread Director is

### 1.1 Identity and placement

- TD hero: "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency."
- TD hero stats: "<100ns" Decision Latency · "4,000×" AFFINITY Power Envelope · "5" Core Classes Managed · "372" CPU Cores Orchestrated.
- TD Silicon Placement: "The Thread Director lives inside the FOveros 2.0 interconnect fabric — a smart mux/demux layer between cache, cores, GPU command queues, and I/O. It receives telemetry from every tile and makes dispatch decisions before the OS scheduler even sees a runnable thread ."
  - The diagram feeds the "Thread Director Tile" from five inputs:
    - "Thermal Monitor Mesh"
    - "LPNPU Co-Pilot · GNA Assist"
    - "AFFINITY™ Power Contract"
    - "GPU / NPU Escalation"
    - "FOveros 2.0 Photonic Bus"
- TD data sheet:

  | Field | V1 value |
  |---|---|
  | Tile Type | "Dedicated Scheduler (in-fabric)" |
  | Process Node | "Intel 04A" |
  | Decision Latency | "<100 nanoseconds" |
  | Core Classes | "5 (UHP/DP/SPE/UHE/LPE)" |
  | GPU Dispatch Class | "MESH/BVH · 2-stage (DP/UHE → SPE/LPE)" |
  | Per-Title GPU Tuning | "XeAPO (via LPNPU co-pilot)" |
  | Co-Pilots | "LPNPU (88 TOPS) + GNA" |
  | AFFINITY™ Contexts | "Battery / Adapter / Dock" |
  | AFFINITY™ Envelope | "0.5W – 2,000W (SKU-dependent)" |
  | Interconnect | "FOveros 2.0 Photonic" |
  | Thermal Monitoring | "Per-Core Real-Time" |
  | Power Draw | "~2-3W Typical" |

- HUB:
  - "Thread Director Tile Dedicated silicon scheduler tile."
  - "The Hardware Thread Director is not firmware."
  - "The Thread Director tile monitors every core's thermal headroom, instruction profile, and priority class simultaneously, and reassigns threads in hardware without OS intervention."
  - Spec strip: "Scheduling latency <100ns hardware Core classes managed 5 (UHP, DP, SPE, UHE, LPE) Process node Intel 14A-E (scheduler logic) LPNPU AI assist Yes — predictive dispatch OS dependency None — fully hardware-native".
  - "Complexity is managed by the dedicated Thread Director tile and FOveros 2.0 photonic scheduling bus, not software."
- CPU/SolarEclipse:
  - "The Thread Director tile is dedicated silicon, not firmware."
  - "Thread Director tile operates independently of all CPU cores."
- GLOSS: "A dedicated in-fabric scheduling tile making hardware-native, sub-100ns core/GPU/NPU placement decisions."
- SKU (107): "Dedicated in-fabric scheduling tile making sub-100-nanosecond core, GPU and NPU placement decisions — not a software layer."
- ROOT card (`data/cards.json`): "Hardware Thread Director" / "Per-core, per-frame, per-packet scheduling silicon."

### 1.2 Decision latencies

These are quoted from TD, "A Scheduler Tick Is An Eternity."

| Decision type | Latency | Mechanism |
|---|---|---|
| "Packet steering (Killer S1 fabric)" | "<1 ns" | "Real-time demux inside the controller fabric" |
| "Core wake / sleep" | "1–10 ns" | "Direct cache-coherency signal — no OS in the loop" |
| "Frequency & voltage scale" | "10–100 ns" | "PMIC pre-programmed from predicted load" |
| "GPU path swap (Druid ↔ 2D Kanvas)" | "100–500 ns" | "Frame-end detection, display tile redirect" |
| "Full tile power-gate (FOveros 2.0)" | "<1 µs" | "Hardware rail cut; dark photonic links leak nothing" |
| "OS scheduler tick (reference)" | "~1,000,000 ns" | "Software timer interrupt, fairness pass, migration" |

On the same page: "The Thread Director intercepts at the cache and dispatch level, where decisions land 1,000–10,000× faster than any scheduler tick — and where an entire GPU tile can be power-gated the instant work shifts away from it."

The TD comparison table gives "Decision Latency <100ns" for the HW Thread Director against "~10-50μs" for the OS Scheduler. The tick and the context-switch figures sit separately on the page.

### 1.3 Five core classes and four dispatch classes

**TD.**

| Class | V1 text |
|---|---|
| UHP · Solar Eclipse | "Flagship P-cores on Intel 04A… Thread Director targets UHP for burst compute, game physics, and V8 HyperBOOST sequencing." "32 cores (4×8-core tiles) · 10 GHz HyperBOOST" |
| DP · Sunset Cove | "Thread Director routes parallel compute, compilation, and data processing here." "24 cores · 5.2 GHz max turbo" |
| SPE · Venusmont | "Thread Director dispatches SPE when a workload wants hundreds of threads — rendering, encoding, server-class fan-out." "288+ cores · Intel 04A · 9-core clusters" |
| UHE · Lunar Eclipse | "Efficiency-first cores on Intel 06E. Background tasks and light interactive work land here, preserving thermal headroom for the performance tiles." "16 cores · Intel 06E · Low power" |
| LPE · Darkmont | "Always-on LP Island cores. Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep — without ever waking a compute tile." "16 cores · Intel 06E · Always-on" |

**Dispatch taxonomy, from the CPU pages.**

- CPU/LunarEclipse:
  - "TD dispatch priority Class 0 — First Assignment"
  - "Thread Director routes all new threads to UHE first."
  - "Only when the Thread Director's instruction profiler identifies that a thread genuinely requires the wider pipeline of a DP core (IPC-bound workloads), the higher clock of a UHP core (frequency-bound workloads), or the massive parallelism of the SPE cluster (throughput-bound workloads) does it migrate the thread to the Compute Tile."
  - "When a workload genuinely requires AVX-512 (ML inference, scientific compute, media encoding), the Thread Director will route it to UHP, DP, or SPE cores on the Compute Tile, where AVX-512 support is full-width."
  - "This flat cache access model — where every core in the system, regardless of tile, sees the same bLLC latency through the photonic fabric — is what allows the Thread Director to make clean dispatch decisions without worrying about cache residency."
  - UHE "Idle power (gate off) <0.2W", "DVFS granularity Per-cluster · multi-Vt ABB".
- CPU/SolarEclipse:
  - "TD dispatch class Class 1 — Frequency-Bound"
  - "This classification means the Thread Director will route a thread here only when it has determined — through instruction profiling and workload telemetry — that the thread's performance is genuinely constrained by clock frequency rather than core count or instruction width."
  - "by the time a thread reaches the scheduler, its destination core class has already been decided, and the target UHP core has pre-staged its TBM 5.0 frequency target accordingly."
  - "Thread Director classifies by instruction profile, not manual hints."
- CPU/SunsetCove:
  - "TD dispatch class Class 2 — IPC-Bound MT"
  - "Thread Director routes threads here when instruction-level parallelism is high and working set fits in the large L2 hierarchy."
- CPU/Venusmont:
  - "TD dispatch class Class 3 — Parallel Density"
  - "the cluster presenting as a single scheduling unit to the Hardware Thread Director"
  - "cluster-level scheduling · per-core fine power gate management · tile sleep/wake arbitration".
- CPU/Darkmont:
  - "The Hardware Thread Director classifies incoming work and routes background tasks, system telemetry, notification polling, audio playback, and ambient sensor processing to the LPE island."
  - "The Thread Director dynamically consolidates work onto the fewest possible clusters, maximizing the number of clusters in deep sleep at any given moment."
  - V1 gives the LPE **no** class number.
- SKU (107): "Thread Director Scheduling Classes", and the A3 page adds "5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class".

### 1.4 MESH/BVH, the sixth thread class

TD:

- "MESH/BVH is a dispatch class, not a sixth core — it routes ray-tracing acceleration-structure work onto existing cores, in two stages with different latency profiles."
- Stage 1 "Top-Tree Rebuild / Resort":
  - "Routed to DP · Sunset Cove under Performance / Unleashed AFFINITY. When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse ."
  - Label: "DP → UHE fallback · AFFINITY-selected".
- Stage 2 "Leaf-Level Bounding-Box Refit":
  - "Routed to idle SPE · Venusmont where present; on tiers without SPE it falls back to idle LPE · Darkmont ."
  - Label: "SPE → LPE fallback · never SPE-exclusive".
- "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns, no PCIe-equivalent round trip". V1 spells it "Foveros" here.

GPU/Elementalist repeats the stage 1 rule: "Stage 1's target likewise follows the active AFFINITY profile (DP under Performance/Unleashed, UHE under Balanced/Efficiency), an extension of Thread Director's existing profile-aware dispatch rather than a new mechanism."

### 1.5 Pipeline and prediction

**The TD pipeline steps.**

- 01: "Classify as latency-bound, throughput-bound, or memory-bound — per cache line, per frame, per packet."
- 02: "The LPNPU co-pilot runs Intel's on-chip workload prediction model; the GNA continuously pre-filters low-rate telemetry streams for it at microwatt cost."
- 03: "Query per-core thermal headroom and the active AFFINITY™ contract… the check costs nanoseconds, not ticks."
- 04: "Select the optimal core class, signal the OS with a dispatch hint, and pre-stage frequency, voltage, and cache state so the core is already at speed when the thread arrives."
- 05: "If a thread's character changes — compute-bound turns I/O-bound — migrate it and remember the lesson. The prediction model updates from every observed run".

**"Prediction, Not Reaction" (TD), with four channels.**

- GPU: "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives."
- CPU: "Apps and the OS can annotate threads ("latency-sensitive", "background"). Thread Director honors the hints, then refines them against observed behavior".
- Network: "SYN/ACK cadence flags interactive traffic; large TCP windows flag bulk transfers. Killer S1 packet steering happens in-fabric, with latency-sensitive flows routed to the fastest path."
- Power: "Near the thermal ceiling, arbitration turns conservative before throttling can happen. Under an efficiency AFFINITY, wake requests for big cores are simply denied — politely, in hardware."

**"LPNPU Co-Pilot Mode" (TD).**

- "the Thread Director was designed from day one to work with the LPNPU (88 TOPS, <1.4W, always-on) and the GNA ."
- "The GNA handles continuous, microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does."
- "proactive core preparation : frequency scaling, voltage adjustment, and cache pre-warming before threads become runnable".

The co-pilot benefits are "Sub-100ns Dispatch Advantage", "Predictive Core Preparation", "Behavioral Learning", "Thermal Foresight" and "Always-On Supervision" / "GNA keeps watch at microwatt cost while tiles sleep".

**The same role on other pages.**

- HUB:
  - "A new capability in Eventide: the HW Thread Director now operates in co-pilot mode with the LPNPU ."
  - "The always-on Low Power NPU (88 TOPS, Intel 06E) runs a lightweight on-chip AI scheduling model that predicts workload class in advance — feeding predictive dispatch decisions to the Thread Director before threads even become runnable."
  - "Running at under 1.4W peak, the LPNPU never sleeps".
- TILE/LPNPU: "Hardware Thread Director Co-Pilot Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable."
- SKU (87): "LPNPU delivers always-on inferencing — wake-on-voice, presence sensing, and Thread Director's predictive co-pilot — within a sub-1.5W envelope, and never powers down."

### 1.6 GPU, NPU and memory roles

- TD XeAPO:
  - "Intel Application Optimization — part of Dynamic Tuning Technology, working alongside Thread Director — currently tunes only CPU thread scheduling per title."
  - "XeAPO extends the same per-title profile system to GPU dispatch".
  - The knobs are "Kachelraster bin size", "VRS 3.0 aggressiveness", "SBP / KPA residency policy" and "Wavefront occupancy targets", running "through the same LPNPU predictive co-pilot… not a separate system, not new hardware."
- GPU/Elementalist: VRS 3.0 is "selected by the LPNPU co-pilot's predictive model — the same silicon that drives Thread Director's dispatch."
- TD feature matrix, GPU/NPU Escalation: "Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip."
- TILE/HNPU:
  - "The Hardware Thread Director coordinates task routing between HNPU and LPNPU, escalating background AI workloads upward only when power budget and thermal headroom permit sustained execution."
  - "Hardware Thread Director: Escalation Model Level 1: LPNPU Always-on, low-power background AI."
- HUB:
  - "FOveros 2.0 photonic arbitration + HW Thread Director allow four discrete Arc E1080 tiles to present as a single render device to drivers and games — unified command queues, unified framebuffer."
  - "HW Thread Director dynamically routes hot data" (Kache Kore).
- SKU:
  - "4× E1080 appear as a single render device via FOveros 2.0 + Thread Director" (X9).
  - "2× E1080 appear as a single render device via FOveros 2.0 + Thread Director" (X7).
  - "FOveros 2.0 photonic · direct link to Kache Kore™ and Thread Director" (46).
  - "Scheduled by Thread Director alongside LPNPU and GPU XMX5 engines" (38).
- TILE/ZAM:
  - "The Hardware Thread Director’s workload classification feeds directly into the memory scheduler".
  - "The Hardware Thread Director and memory scheduler automatically place data on the optimal tier: hot working sets on Kache Kore™ bLLC, active runtime data on ZAM, large datasets and staging buffers on DDR6."
  - "The Hardware Thread Director coordinates the pre-fetch engine, using workload classification to predict which data will be needed next and begin staging it before the GPU requests it."
  - "Data flows automatically through tiers via Hardware Thread Director predictive pre-fetch."

### 1.7 V8 HyperBOOST and thermal

- TD feature matrix: "Coordinates UHP octets in the Ford Mustang V8 offset firing order, pre-scheduling burst windows to sustain effective 10 GHz throughput inside the thermal budget."
- TD feature matrix, Thermal Budget Management: "Continuous per-core thermal telemetry with predictive headroom analysis. Threads route away from hot silicon before throttling can ever begin."
- HUB: "Pre-schedules UHP burst firing windows using TBM 5.0 thermal data — coordinates the 1-4-6-3-8-5-7-2 offset sequence"; "Hardware Thread Director pre-schedules burst windows."
- CPU/SolarEclipse:
  - "During V8 HyperBOOST burst sequences, the Thread Director pre-emptively modulates each core's burst window duration based on real-time thermal readings — distributing thermal budget across the 8-core firing sequence before any core approaches its safe ceiling."
  - "The Hardware Thread Director automatically disables V8 HyperBOOST when running on battery."
  - "Burst window 8–40 ms per cycle", "Thermal data source TBM 5.0 real-time".
  - **Ford lineage:** "Ford's powertrain thermal engineering contributed critical insights on heat distribution and sustained-power management under cyclic maximum load — directly informing the thermal model used by the HW Thread Director's burst scheduler."
- SKU (107):
  - "V8 HyperBOOST — an 8–40ms hardware-scheduled burst clock above sustained Max Turbo, thermally gated and scheduled entirely by Thread Director."
  - "Per-core and per-tile digital thermal sensors feeding Thread Director's burst and throttle decisions."

### 1.8 AFFINITY™

- TD: "AFFINITY™ is the contract between the OS, the Thread Director, and every tile on the package… Profiles are dynamic — generated and refined in real time by the HW-TD and the LPNPU — and simultaneously user-choosable on NewGen's custom OS."
- TD contexts:
  - "ON BATTERY 0.5W – 45W envelope":
    - SUPERSAVER 0.5 – 5W
    - CASUAL 1 – 12W
    - BALANCED (capped) 15 – 45W
    - "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here."
  - "ON ADAPTER 15W – 175W envelope":
    - BALANCED 15 – 45W
    - PERFORMANCE 55 – 175W
  - "IN THE DOCK Up to 2,000W envelope":
    - PERFORMANCE+ 175 – 300W
    - UNLEASHED Up to 2,000W
    - V8 HyperBOOST Enabled
  - The log chart labels the top profile "UNLEASHED 300 – 2,000W".
- TD feature matrix, AFFINITY™ Enforcement: "wake vetoes, envelope caps, and profile transitions land in sub-millisecond time — dynamic by AI, overridable by you."
- TD: "with the Thread Director enforcing interactivity first and spending watts only where a human would notice their absence."
- HUB:
  - "The Thread Director is also the enforcement engine behind System AFFINITY™ — Eventide's hardware power identities."
  - The profile table has "LPNPU solo managed" (CASUAL) and "HW-TD + LPNPU managed" (BALANCED, PERFORMANCE).
- SKU (107) and GLOSS: "Supersaver / Efficiency / Balanced / Performance / Unleashed profiles, hardware-enforced by Thread Director and the LPNPU co-pilot."
- SKU tile-state tables:
  - "LP Island active for everyday light use — Compute Tiles and GPU tiles stay parked unless woken by Thread Director." (58)
  - "LP Island active for everyday light use — MFX/IPU and the LPNPU wake on demand under Thread Director." (49)
  - "Sustained Max Turbo across all active tiles — … thermally gated by Thread Director." (58 + 49)

### 1.9 Power, gating and quiescence

- TD:
  - "True Tile Power-Cut": "FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely ."
  - "Refresh On Demand": "The display pipeline drops below the industry's 1Hz floor — to zero ."
  - "The OS Stops Ticking": "the kernel itself goes fully tickless: between events the system literally stops , with the GNA standing watch."
  - "Smoothness-First Arbitration": "Under any envelope, UI threads outrank everything."
- TD feature matrix:
  - "Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions. Dark fiber-optic links leak nothing while tiles sleep."
  - System Quiescence: "Coordinates refresh-on-demand (0Hz display) and the tickless OS idle state — the whole machine goes still between events, and wakes before you notice it was gone."
  - Performance Telemetry: "Real-time instruction profiling, branch accuracy, and bandwidth monitoring — streamed to the LPNPU for continuous learning and adaptation."
- SKU (107): "Full ACPI C-state support across all five core classes."
- SKU (87): "The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down."

### 1.10 Day in the life and measured impact (TD, X9 599HKX)

**Day in the life.**

| Scenario | V1 text |
|---|---|
| Reading on the train | "0.8W", "LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and Druid all power-cut. The OS ticks only when you do." |
| Video call | "6W", "UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio." |
| Workstation build | "120W", "DP and SPE fan out across the compile; UHP takes the linker's critical path. LP Island keeps the desktop responsive throughout." |
| Render | "1,850W", "All 372 cores. All four E1080 tiles. V8 HyperBOOST sequencing at 10 GHz." |

**Measured impact.**

- PPW uplift vs the OS scheduler: Gaming "+42%", Compilation "+44%", Rendering "+56%", ML Inference "+64%".
- "+48% Average PPW Improvement", "97% Performance Retention", "34% Throttling Reduction".
- "<100ns Decision Overhead 500× faster than OS scheduler context switches".
- Power chart:
  - "LPE Max (5W)", "UHE Max (10W)", "Compute Tile (25W)", "Web, Docs, Video ~5W", "FAST RAMP-DOWN Lower idle power".
  - "Gaming workload uses LPiGPU only (E1080s gated)".

### 1.11 Family pages

- FAM/Atom500: "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore." "0.05W Idle floor". "A3 is LPE-only".
- FAM/AtomUltra500: "Built From Killer S1 → Arc Druid → 2DKanvas → Thread Director → Darkmont (LPE)".
- FAM/CoreUltra500: "Full AFFINITY™ power system, Supersaver → Unleashed"; "Built From Solar Eclipse (UHP) → Venusmont (SPE) → Elementalist GPU → Arc Druid → Thread Director".
- FAM/CoreXeon500: "The top of the Eventide stack — vPro, Pluton, full AFFINITY™." "2000W Unleashed, docked".
- FAM/Core500: "LP Island only, Arc Druid iGPU"; "LPNPU AI, 88 TOPS always-on"; "HNPU present in a low-power configuration". The page does not name the Thread Director.
- FAM/CoreI500: "Compute Tile only, no LP Island, no NPU, no ZAM"; "No Low Power Island — classic always-on design"; "No NPU — HNPU and LPNPU both disabled". The page does not name the Thread Director or AFFINITY.
- HUB: "Intel Atom returns as Eventide's phone/mobile SoC tier — the same LP Island, Arc Druid and Thread Director architecture as Core 500, rescaled for a phone chassis."

### 1.12 Partner and real-world lineage

- **Intel (real).**
  - Thread Director shipped with Alder Lake (2021) as a hardware feedback unit that gives the OS scheduler class hints. V1's own trademark line lists "Thread Director" as an Intel trademark.
  - Intel Application Optimization (APO) shipped with 14th-gen Core (Oct 2023) and runs inside Dynamic Tuning Technology. Sources: [Intel support 000095419](https://www.intel.com/content/www/us/en/support/articles/000095419/processors.html), [Tom's Hardware](https://www.tomshardware.com/news/application-optimizer-31-percent-higher-fps-on-i9-14900k).
  - V1 builds XeAPO on APO.
- **Ford:** the V8 offset firing order, and the burst-scheduler thermal model (CPU/SolarEclipse quote in 1.7).
- **Lightmatter:** the photonic fabric that TD lives in (ROOT: "rides an Intel Eventide iDP link across Lightmatter photonic fabric, gets scheduled by Hardware Thread Director").
- **Killer (OPPO × Intel):** in-fabric packet steering, "<1 ns".
- **Intel spearhead remark** (`data/quotes.json`): "Every tile on this chip only works because the scheduling silicon underneath it never sleeps on the job — Hardware Thread Director is the reason the rest of NewGen gets to argue about optics and sound instead of about jitter."
- **Intel division blurb** (`data/divisions.json`): "Hardware Thread Director".
- B&O wH105 and Sonoral do not mention the Thread Director.

---

## 2. Places where V1 contradicts itself (Francis to rule; nothing decided here)

| # | Conflict | Where |
|---|---|---|
| V1-C1 | Process node: "Intel 04A" vs "Intel 14A-E (scheduler logic)" | TD data sheet vs HUB spec strip |
| V1-C2 | Cores orchestrated: "372" (TD stat and day-in-the-life) vs 4×8 UHP + 24 DP + 288 SPE + 16 + 16 = 376 (TD class roster) | TD |
| V1-C3 | The LPNPU is "always-on", "never sleeps" and "never powers down", yet "prediction never sleeps even when the LPNPU does" | TD vs HUB, SKU |
| V1-C4 | Hints: "Thread Director honors the hints" vs "classifies by instruction profile, not manual hints" | TD vs CPU/SolarEclipse |
| V1-C5 | Profile names. TD uses Supersaver / Casual / Balanced / Performance / Performance+ / Unleashed. SKU, GLOSS and Elementalist use Supersaver / Efficiency / Balanced / Performance / Unleashed. TD also writes "Balanced / Efficiency AFFINITY". | TD vs SKU, GLOSS |
| V1-C6 | Unleashed range: "Up to 2,000W" next to PERFORMANCE+ 175–300W, vs the chart's "300 – 2,000W" | TD |
| V1-C7 | Core i500 has "No NPU — HNPU and LPNPU both disabled" and "No Low Power Island". Yet: <br>• SKU (107) says AFFINITY is "hardware-enforced by Thread Director and the LPNPU co-pilot" <br>• SKU (87) says "The LP Island is present on every Eventide SKU" <br>• TD says "Every SKU … can live here" ("LP Island first") <br>• XeAPO runs only "via LPNPU co-pilot" <br>The family page wins, so V1 leaves the i500's predictor, battery context and XeAPO unexplained. | FAM/CoreI500 vs SKU, TD |
| V1-C8 | The co-pilot GNA ("Co-Pilots LPNPU (88 TOPS) + GNA") is on the TD page, but no family page lists a GNA | TD vs FAM/* |
| V1-C9 | Atom A3 SKU page: "5 hardware classes (UHP/DP/SPE/UHE/LPE)" on an LPE-only part | SKU A3-533U vs FAM/Atom500 |
| V1-C10 | Tile wake. TD says "Full power-cut of idle tiles in microseconds" and "<1 µs" for a full tile gate, while also giving "Core wake / sleep 1–10 ns". The ns figure is for a core already on a powered tile; the µs figure is for a dark tile. The two are consistent once read that way, and the reading is noted so that V2 does not merge them. | TD |
| V1-C11 | Spelling: "Foveros 2.0" in the MESH/BVH paragraph vs "FOveros 2.0" everywhere else | TD |

---

## 2b. Clashes between V1 and Francis's own picks (Francis to rule; no recommendation)

| # | V1 says | Francis picked |
|---|---|---|
| VP-1 | Process node: TD data sheet "Intel 04A"; HUB "Intel 14A-E (scheduler logic)" | The Thread Director on Intel 06E, under the Dec 15 node card ("Everything from 04A, 06E, 14A-E, and FOveros 2.0, elementalist, I approve.") |
| VP-2 | A single "Dedicated Scheduler (in-fabric)" tile; no spare directors stated | "HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares)" |

---

## 3. Where the rejected V2 work missed or contradicted V1

**Contradictions.**

1. **Wake latency.** Rounds 11–12 (`v2-notes.md` 3i/3j, `sim/gating_wake.py`) used a 2 µs island wake and a 5 µs package wake as "Eventide" figures. V1 gives "Core wake / sleep 1–10 ns" and a full tile gate of "<1 µs".
2. **Pre-wake re-proposed.** The "predictive pre-wake" lever (P2/P9/P11, round 12 "wake 230 µs → 0 µs with pre-wake") is V1: "proactive wake from LPNPU predictions", "wakes before you notice it was gone", "pre-stage frequency, voltage, and cache state".
3. **Wrong baseline.** Round 12 used Linux `intel_idle` Alder Lake C-states (230 µs C10) as the OS baseline. V1's own OS "goes fully tickless … with the GNA standing watch", and V1 compares against "~10-50μs" OS decisions and the ~1 ms tick.
4. **Outcome contradicts V1.** Round 12 concluded "core-island mW parity" with an OS governor, and "throughput/joules equal within 1%" under X9 heavy load. V1 states PPW +42/+44/+56/+64% (+48% average), "97% Performance Retention", "34% Throttling Reduction" and "FAST RAMP-DOWN Lower idle power". The V2 models left out V1's mechanisms (pre-staged DVFS in 10–100 ns, burst-window thermal sequencing, consolidation onto the fewest clusters), so they could not reproduce V1. The fault is in the models, not in V1.
5. **Decision granularity.** The 100 µs epoch model (`placement_oracle.py`, `worst_case.py`) contradicts "per cache line, per frame, per packet".
6. **Placement taxonomy.** V2 placed threads by lat/thr/mem kinds plus an EDP oracle and ignored V1's dispatch classes:
   - Class 0 UHE first assignment
   - Class 1 frequency-bound UHP
   - Class 2 IPC-bound DP
   - Class 3 parallel-density SPE
   - the AVX-512 routing rule
   - the "fewest possible clusters" consolidation
   
   C5 "LPE = Class 4" was invented; V1 gives the LPE no class number.
7. **Process node.** Moved to V1-vs-pick clash VP-1 in section 2b, because the 06E move came from Francis's Dec 15 node card.
8. **Core count.** C2's default of 376 overrode V1's stat "372" instead of listing it as V1-C2.
9. **Spares.** Moved to V1-vs-pick clash VP-2 in section 2b, because the spares are Francis's own decision.
10. **GNA role.** C8 flipped the GNA/LPNPU roles back and forth, and round 13 made the i500 predictor run on a director core. In V1 the GNA's role is to "pre-filters low-rate telemetry streams" *for* the LPNPU, and to stand watch while the OS is tickless. It is not a standalone predictor.
11. **Leaf/root topology.** P5 (leaf directors + root, X9 9 directors) was written as if it replaced V1's single "Dedicated Scheduler (in-fabric)" tile. It never said what becomes of the "smart mux/demux layer" placement. Francis's own scalable director-cores decision stands, but it must be written as living inside V1's in-fabric tile.
12. **LPE gating.** The gating models cut LPE islands in standby. V1: "Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep".
13. **Power draw.** The "root idle 6–35 µW" figure was given with no link to the V1 data sheet's "~2-3W Typical" and no explanation of the gap.

**V1 roles that V2 never modelled or wrote in.**

14. MESH/BVH two-stage dispatch: AFFINITY-selected DP→UHE, SPE→LPE, nodes into Kache Kore at sub-8 ns.
15. XeAPO: per-title GPU tuning of Kachelraster bin size, VRS 3.0, SBP/KPA residency and wavefront occupancy.
16. Three of the four prediction channels (GPU frame classification, network flow analysis, power budget awareness), and the CPU hint/history channel.
17. GPU/NPU escalation to E1080, Druid, 2D Kanvas, HNPU and LPNPU. The HNPU↔LPNPU escalation model, Level 1 LPNPU.
18. GPU path swap Druid ↔ 2D Kanvas in 100–500 ns at frame end.
19. ZAM/Kache tier placement, and coordination of the predictive pre-fetch engine.
20. Unification of 4× (X9) and 2× (X7) E1080 into one render device.
21. V8 HyperBOOST:
    - burst-window modulation from TBM 5.0 thermal data
    - the 1-4-6-3-8-5-7-2 order
    - automatic disable on battery
    - Ford lineage
22. AFFINITY contexts (Battery / Adapter / Dock) and the profile sets:
    - "LPNPU solo managed" vs "HW-TD + LPNPU managed"
    - wake vetoes
    - sub-millisecond profile transitions
23. Refresh-on-Demand coordination and System Quiescence with the tickless OS.
24. Killer S1 packet steering in under 1 ns.
25. Smoothness-first arbitration ("UI threads outrank everything").
26. Kache Kore hot-data routing, and the flat bLLC latency that dispatch relies on.
27. Thermal Monitor Mesh, per-core and per-tile DTS, and "Full ACPI C-state support across all five core classes".
28. The day-in-the-life scenarios (0.8 / 6 / 120 / 1,850 W). V2 used its own synthetic traces instead.
29. Partner lineage: real Intel TD 2021, APO/DTT, Ford, Lightmatter, Killer.

**Family handling.**

30. The family audit (rounds 11–13) read the SKU pages first, and some family facts had to be fixed afterwards: the i500 GNA, and LPNPU 88 everywhere. V1-C7 (the i500's predictor, XeAPO and battery context with no NPU and no LP Island) was never raised as a V1 conflict. V2 picked a default (predictor on a director core) on its own.

---

## 4. What is rejected

The following are all **REJECTED**:

- Every V2 pitch, default and figure in `v2-notes.md` 3–3k, `REPORT.md`, `SUMMARY.md` and the deck. That covers:
  - P2–P11
  - C1–C8 defaults
  - rounds 10–13
  - the 0.04% / 6.3% gap figures
  - wake 230→0 µs
  - 5.3–7.6× package figures
  - metering ±0.58%
  - sensor-to-cut 0.31 µs
  - director counts
  - i500 director-core predictor
- The `sim/` tools remain as code, but none of their outputs is a proposal.

---

## 5. Decisions that stand (Francis's own, `../../FRANCIS-DECISIONS.md`)

- HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares).
- Power and clocks are fully dynamic: AFFINITY and HWTD adapt to the environment, and every chip idles below 1 W.
- HWTD gates everything (never "envelope gated"); AFFINITY is an instruction to HWTD.
- Island Sense Mesh sensors are shared with HWTD telemetry.
- Per-island regulators have ~10 mA budgets allotted by HWTD.
- HWTD enforces Tj ≤105 °C.
- Hardened latches hold the HWTD director state.
- The fault detectors are HWTD telemetry sensors.
- Ageing monitors feed HWTD, and HWTD fences only on real failure.
- Nodes approved: 04A, 06E, 14A-E, FOveros 2.0. These were locked, and are reopened for this audit per Francis, Dec 18.

---

## 6. V1 technologies the V2 docs must carry (unless superseded, naming the replacement)

Each item stays in V2 as written in V1. Nothing below is superseded yet. A row changes only when Francis approves a replacement, and the replacement is named in that row.

| V1 technology (TD role) | V1 source | V2 status |
|---|---|---|
| Dedicated in-fabric scheduler tile, smart mux/demux in FOveros 2.0 | TD, HUB, SKU | carried |
| Process node Intel 04A (TD); hub says 14A-E for scheduler logic | TD, HUB | V1-C1 and VP-1 (Francis's 06E pick) open |
| <100 ns decisions; 1–10 ns core wake; 10–100 ns DVFS via pre-programmed PMIC; <1 µs tile gate | TD | carried |
| 5 core classes: UHP Solar Eclipse 04A, DP Sunset Cove, SPE Venusmont 04A, UHE Lunar Eclipse 06E, LPE Darkmont 06E | TD, CPU/* | carried |
| Dispatch Classes 0–3 (UHE first, UHP freq-bound, DP IPC-bound, SPE parallel density); AVX-512 routing; fewest-cluster consolidation | CPU/* | carried |
| MESH/BVH two-stage dispatch class | TD, GPU/Elementalist, SKU | carried |
| LPNPU co-pilot (88 TOPS, <1.4 W, 06E) + GNA pre-filter / tickless watch | TD, HUB, TILE/LPNPU | carried (i500: V1-C7 open) |
| Four prediction channels (GPU frame, CPU hint and history, network flow, power budget) | TD | carried |
| 5-step pipeline incl. OS dispatch hint and pre-staging | TD | carried |
| XeAPO (APO/DTT lineage) | TD, GPU/Elementalist | carried |
| GPU/NPU escalation; HNPU↔LPNPU escalation model | TD, TILE/HNPU | carried |
| Druid ↔ 2D Kanvas path swap | TD | carried |
| E1080 multi-tile unification (4× X9, 2× X7) | HUB, SKU | carried |
| ZAM/Kache/DDR6 tier placement + predictive pre-fetch; Kache hot-data routing | TILE/ZAM, HUB | carried |
| V8 HyperBOOST sequencing (1-4-6-3-8-5-7-2, 8–40 ms, TBM 5.0, battery auto-disable, Ford thermal model) | TD, CPU/SolarEclipse, HUB, SKU | carried |
| Thermal budget management, Thermal Monitor Mesh, per-core/per-tile DTS | TD, SKU | carried |
| AFFINITY™ contexts and profile sets, wake vetoes, sub-ms transitions, user override on NewGen OS | TD, HUB, SKU | carried; V1-C5/C6 open |
| True Tile Power-Cut; Tile Sleep/Wake Orchestration | TD | carried |
| Refresh On Demand coordination; System Quiescence; tickless OS | TD | carried |
| Smoothness-First Arbitration | TD | carried |
| Killer S1 in-fabric packet steering | TD | carried |
| Performance telemetry streamed to the LPNPU; behavioural learning | TD | carried |
| Full ACPI C-states across five classes | SKU | carried |
| LPE kept alive through standby; LP Island last domain to power down | TD, SKU | carried (i500 has no LP Island) |
| Power draw ~2–3 W typical | TD | carried |
| Measured impact: +42/+44/+56/+64% PPW, +48% avg, 97% retention, 34% throttling reduction | TD | carried |

---

## 7. V1 restored in V2 (coordinator approval, Dec 18 11:11 UTC)

On every point below, V2 had only a proposal and V1 had a statement, so V2 now carries the V1 statement. These lines replace the rejected V2 figures wherever `REPORT.md` and `v2-notes.md` give them.

**Latencies.**

| Decision | V1 latency (now V2) | Rejected V2 figure it replaces |
|---|---|---|
| Core wake / sleep | 1–10 ns | 2 µs island, 5 µs package |
| DVFS, PMIC pre-programmed from predicted load | 10–100 ns | — |
| Druid ↔ 2D Kanvas swap | 100–500 ns | — |
| Full tile gate | <1 µs | — |
| Killer S1 packet steering | <1 ns | — |
| Every decision | <100 ns | — |

The OS reference is V1's own: a "~1,000,000 ns" tick and "~10-50μs" OS decisions. V2 no longer uses an intel_idle baseline.

**Results.** These are V1's, and V2 carries them:

- PPW uplift vs the OS scheduler: Gaming +42%, Compilation +44%, Rendering +56%, ML Inference +64%, +48% average.
- 97% performance retention and 34% throttling reduction.
- "FAST RAMP-DOWN Lower idle power".

The V2 "core-island mW parity" and "joules within 1%" findings are withdrawn.

**How dispatch works.**

- Classification is "per cache line, per frame, per packet". The 100 µs epoch model is withdrawn.
- The dispatch classes are V1's:
  - Class 0 UHE first assignment
  - Class 1 frequency-bound UHP
  - Class 2 IPC-bound MT DP
  - Class 3 parallel-density SPE, with the 9-core cluster as one scheduling unit
- AVX-512 work goes to the Compute Tile, and work is consolidated onto the fewest LPE clusters.
- The LPE has no class number. "LPE = Class 4" is withdrawn.
- MESH/BVH is the GPU-coupled dispatch class.

**Co-pilots.**

- The LPNPU co-pilot runs the prediction model.
- The GNA "continuously pre-filters low-rate telemetry streams for it at microwatt cost" and keeps watch while the OS is tickless. It is not a standalone predictor.
- On the i500 (V1-C7) the question stays open for Francis.

**Standby.** "Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep". V2 never cuts the LPE in standby, and the LP Island is the last domain to power down.

**V1 roles written in.** Every V1 role in section 3 items 14–29 is a V2 role, as quoted in section 1:

- MESH/BVH
- XeAPO
- the four prediction channels, including hints and history
- GPU/NPU escalation, with the HNPU↔LPNPU escalation model
- the Druid↔2D Kanvas swap
- ZAM/Kache/DDR6 tier placement and predictive pre-fetch
- E1080 unification
- V8 HyperBOOST sequencing (1-4-6-3-8-5-7-2, 8–40 ms windows from TBM 5.0, auto-disable on battery, Ford thermal model)
- AFFINITY contexts, profile sets, wake vetoes and sub-ms transitions
- Refresh-on-Demand and System Quiescence
- Killer S1 steering
- Smoothness-First Arbitration
- Kache hot-data routing
- the Thermal Monitor Mesh, per-core and per-tile DTS, and ACPI C-states
- the day-in-the-life envelope (0.8 / 6 / 120 / 1,850 W)
- the Intel TD/APO, Ford, Lightmatter and Killer lineage

**Still open for Francis:**

- the 11 V1 self-conflicts (section 2)
- the two V1-vs-pick clashes (section 2b)
