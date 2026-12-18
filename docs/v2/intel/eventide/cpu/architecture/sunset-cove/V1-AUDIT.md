# Sunset Cove (DP) — V1 audit

Verbatim audit of every V1 page that describes Sunset Cove, done Dec 18 2026 at the coordinator's request after Francis reopened the work ("all docs need to have their V1 technologies (unless superceded) written in"). Every quote below is copied word for word from the page named, using the text as it renders (HTML tags removed). Nothing here is a proposal.

## 0. Pages read

| Page | What it says about DP |
|---|---|
| `Intel/Eventide/CPU/SunsetCove/index.html` | The core page. Full text in Appendix A. |
| `Intel/Eventide/index.html` (hub) | DP core card, compute tile, Thread Director block, core-class graphs, family table, AFFINITY modes |
| `Intel/Eventide/Technology/ThreadDirector/index.html` | DP class card, MESH/BVH Stage 1, silicon placement, scenario timeline, spec table |
| `Intel/Eventide/Family/CoreI500/index.html` | i500 tile composition (UHP + DP) |
| `Intel/Eventide/CPU/SolarEclipse/index.html` | DP decode width comparison, shared L3 |
| `Intel/Eventide/CPU/LunarEclipse/index.html` | DP in dispatch, AVX-512/AMX/P-SMT routing, migration |
| `Intel/Eventide/CPU/Venusmont/index.html` | DP decode and ROB comparison, identical AVX-512/VNNI2 units, shared L3 |
| `Intel/Eventide/GPU/Elementalist/index.html` | Symbiotic BVH Pipeline Stage 1 on DP |
| `Intel/Eventide/SKU/*` (107 pages) | 46 SKUs carry DP (all I, U, X); 61 say "Not present" (all A, C, P). Table in Appendix B. |
| Family pages Core 500, Core Ultra 500, Core Xeon 500, Atom 500, Atom Ultra 500; Druid, 2DKanvas, AcoustX, Sonoral, Darkmont | No DP or Sunset Cove mention. |

## 1. Sunset Cove core page (`Intel/Eventide/CPU/SunsetCove/index.html`)

### 1.1 Identity and framing
- Breadcrumb: "Compute Tile · Intel 04A · DP Core · Architecture Deep Dive"
- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it."
- Hero badges: "Intel 04A · 0.4nm-class GAA" · "P-SMT · 2T Per Core · Returns" · "10-Wide Decode — Widest On-Chip" · "720-Entry ROB" · "20 Disjoint Execution Ports" · "No V8 HyperBOOST"
- Hero stats: "+38%" "IPC Over PTL P-Core" "highest IPC in lineup" · "10W" "Decode Width" "widest on-chip" · "720" "ROB Entries" "deepest OOO window" · "+92%" "MT Throughput vs PTL" "P-SMT · 2T · disjoint ports"
- Section title: "Design Philosophy · IPC and Thread Density Over Frequency" / "The IPC Workhorse"
- "The Sunset Cove Dense Performance core takes the opposite architectural bet from the UHP Solar Eclipse. Where Solar Eclipse pursues frequency headroom at the expense of instruction-level depth, Sunset Cove maximizes IPC — instructions per clock cycle — across every execution unit in the design."
- "+38% IPC over the Panther Lake P-core (Cougar Cove)" … "This is an architectural achievement that comes from three compounding decisions: the widest decode front-end on the chip, the deepest out-of-order execution window, and the most ambitious multi-porting strategy in recent x86 history."
- "the reintroduction of Hyper-Threading to the P-core class" … "Sunset Cove re-adds it — but with a fundamentally re-engineered implementation that specifically addresses those prior criticisms."

### 1.2 Full core specification (table, verbatim)
| Field | V1 value |
|---|---|
| Core class | DP — Dense Performance |
| Codename | Sunset Cove |
| Process node | Intel 04A · 0.4nm-class GAA |
| Base clock | 2.1 GHz |
| Max turbo | 5.2 GHz |
| SMT | P-SMT · 2 threads/core |
| Logical threads | 2× physical core count |
| Decode pipeline width | 10-wide (widest on-chip) |
| OOO ROB depth | 720 entries |
| Execution ports | 20 — dual-thread aware |
| Port allocation model | Disjoint — no thread contention |
| L0 extra-LLC cache | 128 KB / core |
| L2 private cache | 6 MB / core (largest on-chip) |
| V8 HyperBOOST | Not supported |
| IPC class | Highest on-chip |
| TD dispatch class | Class 2 — IPC-Bound MT |
| Feature chips | P-SMT 2T · AVX-512 · AMX · VNNI2 · CET · ENQCMD · TSX-NI · CLDEMOTE |

### 1.3 P-SMT
- Section: "P-SMT · Hyper-Threading Reinvented" / "P-SMT Returns — Zero Port Contention" / "Why Intel Removed SMT — And Why It's Back"
- "P-SMT uses disjoint execution port allocation. The two hardware threads on a Sunset Cove core do not share execution ports. Each thread is assigned a dedicated subset of the 20-port execution array. There is no runtime arbitration between threads for port access, no contention latency, and no head-of-line blocking."
- "The result is SMT that genuinely behaves like having two narrower cores within one core's die footprint — the instruction throughput per mm² is exceptional, without the latency pathologies that got SMT removed in the first place."
- Port diagram, per thread (identical for Thread 0 and Thread 1): "Integer ALU (×4 dedicated)" · "FP / Vector units (×2)" · "Load port (×2)" · "Store port (×1)" · "AGU (×1)"
- "20 execution ports total · no inter-thread contention · disjoint allocation enforced in hardware"
- "At 20 ports across a dual-thread design, each thread effectively has access to the equivalent of a 10-port out-of-order engine" … "This is not a compromise configuration. This is a dual high-performance execution engine housed in a single core."
- "A 720-entry ROB means the Sunset Cove can have 720 in-flight micro-operations at once across both hardware threads." … "this is where the +92% MT throughput figure comes from."
- "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB — because a 10-wide decode front-end serving two threads simultaneously has proportionally higher instruction fetch bandwidth requirements. The 6 MB private L2 is similarly the largest per-core L2 in the lineup, reflecting the working set pressure that two active threads generate."

### 1.4 Pipeline diagram (every box, verbatim)
"INST FETCH" "TBM 5.0 · dual-thread" → "BRANCH PRED" "per-thread predictor" → "10-WIDE DECODE" "10 instr/cycle → µOPs" "widest on-chip ↑" → "µOP CACHE / LOOP STREAM DETECTOR · DUAL-THREAD AWARE" "128KB L0 feeds both threads simultaneously" → "P-SMT THREAD ARBITER" "Thread 0 + Thread 1 · disjoint port allocation · no contention" → "RENAME T0 / ROB" "720-entry · shared window" | "RENAME T1 / ROB" "shares 720-entry ROB pool" → "T0 EXEC PORTS (10 disjoint)" "ALU·FP·Vec·Ld·St · no sharing" | "T1 EXEC PORTS (10 disjoint)" "ALU·FP·Vec·Ld·St · no sharing" → "RETIRE / WRITEBACK — UNIFIED" "in-order commit from 720-entry ROB · both threads" → "L2 PRIVATE CACHE · 6 MB / CORE (LARGEST IN LINEUP)" "miss → Kache Kore™ bLLC via FOveros 2.0"

### 1.5 Cache hierarchy (verbatim)
- "The 128 KB L0 extra-LLC, the 256 KB private L1, and the 6 MB private L2 are all sized for the bandwidth requirements of two active hardware threads simultaneously feeding a 10-wide decode front-end. L2 misses are absorbed first by the 12 MB Compute Tile shared L3 before reaching the photonic fabric."
- L0: "L0 Extra-LLC" "128 KB / core" "Largest L0 in lineup — feeds 10-wide decode under dual-thread load"
- L1: "L1 I-Cache + D-Cache" "256 KB / core"
- L2: "Private L2 Cache" "6 MB / core" "Largest per-core L2 on-chip — 6 MB shared across 2 hardware threads"
- L3: "Compute Tile Shared L3" "12 MB / tile · 48 MB total" "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB"
- "↓ miss → FOveros 2.0 photonic"
- L4: "Kache Kore™ bLLC" "4 GB · APU-shared" "Shared across all CPU + GPU + NPU tiles via photonic fabric"

### 1.6 Gen-on-gen vs Panther Lake P-core (Cougar Cove), verbatim
"IPC — single-thread" "+38%" · "MT throughput" "+92%" · "Perf/W (multi-thread)" "+44%" · "ROB depth increase" "+2.4×"

### 1.7 Workload scenarios (verbatim)
- Intro: "The Sunset Cove core is the Hardware Thread Director's choice for workloads that are IPC-bound and multi-threaded simultaneously"
- "Thread Director Classification" — "Class 2 — IPC-Bound MT. Thread Director routes threads here when instruction-level parallelism is high and working set fits in the large L2 hierarchy."
- "P-SMT Always Active" — "Unlike prior SMT implementations, P-SMT does not degrade single-thread performance due to disjoint port allocation. Both threads can run simultaneously at full execution width."
- "Deep OOO Window" — "720-entry ROB finds useful work across 720 in-flight instructions, masking memory latency and long-latency operations far more aggressively than shallower OOO designs."
- "AMX + AVX-512 Full Width" — "Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units. No sharing, no throughput division — full acceleration for both threads simultaneously."
- "Productivity Workloads" — "Spreadsheet computation, document processing, and background application load all benefit from IPC. Highest throughput per active cycle of any core."
- "Runtimes & Scripting" — "Python, Node.js, Ruby — interpreted and JIT environments are IPC-bound. The deep OOO window handles irregular instruction patterns that frustrate shallower designs."
- "Local AI Inference" — "Token generation in LLM inference is memory-bandwidth and IPC limited. P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC create an optimal local inference environment."
- "Server-Class MT" — "With P-SMT active, the X500 SKU's Sunset Cove population delivers server-grade multi-thread density in a mobile chassis. Enterprise workloads that expect Xeon-class MT now have a mobile answer."

## 2. Eventide hub (`Intel/Eventide/index.html`)
- Compute tile labels: "INTEL 04A" "UHP · DP · SPE"; photonic mesh diagram "COMPUTE" "INTEL 04A · UHP+DP+SPE"
- DP card: "Compute Tile · DP Core" "SUNSET COVE" "Dense Performance · SMT P-Core"
- "The DP core is the IPC workhorse of Eventide — the highest IPC uplift of any core in this generation's lineup. It reintroduces Hyper-Threading to the P-core class (removed since Lion Cove) with a new 2-thread-per-core implementation featuring disjoint execution ports, minimizing thread contention. While it cannot match the UHP's raw clock ceiling, its instruction throughput per mm² is unmatched in the x86 landscape."
- Card specs: "Base Clock" "2.1 GHz" · "Max Turbo" "5.2 GHz" · "SMT" "2T / core (P-SMT)" · "Logical threads" "2× core count" · "Pipeline width" "10-wide decode" · "OOO ROB depth" "720 entries" · "L0 extra-LL cache" "128 KB/core" · "L2 cache" "6 MB/core" · "Execution ports" "20 (dual-thread aware)" · "Process" "Intel 04A" · "V8 HyperBOOST" "Not supported" · "IPC class" "Highest on-chip"
- Card gen-on-gen: "IPC (ST)" "+38%" · "MT throughput" "+92%" · "Perf/W (MT)" "+44%"
- Thread Director block: "With Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE) spanning two process nodes, software schedulers simply cannot respond fast enough." · "5-Class Core Arbitration" "Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head[room]" · dispatch row "THROUGHPUT" "→ DP Sunset Cove (04A)" · "Core classes managed" "5 (UHP, DP, SPE, UHE, LPE)"
- Core-class graphs: "PERFORMANCE PER WATT · ALL CORE CLASSES", "CLOCKS PER WATT · FREQUENCY vs POWER", "IPC PER WATT · INSTRUCTIONS PER CYCLE" — DP is a plotted curve on all three; the IPC graph carries the label "720-ENTRY ROB".
- Family table: Core i500 "Mid to Enthusiast" "Compute Tile (UHP + DP only)" "No SPE cores" "No Low Power Island" "LPiGPU only (no E1080)" "No NPU (AI disabled)" "2DKR, MFX QuickSync, IPU" "No BionzXR" "F-suffix: no GPU at all" "Classic Intel performance tier; gaming + workstation without LP complexity."
- AFFINITY modes: PERFORMANCE "DP + SPE" "All active; full SMT"; UNLEASHED "DP + SPE" "All active; full SMT". EFFICIENCY "Compute Tile" "Full shutdown". BALANCED lists "UHP cores" "Boost on-demand only" and no DP row.

## 3. Thread Director page (`Intel/Eventide/Technology/ThreadDirector/index.html`)
- Class card: "Data Path" "DP · Sunset Cove" "Balanced P-cores with SMT for sustained multi-threaded throughput. Thread Director routes parallel compute, compilation, and data processing here." "24 cores · 5.2 GHz max turbo"
- MESH/BVH Stage 1: "Top-Tree Rebuild / Resort" "Gates RTU5 dispatch — wants IPC and clock, not core count. Routed to DP · Sunset Cove under Performance / Unleashed AFFINITY. When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse." "DP → UHE fallback · AFFINITY-selected"
- Silicon placement list: "DP Cores (Sunset Cove)" (one of the five core inputs to the Thread Director tile)
- Scenario: "Adapter · Performance" "120W" "Full workstation build" "DP and SPE fan out across the compile; UHP takes the linker's critical path."
- Spec table: "Core Classes" "5 (UHP/DP/SPE/UHE/LPE)" · "GPU Dispatch Class" "MESH/BVH · 2-stage (DP/UHE → SPE/LPE)" · "5-Class Core Arbitration" "Real-time selection between UHP, DP, SPE, UHE, and LPE based on workload profile, thermal budget, and system state."

## 4. Other core pages and Elementalist
- Solar Eclipse: "This is not the widest on-chip — the DP Sunset Cove core has a 10-wide decode — but the Solar Eclipse pairs its 8-wide front-end with a deliberately streamlined out-of-order engine rather than the ultra-deep ROB and extensive execution port array of the DP." · L3 "12 MB / tile · 48 MB total" "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB"
- Lunar Eclipse: "Only when the Thread Director's instruction profiler identifies that a thread genuinely requires the wider pipeline of a DP core (IPC-bound workloads) … does it migrate the thread to the Compute Tile." · "A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level" · "the Thread Director will route it to UHP, DP, or SPE cores on the Compute Tile, where AVX-512 support is full-width." · "AMX matrix tiles are dedicated to the DP core's compute-intensive workloads." · "V8 HyperBOOST is not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node"
- Venusmont: "a 4-wide decode pipeline instead of the 8 or 10 of the UHP or DP cores, no OOO execution depth that approaches the DP's 720-entry ROB" · "less than half of the 10-wide design in the DP core" · "the AVX-512 and VNNI2 execution units are sized identically to those in the DP core"
- Elementalist: "Symbiotic BVH Pipeline · Two-Stage, Profile-Aware Routing" "Stage 1 · Critical path" "Top-tree rebuild / resort" "DP · Sunset Cove" "Performance / Unleashed AFFINITY — wants IPC + clock" "Fallback when DP/UHP gated" "UHE · Lunar Eclipse" "Balanced / Efficiency AFFINITY" · "Stage 1's target likewise follows the active AFFINITY profile (DP under Performance/Unleashed, UHE under Balanced/Efficiency)"

## 5. Core i500 family page
- "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM."
- "1" "Compute Tile" "UHP+DP" "Core mix, no SPE"
- "Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only" · "No SPE (Venusmont) cores in the Compute Tile"
- Built From: "Solar Eclipse (UHP) → Sunset Cove (DP) → Arc Druid → MFX Tile → IPU Tile"

## 6. SKU pages (lines common to every DP SKU, verbatim)
- Node: "Intel 04A (0.4nm-class GaNSi GAA)"
- Tile header: "Compute Tile — Solar Eclipse + Sunset Cove + Venusmont" and "Every Compute Tile on this SKU is identical — a single reticle carrying three purpose-built core designs side by side." (I-series also carries "· Core i500 Compute Tile is UHP + DP only")
- Caches: "L0 (DP, per core)" "128 KB instruction + 80 KB data" · "L1 (UHP/DP, per core)" "256 KB" · "L2 (DP, per core)" "6 MB"
- ISA (all 107 SKUs): "AVX2, AVX-512 (UHP/DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI, SHA-NI"
- "Intel® Deep Learning Boost (CPU)" "Yes — AMX-INT8, AMX-BF16" · feature card "AMX-INT8 / AMX-BF16 matrix acceleration on UHP/DP cores, complementing HNPU and XMX5."
- "AES-NI / SHA-NI" "Hardware-accelerated cryptographic instruction extensions on UHP and DP cores."
- X7/X9 only: "Tile-based matrix multiply units on DP cores for INT8/BF16 inference and training acceleration."
- Thread Director line: "5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class"
- HK/HKX SKUs: "Overclocking" "Yes — UHP, DP, SPE; per-tile granular multiplier unlock"
- DP Base / Max Turbo by suffix: T 2.1/4.5 · V 2.1/4.6 · U 2.1/4.7 · H 2.1/4.9 · F 2.1/5 · HX and HK 2.1/5.1 · HKX 2.1/5.2 GHz. Base is 2.1 GHz everywhere; 5.2 GHz only on X7-579HKX and X9-599HKX.
- DP per tile: I3, U3, U5, U7 = 2 · I5, I7, U9 = 4 · X7, X9 = 6 · I9 = 8. Totals: X7 = 12 (2 tiles), X9 = 24 (4 tiles).

## 7. V1 conflicts found (recorded, not resolved here)
1. **Name of DP.** Core page and hub: "Dense Performance". Thread Director page: "Data Path". Same page calls DP "Balanced P-cores", against "IPC workhorse".
2. **Hero stat "10W".** The hero reads "10W" over "Decode Width"; every other place says "10-wide". Reads as a typo for "10-wide".
3. **Node string.** Core page "0.4nm-class GAA"; SKU pages "0.4nm-class GaNSi GAA".
4. **L0 label.** Core page "L0 extra-LLC"; hub "L0 extra-LL cache"; SKU pages split it as "128 KB instruction + 80 KB data". The core page never mentions the 80 KB data side.
5. **Max turbo.** Core page, hub and Thread Director say 5.2 GHz; 44 of 46 DP SKUs cap DP at 4.5 to 5.1 GHz. Only the two HKX parts reach 5.2 GHz.
6. **AMX ownership.** Lunar Eclipse: "AMX matrix tiles are dedicated to the DP core". SKU pages: AMX "on UHP/DP cores".
7. **AVX-512 scope.** SKU: "AVX-512 (UHP/DP only)". Venusmont page: SPE "retains full-width AVX-512". (Superseded by the V2 ISA decision.)
8. **Balanced AFFINITY.** Thread Director and Elementalist say DP/UHP are "power-gated off under Balanced / Efficiency". Hub Balanced row says UHP "Boost on-demand only" and gives no DP row.
9. **"P-SMT does not degrade single-thread performance … full execution width"** against a fixed 10/10 port split. Resolved by the coordinator's Dec 16 ruling (idle-sibling release, P2).

## 8. Errors this audit found in the Sunset Cove V2 notes (corrected in v2-notes.md, Dec 18)
1. **Gen-on-gen line was wrong.** The notes said "+92% Perf/W (multi-thread), +44% ROB depth increase, +2.4× L2". V1 says Perf/W (multi-thread) +44% and ROB depth increase +2.4×. V1 has no L2 gen-on-gen figure.
2. **V1 L3 total was wrong.** The notes said "96 MB L3 total at V1 (12 MB per tile)". V1 says "12 MB / tile · 48 MB total". 96 MB is the V2 figure (24 MB per tile).
3. **Max turbo was wrong.** The notes said DP is 2.1 / 5.2 GHz "on every SKU page that states it". Only X7-579HKX and X9-599HKX reach 5.2 GHz; the rest run 4.5 to 5.1 GHz by suffix (Section 6).
4. **Core i500 was called "DP-only".** V1 Core i500 is UHP + DP with no SPE ("Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only"). The two-builds decision still holds, because its reason is the absence of SPE, but the wording "DP-only tiles" was wrong in three places.
5. **The 80 KB data L0 was missing.** The SKU pages give DP's L0 as "128 KB instruction + 80 KB data". No V2 doc mentions the 80 KB data side.

## 9. Coverage: every V1 technology and fact against the V2 docs

Status key: **Carried** = V2 keeps it as V1 (now written into v2-notes.md if it was missing). **Superseded** = a Francis decision replaces it; the replacement is named. **Gap** = V2 does not say what happens to it; needs a ruling.

| # | V1 technology or fact (source) | V2 status |
|---|---|---|
| 1 | Intel 04A node (core page, SKUs) | Carried. 04A is locked (Francis, Dec 16). |
| 2 | DP — Dense Performance class name; "IPC workhorse"; "Highest on-chip" IPC class | Carried (framing). V1 "Data Path" conflict open (Section 7.1). |
| 3 | P-SMT, 2 threads per core; "Logical threads 2× physical core count" | Carried on Sunset Cove-2T (Core Ultra 500, Core Xeon 500). **Superseded on Core i500** by Sunset Cove-4T, 4 threads per core (Francis card, Dec 16). |
| 4 | 10-wide decode, "widest on-chip" | **Superseded** by 4×4 clustered 16-wide decode, still the widest core (Dec 16 decision). |
| 5 | 720-entry ROB, shared pool, "deepest OOO window" | Carried on 2T. **Superseded on 4T** by about 1,024 entries (Francis, "Sure. Rob."). |
| 6 | 20 execution ports, disjoint, "dual-thread aware"; per thread 4 int ALU, 2 FP/vector, 2 load, 1 store, 1 AGU | Carried on 2T. **Gap on 4T:** no V2 doc says how 20 ports split across 4 threads. |
| 7 | "Disjoint — no thread contention"; "disjoint allocation enforced in hardware" | Carried. |
| 8 | P-SMT thread arbiter (pipeline box) | Carried. |
| 9 | "P-SMT Always Active … Both threads can run simultaneously at full execution width" | Carried; delivered by idle-sibling release per the coordinator's Dec 16 ruling. |
| 10 | Inst fetch "TBM 5.0 · dual-thread" | Carried (written in). V1 never expands "TBM". |
| 11 | Branch predictor "per-thread predictor" | Carried, with ahead branch prediction added (Francis's decision, Dec 16). |
| 12 | µOP cache / Loop Stream Detector, "dual-thread aware" | Carried (written in). |
| 13 | Rename T0 / T1 into a shared ROB pool | Carried. |
| 14 | "RETIRE / WRITEBACK — UNIFIED", in-order commit, both threads | Carried (written in). V1 gives no retire width. |
| 15 | L0 extra-LLC 128 KB instruction, "largest L0 in lineup" | Carried (Francis, Dec 16: V1 size). |
| 16 | L0 80 KB data (SKU pages) | **Gap.** No V2 doc mentions it. Written in as carried pending a ruling. |
| 17 | L1 I + D 256 KB per core | **Superseded** by 512 KB (Francis, Dec 16). |
| 18 | L2 6 MB per core, "largest per-core L2 on-chip", shared by 2 threads | Carried (Francis, Dec 16: unchanged). **Gap on 4T:** V1's "shared across 2 hardware threads" becomes 4 threads; no sizing note. |
| 19 | Compute Tile L3 12 MB per tile, 48 MB on 4 tiles, shared by UHP + DP + SPE | **Superseded** by 24 MB per tile, 96 MB on X9 (Francis, Dec 16). |
| 20 | L4 Kache Kore™ bLLC, 4 GB, APU-shared, via FOveros 2.0 | Carried as the DP miss path. Kache V2 tiers are owned by the Kache docs (SRAM hot tier on 04A, IGZO tiers on 06E). |
| 21 | L2 miss path "via FOveros 2.0" photonic fabric | Carried. FOveros 2.0 is locked. |
| 22 | No V8 HyperBOOST | Carried (written in). |
| 23 | Base 2.1 GHz; max turbo 5.2 GHz; SKU ladder 4.5 to 5.2 GHz | Carried as V1 record. No V2 DP clock decision exists. |
| 24 | Thread Director Class 2 — IPC-Bound MT | Carried (written in). |
| 25 | 5-class arbitration (UHP, DP, SPE, UHE, LPE); "→ DP Sunset Cove" for THROUGHPUT | Carried. HWTD itself is now scalable director cores (Francis). |
| 26 | UHE→DP migration with no bLLC coherency penalty (Lunar Eclipse page) | Carried (written in). |
| 27 | MESH/BVH Stage 1, top-tree rebuild/resort on DP under Performance/Unleashed; UHE fallback (Symbiotic BVH Pipeline) | Carried (written in). |
| 28 | AFFINITY: Performance and Unleashed "DP + SPE All active; full SMT"; DP gated under Balanced/Efficiency | Carried (written in). Hub Balanced row conflict open (Section 7.8). |
| 29 | Overclocking on HK/HKX: "UHP, DP, SPE; per-tile granular multiplier unlock" | Carried (written in). |
| 30 | AVX-512 (and "AVX-512 (UHP/DP only)") | **Superseded** by APX + AVX10.2 at 512 bits on every Eventide core (Francis, Dec 16). V1's AVX-512 instructions stay; the "UHP/DP only" scope ends. |
| 31 | AVX2, VNNI2, CET, ENQCMD, TSX-NI, CLDEMOTE, AES-NI, SHA-NI | Carried (written in). |
| 32 | AMX, AMX-Tile, AMX-INT8, AMX-BF16; Deep Learning Boost; "Tile-based matrix multiply units on DP cores" | Carried (written in). FP16/FP8 additions declined (Francis, "Skip it"). |
| 33 | "Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units. No sharing" | Carried on 2T. **Gap on 4T:** no V2 doc says whether 4 threads get 4 dedicated sets or share 2. |
| 34 | AVX-512/VNNI2 units "sized identically" to SPE's (Venusmont page) | Carried. |
| 35 | Gen-on-gen vs Cougar Cove: +38% IPC, +92% MT, +44% Perf/W MT, +2.4× ROB | Carried as the V1 record. **Gap:** no V2 gen-on-gen figures exist. |
| 36 | Workload scenarios: productivity, runtimes and scripting, local AI inference, server-class MT (X500), compile fan-out | Carried (written in). |
| 37 | "instruction throughput per mm² is unmatched in the x86 landscape" (hub) | Carried (framing). |
| 38 | DP counts: 2 per tile (I3, U3, U5, U7), 4 (I5, I7, U9), 6 (X7, X9), 8 (I9); X7 12, X9 24; none on Atom, Atom Ultra, Core 500 | Carried. **Gap:** under Sunset Cove-4T, every Core i500 SKU's "Total Logical Threads" changes (e.g. I9-593H 24 → 40). Not yet in any SKU doc. |

## 10. Gaps for the coordinator (summary)
1. **L0 80 KB data side** (row 16): V2 never mentions it. Written in as carried; needs a ruling.
2. **Port split on the 4-thread build** (row 6): 20 ports across 4 threads is not defined.
3. **AMX and VNNI2 per thread on the 4-thread build** (row 33): V1 promises dedicated units per thread.
4. **L2 6 MB shared by 4 threads** (row 18): V1 sizes it for 2.
5. **i500 thread counts** (row 38): every I-series SKU changes under 4T.
6. **No V2 gen-on-gen figures** (row 35).
7. **V1 conflicts** in Section 7 (Data Path vs Dense Performance, "10W", node string, L0 label, 5.2 GHz vs SKU turbo, AMX ownership, Balanced AFFINITY row).
8. **Status of the Dec 17 "Yes, approve all" list.** Francis's Dec 18 message rejects all proposals for now. That list was approved by his own card, so it is unclear whether it counts as his decision or as rejected proposals. The notes leave it in place, marked as held, until the coordinator rules.

## Appendix A. Full rendered text of the V1 core page (verbatim, `Intel/Eventide/CPU/SunsetCove/index.html`)

```text
Compute Tile · Intel 04A · DP Core · Architecture Deep Dive
SUNSET
COVE
The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it.
Intel 04A · 0.4nm-class GAA
P-SMT · 2T Per Core · Returns
10-Wide Decode — Widest On-Chip
720-Entry ROB
20 Disjoint Execution Ports
No V8 HyperBOOST
+38%
IPC Over PTL P-Core
highest IPC in lineup
10W
Decode Width
widest on-chip
720
ROB Entries
deepest OOO window
+92%
MT Throughput vs PTL
P-SMT · 2T · disjoint ports
Design Philosophy · IPC and Thread Density Over Frequency
The IPC 
Workhorse
The Sunset Cove Dense Performance core takes the opposite architectural bet from the UHP Solar Eclipse. Where Solar Eclipse pursues frequency headroom at the expense of instruction-level depth, Sunset Cove maximizes IPC — instructions per clock cycle — across every execution unit in the design. It is the core in the Eventide lineup that extracts the most useful computation from every cycle that elapses, regardless of what that clock frequency is.
The headline numbers reflect this: +38% IPC over the Panther Lake P-core (Cougar Cove), which was itself a significant IPC improvement over its predecessors. At the same operating frequency, a Sunset Cove core completes 38% more work per cycle than the last-generation flagship. This is an architectural achievement that comes from three compounding decisions: the widest decode front-end on the chip, the deepest out-of-order execution window, and the most ambitious multi-porting strategy in recent x86 history.
The Sunset Cove is also the core that makes one of the most architecturally significant reversals in recent Intel history: the reintroduction of Hyper-Threading to the P-core class. Intel removed SMT from its Performance cores starting with Lion Cove in Lunar Lake, citing the latency and execution port contention problems that traditional SMT introduced. Sunset Cove re-adds it — but with a fundamentally re-engineered implementation that specifically addresses those prior criticisms.
FULL CORE SPECIFICATION
Core class
DP — Dense Performance
Codename
Sunset Cove
Process node
Intel 04A · 0.4nm-class GAA
Base clock
2.1 GHz
Max turbo
5.2 GHz
SMT
P-SMT · 2 threads/core
Logical threads
2× physical core count
Decode pipeline width
10-wide (widest on-chip)
OOO ROB depth
720 entries
Execution ports
20 — dual-thread aware
Port allocation model
Disjoint — no thread contention
L0 extra-LLC cache
128 KB / core
L2 private cache
6 MB / core (largest on-chip)
V8 HyperBOOST
Not supported
IPC class
Highest on-chip
TD dispatch class
Class 2 — IPC-Bound MT
P-SMT 2T
AVX-512
AMX
VNNI2
CET
ENQCMD
TSX-NI
CLDEMOTE
P-SMT · Hyper-Threading Reinvented
P-SMT Returns — Zero Port Contention
Why Intel Removed SMT — And Why It's Back
Intel's original Hyper-Threading, as implemented through Alder Lake and prior generations, shared execution ports between the two hardware threads on each P-core. When both threads were running instructions that needed the same execution unit at the same time, one thread had to wait. The result was a technology that provided genuine multi-thread throughput in some workloads, but introduced latency unpredictability in others — particularly in latency-sensitive gaming scenarios where thread contention caused frame time variance. Lion Cove in Lunar Lake removed SMT entirely from P-cores for this reason. The simplification improved single-thread predictability and reduced power, and for Lunar Lake's efficiency-first mission, that was the right call.
Sunset Cove re-adds SMT, but with a different design: P-SMT uses disjoint execution port allocation. The two hardware threads on a Sunset Cove core do not share execution ports. Each thread is assigned a dedicated subset of the 20-port execution array. There is no runtime arbitration between threads for port access, no contention latency, and no head-of-line blocking. The result is SMT that genuinely behaves like having two narrower cores within one core's die footprint — the instruction throughput per mm² is exceptional, without the latency pathologies that got SMT removed in the first place.
THREAD 0 — DEDICATED PORTS
Integer ALU (×4 dedicated)
FP / Vector units (×2)
Load port (×2)
Store port (×1)
AGU (×1)
THREAD 1 — DEDICATED PORTS
Integer ALU (×4 dedicated)
FP / Vector units (×2)
Load port (×2)
Store port (×1)
AGU (×1)
20 execution ports total · no inter-thread contention · disjoint allocation enforced in hardware
The 20-port execution array is the physical implementation of the P-SMT promise. At 20 ports across a dual-thread design, each thread effectively has access to the equivalent of a 10-port out-of-order engine — which, for reference, is wider than the execution arrays of most prior-generation Intel P-cores. This is not a compromise configuration. This is a dual high-performance execution engine housed in a single core.
The 720-entry Reorder Buffer is the other key enabler. The ROB is the OOO window — it defines how many instructions ahead of the current commit point the processor can speculatively execute. A 720-entry ROB means the Sunset Cove can have 720 in-flight micro-operations at once across both hardware threads. This deep speculative window allows the core to continue finding work to do even when individual threads are waiting on memory accesses, branch misprediction recovery, or long-latency instructions. For multi-threaded workloads where both threads are executing non-trivially, this is where the +92% MT throughput figure comes from.
The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB — because a 10-wide decode front-end serving two threads simultaneously has proportionally higher instruction fetch bandwidth requirements. The 6 MB private L2 is similarly the largest per-core L2 in the lineup, reflecting the working set pressure that two active threads generate.
Pipeline Architecture · The Deepest OOO Window in the Lineup
10-Wide Decode, 
720-Entry ROB
SUNSET COVE · P-SMT PIPELINE DIAGRAM
INST FETCH
TBM 5.0 · dual-thread
BRANCH PRED
per-thread predictor
10-WIDE DECODE
10 instr/cycle → µOPs
widest on-chip ↑
µOP CACHE / LOOP STREAM DETECTOR · DUAL-THREAD AWARE
128KB L0 feeds both threads simultaneously
P-SMT THREAD ARBITER
Thread 0 + Thread 1 · disjoint port allocation · no contention
RENAME T0 / ROB
720-entry · shared window
RENAME T1 / ROB
shares 720-entry ROB pool
T0 EXEC PORTS (10 disjoint)
ALU·FP·Vec·Ld·St · no sharing
T1 EXEC PORTS (10 disjoint)
ALU·FP·Vec·Ld·St · no sharing
RETIRE / WRITEBACK — UNIFIED
in-order commit from 720-entry ROB · both threads
L2 PRIVATE CACHE · 6 MB / CORE (LARGEST IN LINEUP)
miss → Kache Kore™ bLLC via FOveros 2.0
Cache Hierarchy · Sunset Cove
The Sunset Cove carries the largest private cache of any core in the Eventide lineup. The 128 KB L0 extra-LLC, the 256 KB private L1, and the 6 MB private L2 are all sized for the bandwidth requirements of two active hardware threads simultaneously feeding a 10-wide decode front-end. L2 misses are absorbed first by the 12 MB Compute Tile shared L3 before reaching the photonic fabric.
L0
L0 Extra-LLC
128 KB / core
Largest L0 in lineup — feeds 10-wide decode under dual-thread load
↓ miss
L1
L1 I-Cache + D-Cache
256 KB / core
↓ miss
L2
Private L2 Cache
6 MB / core
Largest per-core L2 on-chip — 6 MB shared across 2 hardware threads
↓ miss
L3
Compute Tile Shared L3
12 MB / tile · 48 MB total
Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB
↓ miss → FOveros 2.0 photonic
L4
Kache Kore™ bLLC
4 GB · APU-shared
Shared across all CPU + GPU + NPU tiles via photonic fabric
Gen-on-Gen Performance · vs Panther Lake P-Core (Cougar Cove)
IPC — single-thread
+38%
MT throughput
+92%
Perf/W (multi-thread)
+44%
ROB depth increase
+2.4×
Workload Scenarios · Where DP Dominates
Where 
IPC Is Everything
The Sunset Cove core is the Hardware Thread Director's choice for workloads that are IPC-bound and multi-threaded simultaneously — scenarios where raw instruction throughput per core matters more than frequency headroom or core density. These are the workloads where the 720-entry ROB, 20-port disjoint execution array, and P-SMT combine into a result that no single-threaded or density-optimized core can match.
⚙️
Thread Director Classification
Class 2 — IPC-Bound MT. Thread Director routes threads here when instruction-level parallelism is high and working set fits in the large L2 hierarchy.
🧵
P-SMT Always Active
Unlike prior SMT implementations, P-SMT does not degrade single-thread performance due to disjoint port allocation. Both threads can run simultaneously at full execution width.
📐
Deep OOO Window
720-entry ROB finds useful work across 720 in-flight instructions, masking memory latency and long-latency operations far more aggressively than shallower OOO designs.
🧮
AMX + AVX-512 Full Width
Both hardware threads have dedicated access to full-width VNNI2 and AMX matrix acceleration units. No sharing, no throughput division — full acceleration for both threads simultaneously.
💼
Productivity Workloads
Spreadsheet computation, document processing, and background application load all benefit from IPC. Highest throughput per active cycle of any core.
🐍
Runtimes & Scripting
Python, Node.js, Ruby — interpreted and JIT environments are IPC-bound. The deep OOO window handles irregular instruction patterns that frustrate shallower designs.
📊
Local AI Inference
Token generation in LLM inference is memory-bandwidth and IPC limited. P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC create an optimal local inference environment.
🏗️
Server-Class MT
With P-SMT active, the X500 SKU's Sunset Cove population delivers server-grade multi-thread density in a mobile chassis. Enterprise workloads that expect Xeon-class MT now have a mobile answer.
```

## Appendix B. Every SKU that carries DP (verbatim values from each SKU page)

| SKU | Tiles | UHP+DP+SPE per tile | Total DP | DP Base / Max Turbo | Total logical threads | Overclocking |
|---|---|---|---|---|---|---|
| I3-533H | 1 | 4 + 2 + 0 = 6 | 2 | 2.1 GHz / 4.9 GHz | 8 | No — locked multiplier |
| I3-534HX | 1 | 4 + 2 + 0 = 6 | 2 | 2.1 GHz / 5.1 GHz | 8 | No — locked multiplier |
| I3-535HK | 1 | 4 + 2 + 0 = 6 | 2 | 2.1 GHz / 5.1 GHz | 8 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I3-536F | 1 | 4 + 2 + 0 = 6 | 2 | 2.1 GHz / 5 GHz | 8 | No — locked multiplier |
| I3-537T | 1 | 4 + 2 + 0 = 6 | 2 | 2.1 GHz / 4.5 GHz | 8 | No — locked multiplier |
| I5-553H | 1 | 6 + 4 + 0 = 10 | 4 | 2.1 GHz / 4.9 GHz | 14 | No — locked multiplier |
| I5-554HX | 1 | 6 + 4 + 0 = 10 | 4 | 2.1 GHz / 5.1 GHz | 14 | No — locked multiplier |
| I5-555HK | 1 | 6 + 4 + 0 = 10 | 4 | 2.1 GHz / 5.1 GHz | 14 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I5-556F | 1 | 6 + 4 + 0 = 10 | 4 | 2.1 GHz / 5 GHz | 14 | No — locked multiplier |
| I5-557T | 1 | 6 + 4 + 0 = 10 | 4 | 2.1 GHz / 4.5 GHz | 14 | No — locked multiplier |
| I7-573H | 1 | 8 + 4 + 0 = 12 | 4 | 2.1 GHz / 4.9 GHz | 16 | No — locked multiplier |
| I7-574HX | 1 | 8 + 4 + 0 = 12 | 4 | 2.1 GHz / 5.1 GHz | 16 | No — locked multiplier |
| I7-575HK | 1 | 8 + 4 + 0 = 12 | 4 | 2.1 GHz / 5.1 GHz | 16 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I7-576F | 1 | 8 + 4 + 0 = 12 | 4 | 2.1 GHz / 5 GHz | 16 | No — locked multiplier |
| I7-577T | 1 | 8 + 4 + 0 = 12 | 4 | 2.1 GHz / 4.5 GHz | 16 | No — locked multiplier |
| I9-593H | 1 | 8 + 8 + 0 = 16 | 8 | 2.1 GHz / 4.9 GHz | 24 | No — locked multiplier |
| I9-594HX | 1 | 8 + 8 + 0 = 16 | 8 | 2.1 GHz / 5.1 GHz | 24 | No — locked multiplier |
| I9-595HK | 1 | 8 + 8 + 0 = 16 | 8 | 2.1 GHz / 5.1 GHz | 24 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| I9-596F | 1 | 8 + 8 + 0 = 16 | 8 | 2.1 GHz / 5 GHz | 24 | No — locked multiplier |
| I9-597T | 1 | 8 + 8 + 0 = 16 | 8 | 2.1 GHz / 4.5 GHz | 24 | No — locked multiplier |
| U3-533U | 1 | 2 + 2 + 9 = 13 | 2 | 2.1 GHz / 4.7 GHz | 23 | No — locked multiplier |
| U3-534H | 1 | 2 + 2 + 9 = 13 | 2 | 2.1 GHz / 4.9 GHz | 23 | No — locked multiplier |
| U3-535HX | 1 | 2 + 2 + 9 = 13 | 2 | 2.1 GHz / 5.1 GHz | 23 | No — locked multiplier |
| U3-536HK | 1 | 2 + 2 + 9 = 13 | 2 | 2.1 GHz / 5.1 GHz | 23 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U3-537V | 1 | 2 + 2 + 9 = 13 | 2 | 2.1 GHz / 4.6 GHz | 23 | No — locked multiplier |
| U5-553U | 1 | 4 + 2 + 18 = 24 | 2 | 2.1 GHz / 4.7 GHz | 34 | No — locked multiplier |
| U5-554H | 1 | 4 + 2 + 18 = 24 | 2 | 2.1 GHz / 4.9 GHz | 34 | No — locked multiplier |
| U5-555HX | 1 | 4 + 2 + 18 = 24 | 2 | 2.1 GHz / 5.1 GHz | 34 | No — locked multiplier |
| U5-556HK | 1 | 4 + 2 + 18 = 24 | 2 | 2.1 GHz / 5.1 GHz | 34 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U5-557V | 1 | 4 + 2 + 18 = 24 | 2 | 2.1 GHz / 4.6 GHz | 34 | No — locked multiplier |
| U7-573U | 1 | 6 + 2 + 27 = 35 | 2 | 2.1 GHz / 4.7 GHz | 45 | No — locked multiplier |
| U7-574H | 1 | 6 + 2 + 27 = 35 | 2 | 2.1 GHz / 4.9 GHz | 45 | No — locked multiplier |
| U7-575HX | 1 | 6 + 2 + 27 = 35 | 2 | 2.1 GHz / 5.1 GHz | 45 | No — locked multiplier |
| U7-576HK | 1 | 6 + 2 + 27 = 35 | 2 | 2.1 GHz / 5.1 GHz | 45 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U7-577V | 1 | 6 + 2 + 27 = 35 | 2 | 2.1 GHz / 4.6 GHz | 45 | No — locked multiplier |
| U9-593U | 1 | 8 + 4 + 36 = 48 | 4 | 2.1 GHz / 4.7 GHz | 60 | No — locked multiplier |
| U9-594H | 1 | 8 + 4 + 36 = 48 | 4 | 2.1 GHz / 4.9 GHz | 60 | No — locked multiplier |
| U9-595HX | 1 | 8 + 4 + 36 = 48 | 4 | 2.1 GHz / 5.1 GHz | 60 | No — locked multiplier |
| U9-596HK | 1 | 8 + 4 + 36 = 48 | 4 | 2.1 GHz / 5.1 GHz | 60 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| U9-597V | 1 | 8 + 4 + 36 = 48 | 4 | 2.1 GHz / 4.6 GHz | 60 | No — locked multiplier |
| X7-577HX | 2 | 8 + 6 + 72 = 86 | 12 | 2.1 GHz / 5.1 GHz | 216 | No — locked multiplier |
| X7-578HK | 2 | 8 + 6 + 72 = 86 | 12 | 2.1 GHz / 5.1 GHz | 216 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X7-579HKX | 2 | 8 + 6 + 72 = 86 | 12 | 2.1 GHz / 5.2 GHz | 216 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X9-597HX | 4 | 8 + 6 + 72 = 86 | 24 | 2.1 GHz / 5.1 GHz | 400 | No — locked multiplier |
| X9-598HK | 4 | 8 + 6 + 72 = 86 | 24 | 2.1 GHz / 5.1 GHz | 400 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |
| X9-599HKX | 4 | 8 + 6 + 72 = 86 | 24 | 2.1 GHz / 5.2 GHz | 400 | Yes — UHP, DP, SPE; per-tile granular multiplier unlock |

SKUs with "Total DP Cores (Sunset Cove)" "Not present" (61): every Atom 500 (A), Atom Ultra 500 (P) and Core 500 (C) part.
