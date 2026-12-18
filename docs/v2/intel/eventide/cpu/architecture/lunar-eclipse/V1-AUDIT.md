# Lunar Eclipse (UHE) — V1 audit, verbatim

Written Dec 18 2026 after Francis reopened the locked V2 work. Every V1 technology and fact about Lunar Eclipse is quoted here word for word, with its page. Source: `main` branch, read in full. Page text was taken from the HTML with scripts, styles and images removed; diagram labels were read from the SVG `<text>` elements.

Pages read: the Lunar Eclipse CPU page; the Eventide hub; Thread Director; the Darkmont CPU page; the Druid and Elementalist GPU pages; the Atom 500, Atom Ultra 500, Core 500 and Core Ultra 500 family pages; all 107 SKU pages. The Core i500 and Core Xeon 500 family pages and every tile page were also checked; they do not name Lunar Eclipse or UHE (the Xeon page says "Full Low Power Island", quoted in §5).

Section 7 maps every V1 item to V2: carried, superseded (naming the Francis decision that supersedes it), or a gap.

## 1. Lunar Eclipse CPU page (`Intel/Eventide/CPU/LunarEclipse/index.html`)

### 1a. Full page text, verbatim

> Low Power Island · Intel 06E · UHE Core · Architecture Deep Dive
> LUNAR
> ECLIPSE
> Last-generation P-core performance. E-core power consumption. The Lunar Eclipse UHE core on Intel 06E is the spiritual successor to Lunar Lake's efficiency-first philosophy, evolved to its logical conclusion: a core that makes the Compute Tile an optional upgrade, not the baseline.
> Intel 06E · 0.6nm-class FinFlex GAA
> +68% PPW vs Panther Lake LP-E
> ≥ PTL P-Core ST Performance
> 4.8 GHz Max Turbo
> 1.2W – 8W TDP Range
> Compute Tile Optional — LP Island Handles All Typical Work
> 4.8
> GHz Max Turbo
> ≥ PTL P-core single-thread
> +68%
> PPW vs PTL LP-E
> performance per watt
> 1.2W
> Min TDP Operating
> Compute Tile off
> −55%
> Min Operating Power
> vs Panther Lake LP-E
> Design Philosophy · Efficiency-First Scheduling
> The
> LP Island Is First Choice, Not Fallback
> The Lunar Lake Principle — Carried Forward
> Lunar Lake introduced a scheduling philosophy that was, at the time, a significant departure from Intel's prior approach: the efficiency cores are the primary execution tier, not a background offload engine. In Lunar Lake, the LP island handled all typical user workloads — browsing, documents, video calls, light photo editing — with the performance tile remaining powered off entirely until the system was genuinely pushed. The result was battery life that surprised everyone who benchmarked it.
> The Lunar Eclipse UHE core on Intel 06E takes this philosophy and extends it with a more powerful core and a more advanced process node. The UHE is not just an efficiency core that handles light tasks — it is a core that meets or exceeds the single-threaded performance of the last-generation flagship P-core (Cougar Cove on Panther Lake), while operating at a fraction of the power. For the first time, the efficiency tier is performance-competitive with the prior generation's performance tier. This changes the calculus entirely: the Compute Tile with its UHP and DP cores is no longer a baseline requirement for productive work — it is an upgrade you invoke for demanding workloads, not the tier you're running on by default.
> The Intel 06E process node is the foundation for this. Purpose-designed for efficiency-first operation — FinFlex GAA architecture, efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm — it provides +54% performance per watt over Intel 14A at node level alone. Combined with the architectural improvements of the UHE core design, the +68% PPW figure over Panther Lake LP-E cores reflects both the node improvement and the microarchitectural improvement compounding together.
> The Thread Director's dispatch classification underlines the philosophical point. UHE cores sit at Class 0 — First Assignment, the highest-priority dispatch tier. Every thread begins its life on the LP Island. Only when the Thread Director's instruction profiler identifies that a thread genuinely requires the wider pipeline of a DP core (IPC-bound workloads), the higher clock of a UHP core (frequency-bound workloads), or the massive parallelism of the SPE cluster (throughput-bound workloads) does it migrate the thread to the Compute Tile. If none of those conditions are met — and for the vast majority of user-visible tasks, they are not — the thread stays on Lunar Eclipse for its entire lifetime. The Compute Tile remains powered off, drawing zero active power.
> FULL CORE SPECIFICATION
> Core class
> UHE — Ultra High Efficiency
> Codename
> Lunar Eclipse
> Process node
> Intel 06E · 0.6nm-class FinFlex
> Base clock
> 1.6 GHz
> Max turbo
> 4.8 GHz
> Performance target
> ≥ PTL P-core (ST)
> TDP operating range
> 1.2W – 8W
> Idle power (gate off)
> <0.2W
> SMT
> None
> Pipeline decode width
> 6-wide
> L2 cache
> 3 MB / core
> Kache Kore™ access
> Full — FOveros 2.0 photonic
> TD dispatch priority
> Class 0 — First Assignment
> DVFS granularity
> Per-cluster · multi-Vt ABB
> Clock network
> Resonant mesh · multi-Vt ABB
> V8 HyperBOOST
> Not supported
> AVX2
> VNNI
> CET
> 06E-DVFS
> SSE4.2
> AVX-512
> AMX
> P-SMT
> Strikethrough = not available on UHE tier. AVX-512 excluded — 06E efficiency tradeoff.
> Pipeline Architecture · 6-Wide, Efficiency-Biased
> 6-Wide Balance: Speed
> Without Waste
> The 6-wide decode front-end of the Lunar Eclipse is a deliberate balance point. Wider than the SPE Venusmont's 4-wide (reflecting the UHE's higher per-core performance ambitions), but narrower than the compute tile cores' 8 and 10-wide decoders (reflecting the 06E node's efficiency-first bias toward leaner decode circuitry). A 6-wide front-end provides enough instruction dispatch bandwidth to sustain the 4.8 GHz turbo clock target without requiring the circuit complexity — and therefore the power budget — of wider designs.
> The efficiency argument is not just about fewer transistors in the decode stage, though that is part of it. A wider decode pipeline requires proportionally wider rename/allocate logic, a larger physical register file, and a wider issue window — each of which adds active power draw that scales super-linearly with width. The 6-wide UHE design sits at the bend in this power curve: it captures the majority of single-thread IPC available from wider issue (because real-world instruction streams rarely sustain more than 5–6 useful instructions per cycle anyway) while avoiding the steep power escalation that comes with the 8-wide and 10-wide designs on the Compute Tile.
> The resonant clock mesh is a key enabling technology at the circuit level. Rather than driving the clock network with a brute-force tree of buffers — which is the standard approach and which consumes a significant fraction of a core's dynamic power — the resonant mesh uses on-die inductors that form LC oscillator circuits with the intrinsic capacitance of the clock network. The result is clock distribution that recycles a portion of the energy each cycle rather than dissipating it. On the 06E node, Intel reports that the resonant mesh reduces clock network power by approximately 30% compared to a conventional mesh at equivalent frequency — a non-trivial contribution to the overall PPW figure of the UHE core.
> Multi-Vt adaptive body biasing (ABB) provides per-cluster dynamic leakage control. As voltage and frequency scale down during light workloads, the ABB circuitry reverse-biases the transistor body terminals to increase the effective threshold voltage, reducing sub-threshold leakage. When frequency ramps up for turbo, the bias reverses to lower the threshold voltage, enabling faster switching at the cost of higher leakage — a tradeoff that is acceptable during short burst windows. This dynamic leakage management, combined with the 06E node's inherently low leakage floor (<0.3 nA/µm), is what enables the UHE core's <0.2W gate-off idle power and sub-nanosecond clock gating transitions.
> The per-cluster granular DVFS (Dynamic Voltage and Frequency Scaling) operates at a finer granularity than previous-generation efficiency cores. Rather than scaling the entire LP Island as a single power domain, the 06E island allows individual UHE clusters to operate at independent voltage-frequency points. This means a cluster handling an active foreground thread can turbo to 4.8 GHz while adjacent clusters handling background tasks remain at base frequency or below — avoiding the penalty of dragging the entire island to a higher power state for one active thread.
> LUNAR ECLIPSE UHE · 6-WIDE PIPELINE · EFFICIENCY-BIASED
> Performance-per-Watt Curve · The Defining Chart
> P-Core Performance at
> E-Core Power
> This is the chart that defines the Lunar Eclipse UHE core's value proposition. The two curves show relative single-threaded performance (Y-axis) plotted against active power consumption (X-axis) for two cores: the Panther Lake LP-E core (Darkmont on Intel 14A) and the UHE Lunar Eclipse on Intel 06E.
> The Panther Lake LP-E curve (gray dashed line) rises steadily with power — it needs roughly 8W to reach its peak performance level, which tops out at approximately 0.6× normalized performance (where 1.0 = Panther Lake P-core single-thread performance). It never reaches P-core parity regardless of how much power you give it. This is the fundamental limitation of the prior-generation LP-E architecture: it was a genuinely different, lower-IPC microarchitecture designed for background tasks, not for performance-competitive workloads.
> The Lunar Eclipse UHE curve (teal solid line) tells a different story entirely. It starts higher at low power — at 1.2W, the UHE already delivers meaningful performance because the 06E node's efficiency floor is dramatically lower. As power increases, the UHE curve rises steeply, reaching and crossing the 1.0 normalized performance line at approximately 4.8W — which means at 4.8W active draw, the UHE core on the LP Island matches or exceeds the single-threaded performance that the Panther Lake P-core delivered at its full power envelope. The shaded teal region represents the UHE's normal operating zone: the vast majority of the time, the core is operating between 1.2W and 5W, delivering between 0.4× and 1.0× P-core-equivalent performance. The Compute Tile's UHP and DP cores only need to engage for workloads that require sustained performance above the prior-gen P-core level.
> The +68% PPW improvement is derived from comparing the two curves at equivalent performance points: at any given performance level, the UHE reaches it at significantly lower power — or equivalently, at any given power budget, the UHE delivers substantially more performance. The 06E node's process-level efficiency (+54% PPW over 14A) accounts for the majority of this gap, with the architectural improvements of the UHE microarchitecture (wider pipeline, resonant clock mesh, per-cluster DVFS, multi-Vt ABB) contributing the remaining delta.
> PERFORMANCE vs POWER · UHE LUNAR ECLIPSE vs PTL LP-E (DARKMONT)
> Cache Hierarchy · LP Island to Kache Kore™
> Full
> System Cache Access
> Despite living on the Low Power Island — a physically separate tile manufactured on the Intel 06E node — the Lunar Eclipse UHE cores carry a 48 KB L0 extra-LLC and 128 KB private L1 feeding a 3 MB private L2, with full, first-class access to the 4 GB Kache Kore™ L4 bLLC. L2 misses are first served by the 8 MB LP Island shared L3 before reaching the FOveros 2.0 photonic fabric. This is a critical architectural decision: it means UHE cores do not pay a memory bandwidth or latency penalty when their working sets exceed the private caches compared to what the Compute Tile cores experience.
> The 3 MB private L2 per core is sized for the typical working-set footprint of productivity, browsing, and communication workloads. Web browsers, document editors, email clients, video conferencing — these applications typically have active working sets well under 3 MB per thread, meaning the UHE core can execute almost entirely from private L2 without touching the inter-tile photonic fabric. This is the ideal power efficiency scenario: the FOveros 2.0 fabric, while faster than any off-die interconnect, still draws more power per access than the on-die L2.
> When workloads do exceed the L2 — a large spreadsheet recalculation, a moderately-sized compilation task, or a JavaScript-heavy web application — the L2 miss path first reaches the 8 MB LP Island L3 (shared with LPE cores on the same 06E tile), then continues through FOveros 2.0 to the shared Kache Kore™ bLLC. At 4 GB, the bLLC covers working sets that would otherwise require DRAM access, and FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency. The result is that even when the UHE core's working set spills past the L2, the performance penalty is far smaller than traditional cache-miss-to-DRAM scenarios.
> This flat cache access model — where every core in the system, regardless of tile, sees the same bLLC latency through the photonic fabric — is what allows the Thread Director to make clean dispatch decisions without worrying about cache residency. A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level, because the bLLC is shared and the coherency protocol operates at the system level through the photonic fabric.
> L0
> L0 Extra-LLC
> 48 KB / core
> Instruction buffer — efficiency-optimized for LP Island workloads
> ↓ miss
> L1
> L1 I-Cache + D-Cache
> 128 KB / core
> Private instruction + data cache per UHE core
> ↓ miss
> L2
> Private L2 Cache
> 3 MB / core
> Covers typical productivity working sets — browser, docs, comms
> ↓ miss
> L3
> LP Island Shared L3
> 8 MB · LP Island shared
> Shared across UHE + LPE cores on LP Island (Intel 06E tile)
> ↓ miss → FOveros 2.0 photonic fabric
> L4
> Kache Kore™ bLLC
> 4 GB · APU-shared
> Shared across all CPU, GPU, and NPU tiles — −70% latency vs DRAM
> ↓ miss → ZAM / DDR6
> Gen-on-Gen Performance · vs Panther Lake LP-E Core (Darkmont on 14A)
> ST performance
> +52%
> Performance per watt
> +68%
> Min operating power
> −55%
> Process node PPW (06E vs 14A)
> +54%
> Idle power (gate-off)
> <0.2W
> Kache Kore™ Integration Note
> Despite residing on the Low Power Island (Intel 06E), UHE cores have full, first-class access to the 4 GB Kache Kore™ L4 bLLC via FOveros 2.0 photonic fabric. There is no memory bandwidth penalty versus Compute Tile cores for working-set-sized workloads. Thread migration between UHE and Compute Tile cores incurs no cache coherency penalty at the bLLC level — the coherency protocol operates system-wide through the photonic fabric.
> Architectural Highlights · What Makes the UHE Different
> Efficiency Is an
> Architecture, Not a Compromise
> The Lunar Eclipse UHE core is not simply a "smaller P-core" or a "faster E-core." It is a purpose-designed architecture for a specific role: handling the workloads that constitute 80–90% of what most users do with their computers, and doing so at a power level that allows the entire Compute Tile to remain off. Every architectural decision — from the 6-wide decode to the resonant clock mesh to the per-cluster DVFS to the multi-Vt ABB — is oriented toward this role.
> The absence of certain capabilities is equally deliberate. AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff: AVX-512 execution units are physically large, consume significant power even when idle due to leakage through wide datapaths, and are rarely needed for the productivity workloads the UHE targets. When a workload genuinely requires AVX-512 (ML inference, scientific compute, media encoding), the Thread Director will route it to UHP, DP, or SPE cores on the Compute Tile, where AVX-512 support is full-width.
> Similarly, AMX (Advanced Matrix Extensions) and P-SMT are absent. AMX matrix tiles are dedicated to the DP core's compute-intensive workloads. P-SMT would add thread arbitration complexity that conflicts with the UHE's single-thread efficiency optimization. And V8 HyperBOOST is not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island.
> 🔋
> Per-Cluster Granular DVFS
> Individual UHE clusters operate at independent V/F points. Active thread turbos to 4.8 GHz while neighbors idle at base — no penalty for mixed load.
> ⏱️
> Resonant Clock Mesh
> LC oscillator clock distribution recycles energy each cycle. −30% clock network power vs conventional mesh at equivalent frequency.
> 🧬
> Multi-Vt Adaptive Body Biasing
> Dynamic leakage control adjusts transistor threshold voltage in real-time. Low leakage at idle, fast switching during turbo bursts.
> 🎯
> TD Class 0 — First Assignment
> Thread Director routes all new threads to UHE first. Compute Tile cores only engage when profiling confirms the thread needs more.
> 🌊
> FOveros 2.0 Photonic Access
> Full-bandwidth photonic fabric connection to Kache Kore™ bLLC. No memory penalty despite being on a separate tile and process node.
> ⚡
> Sub-Nanosecond Power Gating
> <1ns clock-gate and power-gate transitions. Core can enter and exit deep sleep between instruction bursts without visible latency.
> 🛡️
> CET Shadow Stack
> Control-flow Enforcement Technology active on UHE. Full hardware-assisted ROP/JOP mitigation without performance overhead.
> 🤖
> LPNPU Co-Pilot Ready
> Deep integration with the 88 TOPS always-on LPNPU. Wake-on-voice, predictive dispatch, and AI-assisted power state management.
> 💼
> Sustained Productivity
> Spreadsheets, documents, email, and office applications run entirely on the LP Island. The Compute Tile stays off — battery life scales directly with UHE efficiency. Full workdays on a single charge.
> 🌐
> Web Browsing
> JavaScript-heavy web applications, multiple browser tabs, WebAssembly workloads — the UHE's 4.8 GHz turbo handles modern web complexity without waking the performance tile. Smooth scrolling, fast page loads.
> 📹
> Video Conferencing
> Zoom, Teams, WebRTC — video decode, audio processing, screen sharing, and background blur all run comfortably within the UHE's power envelope. No fan noise, no thermal throttling.
> 🔋
> Battery-Critical Mobile
> Long flights, conference days, field work — when battery life is the constraint, the UHE core delivers usable, responsive performance at 1.2W minimum TDP. The 06E efficiency floor changes what “all-day battery” means.

### 1b. Diagram labels, verbatim (SVG text)

Pipeline diagram:
> INST FETCH | 06E resonant mesh clk | BRANCH PREDICTOR | efficiency-tuned TAGE | 6-WIDE DECODE | 6 instr/cycle → µOPs | balanced width ↑ | µOP CACHE / LOOP STREAM DETECTOR | hot loops bypass decode → power savings during sustained workloads | RENAME / ALLOC | 6-wide register rename | REORDER BUFFER | OOO · efficiency-sized | SCHEDULER | µOP dispatch queue | INT EXECUTION PORTS | ALU · AGU · branch | FP / VECTOR PORTS | AVX2 · VNNI · SSE4.2 | LOAD / STORE PORTS | L2 3MB → bLLC 4GB | RETIRE / WRITEBACK | architectural state commit · per-cluster DVFS feedback | DVFS / ABB | per-cluster | <1ns gate | L2 PRIVATE CACHE · 3 MB / CORE | miss → Kache Kore™ bLLC via FOveros 2.0 photonic fabric | RESONANT CLOCK MESH · −30% clock power vs conventional · LC oscillator energy recycle | MULTI-Vt ADAPTIVE BODY BIASING · dynamic leakage control · <0.3 nA/µm standby

Performance-per-watt chart:
> 0 | 0.2× | 0.4× | 0.6× | 0.8× | 1.0× | PTL P-core parity | 0W | 2W | 4W | 6W | 8W | ACTIVE POWER (WATTS) | RELATIVE ST PERF | PTL LP-E | (Darkmont 14A) | UHE Lunar Eclipse | P-CORE PERF ACHIEVED | ~4.8W · Compute Tile still off | UHE OPERATING ZONE (1.2–5W) | +68% PERF-PER-WATT vs PTL LP-E at equivalent performance points

Spec-table feature row: "AVX2", "VNNI", "CET", "06E-DVFS", "SSE4.2" available; "AVX-512", "AMX", "P-SMT" struck through. Caption: "Strikethrough = not available on UHE tier. AVX-512 excluded — 06E efficiency tradeoff."

## 2. Eventide hub (`Intel/Eventide/index.html`)

> Tiles built on 06E
> Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU

> LP ISLAND
> INTEL 06E · UHE+LPE

> — LOW POWER ISLAND · INTEL 06E —
> Low Power Island · UHE Core
> LUNAR ECLIPSE
> Ultra High Efficiency · Next-Gen Lunar Lake Heir
> The UHE is the spiritual successor to the Lunar Lake efficiency core — but now manufactured on Intel 06E,
> a purpose-built efficiency node. The result is a core that meets or exceeds last-generation P-core performance
> while operating at dramatically lower voltages. As in Lunar Lake's philosophy, the system preferentially
> delegates all workloads to UHE cores before escalating to the Compute Tile. The Low Power Island
> can sustain all typical productivity, browsing, streaming, and communication tasks indefinitely with
> the Compute tile fully powered off.
> Base Clock 1.6 GHz · Max Turbo 4.8 GHz · Performance target ≥ PTL P-core (ST) · TDP operating range 1.2W – 8W · SMT None · L2 cache 3 MB/core · Shared with Kache Kore™ L4 · Process Intel 06E · Pipeline width 6-wide decode · Idle power <0.2W (gate off)
> GEN-ON-GEN vs PANTHER LAKE LP-E CORE · ST perf +52% · PPW (active) +68% · Min operating W −55%

Darkmont block on the hub: "Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's sustained operational envelope without touching the UHE or Compute Tile."

Thread Director block on the hub:
> With Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE) spanning two process nodes,
> 5-Class Core Arbitration · Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head[room]
> BALANCED → UHE Lunar Eclipse (06E)
> Core classes managed · 5 (UHP, DP, SPE, UHE, LPE)

Power-mode table on the hub:
> EFFICIENCY · Battery · casual daily use · LPNPU solo managed · Compute Tile Full shutdown · UHE + LPE Primary; background tasks · Typical TDP 0.5–5W
> BALANCED · Intelligent AI-driven arbitration · HW-TD + LPNPU managed · UHP cores Boost on-demand only · V8 HyperBOOST Disabled · Low Power Island UHE primary; LPE overflow · Typical TDP 15–45W

Family blocks on the hub:
> No High-Performance iGPU · Low Power Island (UHE + LPE) · LPiGPU (Arc Druid) only
> Unlike the rest of Eventide, Atom bins by clock as well as core count: an 8-tier ladder running from the LPE-only Atom 500 A3 floor (2.6 GHz, no Lunar Eclipse cores at all) up to the Atom Ultra 500 P9 flagship (5.0 GHz) — with a dedicated 7-core config (P7, 2 UHE + 5 LPE) tuned for foldables along the way.
> Atom 500 · No Compute Tile, no Elementalist GPU · 0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE) · A3: LPE-only floor SKU — no UHE cores at all
> Atom Ultra 500 · No Compute Tile, no Elementalist GPU · 2× Lunar Eclipse (UHE, 4.3-5.0 GHz) + 5-8× Darkmont (LPE) · P7: 7-core foldable config (2 UHE + 5 LPE)

## 3. Thread Director (`Intel/Eventide/Technology/ThreadDirector/index.html`)

> Ultra High Efficiency
> UHE · Lunar Eclipse
> Efficiency-first cores on Intel 06E. Background tasks and light interactive work land here,
> preserving thermal headroom for the performance tiles.
> 16 cores · Intel 06E · Low power

> Stage 1 · Critical Path · Top-Tree Rebuild / Resort … Routed to DP · Sunset Cove under Performance / Unleashed AFFINITY. When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse. The target follows the active AFFINITY profile — an extension of Thread Director's existing profile-aware dispatch, not a new mechanism.
> DP → UHE fallback · AFFINITY-selected

> UHE Cores (Lunar Eclipse)  [telemetry list]
> Video call + notes · UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio. Still no compute tile. Still perfectly smooth.
> 5-Class Core Arbitration · Real-time selection between UHP, DP, SPE, UHE, and LPE based on workload profile, thermal budget, and system state. Hardware-native decisions with no OS involvement.
> Core Classes 5 (UHP/DP/SPE/UHE/LPE) · GPU Dispatch Class MESH/BVH · 2-stage (DP/UHE → SPE/LPE)

## 4. Other CPU and GPU pages

Darkmont (`Intel/Eventide/CPU/Darkmont/index.html`):
> Only when a task exceeds Darkmont's throughput ceiling does the system escalate to the UHE Lunar Eclipse cores on the same Low Power Island, and only genuinely compute-intensive work ever reaches the Compute Tile.
> …the sibling UHE Lunar Eclipse core that shares the same Low Power Island.
> L2 misses are first absorbed by the 8 MB LP Island shared L3 (shared with the UHE Lunar Eclipse cores on the same 06E tile)…

Darkmont comparison table, UHE Lunar Eclipse (06E) column: "Min power / core 1.2W"; "Max turbo 4.8 GHz"; "IPC (relative) Different arch"; "L1 cache 128 KB / core"; "L2 cache 3 MB / core"; "L3 cache 8 MB (LP Island shared)"; "Primary role Efficiency P-core".

Druid (`Intel/Eventide/GPU/Druid/index.html`):
> The Xe4E core, the UHE Lunar Eclipse CPU core, the LPNPU, and the LP Island's supporting logic are all fabricated on 06E, forming Eventide's always-on efficiency…
> Uses · LP Island, Xe4E, LPNPU, UHE, LPE

Elementalist (`Intel/Eventide/GPU/Elementalist/index.html`):
> Fallback when DP/UHP gated · UHE · Lunar Eclipse · Balanced / Efficiency AFFINITY
> Stage 1's target likewise follows the active AFFINITY profile (DP under Performance/Unleashed, UHE under Balanced/Efficiency), an extension of Thread Director's existing profile-aware dispatch rather than a new mechanism.

LPNPU tile (`Intel/Eventide/Tile/LPNPU/index.html`), the co-pilot named on the Lunar page:
> …this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU.

## 5. Family pages

Atom 500 (`Family/Atom500`):
> No Compute Tile, no Elementalist GPU, no Kache Kore
> 0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)
> A3 is LPE-only — no UHE cores at all, the floor of the whole Atom stack
> Built From · Lunar Eclipse (UHE)

Atom Ultra 500 (`Family/AtomUltra500`):
> Atom's flagship tier adds a bigger Arc Druid class, UHE clocks up to 5.0GHz, …
> 2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)
> P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables

Core 500 (`Family/Core500`):
> Cores present (UHE + LPE)
> Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)
> Built From · Lunar Eclipse (UHE)

Core Ultra 500 (`Family/CoreUltra500`):
> Full Low Power Island — UHE + LPE

Core Xeon 500 (`Family/CoreXeon500`), no UHE wording:
> Full Low Power Island

Core i500: no LP Island (see SKU rows below: "Not present · no LP Island on Core i500").

## 6. SKU pages (all 107 under `Intel/Eventide/SKU/`)

Per-SKU values, verbatim from each page's "Total UHE Cores (Lunar Eclipse)", "UHE Base / Max Turbo", "L0 (UHE, per core)", "L1 (UHE, per core)" and "L2 (UHE, per core)" rows. A3 pages read "Not present · this Atom tier is LPE-only"; Core i500 pages read "Not present · no LP Island on Core i500".


| SKU | Total UHE cores | UHE base / max turbo | L0 (UHE) | L1 (UHE) | L2 (UHE) |
|---|---|---|---|---|---|
| A3-533U | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A3-534V | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A3-535UL | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A3-536UXL | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A3-537VL | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A3-538VXL | Not present | — | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-553U | 1 | 1.6 GHz / 3.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-554V | 1 | 1.6 GHz / 3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-555UL | 1 | 1.6 GHz / 3.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-556UXL | 1 | 1.6 GHz / 3.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-557VL | 1 | 1.6 GHz / 3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A5-558VXL | 1 | 1.6 GHz / 3.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-573U | 2 | 1.6 GHz / 3.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-574V | 2 | 1.6 GHz / 3.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-575UL | 2 | 1.6 GHz / 3.4 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-576UXL | 2 | 1.6 GHz / 3.4 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-577VL | 2 | 1.6 GHz / 3.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A7-578VXL | 2 | 1.6 GHz / 3.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-593U | 3 | 1.6 GHz / 3.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-594V | 3 | 1.6 GHz / 3.5 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-595UL | 3 | 1.6 GHz / 3.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-596UXL | 3 | 1.6 GHz / 3.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-597VL | 3 | 1.6 GHz / 3.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| A9-598VXL | 3 | 1.6 GHz / 3.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C3-533U | 2 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C3-534H | 2 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C3-535V | 2 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C5-553U | 3 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C5-554H | 3 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C5-555V | 3 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C7-573U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C7-574H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C7-575V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C9-593U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C9-594H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| C9-595V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| I3-533H | Not present | — | — | — | — |
| I3-534HX | Not present | — | — | — | — |
| I3-535HK | Not present | — | — | — | — |
| I3-536F | Not present | — | — | — | — |
| I3-537T | Not present | — | — | — | — |
| I5-553H | Not present | — | — | — | — |
| I5-554HX | Not present | — | — | — | — |
| I5-555HK | Not present | — | — | — | — |
| I5-556F | Not present | — | — | — | — |
| I5-557T | Not present | — | — | — | — |
| I7-573H | Not present | — | — | — | — |
| I7-574HX | Not present | — | — | — | — |
| I7-575HK | Not present | — | — | — | — |
| I7-576F | Not present | — | — | — | — |
| I7-577T | Not present | — | — | — | — |
| I9-593H | Not present | — | — | — | — |
| I9-594HX | Not present | — | — | — | — |
| I9-595HK | Not present | — | — | — | — |
| I9-596F | Not present | — | — | — | — |
| I9-597T | Not present | — | — | — | — |
| P3-533H | 2 | 1.6 GHz / 4.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P3-534DX | 2 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P3-535HL | 2 | 1.6 GHz / 4.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P3-536HXL | 2 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P3-537DXL | 2 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P3-538DXXL | 2 | 1.6 GHz / 4.4 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-553H | 2 | 1.6 GHz / 4.4 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-554DX | 2 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-555HL | 2 | 1.6 GHz / 4.4 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-556HXL | 2 | 1.6 GHz / 4.5 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-557DXL | 2 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P5-558DXXL | 2 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-573H | 2 | 1.6 GHz / 4.5 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-574DX | 2 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-575HL | 2 | 1.6 GHz / 4.5 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-576HXL | 2 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-577DXL | 2 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P7-578DXXL | 2 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-593H | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-594DX | 4 | 1.6 GHz / 5 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-595HL | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-596HXL | 4 | 1.6 GHz / 4.9 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-597DXL | 4 | 1.6 GHz / 5.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-598DXXL | 4 | 1.6 GHz / 5.1 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| P9-599HF | 3 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U3-533U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U3-534H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U3-535HX | 4 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U3-536HK | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U3-537V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U5-553U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U5-554H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U5-555HX | 4 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U5-556HK | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U5-557V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U7-573U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U7-574H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U7-575HX | 4 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U7-576HK | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U7-577V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U9-593U | 4 | 1.6 GHz / 4.3 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U9-594H | 4 | 1.6 GHz / 4.6 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U9-595HX | 4 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U9-596HK | 4 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| U9-597V | 4 | 1.6 GHz / 4.2 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X7-577HX | 16 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X7-578HK | 16 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X7-579HKX | 16 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X9-597HX | 16 | 1.6 GHz / 4.7 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X9-598HK | 16 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |
| X9-599HKX | 16 | 1.6 GHz / 4.8 GHz | 48 KB instruction buffer | 128 KB | 3 MB |


Lines that repeat on SKU pages, verbatim:
> LP Island (UHE/LPE + Druid + BionzXR + LPNPU)
> 5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class
> LP Island only — UHE/LPE cores idle-parked, screen dimmed, Compute/GPU tiles fully power-gated. The assured minimum running power on battery.
> LP Island only — UHE/LPE cores idle-parked, screen dimmed, media and radio blocks power-gated. The assured minimum running power on battery.
> Sustained cTDP with the UHE cores and Arc Druid iGPU active under typical mixed phone load.
> Sustained Max Turbo across all active tiles — UHE cores, Druid iGPU and the LPNPU boosted, thermally gated by Thread Director.

## 6b. V1 conflicts found (V1 against V1; not resolved here)

1. **UHE max turbo.** The CPU page and hub say "Max Turbo 4.8 GHz". The Atom Ultra family page says "UHE clocks up to 5.0GHz", and SKU pages go higher: P9-594DX 5 GHz, P9-596HXL 4.9 GHz, P9-597DXL and P9-598DXXL 5.1 GHz.
2. **Atom Ultra UHE count.** The family page and hub say "2× Lunar Eclipse". P9 SKU pages say 4 (P9-599HF says 3).
3. **Atom 500 UHE count.** The family page and hub say "0-2× Lunar Eclipse". A9 SKU pages say 3.
4. **Thread Director count.** Thread Director says "16 cores". That matches the Xeon X7 and X9 SKUs (16 UHE), but not most of the line (0 to 4).
5. **Darkmont table minimum power.** It gives UHE "Min power / core 1.2W", the same figure the CPU page gives as the minimum TDP of the whole core range ("1.2W – 8W").

## 7. V1 → V2 coverage

Status key: **Carried**: V2 keeps it as V1 wrote it. **Superseded**: a Francis decision replaces it, and the decision is named. **Gap**: the V2 notes did not state it before this audit; the V2 notes now carry it in "V1 technologies carried into V2".

Only Francis's own decisions count as superseding. On Dec 18 Francis rejected every other V2 proposal for now (P1–P13, X3–X8, T2, T3, T8, the coordinator latency rulings, and Blink pending his word). So none of those replaces a V1 item.

| V1 item (page) | V1 wording | V2 status |
|---|---|---|
| Process node (CPU page, hub) | "Intel 06E · 0.6nm-class FinFlex GAA" | Superseded in part by the locked 06E node. "06E" stays. The family name "FinFlex" is dropped ("FinFlex dropped, since it is TSMC's name. No replacement is decided.", nodes/06E/DECISIONS.md). The transistor is Inversa, a GAA nanosheet with an HZO ferroelectric gate stack (nodes/06E TECH-STACK.md). |
| Efficiency-biased Vt; standby leakage (CPU page) | "efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm" | Gap, now carried. |
| Node PPW (CPU page, hub) | "+54% performance per watt over Intel 14A at node level alone" | Superseded by the 06E node decision of 2.96× vs 14A (FRANCIS-DECISIONS.md and nodes/06E/DEC16.md: "2.96× perf/W, about +196% (recomputed)"). Restate with the new number. |
| Core PPW (CPU page, hub) | "+68% PPW vs Panther Lake LP-E" | Superseded as a target by Francis's V2 target (office work at last-gen P-core speed at about 5 W platform). The V2 figure is open (ppw-ledger.md). |
| ST performance (CPU page, hub) | "≥ PTL P-core (ST)"; "meets or exceeds the single-threaded performance of the last-generation flagship P-core (Cougar Cove on Panther Lake)"; "+52%" vs PTL LP-E | Carried. Francis's V2 target keeps P-core parity. Gap: "+52%" and "Cougar Cove" were not in the V2 notes; now carried. |
| Min operating power (CPU page, hub) | "−55% Min Operating Power vs Panther Lake LP-E" | Gap, now carried. |
| Clocks (CPU page, hub, SKUs) | "Base clock 1.6 GHz"; "Max turbo 4.8 GHz"; SKU UHE turbo 3.0 to 5.1 GHz | Carried. Gap: base clock and the SKU range were missing. V1 conflict 6b-1 is open. |
| TDP and idle (CPU page, hub) | "1.2W – 8W"; "Idle power (gate off) <0.2W"; operating zone "1.2–5W" | Gap for idle and the zone, now carried. |
| SMT (CPU page, hub) | "SMT None"; "P-SMT would add thread arbitration complexity…" | Carried. Francis confirmed by declining T10 (Dec 17). |
| Decode (CPU page, hub) | "6-wide" decode; "6 instr/cycle → µOPs" | Superseded by 3×3 clustered decode, 9-wide (Francis, Dec 15). |
| Rename (CPU page diagram) | "6-wide register rename" | Superseded with the decode decision. The kept 3×3 item states rename at 8 per cycle (Skymont precedent). That number rides on the kept item and is flagged for Francis to confirm. |
| Branch predictor (diagram) | "efficiency-tuned TAGE" | Gap, now carried. The kept ahead branch prediction builds on it. |
| µOP cache / loop stream detector (diagram) | "hot loops bypass decode → power savings during sustained workloads" | Gap, now carried. X1 (persistent µop store) was declined by Francis. The V1 µOP cache and LSD stand. |
| ROB (diagram) | "OOO · efficiency-sized" | Carried as V1 wrote it. P3 (416 entries) is rejected. |
| Scheduler (diagram) | "µOP dispatch queue" | Carried. Umbra/Penumbra (Francis approved, Dec 16) splits execution into two lane clusters with their own schedulers. Gap: this supersession was not named against the V1 line. |
| Integer ports (diagram) | "ALU · AGU · branch" | Carried, organised under Umbra/Penumbra. |
| FP/vector ports and ISA (diagram, spec) | "AVX2 · VNNI · SSE4.2"; "CET"; "06E-DVFS" | Carried, and extended by the ISA baseline (APX + AVX10.2, 512-bit; Francis, Dec 16). Gap: "06E-DVFS" was not in the V2 notes; now carried. |
| AVX-512 (CPU page) | "AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff" | Superseded by the ISA baseline (Francis, Dec 16). |
| AMX (CPU page) | "AMX matrix tiles are dedicated to the DP core's compute-intensive workloads." | Carried (absent on UHE). |
| Load/store (diagram) | "L2 3MB → bLLC 4GB" | Carried. |
| Retire (diagram) | "architectural state commit · per-cluster DVFS feedback" | Gap, now carried. |
| Cache stack (CPU page, SKUs) | "48 KB L0 extra-LLC"; "Instruction buffer — efficiency-optimized"; "128 KB private L1"; "3 MB private L2"; "8 MB LP Island shared L3"; "4 GB Kache Kore™ L4 bLLC"; "↓ miss → ZAM / DDR6" | Carried. L0 gains the 0.5 ns target (Francis, PR 379). Gap: the "instruction buffer" role, ZAM/DDR6 and the photonic-latency claim were missing; now carried. |
| Photonic access (CPU page) | "FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency"; "no cache coherency penalty at the bLLC level" | Gap, now carried. |
| Thread Director class (CPU page, TD) | "Class 0 — First Assignment"; "Every thread begins its life on the LP Island." | Carried. |
| Per-cluster DVFS (CPU page) | "individual UHE clusters to operate at independent voltage-frequency points" | Carried. Francis's node decision on micro-steps (1–2 mV, 10 mA, 1 MHz) adds finer steps on top. |
| Multi-Vt ABB (CPU page) | "reverse-biases the transistor body terminals to increase the effective threshold voltage" | Carried. |
| Resonant clock mesh (CPU page) | "reduces clock network power by approximately 30%" | Carried. Both-Edge Clocking (Francis, Dec 16) runs on top. |
| Sub-ns power gating (CPU page) | "<1ns clock-gate and power-gate transitions" | Carried. |
| CET shadow stack (CPU page) | "Full hardware-assisted ROP/JOP mitigation without performance overhead." | Carried. |
| V8 HyperBOOST (CPU page) | "Not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node" | Carried. Gap: the GaNSi reason was missing; now carried. |
| LPNPU co-pilot (CPU page) | "88 TOPS always-on LPNPU. Wake-on-voice, predictive dispatch, and AI-assisted power state management." | Gap for the details, now carried. |
| Role and workloads (CPU page) | "80–90% of what most users do"; Sustained Productivity, Web Browsing, Video Conferencing, Battery-Critical Mobile | Gap, now carried as V1 identity framing. |
| Heritage (hub, CPU page) | "Next-Gen Lunar Lake Heir"; "spiritual successor to Lunar Lake's efficiency-first philosophy" | Carried (the V1 framing names Lunar Lake). |
| Escalation order (Darkmont, hub) | "escalate to the UHE Lunar Eclipse cores"; "UHE primary; LPE overflow" | Gap, now carried. |
| AFFINITY fallback (TD, Elementalist) | "When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse." | Gap, now carried. |
| Family and SKU presence (family pages, SKUs) | Atom A3 none; i500 no LP Island; Xeon 16 UHE | Gap, now carried by pointer to this audit. V1 conflicts 6b-1 to 6b-4 are open. |
| Darkmont-table role (Darkmont) | "Primary role Efficiency P-core" | Gap, now carried. |
