# V1 framing in one place: eyebrows, taglines, badges, stats (verbatim)

Collated from the dossiers so a later thread can quote V1's own words. Each line is verbatim from the page named; the dossier has the line numbers. Research only.

## Dossier: Solar Eclipse (UHP), V1
Source dossier: `cpu/01-solar-eclipse-uhp.md`

- Eyebrow: "Compute Tile · Intel 04A · UHP Core · Architecture Deep Dive"
- Tagline (hero): "The fastest-clocking x86 core Intel has ever committed to silicon. Designed from the ground up to push frequency ceilings that the laws of physics said were impossible — made achievable by the thermal properties of Intel 04A's GaNSi gate material and the architectural intelligence of V8 HyperBOOST."
- Hero badges: "Intel 04A · 0.4nm-class GAA" · "8-Wide Decode Front-End" · "V8 HyperBOOST · Exclusive" · "6.0 GHz Max Turbo (TBM 5.0)" · "4 MB Private L2" · "No SMT — By Design"
- Hero stats: "6.0 GHz Max Turbo / TBM 5.0 · single core" · "8W Decode Width / widest on compute tile" · "4MB L2 Per Core / + 96 KB L0 extra-LLC" · "+67% Peak Clock vs PTL / vs Panther Lake P-Core"
- Section titles: "The Case for Width and Speed" · "The 8-Wide Machine" · "Feed the Front-End" · "Class 1 — Frequency-Bound Dispatch" · "V8 HyperBOOST / 10 GHz. All 8."
- Key lines: "The Solar Eclipse has one job. Everything about it is optimized for that job." · "No Intel core since the late Alder Lake era has pushed the frequency boundary as an explicit design goal." · Overview: "No SMT — threads are power, not sharing." · "it does not react to throttle events, it prevents them."
- Overview card name: "SOLAR ECLIPSE / Ultra High Performance · P-core Evolution"; "The UHP is Intel's fastest-clocking x86 core ever. Built wide for heat dispersion, it sacrifices peak IPC density in favor of raw frequency headroom."
- Badges: "Ford Motor Company Collab" · "UHP Solar Eclipse Exclusive" · "External PSU + Cooler Required".
- Stats: "10 GHz effective throughput", "8 UHP cores in V8 sequence", "8–40 ms per burst window cycle".

## Dossier: Sunset Cove (DP), V1
Source dossier: `cpu/02-sunset-cove-dp.md`

- Eyebrow: "Compute Tile · Intel 04A · DP Core · Architecture Deep Dive"
- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it."
- Badges: "Intel 04A · 0.4nm-class GAA" · "P-SMT · 2T Per Core · Returns" · "10-Wide Decode — Widest On-Chip" · "720-Entry ROB" · "20 Disjoint Execution Ports" · "No V8 HyperBOOST"
- Stats: "+38% IPC Over PTL P-Core / highest IPC in lineup" · "10W Decode Width / widest on-chip" · "720 ROB Entries / deepest OOO window" · "+92% MT Throughput vs PTL / P-SMT · 2T · disjoint ports"
- Section titles: "The IPC Workhorse" · "P-SMT Returns — Zero Port Contention" · "Why Intel Removed SMT — And Why It's Back" · "10-Wide Decode, 720-Entry ROB" · "Where IPC Is Everything"
- Key lines: "This is not a compromise configuration. This is a dual high-performance execution engine housed in a single core." · "SMT that genuinely behaves like having two narrower cores within one core's die footprint" · overview: "its instruction throughput per mm² is unmatched in the x86 landscape."
- Overview card: "SUNSET COVE / Dense Performance · SMT P-Core".

## Dossier: Venusmont (SPE), V1
Source dossier: `cpu/03-venusmont-spe.md`

- Eyebrow: "Compute Tile · Intel 04A · SPE Core · Architecture Deep Dive"; title split "VENUS / MONT".
- Tagline: "Nine cores fit where one used to stand. The Venusmont SPE — Spammable Performance E-Core — is a paradigm shift in x86 density, bringing server-class thread counts to a mobile chassis by stacking extreme core density on Intel 04A with full AVX-512 and VNNI2 support intact."
- Badges: "Intel 04A · 0.4nm-class GAA" · "9× Core Density per UHP Area" · "288+ Cores in X500 SKU" · "AVX-512 + VNNI2 Full Width" · "4-Wide Decode · Area-Optimized" · "No P-SMT · No V8 HyperBOOST"
- Stats: "9× Cores Per UHP Area / same Intel 04A die footprint" · "288+ Max Cores in X500 / 4 compute tiles populated" · "+320% Core Density vs PTL E-Core" · "+280% MT Throughput vs PTL / same thermal envelope"
- Section titles: "The Server Farm in Your Chassis" · "Same Area. 9× Cores." · "Narrow. Dense. Massively Parallel."
- Key lines: "raw thread count is itself a performance metric" · "massively parallel tasks rarely benefit from deep speculation within individual cores" · "Venusmont is deeply aware of its domain." · "make -j288 is no longer hypothetical."

## Dossier: Lunar Eclipse (UHE), V1
Source dossier: `cpu/04-lunar-eclipse-uhe.md`

- Eyebrow: "Low Power Island · Intel 06E · UHE Core · Architecture Deep Dive"; title "LUNAR / ECLIPSE".
- Tagline: "Last-generation P-core performance. E-core power consumption. The Lunar Eclipse UHE core on Intel 06E is the spiritual successor to Lunar Lake's efficiency-first philosophy, evolved to its logical conclusion: a core that makes the Compute Tile an optional upgrade, not the baseline."
- Badges: "Intel 06E · 0.6nm-class FinFlex GAA" · "+68% PPW vs Panther Lake LP-E" · "≥ PTL P-Core ST Performance" · "4.8 GHz Max Turbo" · "1.2W – 8W TDP Range" · "Compute Tile Optional — LP Island Handles All Typical Work"
- Stats: "4.8 GHz Max Turbo / ≥ PTL P-core single-thread" · "+68% PPW vs PTL LP-E" · "1.2W Min TDP Operating / Compute Tile off" · "−55% Min Operating Power vs Panther Lake LP-E"
- Section titles: "The LP Island Is First Choice, Not Fallback" · "The Lunar Lake Principle — Carried Forward" · "6-Wide Balance: Speed Without Waste" · "P-Core Performance at E-Core Power" ("the chart that defines …") · "Full System Cache Access" · "Efficiency Is an Architecture, Not a Compromise"

## Dossier: Darkmont (LPE), V1
Source dossier: `cpu/05-darkmont-lpe.md`

- Eyebrow: "Low Power Island · Intel 06E · LPE Core"; title "DARKMONT — LOW POWER EFFICIENCY".
- Tagline: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "0.18W / CORE" · "INTEL 06E LP ISLAND" · "PTL E-CORE REBIN" · "−80mV UNDERVOLT BIN" · "SUB-µW IDLE / CLUSTER" · "LOWEST POWER x86 CORE IN PRODUCTION"
- Stats: "0.18W Min Power / Core / Lowest in lineup" · "1–5W System Active Draw / LPE island only" · "3.0 GHz Max Turbo on Intel 06E node" · "−72% Min Power vs PTL E-Core / Same IPC class, fraction of power"
- Key lines: "entire clusters of Darkmont cores consume less power than a single status LED." · "thermal silence" · "the laptop is indistinguishable from being powered off." · "Darkmont exists to be small, cold, and always ready." · LPNPU + Darkmont = "the 'ambient intelligence layer'".

## Dossier: Arc Elementalist (Xe5), V1
Source dossier: `gpu/01-elementalist-xe5.md`

- Eyebrow "Arc Elementalist · Xe5 · RTU5"; title "ELEMENTALIST / Xe5".
- Lede: "Arc Elementalist is Intel's Xe5 flagship GPU architecture. It scales as a single coherent render device — from one tile in a thin-and-light to four E1080 tiles in a 2,000 W workstation — joined over FOveros 2.0 photonic fabric and built on Intel 04A. 512-shader Xe5 cores with out-of-order wave dispatch and the XeAVX-2048 vector ISA. XMX5 matrix acceleration with native FP64. RTU5 hardware ray tracing. Across four tiles it delivers up to 20× the raster performance of the RTX 5090 and ~27× the ray tracing."
- Section titles: 01 "Xe5 Core" · 02 "5× per tile is no longer an assertion." · "Four more multipliers." · "Where the 5× comes from." · "2DKR Contribution · Minor, Honest Multiplier" · 03 "XMX5" ("XMX5 makes a discrete AI accelerator unnecessary.") · 04 "RTU5" · "Traversal stays on RTU5. The rest runs on dedicated silicon." · "Closed-form math, moved to dedicated silicon." · 05 "Unified Memory" · "Two new tiers. Two bumps." · 06 "Intel 04A + FOveros 2.0" ("This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics.") · "E1080 ×4, to scale." · "A real-time GPU, next to an offline accelerator."

## Dossier: Arc Druid (Xe4E), V1
Source dossier: `gpu/02-druid-xe4e.md`

- Eyebrow "Arc Druid · Xe4E Technology Showcase"; headline "Efficiency, redefined."
- Lede: "Xe4E is not a cut-down Xe5. It is a purpose-built efficiency variant of the Xe4 desktop architecture, re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built. Where Xe5 pursues peak throughput without regard for power, Xe4E pursues the maximum useful work per milliwatt."
- Overview card: "Intel® Arc · Eventide LP / Druid / Xe4E Architecture · Intel 06E · Efficiency LP iGPU"; D390 "Always-on in Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles".
- Stats: "+58% PPW vs B390 (Panther Lake)" · "3W sustained active floor" · "per-shader power gating".
- Stats: "~553 TOPS at D390 (INT4)" · "GPU-coupled burst AI" · "3-5W during inference". Gen-on-gen vs PTL LP iGPU AI: AI TOPS (sustained) +280% · Power during inference −45% · GPU AI throughput New.
- Stats: HW BVH · 56 RTU4 units (D390) · Area-light. Vs software RT on prior LP iGPUs: RT rays/s at 10W +500% · RT-enabled titles at LP "1st gen" · Shadow quality/ray +300%.
- Stats: −35% power vs 04A · Always-on GPU-switch safe · < N5 standby leakage. Vs 04A: Power per transistor −35% · Standby leakage < N5 · Die area efficiency +20%.

## Dossier: 2D Kanvas Renderer (2DKR), V1
Source dossier: `gpu/03-2d-kanvas-renderer.md`

- Eyebrow "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"; title "2D KANVAS / RENDERER".
- Tagline: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- Badges: "Intel 14A-E" · "Modernised Blitter Engine" · "Zero 3D ALUs" · "Sub-ms UI Latency" · "<1W Active"
- Stats: "<1W Active Power Draw / Entire tile under load" · "0 3D ALUs / Pure 2D silicon" · "<0.3ms Frame Latency / Desktop composition" · "14A-E Process Node / Intel efficiency node"
- Overview card: "Intel® · Ancillary Tile / 2D Kanvas Renderer / 2DKR · Intel 14A-E · Dedicated 2D Silicon"; "The 2DKR handles every pixel you see when you're not gaming".

## Thread Director + AFFINITY™ (V1) — cross-check against CPU, GPU and SKU pages
Source dossier: `technology/thread-director-affinity.md`

- Eyebrow: "Dedicated Scheduler Silicon · Hardware Thread Director · AFFINITY™" (L004)
- Headline: "Intelligence That / Never Waits." (L005–L006)
- Lede: "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency. And through AFFINITY™, that same engine gives one physical chip many identities: the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock — without ever feeling like a different machine." (L007–L019)
- Pills: "Dedicated Tile · Sub-100ns · 5-Class Scheduling · LPNPU + GNA Co-Pilots · AFFINITY™ 0.5W → 2,000W" (L020–L024)
- Hero stats: "<100ns Decision Latency" · "4,000× AFFINITY Power Envelope" · "5 Core Classes Managed" · "372 CPU Cores Orchestrated" (L025–L032)
- Section titles: "A Scheduler Tick Is An Eternity." · "Five Core Classes. One Unified Intelligence." · "A Sixth Class. MESH/BVH." · "Per-Title Tuning, Now On The GPU." · "Hardware Arbitration Architecture" · "Hardware Scheduling Pipeline" · "Prediction, Not Reaction." · "LPNPU Co-Pilot Mode" · "One Chip. Every Identity." · "Not A Throttle. A Philosophy." · "A Day In The Life · Core™ Xeon® 9 599HKX" · "Hardware vs. Software Scheduling" · "Performance Benefits" · "Core Capabilities" · "Technical Specifications"
- Ranking language: "Eventide is the most segmented x86 design in history — five core classes across two process nodes" (L069); "No OS on Earth can arbitrate that in software at frame speed." (L070)
