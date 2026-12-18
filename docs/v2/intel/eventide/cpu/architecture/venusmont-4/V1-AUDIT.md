# Venusmont 4 (SPE): verbatim V1 audit

Audit date: Dec 18 2026. Source branch: `main` (V1 pages). Every quote below is copied word for word from the page named. Text was taken from the rendered page text (HTML tags removed). Nothing here is a page plan.

Pages read:
1. `Intel/Eventide/CPU/Venusmont/index.html` (the V1 core page), in full.
2. `Intel/Eventide/index.html` (hub: Venusmont card, Thread Director section, core-class rows).
3. `Intel/Eventide/Technology/ThreadDirector/index.html`.
4. `Intel/Eventide/CPU/SolarEclipse/index.html`, `CPU/SunsetCove/index.html`, `CPU/LunarEclipse/index.html` (lines that name SPE).
5. `Intel/Eventide/Family/CoreI500/`, `Family/CoreUltra500/`, `Family/CoreXeon500/`.
6. `Intel/Eventide/GPU/Elementalist/index.html` (SBP Stage 2).
7. All 107 pages under `Intel/Eventide/SKU/` (SPE rows, ISA row, overclocking row, Thread Director row).

---

## 1. Venusmont core page (`Intel/Eventide/CPU/Venusmont/index.html`)

### 1.1 Identity and framing
- Breadcrumb: "Compute Tile · Intel 04A · SPE Core · Architecture Deep Dive"
- Title: "VENUS" / "MONT"
- Hero: "Nine cores fit where one used to stand. The Venusmont SPE — Spammable Performance E-Core — is a paradigm shift in x86 density, bringing server-class thread counts to a mobile chassis by stacking extreme core density on Intel 04A with full AVX-512 and VNNI2 support intact."
- Badges: "Intel 04A · 0.4nm-class GAA" · "9× Core Density per UHP Area" · "288+ Cores in X500 SKU" · "AVX-512 + VNNI2 Full Width" · "4-Wide Decode · Area-Optimized" · "No P-SMT · No V8 HyperBOOST"
- Stat cells: "9×" "Cores Per UHP Area" "same Intel 04A die footprint" · "288+" "Max Cores in X500" "4 compute tiles populated" · "+320%" "Core Density vs PTL E-Core" "gen-on-gen density uplift" · "+280%" "MT Throughput vs PTL" "same thermal envelope"
- Section: "Design Philosophy · Density as a Superpower" / "The Server Farm in Your Chassis"
- "nine SPE cores fit in the same die area as a single UHP Solar Eclipse core. At the X500 SKU level, with four compute tiles populated, this means more than 288 SPE cores can exist in a package that still fits in a mobile chassis."
- "raw thread count is itself a performance metric that no single-core or small-core-count design can compete with for a specific class of workloads: massively parallel computation."
- "Venusmont makes deliberate sacrifices: a 4-wide decode pipeline instead of the 8 or 10 of the UHP or DP cores, no OOO execution depth that approaches the DP's 720-entry ROB, and no Hyper-Threading."
- "Venusmont is deeply aware of its domain."

### 1.2 Full core specification table
| Row | V1 value (verbatim) |
|---|---|
| Core class | "SPE — Spammable E-Core" |
| Codename | "Venusmont" |
| Process node | "Intel 04A · 0.4nm-class GAA" |
| Core density ratio | "9× per UHP Solar Eclipse area" |
| Base clock | "1.8 GHz" |
| Max turbo | "3.6 GHz" |
| SMT | "None" |
| Pipeline decode width | "4-wide (area-optimized)" |
| L0 cache | "24 KB / core shared" |
| Shared L2 per cluster | "2 MB / 9-SPE cluster" |
| Power state | "Per-core fine-grained gate" |
| Max cores in X500 SKU | "288+ (4 compute tiles)" |
| TD dispatch class | "Class 3 — Parallel Density" |
| V8 HyperBOOST | "Not supported" |

### 1.3 ISA pills
- Present: "AVX-512", "VNNI2", "AVX-VNNI", "CET"
- Struck through ("Strikethrough = not available on SPE tier"): "AMX", "P-SMT", "TBM 5.0"

### 1.4 Die area section ("Die Area Comparison · 9× Density Visualized" / "Same Area. 9× Cores.")
- "Because both the UHP Solar Eclipse and the SPE Venusmont are manufactured on the same Intel 04A process node, their die area consumption can be directly compared on an equal footing. The result: nine Venusmont cores occupy the same silicon area as one Solar Eclipse core."
- "4-wide decode vs 8-wide, no deep OOO engine, cluster-shared L2 instead of per-core large private L2"
- "At 0.4nm-class geometry with GaNSi gate material, the physical gate pitches achievable on 04A allow circuits that were previously physically impossible at this density to be realized in a manufacturable flow."
- "the processor can sustain 288+ simultaneous hardware threads"
- Diagram labels: "1× UHP SOLAR ECLIPSE" "8-wide · 4MB L2 · no SMT" "=" "9× VENUSMONT SPE"
- Scaling chart: "8T — light batch tasks" · "32T — 3D rendering frame" · "64T — simulation sweep" · "128T — parallel compile" · "288T — full saturation" · "Illustrative scaling curves — not claimed benchmark results"

### 1.5 Pipeline section ("Pipeline Architecture · 4-Wide, Area-Optimized" / "Narrow. Dense. Massively Parallel.")
- "A 4-wide decoder requires approximately half the silicon area of an 8-wide decoder, and less than half of the 10-wide design in the DP core. This is the primary contributor — along with the cluster-shared L2 — to the 9× density ratio"
- "the Venusmont retains full-width AVX-512 and VNNI2 execution"
- "the AVX-512 and VNNI2 execution units are sized identically to those in the DP core, and only the integer front-end and OOO engine are simplified."
- "When 200+ cores are populated but only a fraction are active at any given moment ... the idle SPE cores must draw essentially zero power. The Intel 04A node's clockgate and powergate capability, operating at under 1 ns transition time, enables per-core power states"
- "Nine SPE cores share a 128 KB cluster L1 and a 2 MB cluster L2 cache , with the cluster presenting as a single scheduling unit to the Hardware Thread Director."
- "L2 misses first reach the 12 MB Compute Tile shared L3 (48 MB total across 4 tiles) before exiting through the FOveros 2.0 photonic fabric to the Kache Kore™ 4 GB bLLC — which, at APU-shared scale, means all 288+ SPE cores ultimately share the same 4 GB last-level cache resource."
- Pipeline diagram: "INST FETCH" "branch pred." · "4-WIDE DECODE" "area-optimized · 9× density" · "RENAME / ROB" "streamlined OOO" · "EXEC + RETIRE" "AVX-512 · VNNI2 full" · "PER-CORE FINE POWER GATE" "<1ns transition · sub-µW idle" · "L0: 24 KB / CORE (SHARED IN CLUSTER)" "feeds 4-wide decode · small L0 acceptable at 4-wide rate"
- Cluster diagram: "SHARED L2 CACHE · 2 MB / 9-SPE CLUSTER" "9 cores share 2MB · miss exits to Compute Tile L3 (12 MB), then bLLC" · "→ KACHE KORE™ bLLC · 4 GB · APU-WIDE SHARED" "FOveros 2.0 photonic · −70% latency vs DRAM" · "HW THREAD DIRECTOR · CLASS 3 — PARALLEL DENSITY DISPATCH" "cluster-level scheduling · per-core fine power gate management · tile sleep/wake arbitration"

### 1.6 Cache ladder
| Level | V1 (verbatim) |
|---|---|
| L0 | "Per-Core L0" "24 KB / core" |
| L1 | "Cluster-Shared L1" "128 KB / 9-cluster" "Shared instruction + data L1 across all 9 SPE cores in cluster" |
| L2 | "Cluster-Shared L2" "2 MB / 9-cluster" "9 cores share 2 MB — primary bulk cache for cluster-wide working sets" |
| L3 | "Compute Tile Shared L3" "12 MB / tile · 48 MB total" "Shared across all UHP + DP + SPE on Compute Tile — 4 tiles × 12 MB" "↓ miss → FOveros 2.0 photonic fabric" |
| L4 | "Kache Kore™ bLLC" "4 GB · APU-shared" "Shared across all CPU, GPU, and NPU tiles — −70% latency vs DRAM" "↓ miss → ZAM / DDR6" |

### 1.7 Gen-on-gen ("vs Panther Lake E-Core")
"Core density" "+320%" · "MT throughput" "+280%" · "Perf/W (parallel)" "+38%" · "Max thread count" "+900%+"

### 1.8 Key features and workloads
- "Fine Power Gating": "Per-core <1ns gate transition. Idle cores draw sub-µW. 288-core population remains viable at mobile TDP through selective activation."
- "Full-Width AVX-512": "Despite narrow front-end, AVX-512 and VNNI2 execution units are full-width. Dense cores do not sacrifice SIMD capability for vectorized AI and scientific workloads."
- "9-SPE Cluster L2": "2 MB shared L2 per 9-core cluster reduces per-core silicon cost versus private L2 per core while maintaining effective cache hit rates at typical SPE working-set sizes."
- "TD Class 3 Dispatch": "Thread Director routes massively-parallel workloads to SPE cluster populations automatically. No manual thread affinity required — hardware classification handles it."
- "Scientific Simulation": "Physics, fluid dynamics, FEM ... 288+ threads changes what is feasible on a mobile device."
- "3D Rendering": "Blender, V-Ray, Arnold — all benefit directly from SPE density."
- "AI Data Preprocessing": "Tokenization, augmentation, normalization ... SPE + VNNI2 handles them with throughput that previously required cluster compute."
- "Parallel Compilation": "make -j288 is no longer hypothetical."

---

## 2. Hub (`Intel/Eventide/index.html`)
- Node rows: "INTEL 04A" "UHP · DP · SPE"; tile diagram "INTEL 04A · UHP+DP+SPE"
- Venusmont card: "Compute Tile · SPE Core" "VENUSMONT" "SPammable E-Core · Extreme Density"
- Card body: "Nine SPE cores fit in the same die footprint as a single UHP core. Designed for massively parallel workloads traditionally requiring server infrastructure: scientific compute, AI data prep, parallel compilation, simulation. The X500 SKU can house hundreds of SPE cores across four compute tiles, delivering server-grade thread counts in a mobile chassis."
- Card specs: "Core density" "9× per UHP footprint" · "Base Clock" "1.8 GHz" · "Max Turbo" "3.6 GHz" · "SMT" "None" · "Pipeline width" "4-wide decode" · "L0 cache" "24 KB/core shared" · "Shared L2" "2 MB / 9-SPE cluster" · "Process" "Intel 04A" · "Max in X500" "288+ cores" · "Power state" "Per-core fine gate"
- Thread Director: "Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE)"; "Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E)"; dispatch row "PARALLEL" "→ SPE Venusmont (04A)"; "Core classes managed" "5 (UHP, DP, SPE, UHE, LPE)"

## 3. Thread Director page (`Intel/Eventide/Technology/ThreadDirector/index.html`)
- Class card: "Spatial Processing Engine" "SPE · Venusmont" "Ultra-dense E-cores for massive parallelism. Thread Director dispatches SPE when a workload wants hundreds of threads — rendering, encoding, server-class fan-out." "288+ cores · Intel 04A · 9-core clusters"
- MESH/BVH: "Routed to idle SPE · Venusmont where present; on tiers without SPE it falls back to idle LPE · Darkmont . Feature-uniform, quantity-scaled" · "SPE → LPE fallback · never SPE-exclusive"
- Compile scenario: "DP and SPE fan out across the compile; UHP takes the linker's critical path."
- Low-power scenario: "Low power affinity · No V8 HyperBOOST · UHP/SPE cores idle or low power"
- Specs: "Core Classes" "5 (UHP/DP/SPE/UHE/LPE)" · "GPU Dispatch Class" "MESH/BVH · 2-stage (DP/UHE → SPE/LPE)"

## 4. Other core pages
- Solar Eclipse: "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB"; "UHP drives the critical path while SPE Venusmont handles the parallel translation unit flood in tandem."
- Sunset Cove: "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB"
- Lunar Eclipse: "Only when the Thread Director's instruction profiler identifies that a thread genuinely requires ... the massive parallelism of the SPE cluster (throughput-bound workloads) does it migrate the thread to the Compute Tile."; "Wider than the SPE Venusmont's 4-wide"

## 5. Family pages
- Core i500: "Core mix, no SPE"; "No SPE (Venusmont) cores in the Compute Tile"
- Core Ultra 500: "Single Compute Tile with limited SPE cores"
- Core Xeon 500: "Up to 4× Compute Tiles, 4× Arc E1080, 288+ SPE cores. The top of the Eventide stack — vPro, Pluton, full AFFINITY™."; "288+ SPE (Venusmont) cores"

## 6. Elementalist (`Intel/Eventide/GPU/Elementalist/index.html`)
- SBP Stage 2: "Stage 2 · Bulk parallel" "Leaf-level bbox refit" "SPE · Venusmont" "Thousands of independent per-object updates" "Fallback on tiers w/o SPE" "LPE · Darkmont"
- "Core 500 has no Compute Tile, Core i500 has a Compute Tile but no SPE cores, and Core Ultra 500 carries only limited SPE. SBP Stage 2 is therefore not SPE-exclusive : on tiers without SPE it falls back to idle LPE (Darkmont) cores."

## 7. SKU pages (all 107 under `Intel/Eventide/SKU/`)
"Total SPE Cores (Venusmont)" and "SPE Base / Max Turbo":

| SKUs | SPE cores | SPE base / turbo |
|---|---|---|
| U3-533U, U3-537V | 9 | "1.8 GHz / 3.2 GHz" |
| U3-534H | 9 | "1.8 GHz / 3.4 GHz" |
| U3-535HX | 9 | "1.8 GHz / 3.5 GHz" |
| U3-536HK | 9 | "1.8 GHz / 3.6 GHz" |
| U5-553U/554H/555HX/556HK/557V | 18 | same suffix pattern (3.2 / 3.4 / 3.5 / 3.6 / 3.2) |
| U7-573U/574H/575HX/576HK/577V | 27 | same suffix pattern |
| U9-593U/594H/595HX/596HK/597V | 36 | same suffix pattern |
| X7-577HX / 578HK / 579HKX | 144 | 3.5 / 3.6 / 3.6 |
| X9-597HX / 598HK / 599HKX | 288 | 3.5 / 3.6 / 3.6 |
| All A, C, P SKUs (57) | "Not present" | — |
| All I SKUs (20) | "Not present · Core i500 Compute Tile is UHP + DP only" | — |

Other SKU rows that name SPE:
- "Instruction Set Extensions": "AVX2, AVX-512 (UHP/DP only), AMX-Tile, AMX-INT8, AMX-BF16, AES-NI, SHA-NI" (all 107 SKUs).
- "Overclocking": "Yes — UHP, DP, SPE; per-tile granular multiplier unlock" on I3-535HK, I5-555HK, I7-575HK, I9-595HK, U3-536HK, U5-556HK, U7-576HK, U9-596HK, X7-578HK, X7-579HKX, X9-598HK, X9-599HKX. The other 95 say "No — locked multiplier".
- "Thread Director Scheduling Classes": "5 hardware classes (UHP/DP/SPE/UHE/LPE) + GPU-coupled RT/BVH dispatch class" (all 107).

---

## 8. V1 conflicts found (V1 against V1)
1. **AVX-512 on SPE.** Venusmont page: "AVX-512 + VNNI2 Full Width". All 107 SKU pages: "AVX-512 (UHP/DP only)". These contradict.
2. **Name.** Venusmont hero: "Spammable Performance E-Core". Spec: "SPE — Spammable E-Core". Hub: "SPammable E-Core". Thread Director page: "Spatial Processing Engine". Four forms. (The first three were raised before; the Thread Director form is new in this audit.)
3. **SPE overclocking on Core i500.** I3/I5/I7/I9-HK say "Yes — UHP, DP, SPE", but the same pages say "Not present · Core i500 Compute Tile is UHP + DP only".
4. **L0 wording.** "24 KB / core shared" (spec, hub), "Per-Core L0 24 KB / core" (ladder), "L0: 24 KB / CORE (SHARED IN CLUSTER)" (diagram).
5. **Cluster L1 128 KB** appears in the pipeline text, diagram and ladder only. It is absent from the spec table and the hub card.
6. **Core count.** "288+" (page, hub, Xeon family, TD) and "hundreds" (hub) vs exactly 288 on X9 SKUs, and 144 on X7.
7. **AMX.** The SPE ISA pills strike AMX. The SKU ISA row lists AMX-Tile/INT8/BF16 at chip level, with no per-core split. Not a direct contradiction, but unclear.
8. **Turbo.** Page and hub: "3.6 GHz". SKUs: 3.2 / 3.4 / 3.5 / 3.6 GHz by suffix. Consistent if 3.6 is the top bin; the page never says so.

---

## 9. V1 → V2 carry-over check (against `venusmont-4/v2-notes.md` on `v2-docs`, Dec 18)

Status key: **Carried** = in the V2 notes as V1 states it. **Superseded** = V2 replaces it, and the replacement is named. **Gap** = V1 states it and the V2 notes did not carry it before this audit. Gaps are now written into the notes' "V1 baseline" section.

Rule (Francis, Dec 18 11:03–11:04 UTC): all V2 proposals are rejected for now; Francis's own decisions stand. Supersessions are listed only where Francis decided them himself. Where the decider is unclear, it is marked **check**.

| # | V1 item (page) | V2 status | Replacement or note |
|---|---|---|---|
| 1 | Intel 04A, "0.4nm-class GAA" (core page, hub) | Carried | 04A hero approved by Francis: "The world's first process node below half a nanometre." Badge wording open. |
| 2 | "GaNSi gate material" (core page) | Carried as a flagged conflict | 04A README marks it "Remove". Francis's call, still open. |
| 3 | 9× per UHP area; "Same Area. 9× Cores." | Carried | Francis kept the 9× figure (Dec 16 20:54–20:56 PH) and the 3×3 grid in one UHP slot ("stack whatever is needed", Dec 16 21:00 PH). |
| 4 | 288+ cores in X500, 4 compute tiles | Carried | Francis card, Dec 16 20:54 PH: keep 288. |
| 5 | Base 1.8 GHz / turbo 3.6 GHz | Carried | SKU bins 3.2/3.4/3.5/3.6 GHz were a **gap**, now written in. |
| 6 | SMT "None"; "No P-SMT"; "no Hyper-Threading" | Carried | Francis rule Dec 17: SMT only on DP. |
| 7 | 4-wide decode, "approximately half the silicon area of an 8-wide decoder" | Carried (width); area line was a **gap**, now written in | — |
| 8 | "streamlined OOO"; "no OOO execution depth that approaches the DP's 720-entry ROB"; "branch pred." | **Gap**, now written in | — |
| 9 | L0 "24 KB / core shared" | Superseded | Removed. Francis, Dec 16 18:43 PH: "or just get rid of L0" / "idt SPEs even need it". |
| 10 | Cluster L1 "128 KB / 9-cluster", shared I+D | Carried | Grows to about 192 KB without L0 (estimate, not decided). Placement on the 06E base under the 3×3 stack decision. **Check** whether the size change counts as decided. |
| 11 | Cluster L2 "2 MB / 9-SPE cluster" | Carried | Placed on the 06E base (part of the 3×3 stack decision). |
| 12 | L3 "12 MB / tile · 48 MB total" | Superseded | 24 MB per compute tile, X9 = 96 MB (FRANCIS-DECISIONS.md, Dec 16; exact wording not recorded). |
| 13 | Kache Kore 4 GB bLLC, "APU-shared" | Carried | — |
| 14 | "−70% latency vs DRAM"; "↓ miss → ZAM / DDR6" | **Gap**, now written in | — |
| 15 | "FOveros 2.0 photonic fabric" on the L3 → bLLC path | **Gap**, now written in | — |
| 16 | AVX-512 + VNNI2 full width, units "sized identically to those in the DP core" | Carried (full width). Per-core sizing: Superseded, **check** | Francis: "keep full AVX 512" (Dec 16 18:42 PH). V2 shares one full-width unit per 3 cores (T2). T2 came from a thread proposal after Francis's "keep as much ... shared" LGTM, so whether it is his own decision needs a check. |
| 17 | AVX-VNNI present | **Gap**, now written in | — |
| 18 | CET present | Carried (mentioned) | Now listed explicitly. |
| 19 | AMX struck | Carried | Francis card Dec 17: keep AMX out. |
| 20 | TBM 5.0 struck | **Gap**, now written in | — |
| 21 | V8 HyperBOOST "Not supported" | Carried | — |
| 22 | Per-core fine gate, "<1ns transition · sub-µW idle", "viable at mobile TDP through selective activation" | Carried | — |
| 23 | TD "Class 3 — Parallel Density" | Carried | — |
| 24 | Cluster as "a single scheduling unit" to HWTD; "cluster-level scheduling · per-core fine power gate management · tile sleep/wake arbitration" | **Gap**, now written in | — |
| 25 | Gen-on-gen vs PTL E-core: +320% / +280% / +38% / +900%+ | Carried | — |
| 26 | Workloads: scientific simulation, 3D rendering, AI data preprocessing, parallel compilation | Carried | TD page adds "encoding", "server-class fan-out": **gap**, now written in. |
| 27 | Illustrative scaling 8T/32T/64T/128T/288T with disclaimer | Carried (disclaimer) | Steps now listed. |
| 28 | Five-class membership (UHP, DP, SPE on 04A; UHE, LPE on 06E) | Carried implicitly | Now explicit. |
| 29 | Lunar Eclipse: threads start on UHE (Class 0), migrate to SPE only when throughput-bound | **Gap**, now written in | — |
| 30 | TD/Elementalist: MESH/BVH Stage 2 routed to SPE; falls back to LPE where SPE is absent; "never SPE-exclusive" | **Gap**, now written in | — |
| 31 | TD/Solar: compile pairing, "DP and SPE fan out ... UHP takes the linker's critical path" | **Gap**, now written in | — |
| 32 | TD: "Low power affinity · No V8 HyperBOOST · UHP/SPE cores idle or low power" | **Gap**, now written in | — |
| 33 | Family split: Core i500 none; Core Ultra 500 "limited SPE"; Core Xeon 500 288+; Core 500 / A / P none | Partly carried | Per-SKU counts 9/18/27/36 (U), 144 (X7), 288 (X9) were a **gap**, now written in. |
| 34 | SKU overclocking "UHP, DP, SPE; per-tile granular multiplier unlock" on HK/HKX parts | **Gap**, now written in | Core i500 HK conflict flagged (V1 conflict 3). |
| 35 | SKU ISA row "AVX-512 (UHP/DP only)" | **Gap / V1 conflict** | Contradicts the core page. V2 keeps full-width AVX-512 on SPE (Francis), so the SKU row is the one that needs changing. Francis's call. |
| 36 | DSA | Not on the V1 SPE page. V1 lists DSA only on six X7/X9 SKUs. | V2: DSA on every SKU (Francis card, Dec 16 20:26 PH). |
| 37 | Name forms (four, see V1 conflict 2) | Carried as an open conflict | "Spatial Processing Engine" (TD page) is new in this audit. |

### V2 items whose status needs a check after Dec 18
These were recorded Kept in the notes on a card or relay, but they are thread or coordinator proposals, not Francis's own words. Under the Dec 18 rule they may be rejected for now. The coordinator decides; the notes are not changed in this PR.
- Niche items A1–A4, B1–B3, B5, C1, D1, E1 (Kept on the Dec 17 18:54 UTC "Yes, approve all" card, before the Dec 18 rejection).
- T2 (one AVX-512 unit per 3 cores), T3 (L2 on the 06E base), P1–P9 and B1–B3 in the early sections.
- The heat-path sizing and Swarm sizing are PROPOSED already.

Francis's own decisions that stand: no L0; full AVX-512; keep 288 cores and the 9× figure; 3×3 grid in one UHP slot with the stack under it; heat path option (a); APX + AVX10.2 on every core; DSA on every SKU; SMT only on DP (C2 declined); AMX out; cluster-local TM (C3, his card); core fusion declined (B4).
