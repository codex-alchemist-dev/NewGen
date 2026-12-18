# V1 audit: the Eventide LPE core (V1 "Darkmont", V2 "Arctic Wolf")

Written Dec 18 2026 after Francis reopened the core work and rejected V2 proposals for now. This is a verbatim audit of V1. Every quote below is copied word for word from the page named before it, as the page renders (text extracted from the committed HTML on `main`). Nothing here is a V2 proposal.

Pages read in full: `Intel/Eventide/CPU/Darkmont/index.html`. Pages read for every LPE mention: `Intel/Eventide/index.html` (hub), `Intel/Eventide/Technology/ThreadDirector/index.html`, `Intel/Eventide/CPU/LunarEclipse/index.html`, `Intel/Eventide/Tile/LPNPU/index.html`, `Intel/Eventide/Tile/BionzXR/index.html`, `Intel/Eventide/GPU/Druid/index.html`, `Intel/Eventide/GPU/Elementalist/index.html`, all six family pages under `Intel/Eventide/Family/`, and all 107 SKU pages under `Intel/Eventide/SKU/`.

Partner lineage: V1 names no partner company for this core. It is an Intel core. Its lineage in V1 is Intel's own Panther Lake E-core ("PTL E-Core (Darkmont) rebin").

---

## 1. Core page: `Intel/Eventide/CPU/Darkmont/index.html`

### 1.1 Identity, hero and badges

- Eyebrow: "Low Power Island · Intel 06E · LPE Core"
- Title: "DARKMONT — LOW POWER EFFICIENCY"
- Hero: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "0.18W / CORE", "INTEL 06E LP ISLAND", "PTL E-CORE REBIN", "−80mV UNDERVOLT BIN", "SUB-µW IDLE / CLUSTER", "LOWEST POWER x86 CORE IN PRODUCTION"
- Stat tiles: "0.18W" / "Min Power / Core" / "Lowest in lineup"; "1–5W" / "System Active Draw" / "LPE island only"; "3.0 GHz" / "Max Turbo" / "on Intel 06E node"; "−72%" / "Min Power vs PTL E-Core" / "Same IPC class, fraction of power"

### 1.2 Part 1, "The Core That Never Sleeps"

- "Darkmont is not a performance core that happens to be efficient — it is an efficiency core purpose-built for always-on operation . Based on the proven Panther Lake E-core architecture, Darkmont is rebinned onto Intel 06E with a certified −80mV undervolt bin , achieving power floors that redefine what an x86 core can do at idle. At 0.18W per core, entire clusters of Darkmont cores consume less power than a single status LED."
- "The Eventide power management hierarchy operates on a simple principle: Darkmont handles everything it can before any other core wakes up . The Hardware Thread Director classifies incoming work and routes background tasks, system telemetry, notification polling, audio playback, and ambient sensor processing to the LPE island. Only when a task exceeds Darkmont's throughput ceiling does the system escalate to the UHE Lunar Eclipse cores on the same Low Power Island, and only genuinely compute-intensive work ever reaches the Compute Tile."
- "This isn't just about saving battery — it's about thermal silence . When the system runs entirely on Darkmont cores, there is no fan activation, no thermal throttling, no audible noise whatsoever. The 1–5W total system draw during LPE-only operation means passively cooled operation is the default state, not an exception. For users in meetings, libraries, or quiet environments, the laptop is indistinguishable from being powered off."
- "The −80mV undervolt certification is not a user-applied overclock — it is a factory-validated bin . Every Darkmont core in every Eventide APU is tested and certified to operate stably at this reduced voltage, extracting the full benefit of Intel 06E's low-leakage transistor library. Combined with per-cluster DVFS granularity and sub-nanosecond power gating, the result is a core that spends the vast majority of its time in near-zero-power states, waking only in microsecond bursts to service interrupts and background tasks."

### 1.3 Spec table (verbatim label: value)

| Label | Value |
|---|---|
| ARCHITECTURE BASE | PTL E-Core (Darkmont) rebin |
| PROCESS NODE | Intel 06E (Low Power) |
| TILE | Low Power Island |
| BASE CLOCK | 0.8 GHz |
| MAX TURBO | 3.0 GHz |
| UNDERVOLT BIN | −80mV certified |
| MIN POWER / CORE | 0.18W |
| SYSTEM ACTIVE DRAW | 1–5W (LPE island) |
| L2 CACHE | 1 MB / 4-core cluster |
| IDLE POWER | sub-µW / cluster |
| POWER GATE LATENCY | <1ns |
| SMT | None |
| V8 HYPERBOOST | Not supported |
| KACHE KORE ACCESS | via FOveros 2.0 |
| LPNPU CO-PILOT | Connected |

### 1.4 ISA pills

- Available: "SSE4.2", "AVX2", "VNNI", "CET"
- Struck through (class `absent`): "AVX-512", "AMX", "P-SMT", "TBM 5.0"
- Caption: "Struck-through extensions are not available on the LPE core — efficiency node tradeoff."

### 1.5 Part 2, "The Always-On Workload Map"

- "The following workloads run entirely on Darkmont LPE cores without waking any other core on the chip. Each tile shows the task category and approximate power draw when handled exclusively by the LPE island. This is what sub-5W total system draw looks like in practice:"
- Tiles: "Background Sync ~0.3W"; "Email Checking ~0.2W"; "Music Playback ~0.4W"; "Clock / Timers ~0.18W"; "Wake-on-Voice ~0.5W"; "Notifications ~0.2W"; "Thermal Management ~0.18W"; "System Telemetry ~0.25W"

### 1.6 Part 3, "Rebinned for Minimum Power"

- "Darkmont's pipeline is architecturally identical to the Panther Lake E-core — the same decode width, the same execution backend, the same proven microarchitecture. What changes is the process node and voltage floor . By rebinning onto Intel 06E with a certified −80mV undervolt, Intel extracts dramatically lower power at every operating point without sacrificing IPC."
- "At the same voltage and frequency, Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake's 14A node. This improvement comes entirely from 06E's superior transistor characteristics: lower interconnect resistance, tighter gate control, and reduced parasitic capacitance. The architecture doesn't need to change when the node does this much of the heavy lifting."
- "The pipeline explicitly omits AVX-512, AMX, and P-SMT — these are deliberate exclusions , not limitations. Each of those features adds die area and leakage current that would undermine the core's purpose. Darkmont exists to be small, cold, and always ready. The silicon saved by omitting wide vector units is spent on deeper power gating logic and finer-grained clock distribution."
- "A dashed connection to the LPNPU co-pilot represents the always-on neural processing link. Wake-on-voice triggers, predictive app dispatch, and AI-assisted power state management flow through this connection, allowing Darkmont to pre-stage workloads before the user even touches the keyboard. The LPNPU and Darkmont together form the "ambient intelligence layer" of the Eventide APU."
- "The power state timeline below illustrates Darkmont's operational cadence during typical background workloads. The core spends the overwhelming majority of its time in power-gated (sub-µW) or clock-gated (<0.01W) states, waking in brief microsecond bursts to service interrupts before returning to deep sleep. With <1ns gate transitions, these state changes are invisible to software and introduce zero latency penalty to interrupt response times."

Pipeline diagram, header "DARKMONT LPE · PTL E-CORE REBIN · INTEL 06E −80mV", blocks in order:

| Block | Sub-label |
|---|---|
| INST FETCH | PTL E-Core arch base |
| BRANCH PREDICTOR | area-optimized TAGE |
| DECODE | PTL E-core width |
| uOP CACHE / LOOP STREAM DETECTOR | (none) |
| RENAME / ALLOC | efficiency-sized |
| REORDER BUFFER | compact OOO window |
| SCHEDULER | minimal dispatch width |
| INT EXECUTION | ALU · AGU · branch |
| FP / VECTOR | AVX2 · VNNI · SSE4.2 |
| LOAD / STORE | L2 1MB → bLLC 4GB |
| RETIRE / WRITEBACK | (none) |

Diagram tags: "NO V8 HYPERBOOST", "NO P-SMT", "NO AVX-512", "SHARED L2 CACHE · 1 MB / 4-CORE CLUSTER", "LPNPU CO-PILOT CONNECTION", "−80mV UNDERVOLT BIN".

Power state timeline: "ACTIVE (0.18W)", "CLOCK-GATE (<0.01W)", "POWER-GATE (sub-µW)"; caption "Core spends >90% of time in gate-off states · <1ns transition latency · zero software-visible penalty".

### 1.7 Part 4, "Darkmont in Context"

- "The comparison table below places Darkmont on 06E against its direct predecessor ( Darkmont on 14A in Panther Lake) and the sibling UHE Lunar Eclipse core that shares the same Low Power Island. The pattern is clear: Darkmont trades absolute performance ceiling for dramatically lower power floors."
- "Against its Panther Lake predecessor, the 06E rebin delivers −72% minimum power per core and −60% system idle power , while simultaneously gaining +22% IPC at equivalent voltage and frequency points."
- "The cache hierarchy reflects Darkmont's cluster-oriented architecture. Four LPE cores share a 128 KB L1 cluster cache and a 1 MB L2 cluster cache — small by modern standards, but adequate for the interrupt-driven, bursty workloads this core handles. L2 misses are first absorbed by the 8 MB LP Island shared L3 (shared with the UHE Lunar Eclipse cores on the same 06E tile) before reaching the 4 GB Kache Kore™ bLLC via FOveros 2.0 photonic fabric, ensuring that even cache-miss-heavy background tasks don't need to wake the Compute Tile for DRAM bandwidth."
- "The −72% min power headline is the standout figure, but the +22% IPC gain matters too — it means Darkmont on 06E completes background tasks faster, returning to deep sleep sooner, compounding the power savings through reduced active time."

Comparison table (from the HTML source, all cells):

| Spec | LPE Darkmont (06E) | LPE Darkmont (PTL 14A) | UHE Lunar Eclipse (06E) |
|---|---|---|---|
| Min power / core | 0.18W | 0.65W | 1.2W |
| Max turbo | 3.0 GHz | 2.8 GHz | 4.8 GHz |
| IPC (relative) | 1.22× | 1.0× | Different arch |
| L1 cache | 128 KB / 4-core | None | 128 KB / core |
| L2 cache | 1 MB / 4-core | 1 MB / 4-core | 3 MB / core |
| L3 cache | 8 MB (LP Island shared) | None | 8 MB (LP Island shared) |
| Primary role | Always-on heartbeat | Background E-core | Efficiency P-core |
| Undervolt bin | −80mV | None | None |

Cache ladder: "L1 Shared L1 Cluster Cache 128 KB / 4-core cluster — Cluster-shared instruction + data L1 — first private tier for all 4 LPE cores"; "L2 Shared L2 Cluster Cache 1 MB / 4-core cluster — Compact cluster cache — sized for interrupt-driven bursty workloads. 4 LPE cores share one L2 partition."; "L3 LP Island Shared L3 8 MB · LP Island shared — Shared across UHE + LPE cores on LP Island (Intel 06E tile)"; "↓ miss → FOveros 2.0 photonic fabric"; "L4 Kache Kore™ bLLC 4 GB · APU-shared — Full bLLC access from LP Island — no bandwidth penalty for background tasks that exceed L2 working set."; "↓ miss → DRAM".

Gen-on-gen bars, "vs Panther Lake E-Core (Darkmont on 14A)": "Min power / core −72%"; "System idle draw −60%"; "IPC (same Vf) +22%"; "Node efficiency (06E vs 14A) +48%"; "Gate-off leakage sub-µW".

LPNPU box: "Darkmont maintains a dedicated low-latency link to the 88 TOPS always-on LPNPU . Wake-on-voice triggers, predictive app dispatch, and AI-assisted power state management flow through this connection. The LPNPU and Darkmont together form the ambient intelligence layer — the system is aware and responsive even when every other core is powered off ."

### 1.8 Part 5, "Efficiency by Design"

- "Every architectural decision in Darkmont serves one goal: minimize power while maintaining responsiveness . The features below are not performance enhancements — they are power engineering achievements that make sub-watt x86 operation possible."
- "Intel's factory certification means every Eventide APU ships with Darkmont cores validated at this reduced voltage , extracting maximum benefit from 06E's low-leakage transistor library without any risk to system stability."
- "The cluster-level architecture enables surgical power management . Individual 4-core clusters can be independently clock-gated or power-gated based on workload demand. During typical background operation, most clusters remain power-gated while a single cluster handles all active tasks. The Thread Director dynamically consolidates work onto the fewest possible clusters, maximizing the number of clusters in deep sleep at any given moment."

Feature cards (title: text):

1. "−80mV Factory Undervolt": "Certified voltage reduction on every Darkmont core. Not user-applied — factory-validated for stable sub-watt operation on Intel 06E."
2. "Sub-Nanosecond Power Gating": "<1ns clock-gate and power-gate transitions. Core enters deep sleep between instruction bursts with zero latency penalty."
3. "Sub-µW Idle Per Cluster": "Power-gated clusters draw sub-microwatt leakage. Entire LPE island idles below measurable thresholds during deep sleep."
4. "Per-Cluster DVFS Granularity": "Independent voltage/frequency scaling per 4-core cluster. Active cluster turbos while neighbors stay gated."
5. "LPNPU Wake-on-Voice": "Always-on neural processor monitors audio stream. Darkmont wakes only on confirmed voice trigger — no polling, no wasted cycles."
6. "Predictive App Dispatch": "AI-assisted pre-staging of workloads based on usage patterns. Darkmont + LPNPU anticipate user intent before input arrives."
7. "CET Shadow Stack": "Full Control-flow Enforcement Technology. Hardware ROP/JOP mitigation even on the lowest-power core — no security compromise."
8. "FOveros 2.0 Photonic Access": "Full-bandwidth photonic fabric to Kache Kore bLLC. Background tasks get same memory hierarchy as Compute Tile cores."
9. "Background Apps & Sync": "Cloud sync, file indexing, update checks, antivirus scans — all handled silently on LPE without waking performance cores. Zero fan noise, zero thermal impact."
10. "Audio Playback": "Music and podcast streaming at ~0.4W total CPU draw. Hours of playback from milliwatt-class power consumption. The rest of the APU sleeps entirely."
11. "Always-On Voice & Presence": "LPNPU co-pilot monitors ambient audio; Darkmont wakes on confirmed trigger. Presence detection keeps screen state intelligent without polling."
12. "Connected Standby": "Modern standby with full network connectivity at sub-2W system draw. Instant wake, fresh notifications, zero boot delay. The laptop is always ready."

---

## 2. Hub: `Intel/Eventide/index.html`

- Node badges: "INTEL 06E" / "UHE · LPE".
- Node row "Tiles built on 06E": "Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU".
- Package diagram: "LP ISLAND" / "INTEL 06E · UHE+LPE".
- LPE card: "Low Power Island · LPE Core" / "DARKMONT" / "Low Power Efficiency · Rebinned E-Core on 06E".
- "Darkmont takes the last-generation E-core architecture from Panther Lake and rebins it onto Intel 06E, achieving a dramatic reduction in operating power. At slight undervolting, LPE cores operate in fractions of a watt — enabling a world-first scenario where the system draws as little as 1–5W total under active light use. Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's sustained operational envelope without touching the UHE or Compute Tile."
- Card specs: "Base Clock 0.8 GHz"; "Max Turbo 3.0 GHz"; "Min operating power 0.18W / core"; "System draw (LPE only) 1–5W active"; "SMT None"; "Architecture base PTL E-core, 06E rebin"; "L2 (shared cluster) 1 MB / 4-core cluster".
- Thread Director: "With Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE) spanning two process nodes, software schedulers simply cannot respond fast enough."; "5-Class Core Arbitration: Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head[room]" (text cut at the card edge in the extracted copy); dispatch table "BACKGROUND → LPE Darkmont (06E)"; "Core classes managed 5 (UHP, DP, SPE, UHE, LPE)".
- "Core Architecture Comparison." charts ("PERFORMANCE PER WATT · ALL CORE CLASSES", "CLOCKS PER WATT · FREQUENCY vs POWER", "IPC PER WATT · INSTRUCTIONS PER CYCLE") plot an LPE curve, with an "LP ISLAND ZONE" label. The charts carry no LPE numbers in text.
- Families row: "No High-Performance iGPU / Low Power Island (UHE + LPE) / LPiGPU (Arc Druid) only"; "No SPE cores / No Low Power Island / LPiGPU only (no E1080)"; "Limited SPE cores / Full Low Power Island / Up to ×1 Arc E1080"; "288+ SPE cores / Full Low Power Island / Up to 4× Arc E1080".
- Atom: "Intel Atom returns as Eventide's phone/mobile SoC tier — the same LP Island, Arc Druid and Thread Director architecture as Core 500, rescaled for a phone chassis."; "an 8-tier ladder running from the LPE-only Atom 500 A3 floor (2.6 GHz, no Lunar Eclipse cores at all) up to the Atom Ultra 500 P9 flagship (5.0 GHz) — with a dedicated 7-core config (P7, 2 UHE + 5 LPE) tuned for foldables along the way."; "0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE)"; "A3: LPE-only floor SKU — no UHE cores at all"; "2× Lunar Eclipse (UHE, 4.3-5.0 GHz) + 5-8× Darkmont (LPE)"; "P7: 7-core foldable config (2 UHE + 5 LPE)".
- AFFINITY: "On Battery 0.5W – 45W envelope / Supersaver + Efficiency first; Balanced capped. LP Island leads, compute and GPU tiles power-cut."
  - SUPERSAVER: "Active silicon: LPE cores only"; "All other tiles: Full power-cut"; "Typical TDP 0.5–5W".
  - EFFICIENCY: "UHE + LPE: Primary; background tasks"; "Typical TDP 1–12W".
  - BALANCED: "Low Power Island: UHE primary; LPE overflow"; "Typical TDP 15–45W".
  - UNLEASHED: "LP Island: Active (assist)".

## 3. Thread Director: `Intel/Eventide/Technology/ThreadDirector/index.html`

- "Low Power Execution / LPE · Darkmont / Always-on LP Island cores. Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep — without ever waking a compute tile. / 16 cores · Intel 06E · Always-on"
- MESH/BVH Stage 2: "Routed to idle SPE · Venusmont where present; on tiers without SPE it falls back to idle LPE · Darkmont . Feature-uniform, quantity-scaled — same behavior on every tier, just less parallel throughput lower down." / "SPE → LPE fallback · never SPE-exclusive"; spec "GPU Dispatch Class: MESH/BVH · 2-stage (DP/UHE → SPE/LPE)".
- Diagram: "LPE Cores (Darkmont)" feeds the Thread Director tile.
- "15 – 45W / LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here."
- Day in the life (X9 599HKX): "Battery · Supersaver 0.8W Reading on the train / LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and Druid all power-cut. The OS ticks only when you do."
- "Full workstation build / DP and SPE fan out across the compile; UHP takes the linker's critical path. LP Island keeps the desktop responsive throughout."
- Power chart: "LPE Max (5W)", "UHE Max (10W)", "Compute Tile (25W)"; "UHE/LPE ISLAND Web, Docs, Video ~5W".
- "5-Class Core Arbitration: Real-time selection between UHP, DP, SPE, UHE, and LPE based on workload profile, thermal budget, and system state. Hardware-native decisions with no OS involvement."

## 4. Other pages that name the LPE core

- **Lunar Eclipse** (`CPU/LunarEclipse`): "Shared across UHE + LPE cores on LP Island (Intel 06E tile)" (L3); "the L2 miss path first reaches the 8 MB LP Island L3 (shared with LPE cores on the same 06E tile)"; chart "PERFORMANCE vs POWER · UHE LUNAR ECLIPSE vs PTL LP-E (DARKMONT)" with "PTL LP-E (Darkmont 14A)"; "The Panther Lake LP-E curve (gray dashed line) rises steadily with power — it needs roughly 8W to reach its peak performance level, which tops out at approximately 0.6× normalized performance (where 1.0 = Panther Lake P-core single-thread performance). … This is the fundamental limitation of the prior-generation LP-E architecture: it was a genuinely different, lower-IPC microarchitecture designed for background tasks, not for performance-competitive workloads."; "UHE cores sit at Class 0 — First Assignment , the highest-priority dispatch tier. Every thread begins its life on the LP Island."; 06E "provides +54% performance per watt over Intel 14A at node level alone".
- **LPNPU** (`Tile/LPNPU`): "Running on the same LP Island as the LPE cores and 2DKR tile"; "routes SONAR presence signals—all without involving the main processor or waking the LPE cluster"; wake flow "Darkmont Wakeup / LPNPU triggers LP E-core cluster; system responsive before user finishes speaking"; comparison table "LPE Cores / Low-Power Execution (Darkmont) / ~8W / 5.7× more power" (against the LPNPU at "<1.4W").
- **BionzXR** (`Tile/BionzXR`): node row "Intel 06E / Same as LPNPU and LPE island."
- **Druid** (`GPU/Druid`): 06E "Uses: LP Island, Xe4E, LPNPU, UHE, LPE"; "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic."
- **Elementalist** (`GPU/Elementalist`): "Fallback on tiers w/o SPE: LPE · Darkmont / Feature-uniform, quantity-scaled"; "not SPE-exclusive : on tiers without SPE it falls back to idle LPE (Darkmont) cores."
- **Families**: Atom 500 "0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)", "A3 is LPE-only — no UHE cores at all, the floor of the whole Atom stack", "Everyday mainstream phones — extreme battery life, from the LPE-only budget floor up to A9."; Atom Ultra 500 "2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)", "P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables"; Core 500 "No Compute Tile — LP Island only", "Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)"; Core i500 "No Low Power Island — classic always-on design"; Core Ultra 500 "Full Low Power Island — UHE + LPE"; Core Xeon 500 "Full Low Power Island".

## 5. SKU pages (107)

Rows that name the LPE core, verbatim labels:

- "Total LPE Cores (Darkmont)", "LPE Cores (Darkmont)", "LPE Base / Max Turbo".
- "L1 (LPE, per 4-core cluster) 128 KB shared"; "L2 (LPE, per 4-core cluster) 1 MB shared"; "L3 (LP Island, shared) 8 MB" (on Core 500, Core Ultra and Xeon pages the value reads "8 MB (Kache Kore™ shared)", with the L4 tooltip attached to the L3 row).
- "Lithography (Efficiency — LP Island): Intel 06E (0.6nm-class FinFlex GAA) · LP Island cores, Arc Druid, BionzXR, LPNPU".
- "Thread Director Scheduling Classes: 5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class".
- On 87 pages (all but Core i500): "The LP Island is present on every Eventide SKU — even fanless, GPU-less parts — and is the last domain to power down. It bundles efficiency cores, the always-on Arc Druid iGPU, BionzXR media encode, and LPNPU inferencing into a single tile."
- Atom/Atom Ultra AFFINITY: "LP Island only — UHE/LPE cores idle-parked, screen dimmed, media and radio blocks power-gated. The assured minimum running power on battery."
- Core i500: "Not present · no LP Island on Core i500".
- Atom/Atom Ultra: "Kache Kore™ L4 / bLLC: Not present · phone-scale package has no room for the bLLC interposer".

LPE count and LPE clock by SKU line (base is 0.8 GHz on every SKU):

| Line | UHE | LPE | LPE max turbo |
|---|---|---|---|
| Atom A3 (6 SKUs) | 0 ("this Atom tier is LPE-only") | 6 | 2.3–2.4 GHz |
| Atom A5 (6) | 1 | 6 | 2.6–2.8 GHz |
| Atom A7 (6) | 2 | 6 | 2.6–2.8 GHz |
| Atom A9 (6) | 3 | 5 | 2.6–2.8 GHz |
| Atom Ultra P3 (6) | 2 | 5 | 2.8–3.1 GHz |
| Atom Ultra P5 (6) | 2 | 6 | 2.8–3.1 GHz |
| Atom Ultra P7 (6) | 2 | 8 | 2.8–3.1 GHz |
| Atom Ultra P9 (6) + P9-599HF | 4 (599HF: 3) | 6 | 2.8–3.1 GHz |
| Core 500 C3/C5/C7/C9 | per page | 2 / 3 / 4 / 5 | 2.6–2.8 GHz |
| Core i500 (20) | none | "Not present" | none |
| Core Ultra 500 U3–U9 (20) | per page | 4 | 2.6–3.0 GHz |
| Xeon X7/X9 (6) | per page | 16 | 2.9–3.0 GHz |

Kache Kore on SKU pages: Core 500 0.5–3 GB, Core i500 1–3 GB, Core Ultra 2–4 GB, Xeon 3–4 GB, Atom and Atom Ultra none.

---

## 6. V1 conflicts found (V1 against V1; not resolved here)

1. **Class name.** Darkmont page and hub: "LOW POWER EFFICIENCY". Thread Director page: "Low Power Execution". LPNPU page: "Low-Power Execution (Darkmont)".
2. **Max turbo.** Core page: "3.0 GHz". SKU pages: up to "3.1 GHz" (Atom Ultra DXXL parts) and down to "2.3 GHz" (Atom A3).
3. **Atom LPE and UHE counts.** Hub and Atom 500 family page: "0-2× Lunar Eclipse … + 6-8× Darkmont". SKUs: A9 has 3 UHE + 5 LPE, and no Atom 500 SKU has 7 or 8 LPE.
4. **Atom Ultra P7.** Hub and family page: "P7, 2 UHE + 5 LPE". P7 SKUs: 2 UHE + 8 LPE. The 2 + 5 config is P3. Hub "2× Lunar Eclipse" vs P9 4 UHE and P9-599HF 3 UHE.
5. **Kache size.** Core page: "4 GB Kache Kore™ bLLC", "4 GB · APU-shared", "L2 1MB → bLLC 4GB". SKUs: 0.5–4 GB by part, and none on Atom or Atom Ultra. On Atom the LPE has no L4.
6. **Node efficiency, 06E vs 14A.** Core page: "+48%". Lunar Eclipse page: "+54% performance per watt over Intel 14A at node level alone". Hub node row: "+54%".
7. **Who goes first.** Core page: "Darkmont handles everything it can before any other core wakes up". Lunar page: "UHE cores sit at Class 0 — First Assignment … Every thread begins its life on the LP Island." Hub BALANCED: "UHE primary; LPE overflow". Hub EFFICIENCY: "UHE + LPE: Primary".
8. **Workload scope.** Hub: "Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's sustained operational envelope". Core page workload map lists only background, sync, email, music, timers, wake-on-voice, notifications, thermal and telemetry.
9. **LPE power ceiling.** Core page: "1–5W (LPE island)". Thread Director chart: "LPE Max (5W)". LPNPU page: "LPE Cores … ~8W" for always-on inference. Lunar page: PTL LP-E "needs roughly 8W to reach its peak" (that one is the 14A predecessor).
10. **Undervolt wording.** Core page: "certified −80mV undervolt bin". Hub: "At slight undervolting".
11. **TD core count.** Thread Director: "16 cores · Intel 06E · Always-on". Only Xeon SKUs carry 16 LPE; others carry 2–8.
12. **Predecessor node.** Core page: "PTL 14A", "Panther Lake's 14A node". Real Panther Lake ships on Intel 18A (TechInsights, Oct 2025). Already flagged in the V2 notes; V1 not overruled.
13. **Comparison table, PTL 14A column.** L1 "None" with L2 "1 MB / 4-core". The core page calls the 128 KB L1 the "first private tier", but it is cluster-shared.
