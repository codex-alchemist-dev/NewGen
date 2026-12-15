# Dossier 14 — Hardware Thread Director (HWTD) tile

Source: `main` @ e240fba. `Technology_ThreadDirector.txt` (115 KB HTML), `HUB.txt:367-368, 495-583`, catalog `threaddirector`. AFFINITY gets its own dossier (15).
Reminder (coordinator-mistakes #9): V1 HWTD latency is **<100 ns, "500× faster"**; the "~10–50 µs" is the OS scheduler. Don't mix them.

## 1. What it is
Dedicated scheduler silicon, "woven into the FOveros 2.0 photonic fabric", arbitrating 5 CPU core classes (+ a MESH/BVH dispatch class) at <100 ns, sleeping/waking tiles, escalating to GPU/NPU, sequencing V8 HyperBOOST, and enforcing AFFINITY. Co-piloted by LPNPU (prediction model) and GNA (microwatt pre-filtering). Also drives XeAPO per-title GPU tuning.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Dedicated Scheduler Silicon · Hardware Thread Director · AFFINITY™" |
| Headline | "Intelligence That Never Waits." |
| Lede | "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency. And through AFFINITY™, that same engine gives one physical chip many identities: the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock — without ever feeling like a different machine." |
| Badges | "Dedicated Tile" · "Sub-100ns" · "5-Class Scheduling" · "LPNPU + GNA Co-Pilots" · "AFFINITY™ 0.5W → 2,000W" |
| Stats | "<100ns Decision Latency" · "4,000× AFFINITY Power Envelope" · "5 Core Classes Managed" · "372 CPU Cores Orchestrated" |
| Section headlines | "A Scheduler Tick Is An Eternity." · "Five Core Classes. One Unified Intelligence." · "A Sixth Class. MESH/BVH." · "Per-Title Tuning, Now On The GPU." · "Hardware Arbitration Architecture" · "Hardware Scheduling Pipeline" · "Prediction, Not Reaction." · "LPNPU Co-Pilot Mode — Why a scheduler needs an NPU" · "One Chip. Every Identity." · "Not A Throttle. A Philosophy." · "A Day In The Life" · "Hardware vs. Software Scheduling" · "Performance Benefits" · "Core Capabilities" · "Technical Specifications" |
| Hub section | "Dedicated Scheduler Silicon · HW Thread Director" / "Thread Director" / "Unified Intelligence." / "The Hardware Thread Director is not firmware. It is dedicated silicon…"; "software schedulers simply cannot respond fast enough" |
| Hub feature card | "Thread Director Tile — Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency." |
| Catalog | tagline "Intelligence that never waits."; "plus a sixth GPU-coupled dispatch class for RT/BVH work"; "Co-pilots with LPNPU and GNA" |
| Memory (Francis Dec 15) | Eventide core principle "scalability through cores": a HWTD good enough that scheduling more cores is never the problem. |

## 3. Specs
| Spec | TD page | Hub | Catalog |
|---|---|---|---|
| Node | **Intel 04A** | **Intel 14A-E (scheduler logic)** | **Intel 04A** |
| Latency | <100 ns | <100 ns | <100 ns |
| Power | ~2–3 W typical | — | — |
| OS dependency | "signal the OS with a dispatch hint"; "the OS is a partner, never a bottleneck" | "None — fully hardware-native" | "not polled by an OS scheduler" |
| Core classes | 5 + MESH/BVH dispatch class | 5 | 5 + sixth GPU-coupled |
| Cores orchestrated | 372 | — | — |
| Co-pilots | LPNPU (88 TOPS) + GNA | LPNPU | LPNPU + GNA |
| Thermal | per-core real-time | | |
| Envelope | 0.5–2,000 W (SKU-dependent) | | |
| Per-title GPU | XeAPO (via LPNPU) | | |

**Latency ladder (verbatim)**: "Packet steering (Killer S1 fabric) <1 ns" · "Core wake / sleep 1–10 ns — Direct cache-coherency signal" · "Frequency & voltage scale 10–100 ns — PMIC pre-programmed from predicted load" · "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns" · "Full tile power-gate (FOveros 2.0) <1 µs — Hardware rail cut; dark photonic links leak nothing" · "OS scheduler tick (reference) ~1,000,000 ns".
**Core roster on TD page**: "UHP · Solar Eclipse — 32 cores (4×8-core tiles) · 10 GHz HyperBOOST"; "Data Path DP · Sunset Cove — 24 cores · 5.2 GHz max turbo"; "Spatial Processing Engine SPE · Venusmont — 288+ cores · Intel 04A · 9-core clusters"; "UHE · Lunar Eclipse — 16 cores · Intel 06E"; "Low Power Execution LPE · Darkmont — 16 cores · Intel 06E · Always-on".
**Hub dispatch map**: LATENCY → UHP · THROUGHPUT → DP · PARALLEL → SPE · BALANCED → UHE · BACKGROUND → LPE · AI TASK → HNPU/LPNPU · GRAPHICS → Arc E1080 / Druid.
**Pipeline**: 01 Thread Classification · 02 LPNPU/GNA Prediction · 03 Thermal, Power & AFFINITY Check · 04 Core Selection & Dispatch · 05 Observe, Learn, Migrate.
**Prediction channels**: GPU (frame classification; "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark") · CPU (hints & history) · Network (SYN/ACK cadence; Killer in-fabric steering) · Power (budget awareness; "wake requests for big cores are simply denied — politely, in hardware").
**MESH/BVH**: Stage 1 top-tree rebuild → DP (Perf/Unleashed), fallback UHE; Stage 2 leaf refit → SPE, fallback LPE; "RTU5 performs only ray–AABB and ray–triangle intersection; it never builds trees."
**XeAPO**: Kachelraster bin size · VRS 3.0 aggressiveness · SBP / KPA residency policy · wavefront occupancy.
**Measured impact**: "+48% Average PPW Improvement" · "97% Performance Retention (2+ min thermal load)" · "34% Throttling Reduction" · "<100ns Decision Overhead — 500× faster than OS scheduler context switches".
**SW comparison table**: HWTD <100 ns vs OS ~10–50 µs; HW-only features: tile power-cut, real-time thermal, AI co-pilot, pre-thread frequency scaling, AFFINITY, refresh-on-demand coordination, V8 HyperBOOST, GPU/NPU escalation.

## 4. Connections
Every core class, LPNPU, GNA, HNPU, Elementalist/Druid/2DKR (escalation, path swap), Display (refresh-on-demand, redirect), Killer S1 (packet steering), Kache (hot-data routing, BVH nodes), ZAM controller (workload class feeds memory scheduler; DirectStorage prefetch), PSM (power sequencing overlap), AFFINITY, V8 HyperBOOST/TBM 5.0.

## 5. Lineage
Intel Thread Director (Alder Lake, 2021) as the software-assisted ancestor (implicit); Intel APO / Dynamic Tuning Technology → XeAPO (explicit).

## 6. Inconsistencies & errors
1. **Node**: hub 14A-E vs TD page + catalog 04A.
2. **"372 CPU Cores Orchestrated"** vs its own roster 32+24+288+16+16 = **376** (and tile-sizes' 86 cores/tile ×4 + 32 LP = 376). Either SPE is 284 or the 372 is wrong. (Check SKU data: see cross-checks.)
3. **Core-class name expansions disagree across pages**: DP = "Dense Performance" (hub) vs "Data Path" (TD, LPNPU); SPE = "SPammable E-Core" (hub) vs "Spatial Processing Engine" (TD) vs "Scalar Parallel Engine" (catalog); LPE = "Low Power Efficiency" (hub) vs "Low Power Execution" (TD).
4. **OS dependency**: hub "None"; TD page sends "a dispatch hint" to the OS. HNPU page: GPU XMX5 Level 3 "driven by OS scheduling".
5. **TD power ~2–3 W typical** can't fit the Supersaver envelope (0.5–5 W, "0.8W reading on the train") unless the TD itself is mostly gated — but it's the enforcement engine. A V2 must give HWTD a µW-class always-on slice.
6. **"DP/UHP power-gated off under Balanced"** (MESH/BVH) vs hub Balanced "UHP cores — Boost on-demand only".
7. **Wake latencies**: core wake/sleep 1–10 ns (TD) vs Darkmont "Power gate latency <1ns" vs hub "Powers down entire compute tiles in microseconds".
8. **"Woven into the FOveros 2.0 photonic fabric"/"lives inside the… interconnect fabric"** vs "Dedicated Tile" badge and its own catalog box (4.4×5.0 mm). Is it a tile or a fabric layer?
9. **"500× faster than OS scheduler context switches"** with <100 ns → implies 50 µs; same page also says "1,000–10,000× faster than any scheduler tick" (1 ms tick → 10,000× at 100 ns). Both can be true but two different baselines.

## 7. Derived
- 2,000 W / 0.5 W = 4,000× ✓.
- 376 cores × a decision every 10 µs each = 37.6 M decisions/s → at <100 ns each needs ≥4 parallel decision engines. V1 never says how many.

## 8. Open questions
1. 04A or 14A-E (or split: always-on slice on 06E/14A-E + fast arbiter on 04A)?
2. 372 or 376 cores on X9?
3. One canonical expansion each for DP/SPE/LPE.
4. Is HWTD a separate tile or distributed in the fabric?
5. Who owns power sequencing — TD or PSM's PUNIT?
