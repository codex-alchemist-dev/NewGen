# Solar Eclipse (UHP) V1 audit, verbatim

Written Dec 18 2026 at Francis's request ("all docs need to have their V1 technologies (unless superceded) written in"). Every quote below is copied word for word from the V1 pages on `origin/main` (last updated Dec 1 2026). Each quote names its page. Nothing here is a V2 decision.

Method. Each page's HTML was parsed with scripts and styles skipped; text nodes and `title`, `aria-label`, `alt` and `data-tip` attributes were kept. The Solar Eclipse page has no tooltips, no title attributes and no inline script (only the shared `assets/nav.js`). Every other page was searched for "Solar Eclipse", "UHP", "HyperBOOST", "V8" and "Ultra High Performance", and each hit was read in its surrounding section. All 108 SKU pages were parsed; the 46 that carry a Compute Tile are tabled in section 5.

Pages read:
- `Intel/Eventide/CPU/SolarEclipse/index.html` (the V1 page, read in full)
- `Intel/Eventide/index.html` (hub)
- `Intel/Eventide/Technology/ThreadDirector/index.html`
- `Intel/Eventide/Tile/LPNPU/index.html`
- `Intel/Eventide/Family/CoreI500/index.html`, `Family/CoreUltra500/index.html`, `Family/CoreXeon500/index.html`
- `Intel/Eventide/CPU/LunarEclipse/index.html`, `CPU/SunsetCove/index.html`, `CPU/Venusmont/index.html`, `CPU/Darkmont/index.html`
- `Intel/Eventide/GPU/Elementalist/index.html`
- `Intel/Eventide/SKU/*/index.html` (108 pages; 46 with UHP cores)

## 1. Solar Eclipse page, full text

Source: `Intel/Eventide/CPU/SolarEclipse/index.html`. This is the whole visible text of the page, in page order, one text node per line.

```text
Solar Eclipse — Eventide Deep Dive
← Back to Overview
Compute Tile · Intel 04A · UHP Core · Architecture Deep Dive
SOLAR
ECLIPSE
The fastest-clocking x86 core Intel has ever committed to silicon. Designed from the ground up to push frequency ceilings that the laws of physics said were impossible — made achievable by the thermal properties of Intel 04A's GaNSi gate material and the architectural intelligence of V8 HyperBOOST.
Intel 04A · 0.4nm-class GAA
8-Wide Decode Front-End
V8 HyperBOOST · Exclusive
6.0 GHz Max Turbo (TBM 5.0)
4 MB Private L2
No SMT — By Design
6.0
GHz Max Turbo
TBM 5.0 · single core
8W
Decode Width
widest on compute tile
4MB
L2 Per Core
+ 96 KB L0 extra-LLC
+67%
Peak Clock vs PTL
vs Panther Lake P-Core
Design Philosophy · Why Frequency Over IPC Density
The Case for Width and Speed
The Solar Eclipse core breaks cleanly from the direction Intel's P-core lineage has taken for the past two generations. Lion Cove and Cougar Cove — the P-cores in Lunar Lake and Panther Lake — pursued IPC efficiency obsessively: narrower and more intelligent decode, eliminated Hyper-Threading, deeper speculation with better instruction scheduling. These were the right calls for the efficiency-first era of thin-and-light computing. But they left a gap. No Intel core since the late Alder Lake era has pushed the frequency boundary as an explicit design goal.
The UHP Solar Eclipse fills that gap — deliberately, with architectural trade-offs made with open eyes. The core chooses an 8-wide decode front-end over a deeper OOO engine, because a wider front-end enables more µOPs dispatched per cycle during favorable instruction windows, reducing the number of cycles required to complete a given workload, and therefore reducing the thermal time-integral. This allows the clock to stay higher for longer without accumulating a thermal debt that would force throttling.
Hyper-Threading is absent from the UHP core. This is not a cost cut — it is an architectural necessity. At the frequency levels the Solar Eclipse targets, a second hardware thread would introduce memory bandwidth contention and instruction arbitration overhead that would degrade the single-thread throughput the whole core exists to maximize. The Solar Eclipse has one job. Everything about it is optimized for that job.
The Intel 04A node is an equal partner in this design. Its Gate-All-Around nanosheet transistors built on GaNSi gate material have a thermal conductivity 3× that of conventional silicon and near-zero quantum tunneling at sub-0.5nm gate lengths. This is not just a process node — it is the thermal foundation that makes the Solar Eclipse's frequency targets physically achievable in a mobile chassis. The core was co-designed with the 04A node's thermal spreading characteristics in mind from the very first layout pass. The PowerVia 2.0 backside power delivery network further decouples the power delivery infrastructure from the signal routing, eliminating the IR drop and inductive noise that historically constrain high-frequency designs.
FULL CORE SPECIFICATION
Core class UHP — Ultra High Performance
Codename Solar Eclipse
Process node Intel 04A · 0.4nm-class GAA
Transistor type GaNSi nanosheet, 4-stack
Power delivery PowerVia 2.0 backside PDN
Base clock 2.4 GHz
Max turbo (TBM 5.0) 6.0 GHz
V8 HyperBOOST effective 10 GHz (sustained burst)
SMT None — by architectural decision
Decode pipeline width 8-wide
L0 extra-LLC cache 96 KB / core
L2 private cache 4 MB / core
Burst duration (V8) 8–40 ms / cycle window
Octet grouping 8-core V8 firing sequence
TD dispatch class Class 1 — Frequency-Bound
Physical core size Large (thermal spread layout)
Voltage floor (04A) 0.35V minimum operating
Thermal conductivity GaNSi · peak 850 W/m·K
V8 HyperBOOST
TBM 5.0
AVX-512
AMX
VNNI2
TSX-NI
CET
ENQCMD
CLDEMOTE
Pipeline Architecture · Front-End to Retire
The 8-Wide Machine
The front-end of the Solar Eclipse defines its character as a processor. 8-wide decode means the processor can accept and convert up to 8 x86 instructions per cycle into micro-operations and route them into the back-end scheduler simultaneously. This is not the widest on-chip — the DP Sunset Cove core has a 10-wide decode — but the Solar Eclipse pairs its 8-wide front-end with a deliberately streamlined out-of-order engine rather than the ultra-deep ROB and extensive execution port array of the DP. The result is a pipeline that can be clocked fundamentally higher because the critical path length through the chip is shorter.
The µOP Cache and Loop Stream Detector work hand-in-hand with the wide front-end. Once the processor identifies a hot loop, it begins serving the decoded µOPs from the µOP cache, bypassing the decode stage entirely. This does two things: it eliminates the power draw of the decode hardware during loop execution, and it reduces front-end latency to near-zero since the µOPs are already decoded. In frequency-bound workloads where the same code paths are repeatedly hot, this is where a large fraction of the Solar Eclipse's performance comes from — not from raw decode width alone, but from decode width combined with aggressive loop caching.
The 96 KB L0 extra-LLC is an additional on-core cache layer unique to the UHP tier that feeds the wide decode front-end without starving it. Even at 8-wide dispatch rates, the L1 instruction cache alone can become a bottleneck in working sets that slightly exceed it. The L0 extra-LLC, sitting between L1 and the private 4 MB L2, acts as a second-level instruction buffer that keeps the front-end fed at maximum decode rate across longer code paths.
SOLAR ECLIPSE · SIMPLIFIED PIPELINE DIAGRAM
INST FETCH
TBM 5.0 thermal-aware
BRANCH PREDICTOR
indirect + cond. hybrid
8-WIDE DECODE
8 instr/cycle → µOPs
widest on chip ↑
µOP CACHE / LOOP STREAM DETECTOR
hot loops bypass decode → thermal relief during sustained workloads
RENAME / ALLOC
register rename · alloc
REORDER BUFFER
OOO · thermally-limited
SCHEDULER
µOP dispatch queue
INT EXECUTION PORTS
ALU · AGU · shift · branch
FP / VECTOR PORTS
AVX-512 · AMX · VNNI2
LOAD / STORE PORTS
L0 96KB → L2 4MB → bLLC
RETIRE / WRITEBACK
architectural state commit · V8 burst window tracking
L2 PRIVATE CACHE · 4 MB / CORE
feeds L0 96KB extra-LLC · miss → Kache Kore™ bLLC via FOveros 2.0
Cache Hierarchy · L0 through bLLC
Feed the Front-End
A wide front-end is only as useful as the memory system that feeds it. The Solar Eclipse carries a four-tier cache hierarchy — a dedicated 96 KB L0 extra-LLC , 256 KB private L1, 4 MB private L2, and a 12 MB Compute Tile shared L3 — that ensures the 8-wide decode is never instruction-starved, even in large working-set workloads that would exceed the private caches alone.
The 96 KB L0 extra-LLC is the outermost ring of the core's personal cache, serving as a second-level instruction buffer between L1 and the 4 MB L2. During high-frequency operation — especially at the 6.0 GHz turbo ceiling — instruction fetch bandwidth requirements grow proportionally with clock. Without the L0, the 8-wide decode would routinely stall waiting for L2 misses at high frequencies. The L0 absorbs these misses at near-zero additional latency, keeping the decode stage filled on every cycle.
The 4 MB private L2 is substantially larger than prior P-core generations. Larger L2 reduces the frequency of falls-through to shared cache or DRAM, and for the Solar Eclipse specifically, reduces the frequency of FOveros 2.0 photonic fabric accesses to Kache Kore™ — which, while fast, are not zero latency. For workloads with working sets under ~4 MB per thread, the Solar Eclipse can execute almost entirely from private cache.
When working sets exceed the private hierarchy, the Kache Kore™ 4 GB bLLC acts as a shared, APU-wide fourth tier. Accessed via FOveros 2.0 photonic fabric at roughly 70% lower latency than DDR6 DRAM, the bLLC eliminates most DRAM round-trips for hot working sets. For the Solar Eclipse specifically, this matters during V8 HyperBOOST burst windows: the burst sequence depends on all 8 UHP cores having rapid access to their working sets simultaneously — the bLLC makes this possible without each core competing for DRAM bandwidth.
L0
L0 Extra-LLC
96 KB / core
First-level instruction buffer — feeds 8-wide decode under high-freq load
↓ miss
L1
L1 I-Cache + D-Cache
256 KB / core
Private instruction + data cache — second tier above L2
↓ miss
L2
Private L2 Cache
4 MB / core
Covers most per-thread working sets — reduces L3 and bLLC fabric accesses
↓ miss
L3
Compute Tile Shared L3
12 MB / tile · 48 MB total
Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB
↓ miss → FOveros 2.0 photonic fabric
L4
Kache Kore™ bLLC
4 GB · APU-shared
Shared across all CPU, GPU, and NPU tiles — −70% latency vs DRAM
↓ miss → ZAM / DDR6
Gen-on-Gen Performance · vs Panther Lake P-Core (Cougar Cove)
Peak single-core clock
+67%
IPC — single-thread
+18%
ST burst (V8 HyperBOOST)
+210%
Perf / mm² on 04A
+62%
Active power reduction
−48%
Hardware Thread Director · Dispatch Classification
Class 1 — Frequency-Bound Dispatch
The UHP Solar Eclipse cores occupy Class 1 — Frequency-Bound in the Hardware Thread Director's five-class dispatch taxonomy. This classification means the Thread Director will route a thread here only when it has determined — through instruction profiling and workload telemetry — that the thread's performance is genuinely constrained by clock frequency rather than core count or instruction width.
The Thread Director tile is dedicated silicon, not firmware. It operates at sub-100ns arbitration latency and monitors every core's thermal headroom continuously via Turbo Boost Max 5.0 telemetry. During V8 HyperBOOST burst sequences, the Thread Director pre-emptively modulates each core's burst window duration based on real-time thermal readings — distributing thermal budget across the 8-core firing sequence before any core approaches its safe ceiling. This predictive pre-emption is what distinguishes V8 HyperBOOST from a conventional turbo boost: it does not react to throttle events, it prevents them.
The LPNPU co-pilot — the always-on 88 TOPS neural inference engine on Intel 06E — runs a lightweight on-chip AI model that continuously classifies inbound thread characteristics and predicts their dispatch class before they become runnable. This gives the Thread Director a predictive advantage: by the time a thread reaches the scheduler, its destination core class has already been decided, and the target UHP core has pre-staged its TBM 5.0 frequency target accordingly.
🎯
Class 1 Dispatch
Only frequency-bound threads routed to UHP. Thread Director classifies by instruction profile, not manual hints.
🌡️
TBM 5.0 Telemetry
Per-core voltage-frequency profiling in real time. V8 burst windows modulated before thermal ceilings are reached.
🤖
LPNPU Co-Pilot
88 TOPS always-on AI model predicts dispatch class before threads are runnable. UHP cores pre-stage frequency targets.
⚡
Sub-100ns Arbitration
Thread Director tile operates independently of all CPU cores. Hardware-native — no OS scheduler round-trip.
🎮
Competitive Gaming
Game render threads are the canonical frequency-bound workload. UHP + V8 HyperBOOST delivers responsiveness that no multi-core parallelism strategy can substitute.
🎬
Video Export
Software-path video rendering scales directly with single-core clock. The Solar Eclipse at 6.0 GHz cuts export timelines in proportion — and V8 HyperBOOST mode compresses them further still.
🔧
Build & Compilation
Critical-path compilation units are hard sequential bottlenecks. UHP drives the critical path while SPE Venusmont handles the parallel translation unit flood in tandem.
🎯
Real-Time Signal Processing
Audio DSP, RF processing, and real-time control loops require deterministic low-latency response at every cycle. A wide, fast, uncontested core is the only architecture for this.
↓
Solar Eclipse is the only core in the Eventide lineup that participates in V8 HyperBOOST. The complete V8 HyperBOOST deep-dive — the 8-cylinder firing sequence, thermally orchestrated burst window architecture, Ford Motor Company powertrain thermal engineering collaboration, and the physics of sustained 10 GHz throughput — is detailed in the section immediately below.
V8 HyperBOOST ↓
CPU Boost Technology · Intel 04A
V8 HyperBOOST
10 GHz. All 8.
Ford Motor Company Collab
UHP Solar Eclipse Exclusive
External PSU + Cooler Required
Inspired by the iconic firing order of a V8 engine — the same offset cylinder ignition sequence
that makes a Ford Mustang V8 sound and perform the way it does — Intel's V8 HyperBOOST
technology operates all 8 UHP Solar Eclipse cores in a hardware-scheduled sequential burst pattern.
Rather than all cores simultaneously drawing maximum power (which no mobile thermal system could sustain),
V8 HyperBOOST staggers each core's peak-demand window in a thermally orchestrated firing sequence —
maintaining effective 10 GHz throughput across sustained, frequency-bound single-threaded
and near-single-threaded workloads.
Ford's powertrain thermal engineering contributed critical insights on heat distribution
and sustained-power management under cyclic maximum load — directly informing the thermal model
used by the HW Thread Director's burst scheduler.
10
GHz effective throughput
8
UHP cores in V8 sequence
8–40
ms per burst window cycle
⚡ External PSU + External Cooler Required. V8 HyperBOOST is a Unleashed-profile feature only.
Sustained 10 GHz burst across 8 UHP cores exceeds the thermal and power envelope of any mobile battery configuration.
The Hardware Thread Director automatically disables V8 HyperBOOST when running on battery.
V8 FIRING ORDER — UHP CORES 1–8
1 FIRE
2 COOL
3 COOL
4 FIRE
5 WIND
6 FIRE
7 WIND
8 COOL
FIRING SEQ: 1-4-6-3-8-5-7-2 (offset thermal spread)
Max turbo (any 1 core) 6.00 GHz
V8 HyperBOOST clock 10.00 GHz
Burst window 8–40 ms per cycle
Scheduler HW Thread Director
Thermal data source TBM 5.0 real-time
Power requirement External PSU + cooler
```

## 2. Hub page (`Intel/Eventide/index.html`)

Core card:
> "Compute Tile · UHP Core" · "SOLAR ECLIPSE" · "Ultra High Performance · P-core Evolution"
>
> "The UHP is Intel's fastest-clocking x86 core ever. Built wide for heat dispersion, it sacrifices peak IPC density in favor of raw frequency headroom. V8 HyperBOOST allows octets of UHP cores to fire in sequential bursts using a Ford Mustang V8 cylinder-offset firing pattern, sustaining effective 10 GHz workloads across thermally aware hardware scheduling windows. No SMT — threads are power, not sharing."

Core card spec rows (label, value):
> "Base Clock" "2.4 GHz" · "Max Turbo (TBM 5.0)" "6.0 GHz" · "V8 HyperBOOST" "10 GHz" · "Burst Duration" "~8–40ms / cycle" · "SMT" "None" · "Process" "Intel 04A" · "Pipeline width" "8-wide decode" · "L0 extra-LL cache" "96 KB/core" · "L2 cache" "4 MB/core" · "Octet burst grouping" "8-core V8 firing" · "HW scheduler use" "Pre-distributed" · "Core size" "Large (thermal)"
>
> "GEN-ON-GEN vs PANTHER LAKE P-CORE" · "Peak clock" "+67%" · "IPC (ST)" "+18%" · "ST Perf burst" "+210%"

Neighbouring core cards:
> Sunset Cove: "While it cannot match the UHP's raw clock ceiling, its instruction throughput per mm² is unmatched in the x86 landscape."
>
> Venusmont: "Nine SPE cores fit in the same die footprint as a single UHP core." · "Core density" "9× per UHP footprint"

Technology list:
> "V8 HyperBOOST 1.0" — "Octets of UHP cores fire in Ford Mustang V8 offset sequence. Hardware Thread Director pre-schedules burst windows. Sustains effective 10 GHz throughput for frequency-bound tasks within thermal budget."
>
> "Turbo Boost Max 5.0" — "Next evolution of Intel's binning-based boost algorithm. Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data."
>
> "Kache Kore™" — "4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."
>
> "Thread Director Tile" — "Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency."

Thread Director section:
> "With Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE) spanning two process nodes, software schedulers simply cannot respond fast enough."
>
> "5-Class Core Arbitration" — "Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head" [text is cut off on the page]
>
> "V8 HyperBOOST Sequencer" — "Pre-schedules UHP burst firing windows using TBM 5.0 thermal data — coordinates the 1-4-6-3-8-5-7-2 offset sequence"
>
> "THREAD CLASSIFICATION → CORE DISPATCH" · "LATENCY" "→ UHP Solar Eclipse (04A)"
>
> "Core classes managed" "5 (UHP, DP, SPE, UHE, LPE)" · "Process node" "Intel 14A-E (scheduler logic)"

Architecture comparison charts ("PERFORMANCE PER WATT", "CLOCKS PER WATT", "IPC PER WATT", 0–20 W axis): the UHP curve is labelled, with the marker "10 GHz BURST" on the first two charts.

Family table:
> "Core" "i500" "Mid to Enthusiast" · "Compute Tile (UHP + DP only)" · "No SPE cores" · "No Low Power Island"

AFFINITY section:
> "🧊 Docked" "Up to 2,000W envelope" — "Specialized cooling + power-delivery dock: V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed — up to 2,000W on the top Core™ Xeon® 9."
>
> "EFFICIENCY" — "Compute Tile" "Full shutdown"
>
> "BALANCED" — "UHP cores" "Boost on-demand only" · "V8 HyperBOOST" "Disabled"
>
> "PERFORMANCE" — "UHP cores" "All active; max turbo" · "V8 HyperBOOST" "Off on battery; dock unlocks"
>
> "UNLEASHED" — "Docked · all cores · all GPUs" · "UHP cores" "All active; V8 HyperBOOST"

## 3. Other pages that name Solar Eclipse

### Thread Director (`Intel/Eventide/Technology/ThreadDirector/index.html`)

> "Ultra High Performance" · "UHP · Solar Eclipse" — "Flagship P-cores on Intel 04A. Peak single-thread muscle for latency-critical work. Thread Director targets UHP for burst compute, game physics, and V8 HyperBOOST sequencing." · "32 cores (4×8-core tiles) · 10 GHz HyperBOOST"
>
> (RT pipeline, Stage 1) "When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse."
>
> (Placement diagram) "UHP Cores (Solar Eclipse)" → "Thread Director Tile"; inputs "Thermal Monitor Mesh", "LPNPU Co-Pilot · GNA Assist", "AFFINITY™ Power Contract"
>
> (Dock) "UNLEASHED" "Up to 2,000W" · "V8 HyperBOOST" "Enabled"
>
> (Workload walk) "Adapter · Performance" "120W" "Full workstation build" — "DP and SPE fan out across the compile; UHP takes the linker's critical path. LP Island keeps the desktop responsive throughout."
>
> "Dock · Unleashed" "1,850W" "Overnight path-traced render" — "All 372 cores. All four E1080 tiles. V8 HyperBOOST sequencing at 10 GHz."
>
> (HW vs software table) "V8 HyperBOOST Coordination" ✓ (hardware) ✗ (software)
>
> (Comparison) "Low power affinity · No V8 HyperBOOST · UHP/SPE cores idle or low power"
>
> "V8 HyperBOOST Sequencing" — "Coordinates UHP octets in the Ford Mustang V8 offset firing order, pre-scheduling burst windows to sustain effective 10 GHz throughput inside the thermal budget."

### LPNPU tile (`Intel/Eventide/Tile/LPNPU/index.html`)

> "Hardware Thread Director Co-Pilot" — "Predictive task dispatch co-processor running lightweight AI models to forecast task runqueue states before threads become schedulable. The LPNPU signals the UHP Solar Eclipse cores to pre-stage frequency targets, delivering sub-100ns arbitration advantage over OS scheduler latency."
>
> Power comparison, under the heading "DP Cores": "Data Path (UHP Solar Eclipse)" "~22W" "15.7× more power"

### Lunar Eclipse (`Intel/Eventide/CPU/LunarEclipse/index.html`)

> "Only when the Thread Director's instruction profiler identifies that a thread genuinely requires the wider pipeline of a DP core (IPC-bound workloads), the higher clock of a UHP core (frequency-bound workloads), or the massive parallelism of the SPE cluster (throughput-bound workloads) does it migrate the thread to the Compute Tile."
>
> "When a workload genuinely requires AVX-512 (ML inference, scientific compute, media encoding), the Thread Director will route it to UHP, DP, or SPE cores on the Compute Tile, where AVX-512 support is full-width."
>
> "AMX matrix tiles are dedicated to the DP core's compute-intensive workloads."
>
> "And V8 HyperBOOST is not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island."

### Sunset Cove (`Intel/Eventide/CPU/SunsetCove/index.html`)

> "The Sunset Cove Dense Performance core takes the opposite architectural bet from the UHP Solar Eclipse. Where Solar Eclipse pursues frequency headroom at the expense of instruction-level depth, Sunset Cove maximizes IPC"
>
> "Decode pipeline width" "10-wide (widest on-chip)" · "V8 HyperBOOST" "Not supported"
>
> "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB"
>
> L3 card: "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB"

### Venusmont (`Intel/Eventide/CPU/Venusmont/index.html`)

> "nine SPE cores fit in the same die area as a single UHP Solar Eclipse core."
>
> "a 4-wide decode pipeline instead of the 8 or 10 of the UHP or DP cores"
>
> "Because both the UHP Solar Eclipse and the SPE Venusmont are manufactured on the same Intel 04A process node, their die area consumption can be directly compared on an equal footing. The result: nine Venusmont cores occupy the same silicon area as one Solar Eclipse core."
>
> "A 4-wide decoder requires approximately half the silicon area of an 8-wide decoder, and less than half of the 10-wide design in the DP core. This is the primary contributor — along with the cluster-shared L2 — to the 9× density ratio relative to the UHP Solar Eclipse."
>
> "V8 HyperBOOST" "Not supported" · badge "No P-SMT · No V8 HyperBOOST"

### Darkmont (`Intel/Eventide/CPU/Darkmont/index.html`)

> "V8 HYPERBOOST" "Not supported"

### Elementalist (`Intel/Eventide/GPU/Elementalist/index.html`)

> "Fallback when DP/UHP gated"

### Families

`Family/CoreI500/index.html`:
> "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM." · "Compute Tile" "UHP+DP" "Core mix, no SPE" · "Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only" · Built From: "Solar Eclipse (UHP)"

`Family/CoreUltra500/index.html`:
> "Single Compute Tile with limited SPE cores" · Built From: "Solar Eclipse (UHP)" → "Venusmont (SPE)" → "Elementalist GPU" → "Arc Druid" → "Thread Director"

`Family/CoreXeon500/index.html`:
> "Up to 4× Compute Tiles" · Built From: "Solar Eclipse (UHP)" → "Venusmont (SPE)" → "Elementalist GPU" → "Kache Kore" → "Killer S1"

## 4. SKU pages: shared text

Quoted once; it repeats on every SKU with a Compute Tile (count in brackets).

> "V8 HyperBOOST — an 8–40ms hardware-scheduled burst clock above sustained Max Turbo, thermally gated and scheduled entirely by Thread Director." (153 occurrences)
>
> "· all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery" (46)
>
> "All 8 UHP (Solar Eclipse) cores run a Ford Mustang V8-inspired offset firing sequence (1-4-6-3-8-5-7-2) to sustain an effective 10 GHz across 8–40ms burst windows — Unleashed AFFINITY™ only, requires external PSU + cooler, auto-disabled the instant the system goes on battery. Exclusive to UHP; no other core class supports it." (46)
>
> "Compute Tile — Solar Eclipse + Sunset Cove + Venusmont" (46) · "Every Compute Tile on this SKU is identical — a single reticle carrying three purpose-built core designs side by side."
>
> "Process Node" "Intel 04A (0.4nm-class GaNSi GAA)" · "L3 per Tile (shared)" "12 MB"
>
> "L0 (UHP, per core)" "96 KB instruction + 64 KB data" · "L1 (UHP/DP, per core)" "256 KB" · "L2 (UHP, per core)" "4 MB" (46)
>
> "Instruction Set Extensions" "AVX2, AVX-512 (UHP/DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI, SHA-NI" (107)
>
> "Hardware-accelerated cryptographic instruction extensions on UHP and DP cores." (107) · "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores, complementing HNPU and XMX5." (107)
>
> "Thread Director Scheduling Classes" "5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class"
>
> "Overclocking" "Yes — UHP, DP, SPE; per-tile granular multiplier unlock" (HK and HKX SKUs) or "No — locked multiplier"
>
> "Tile-to-Fabric Interconnect" "FOveros 2.0 photonic · direct link to Kache Kore™ and Thread Director"
>
> Atom SKUs: "Not exposed on the phone tiers — Atom carries no UHP cores, so V8 HyperBOOST and Unleashed AFFINITY™ never engage. Performance is the sustained ceiling." (49)
>
> Core i500 SKUs: "· Core i500 Compute Tile is UHP + DP only" (20)

## 5. SKU pages: UHP values

Values copied from each SKU page. The 61 SKUs not listed have "Total UHP Cores (Solar Eclipse)" "Not present" and "V8 HyperBOOST" "Not applicable — no Compute Tile present on this SKU." Every listed SKU carries the "All 8 UHP…" V8 text quoted in section 4.

| SKU | Title line (verbatim) | Total UHP | UHP per tile | Cores per tile (UHP + DP + SPE) | UHP Base / Max Turbo | Overclocking |
|---|---|---|---|---|---|---|
| I3-533H | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 0 = 6 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| I3-534HX | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 0 = 6 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| I3-535HK | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 0 = 6 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I3-536F | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.8 GHz (9.7 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 0 = 6 | 2.4 GHz / 5.8 GHz | No — locked multiplier |
| I3-537T | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.2 GHz (8.6 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 0 = 6 | 2.4 GHz / 5.2 GHz | No — locked multiplier |
| I5-553H | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 6 | 6 | 6 + 4 + 0 = 10 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| I5-554HX | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 6 | 6 | 6 + 4 + 0 = 10 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| I5-555HK | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 6 | 6 | 6 + 4 + 0 = 10 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I5-556F | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.8 GHz (9.7 GHz HyperBOOST) | 6 | 6 | 6 + 4 + 0 = 10 | 2.4 GHz / 5.8 GHz | No — locked multiplier |
| I5-557T | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.2 GHz (8.6 GHz HyperBOOST) | 6 | 6 | 6 + 4 + 0 = 10 | 2.4 GHz / 5.2 GHz | No — locked multiplier |
| I7-573H | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 0 = 12 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| I7-574HX | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 0 = 12 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| I7-575HK | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 0 = 12 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I7-576F | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.8 GHz (9.7 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 0 = 12 | 2.4 GHz / 5.8 GHz | No — locked multiplier |
| I7-577T | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.2 GHz (8.6 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 0 = 12 | 2.4 GHz / 5.2 GHz | No — locked multiplier |
| I9-593H | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 8 | 8 | 8 + 8 + 0 = 16 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| I9-594HX | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 8 | 8 | 8 + 8 + 0 = 16 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| I9-595HK | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 8 | 8 | 8 + 8 + 0 = 16 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I9-596F | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.8 GHz (9.7 GHz HyperBOOST) | 8 | 8 | 8 + 8 + 0 = 16 | 2.4 GHz / 5.8 GHz | No — locked multiplier |
| I9-597T | Intel® Core™ i-500 Series Processors · Eventide Generation · 12MB Cache, up to 5.2 GHz (8.6 GHz HyperBOOST) | 8 | 8 | 8 + 8 + 0 = 16 | 2.4 GHz / 5.2 GHz | No — locked multiplier |
| U3-533U | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.4 GHz (9 GHz HyperBOOST) | 2 | 2 | 2 + 2 + 9 = 13 | 2.4 GHz / 5.4 GHz | No — locked multiplier |
| U3-534H | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 2 | 2 | 2 + 2 + 9 = 13 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| U3-535HX | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 2 | 2 | 2 + 2 + 9 = 13 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| U3-536HK | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 2 | 2 | 2 + 2 + 9 = 13 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U3-537V | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.3 GHz (8.8 GHz HyperBOOST) | 2 | 2 | 2 + 2 + 9 = 13 | 2.4 GHz / 5.3 GHz | No — locked multiplier |
| U5-553U | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.4 GHz (9 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 18 = 24 | 2.4 GHz / 5.4 GHz | No — locked multiplier |
| U5-554H | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 18 = 24 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| U5-555HX | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 18 = 24 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| U5-556HK | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 18 = 24 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U5-557V | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.3 GHz (8.8 GHz HyperBOOST) | 4 | 4 | 4 + 2 + 18 = 24 | 2.4 GHz / 5.3 GHz | No — locked multiplier |
| U7-573U | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.4 GHz (9 GHz HyperBOOST) | 6 | 6 | 6 + 2 + 27 = 35 | 2.4 GHz / 5.4 GHz | No — locked multiplier |
| U7-574H | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 6 | 6 | 6 + 2 + 27 = 35 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| U7-575HX | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 6 | 6 | 6 + 2 + 27 = 35 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| U7-576HK | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 6 | 6 | 6 + 2 + 27 = 35 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U7-577V | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.3 GHz (8.8 GHz HyperBOOST) | 6 | 6 | 6 + 2 + 27 = 35 | 2.4 GHz / 5.3 GHz | No — locked multiplier |
| U9-593U | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.4 GHz (9 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 36 = 48 | 2.4 GHz / 5.4 GHz | No — locked multiplier |
| U9-594H | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.7 GHz (9.5 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 36 = 48 | 2.4 GHz / 5.7 GHz | No — locked multiplier |
| U9-595HX | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 36 = 48 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| U9-596HK | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 36 = 48 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U9-597V | Intel® Core™ Ultra 500 Series Processors · Eventide Generation · 12MB Cache, up to 5.3 GHz (8.8 GHz HyperBOOST) | 8 | 8 | 8 + 4 + 36 = 48 | 2.4 GHz / 5.3 GHz | No — locked multiplier |
| X7-577HX | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 24MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 16 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| X7-578HK | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 24MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 16 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X7-579HKX | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 24MB Cache, up to 6 GHz (10 GHz HyperBOOST) | 16 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 6 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X9-597HX | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 48MB Cache, up to 5.9 GHz (9.8 GHz HyperBOOST) | 32 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 5.9 GHz | No — locked multiplier |
| X9-598HK | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 48MB Cache, up to 5.9 GHz (9.9 GHz HyperBOOST) | 32 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 5.9 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X9-599HKX | Intel® Core™ Xeon® 500 Series Processors · Eventide Generation · 48MB Cache, up to 6 GHz (10 GHz HyperBOOST) | 32 | 8 | 8 + 6 + 72 = 86 | 2.4 GHz / 6 GHz | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |

## 6. Every V1 technology and fact, with its V2 status

Status key. **Carried**: V1 stands in V2 and is now written into `v2-notes.md` (section "V1 technologies carried into V2"). **Superseded**: a Francis decision replaces it; the replacement is named. **Conflict**: V1 pages disagree with each other or with a Francis decision; Francis decides. "SE" = the Solar Eclipse page.

| # | V1 technology or fact (verbatim) | Page | V2 status |
|---|---|---|---|
| 1 | "UHP — Ultra High Performance" core class; "Ultra High Performance · P-core Evolution" | SE; hub | Carried |
| 2 | "The fastest-clocking x86 core Intel has ever committed to silicon." | SE | Carried (framing) |
| 3 | "Intel 04A · 0.4nm-class GAA" | SE; hub; SKU | Carried. The 04A node itself is reopened in its own thread. |
| 4 | "GaNSi nanosheet, 4-stack" | SE | Carried as V1 wording. The 04A V2 notes (`docs/v2/intel/nodes/04A/DECISION.md`) build the 85x figure on two CFET tiers over A3 cells. If the 04A thread names CFET as the replacement transistor, this line becomes superseded. Gap: 04A thread to confirm. |
| 5 | "PowerVia 2.0 backside PDN"; "eliminating the IR drop and inductive noise that historically constrain high-frequency designs" | SE | Carried |
| 6 | "Base clock" "2.4 GHz" | SE; hub; all 46 SKUs | Carried |
| 7 | "Max turbo (TBM 5.0)" "6.0 GHz"; "TBM 5.0 · single core" | SE; hub | Carried at 6.0 GHz. SKU ladder is a Conflict (section 8, item 1). |
| 8 | "V8 HyperBOOST effective" "10 GHz (sustained burst)"; "10 GHz. All 8." | SE; hub; TD; SKU | Carried |
| 9 | "V8 HyperBOOST 1.0" (version name) | hub | Carried |
| 10 | "Burst duration (V8)" "8–40 ms / cycle window" | SE; hub; SKU | Carried |
| 11 | "Octet grouping" "8-core V8 firing sequence"; "octets of UHP cores" | SE; hub; TD | Carried |
| 12 | "FIRING SEQ: 1-4-6-3-8-5-7-2 (offset thermal spread)"; core states "FIRE", "COOL", "WIND" | SE | Carried |
| 13 | "Ford Motor Company Collab"; "Ford's powertrain thermal engineering contributed critical insights on heat distribution and sustained-power management under cyclic maximum load" | SE; hub | Carried (partner lineage) |
| 14 | "External PSU + Cooler Required"; "V8 HyperBOOST is a Unleashed-profile feature only."; "The Hardware Thread Director automatically disables V8 HyperBOOST when running on battery." | SE; SKU | Carried |
| 15 | "Solar Eclipse is the only core in the Eventide lineup that participates in V8 HyperBOOST." | SE; SKU; other core pages | Carried |
| 16 | AFFINITY rows: Balanced "Boost on-demand only" / V8 "Disabled"; Performance "All active; max turbo" / V8 "Off on battery; dock unlocks"; Unleashed "All active; V8 HyperBOOST"; Efficiency "Compute Tile" "Full shutdown" | hub | Carried |
| 17 | "SMT" "None — by architectural decision"; "No SMT — threads are power, not sharing." | SE; hub | Carried |
| 18 | "Decode pipeline width" "8-wide" | SE; hub | Carried. The 4×2 cluster layout was a coordinator ruling, not a Francis decision, so it is rejected for now and plain V1 8-wide stands. |
| 19 | "a deliberately streamlined out-of-order engine rather than the ultra-deep ROB and extensive execution port array of the DP" | SE | Carried |
| 20 | "µOP Cache and Loop Stream Detector"; "hot loops bypass decode → thermal relief during sustained workloads" | SE | Carried (was missing from the V2 notes) |
| 21 | Pipeline: "INST FETCH" "TBM 5.0 thermal-aware"; "RENAME / ALLOC"; "REORDER BUFFER" "OOO · thermally-limited"; "SCHEDULER" "µOP dispatch queue"; "INT EXECUTION PORTS" "ALU · AGU · shift · branch"; "FP / VECTOR PORTS" "AVX-512 · AMX · VNNI2"; "LOAD / STORE PORTS" "L0 96KB → L2 4MB → bLLC"; "RETIRE / WRITEBACK" "architectural state commit · V8 burst window tracking" | SE | Carried |
| 22 | "BRANCH PREDICTOR" "indirect + cond. hybrid" | SE | Superseded by a TAGE-class predictor (Francis card Dec 17, "Replace with TAGE"). Gap: the card covers the direction predictor; V2 does not yet name what predicts indirect targets. |
| 23 | "L0 extra-LLC cache" "96 KB / core"; "unique to the UHP tier"; "a second-level instruction buffer" | SE; hub | Carried (Francis, Dec 16: sizes at V1). SKU adds a data L0: Conflict (section 8, item 3). |
| 24 | "L1 I-Cache + D-Cache" "256 KB / core" | SE; SKU | Carried |
| 25 | "L2 private cache" "4 MB / core"; "substantially larger than prior P-core generations" | SE; hub; SKU | Carried |
| 26 | "Compute Tile Shared L3" "12 MB / tile · 48 MB total" | SE; SKU | Superseded by 24 MB per Compute Tile, X9 = 96 MB (Francis, Dec 16, FRANCIS-DECISIONS.md). |
| 27 | "Kache Kore™ bLLC" "4 GB · APU-shared"; "−70% latency vs DRAM"; "Accessed via FOveros 2.0 photonic fabric" | SE; hub | Carried |
| 28 | "miss → ZAM / DDR6" | SE | Carried |
| 29 | "a four-tier cache hierarchy" (lists five levels) | SE | Conflict (already listed in v2-notes) |
| 30 | "TD dispatch class" "Class 1 — Frequency-Bound"; "five-class dispatch taxonomy" | SE; hub | Carried |
| 31 | "The Thread Director tile is dedicated silicon, not firmware. It operates at sub-100ns arbitration latency"; Thread Director "Process node" "Intel 14A-E (scheduler logic)" | SE; hub | Carried |
| 32 | "the Thread Director pre-emptively modulates each core's burst window duration based on real-time thermal readings"; "it does not react to throttle events, it prevents them." | SE | Carried |
| 33 | "HW scheduler use" "Pre-distributed" | hub | Carried |
| 34 | "Turbo Boost Max 5.0": "Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data." | hub; SE | Carried |
| 35 | "LPNPU co-pilot — the always-on 88 TOPS neural inference engine on Intel 06E"; "the target UHP core has pre-staged its TBM 5.0 frequency target accordingly" | SE; hub; LPNPU | Carried |
| 36 | "Physical core size" "Large (thermal spread layout)"; "Built wide for heat dispersion" | SE; hub | Carried |
| 37 | "The core was co-designed with the 04A node's thermal spreading characteristics in mind from the very first layout pass." | SE | Carried |
| 38 | "Voltage floor (04A)" "0.35V minimum operating" | SE | Superseded by the 0.25 V headline with a 0.25/0.30/0.35 V Vmin ladder (Francis, Dec 16, 04A). |
| 39 | "Thermal conductivity" "GaNSi · peak 850 W/m·K"; "a thermal conductivity 3× that of conventional silicon" | SE | Conflict (already listed) |
| 40 | ISA badges: "AVX-512", "AMX", "VNNI2", "TSX-NI", "CET", "ENQCMD", "CLDEMOTE", "TBM 5.0", "V8 HyperBOOST" | SE | Carried. APX and AVX10.2 at 512-bit are added on every core (Francis, Dec 16). Note: AVX10.2 includes the AVX-512 instruction set, so AVX-512 is kept as part of it. |
| 41 | SKU ISA: "AVX2, AVX-512 (UHP/DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI, SHA-NI"; "Hardware-accelerated cryptographic instruction extensions on UHP and DP cores." | SKU | Carried, merged with row 40. "UHP/DP only" for AVX-512 is superseded by 512-bit on every core (Francis, Dec 16). |
| 42 | "Overclocking" "Yes — UHP, DP, SPE; per-tile granular multiplier unlock" (HK and HKX SKUs) | SKU | Carried (was missing) |
| 43 | Gen-on-gen vs Panther Lake P-core: "+67%" peak clock, "+18%" IPC single-thread, "+210%" ST burst (V8), "+62%" perf/mm² on 04A, "−48%" active power reduction | SE; hub | Carried as V1 figures. V2 has not re-derived them. |
| 44 | Use cases: "Competitive Gaming", "Video Export", "Build & Compilation" ("UHP drives the critical path while SPE Venusmont handles the parallel translation unit flood"), "Real-Time Signal Processing" | SE; TD | Carried |
| 45 | "Thread Director targets UHP for burst compute, game physics, and V8 HyperBOOST sequencing."; "LATENCY" "→ UHP Solar Eclipse (04A)"; "UHP takes the linker's critical path." | TD; hub | Carried |
| 46 | "32 cores (4×8-core tiles) · 10 GHz HyperBOOST" | TD | Carried as the X9 maximum. SKU per-tile counts are 2, 4, 6 or 8 (section 5). |
| 47 | "When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse." | TD; Elementalist | Carried |
| 48 | "nine SPE cores fit in the same die area as a single UHP Solar Eclipse core" | Venusmont; hub | Carried (area anchor for Venusmont) |
| 49 | "Core i500 Compute Tile is UHP + DP only"; "Atom carries no UHP cores" | SKU; family | Carried |
| 50 | "Every Compute Tile on this SKU is identical — a single reticle carrying three purpose-built core designs side by side." | SKU | Carried |

## 7. Gaps found

Gaps in the V2 notes before this audit (all now written in, except where Francis or another thread must answer):

1. Most V1 V8 HyperBOOST detail was missing: the 8–40 ms window, the octet, the 1-4-6-3-8-5-7-2 firing order and its FIRE/COOL/WIND states, the Ford collaboration, Unleashed-only, the external PSU and cooler, auto-disable on battery, the "V8 HyperBOOST 1.0" name, and the AFFINITY rows. Written in.
2. Base clock 2.4 GHz was missing. Written in.
3. The µOP cache and Loop Stream Detector were missing. Written in.
4. The V1 pipeline stages (thermal-aware fetch, thermally limited ROB, the port list, V8 burst-window tracking at retire) were missing. Written in.
5. GaNSi nanosheet 4-stack, PowerVia 2.0 and the thermal co-design were missing. Written in as V1. The 04A thread must say whether CFET replaces the transistor line.
6. Kache Kore 4 GB bLLC, FOveros 2.0 access, −70% latency and the ZAM/DDR6 miss path were only in the physics numbers. Written in.
7. HWTD Class 1, sub-100 ns, 14A-E scheduler logic, predictive burst-window modulation, TBM 5.0 profiling and the LPNPU co-pilot (88 TOPS, pre-staged frequency targets) were missing. Written in.
8. The ISA list was only quoted inside the APX item. Written in as a full V1 list, with AES-NI, SHA-NI and the AMX sub-types from the SKU pages.
9. Overclocking (per-tile multiplier unlock on HK/HKX) was missing. Written in.
10. Gen-on-gen figures (+67%, +18%, +210%, +62%, −48%) were missing. Written in as V1 figures.
11. Use cases, the large thermal-spread core size, the 9× Venusmont area anchor and the UHP-to-UHE fallback were missing. Written in.
12. Indirect-target prediction: TAGE replaces V1's "indirect + cond. hybrid", but nothing in V2 names the indirect part. Open for Francis.

## 8. V1 conflicts found in this audit (new)

These are added to "V1 conflicts for Francis" in `v2-notes.md`. Nothing is decided here.

1. **"All 8 UHP cores" on SKUs with fewer than 8 UHP cores.** The V8 text says "All 8 UHP (Solar Eclipse) cores run…" on every Compute Tile SKU, but the I3, U3 and U5 SKUs have 2 or 4 UHP cores and the I5 and U7 SKUs have 6. A V8 octet needs 8. Their titles still claim 8.6 to 9.9 GHz HyperBOOST.
2. **HyperBOOST per SKU (already noted as a per-SKU ladder).** SKU titles range from 8.6 GHz (T) to 10 GHz (HKX), while the SE page says 10 GHz flat.
3. **Data L0.** SKU pages list "L0 (UHP, per core)" as "96 KB instruction + 64 KB data". The SE page has only the 96 KB L0, described as an instruction buffer.
4. **AMX on UHP.** The SE page lists AMX on UHP ("FP / VECTOR PORTS" "AVX-512 · AMX · VNNI2"), and the SKU pages say "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores". The Lunar Eclipse page says "AMX matrix tiles are dedicated to the DP core's compute-intensive workloads."
5. **"Widest on chip".** The SE pipeline diagram says the 8-wide decode is "widest on chip ↑" and the hero tile says "widest on compute tile", but the same page says "the DP Sunset Cove core has a 10-wide decode", and Sunset Cove says "10-wide (widest on-chip)".
6. **GaNSi "gate material" or "substrate".** SE says "GaNSi gate material"; Lunar Eclipse says "the GaNSi substrate of the 04A node".
7. **LPNPU page label.** Under "DP Cores" the LPNPU page labels the row "Data Path (UHP Solar Eclipse)" "~22W". The page mixes DP and UHP in one row.
8. **"L0 extra-LL cache".** The hub spells it "extra-LL"; the SE page says "extra-LLC".
