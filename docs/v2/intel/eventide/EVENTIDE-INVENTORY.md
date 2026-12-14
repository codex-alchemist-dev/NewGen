# Eventide inventory (read-only, from repo)

Source: `codex-alchemist-dev/NewGen` main @ e240fba (Dec 1 2026, the current remote main). 137 `index.html` pages under `Intel/Eventide/`.

How headings were read: the pages use almost no `<h1>`–`<h4>` tags; headings are styled divs (and some are built by JS). Each page was rendered in headless Chromium and read in DOM order:
- _italics_ = small uppercase eyebrow/section label (e.g. `section-label`, `*-eyebrow`, `*-tech-label`),
- **bold** = large heading text (≥26 px),
- indented = sub-heading (≥16 px element whose class says title/heading/header/name).
Big numeric stat callouts are filtered out; a few short labels (e.g. core abbreviations) can still slip through. Treat this as the visible heading outline, not a perfect semantic tree.

## 1. Main page: Intel/Eventide/index.html

Title: Intel Eventide — Next-Generation Processor Architecture

- **EVENTIDE**  _(INTEL® CORE™ ARCHITECTURE · GENERATION EVENTIDE · 2028)_
- **Core Ultra 500 / Xeon 500 Series**
- **Four process nodes. One package.**  _(SILICON FOUNDATION)_
  - Half-Nanometer Performance Node
  - Intel 06E Efficiency-First Node Ground-up design for Performance Per Watt, not raw clocks
  - Extended Mature Node
  - FiberOptic-VEROS Photonic Interconnect
- **FOveros 2.0 Photonic**  _(PHOTONIC TILE INTERCONNECT · CO-DEVELOPED WITH LIGHTMATTER USA)_
- **Five core types. One unified vision.**  _(CORE ARCHITECTURE)_
  - COMPUTE TILE · UHP CORE SOLAR ECLIPSE Ultra High Performance · P-core Evolution
  - COMPUTE TILE · DP CORE SUNSET COVE Dense Performance · SMT P-Core
  - COMPUTE TILE · SPE CORE VENUSMONT SPammable E-Core · Extreme Density
  - LUNAR ECLIPSE
  - LOW POWER ISLAND · LPE CORE DARKMONT Low Power Efficiency · Rebinned E-Core on 06E
- **Kache Kore™ How Intel Beats x3D**  _(CACHE ARCHITECTURE · INTEL 04A)_
- **Thread Director Unified Intelligence.**  _(DEDICATED SCHEDULER SILICON · HW THREAD DIRECTOR)_
- **UHP**
- **SPE**
- **UHE**
- **LPE**
- **Core Architecture Comparison.**  _(THREAD DIRECTOR ANALYTICS · ARCHITECTURE EFFICIENCY)_
- **Three GPU architectures. One for everything.**  _(GRAPHICS ARCHITECTURE · EVENTIDE)_
  - Intel® Arc · 1000 Series Elementalist Xe5 Architecture · Intel 04A · Performance iGPU
  - Intel® Arc · Eventide LP Druid Xe4E Architecture · Intel 06E · Efficiency LP iGPU
  - Intel® · Ancillary Tile 2D Kanvas Renderer 2DKR · Intel 14A-E · Dedicated 2D Silicon
- **XeSS 5.0 NEXT IN AI RENDERING**  _(AI RENDERING TECHNOLOGY · POWERED BY HNPU + XE5)_
  - XeSS 5.0
  - XeFG 3.0
  - Xe-MFG 2.0
  - XeLL Pro+
- **The Arc 1000 Series. A new tier is born.**
- **Choose your performance tier.**
  - INTEL® ARC · E-SERIES · FLAGSHIP E1080 Elementalist · Xe5 · Intel 04A · Up to ×4 Tiles
  - INTEL® ARC · EVENTIDE LP · EFFICIENCY FLAGSHIP D390 Druid · Xe4E · Intel 06E · LP Mobile
- _ARC E-SERIES · ELEMENTALIST XE5 · EXTENDED LINEUP_
  - INTEL® ARC E770 Elementalist · Xe5 · rivals RTX 5090
  - INTEL® ARC E750 Elementalist · Xe5 · RTX 5080 tier
  - INTEL® ARC E580 Elementalist · Xe5 · RTX 5070Ti tier
  - INTEL® ARC E560 Elementalist · Xe5 · RTX 5070 tier
  - INTEL® ARC E390 Elementalist · Xe5 · RTX 5060Ti tier
  - INTEL® ARC E380 Elementalist · Xe5 · RTX 5060 tier
  - INTEL® ARC E310 Elementalist · Xe5 · RTX 5050 tier
- _ARC D-SERIES · DRUID XE4E · EVENTIDE LP MOBILE LINEUP_
  - INTEL® ARC · EVENTIDE LP D380 Druid · Xe4E · RTX 5050M tier
  - INTEL® ARC · EVENTIDE LP D310 Druid · Xe4E · Budget Mobile
- **Every function. Its own silicon.**  _(PLATFORM ARCHITECTURE · TILE MOSAIC)_
  - HNPU
  - LPNPU
- **QuickSync BionzXR**
  - MFX QuickSync
  - Intel IPU 8.2
- **Klangkerne™**
  - GNA 5.0
- **Eventide Display Engine**
- **ZAM Memory Controller**
  - Killer SignalBoost S1
  - I/O Controller
- **PSM Tile**
- **One generation. Four tiers. Zero compromise.**  _(PRODUCT FAMILY)_
  - Core 500 Essential / Mainstream
  - Core i500 Mid to Enthusiast
  - Core Ultra 500 High to Enthusiast / U500
  - Core Xeon 500 X500 · Ultimate
- **One architecture. Now in your pocket.**  _(PRODUCT FAMILY · PHONE)_
  - Atom 500 Mainstream Phone
  - Atom Ultra 500 Flagship Phone
- **The AFFINITY™ System**  _(INTELLIGENT POWER MANAGEMENT)_
  - SUPERSAVER Battery · maximum quiescence
  - EFFICIENCY Battery · casual daily use
  - BALANCED Intelligent AI-driven arbitration
  - PERFORMANCE Max throughput · plugged in
  - UNLEASHED Docked · all cores · all GPUs
- **Eventide SKU Library**  _(SKU SELECTOR)_
- **Atom SKU Library**  _(SKU SELECTOR · PHONE)_

## 2. Subpages under Intel/Eventide/ (by category)

### CPU cores (5)
- `Intel/Eventide/CPU/Darkmont/` — Darkmont — Eventide Deep Dive
- `Intel/Eventide/CPU/LunarEclipse/` — Lunar Eclipse — Eventide Deep Dive
- `Intel/Eventide/CPU/SolarEclipse/` — Solar Eclipse — Eventide Deep Dive
- `Intel/Eventide/CPU/SunsetCove/` — Sunset Cove — Eventide Deep Dive
- `Intel/Eventide/CPU/Venusmont/` — Venusmont — Eventide Deep Dive

### GPUs (3)
- `Intel/Eventide/GPU/2DKanvas/` — 2D Kanvas — Eventide Deep Dive
- `Intel/Eventide/GPU/Druid/` — Druid — Eventide Deep Dive
- `Intel/Eventide/GPU/Elementalist/` — Elementalist — Eventide Deep Dive

### Tiles (12)
- `Intel/Eventide/Tile/BionzXR/` — BionzXR — Eventide Deep Dive
- `Intel/Eventide/Tile/Display/` — Display — Eventide Deep Dive
- `Intel/Eventide/Tile/GNA/` — GNA — Eventide Deep Dive
- `Intel/Eventide/Tile/HNPU/` — HNPU — Eventide Deep Dive
- `Intel/Eventide/Tile/IO/` — IO — Eventide Deep Dive
- `Intel/Eventide/Tile/IPU/` — IPU — Eventide Deep Dive
- `Intel/Eventide/Tile/KillerS1/` — KillerS1 — Eventide Deep Dive
- `Intel/Eventide/Tile/Klangkerne/` — Klangkerne — Eventide Deep Dive
- `Intel/Eventide/Tile/LPNPU/` — LPNPU — Eventide Deep Dive
- `Intel/Eventide/Tile/MFX/` — MFX — Eventide Deep Dive
- `Intel/Eventide/Tile/PSM/` — PSM — Eventide Deep Dive
- `Intel/Eventide/Tile/ZAM/` — ZAM — Eventide Deep Dive

### Technologies (3)
- `Intel/Eventide/Technology/AcoustX/` — AcoustX — Open Acoustic Ray-Tracing Specification
- `Intel/Eventide/Technology/Sonoral/` — Sonoral™ — Eventide Deep Dive
- `Intel/Eventide/Technology/ThreadDirector/` — Thread Director — Eventide Deep Dive

### Families (6)
- `Intel/Eventide/Family/Atom500/` — Atom 500 — Eventide Family Overview
- `Intel/Eventide/Family/AtomUltra500/` — Atom Ultra 500 — Eventide Family Overview
- `Intel/Eventide/Family/Core500/` — Core 500 — Eventide Family Overview
- `Intel/Eventide/Family/CoreI500/` — Core i500 — Eventide Family Overview
- `Intel/Eventide/Family/CoreUltra500/` — Core Ultra 500 — Eventide Family Overview
- `Intel/Eventide/Family/CoreXeon500/` — Core Xeon 500 — Eventide Family Overview

### SKUs (107 pages, plus `SKU/skus.json` data file)
Path pattern: `Intel/Eventide/SKU/<L><tier>-5<tier><n><suffix>/`, where L = family letter, tier = 3/5/7/9 and the model number is 5 + tier + a running digit (e.g. `U7-575HX`, `X9-599HKX`). Page title: "Intel® <family> <tier> <model><suffix> Processor — Eventide Deep Dive".

| Letter | Family | Count | Tiers | Suffixes |
|---|---|---|---|---|
| A | Atom 500 (Intel® Atom™ N) | 24 | 3, 5, 7, 9 | U, V, UL, VL, UXL, VXL |
| C | Core 500 (Intel® Core™ N) | 12 | 3, 5, 7, 9 | H, U, V |
| I | Core i500 (Intel® Core™ iN) | 20 | 3, 5, 7, 9 | F, H, T, HK, HX |
| P | Atom Ultra 500 (Intel® Atom™ Ultra N) | 25 | 3, 5, 7, 9 | H, DX, HF, HL, DXL, HXL, DXXL |
| U | Core Ultra 500 (Intel® Core™ Ultra N) | 20 | 3, 5, 7, 9 | H, U, V, HK, HX |
| X | Core Xeon 500 (Intel® Core™ Xeon® N) | 6 | 7, 9 | HK, HX, HKX |

- A: A3-533U, A3-534V, A3-535UL, A3-536UXL, A3-537VL, A3-538VXL, A5-553U, A5-554V, A5-555UL, A5-556UXL, A5-557VL, A5-558VXL, A7-573U, A7-574V, A7-575UL, A7-576UXL, A7-577VL, A7-578VXL, A9-593U, A9-594V, A9-595UL, A9-596UXL, A9-597VL, A9-598VXL
- C: C3-533U, C3-534H, C3-535V, C5-553U, C5-554H, C5-555V, C7-573U, C7-574H, C7-575V, C9-593U, C9-594H, C9-595V
- I: I3-533H, I3-534HX, I3-535HK, I3-536F, I3-537T, I5-553H, I5-554HX, I5-555HK, I5-556F, I5-557T, I7-573H, I7-574HX, I7-575HK, I7-576F, I7-577T, I9-593H, I9-594HX, I9-595HK, I9-596F, I9-597T
- P: P3-533H, P3-534DX, P3-535HL, P3-536HXL, P3-537DXL, P3-538DXXL, P5-553H, P5-554DX, P5-555HL, P5-556HXL, P5-557DXL, P5-558DXXL, P7-573H, P7-574DX, P7-575HL, P7-576HXL, P7-577DXL, P7-578DXXL, P9-593H, P9-594DX, P9-595HL, P9-596HXL, P9-597DXL, P9-598DXXL, P9-599HF
- U: U3-533U, U3-534H, U3-535HX, U3-536HK, U3-537V, U5-553U, U5-554H, U5-555HX, U5-556HK, U5-557V, U7-573U, U7-574H, U7-575HX, U7-576HK, U7-577V, U9-593U, U9-594H, U9-595HX, U9-596HK, U9-597V
- X: X7-577HX, X7-578HK, X7-579HKX, X9-597HX, X9-598HK, X9-599HKX

Other folders: `Intel/Eventide/Media/` (NewGenLogo.svg, MustangLogo.svg, MustangOutline.svg) and `Intel/Eventide/assets/` (spec-engine.js/.css, tile-sizes.js, tile-catalog.js, logos/ for the six families). No pages.

## 3. Section headings per subpage

### CPU cores

#### `Intel/Eventide/CPU/Darkmont/`
Title: Darkmont — Eventide Deep Dive

- **DARKMONT — LOW POWER EFFICIENCY**  _(LOW POWER ISLAND · INTEL 06E · LPE CORE)_
- **The Core That Never Sleeps**  _(PART 1 — THE ALWAYS-ON PHILOSOPHY)_
  - SUB-WATT OPERATION
- **The Always-On Workload Map**  _(PART 2 — WHAT DARKMONT HANDLES)_
- **Rebinned for Minimum Power**  _(PART 3 — PIPELINE ARCHITECTURE & POWER STATES)_
- **Darkmont in Context**  _(PART 4 — COMPARISON, CACHE HIERARCHY & GEN-ON-GEN)_
  - LPNPU CO-PILOT INTEGRATION
- **Efficiency by Design**  _(PART 5 — ARCHITECTURAL FEATURES)_

#### `Intel/Eventide/CPU/LunarEclipse/`
Title: Lunar Eclipse — Eventide Deep Dive

- **LUNAR ECLIPSE**  _(LOW POWER ISLAND · INTEL 06E · UHE CORE · ARCHITECTURE DEEP DIVE)_
- **The LP Island Is First Choice, Not Fallback**  _(DESIGN PHILOSOPHY · EFFICIENCY-FIRST SCHEDULING)_
  - The Lunar Lake Principle — Carried Forward
- **6-Wide Balance: Speed Without Waste**  _(PIPELINE ARCHITECTURE · 6-WIDE, EFFICIENCY-BIASED)_
- **P-Core Performance at E-Core Power**  _(PERFORMANCE-PER-WATT CURVE · THE DEFINING CHART)_
- **Full System Cache Access**  _(CACHE HIERARCHY · LP ISLAND TO KACHE KORE™)_
  - Kache Kore™ Integration Note
- **Efficiency Is an Architecture, Not a Compromise**  _(ARCHITECTURAL HIGHLIGHTS · WHAT MAKES THE UHE DIFFERENT)_

#### `Intel/Eventide/CPU/SolarEclipse/`
Title: Solar Eclipse — Eventide Deep Dive

- **SOLAR ECLIPSE**  _(COMPUTE TILE · INTEL 04A · UHP CORE · ARCHITECTURE DEEP DIVE)_
- **The Case for Width and Speed**  _(DESIGN PHILOSOPHY · WHY FREQUENCY OVER IPC DENSITY)_
- **The 8-Wide Machine**  _(PIPELINE ARCHITECTURE · FRONT-END TO RETIRE)_
- **Feed the Front-End**  _(CACHE HIERARCHY · L0 THROUGH BLLC)_
- **Class 1 — Frequency-Bound Dispatch**  _(HARDWARE THREAD DIRECTOR · DISPATCH CLASSIFICATION)_
- **V8 HyperBOOST 10 GHz. All 8.**  _(CPU BOOST TECHNOLOGY · INTEL 04A)_

#### `Intel/Eventide/CPU/SunsetCove/`
Title: Sunset Cove — Eventide Deep Dive

- **SUNSET COVE**  _(COMPUTE TILE · INTEL 04A · DP CORE · ARCHITECTURE DEEP DIVE)_
- **The IPC Workhorse**  _(DESIGN PHILOSOPHY · IPC AND THREAD DENSITY OVER FREQUENCY)_
- **P-SMT Returns — Zero Port Contention**  _(P-SMT · HYPER-THREADING REINVENTED)_
  - Why Intel Removed SMT — And Why It's Back
- **10-Wide Decode, 720-Entry ROB**  _(PIPELINE ARCHITECTURE · THE DEEPEST OOO WINDOW IN THE LINEUP)_
- _CACHE HIERARCHY · SUNSET COVE_
- **Where IPC Is Everything**  _(WORKLOAD SCENARIOS · WHERE DP DOMINATES)_

#### `Intel/Eventide/CPU/Venusmont/`
Title: Venusmont — Eventide Deep Dive

- **VENUS MONT**  _(COMPUTE TILE · INTEL 04A · SPE CORE · ARCHITECTURE DEEP DIVE)_
- **The Server Farm in Your Chassis**  _(DESIGN PHILOSOPHY · DENSITY AS A SUPERPOWER)_
- **Same Area. 9× Cores.**  _(DIE AREA COMPARISON · 9× DENSITY VISUALIZED)_
- **Narrow. Dense. Massively Parallel.**  _(PIPELINE ARCHITECTURE · 4-WIDE, AREA-OPTIMIZED)_
- _GEN-ON-GEN · VS PANTHER LAKE E-CORE_
- _KEY FEATURES_

### GPUs

#### `Intel/Eventide/GPU/2DKanvas/`
Title: 2D Kanvas — Eventide Deep Dive

- **2D KANVAS RENDERER**  _(ANCILLARY TILE · INTEL 14A-E · 2DKR · ARCHITECTURE DEEP DIVE)_
- **<0.3ms**
- **WHY DEDICATED 2D SILICON**  _(DESIGN PHILOSOPHY · SEPARATION OF CONCERNS)_
- **THE SCANLINE MACHINE**  _(PIPELINE ARCHITECTURE · MODERNISED BLITTER ENGINE)_
- **INVISIBLE POWER**  _(POWER EFFICIENCY · DESKTOP WITHOUT COST)_
- **TWO PIPELINES, ZERO CONTENTION**  _(API ROUTING · GAME HEADER SPLIT)_

#### `Intel/Eventide/GPU/Druid/`
Title: Druid — Eventide Deep Dive

- **Efficiency, redefined.**  _(ARC DRUID · XE4E TECHNOLOGY SHOWCASE)_
- **Xe4E Core**  _(SHADER ARCHITECTURE · XE4 EFFICIENCY VARIANT)_
- **XMX4E**  _(AI MATRIX ACCELERATION · GENERATION 4E)_
- **RTU4**  _(RAY TRACING · GENERATION 4)_
- **Intel 06E**  _(PROCESS NODE · EFFICIENCY BREAKTHROUGH)_
- **Same tier. Different silicon categories.**  _(DRUID D390 · EFFICIENCY-TIER CROSS-REFERENCE)_
- **Where each part spends its watts.**  _(PERF-PER-WATT CURVE)_

#### `Intel/Eventide/GPU/Elementalist/`
Title: Elementalist — Eventide Deep Dive

- **ELEMENTALIST Xe5**
- **Xe5 Core**  _(SHADER ARCHITECTURE · GENERATION 5)_
- **5× per tile is no longer an assertion.**  _(XE5 RASTER · THE ARCHITECTURE BEHIND THE NUMBER)_
- **Kachelraster Engine**  _(TILE-BASED BINNING RASTERIZER)_
- **Feingeometrie Engine**  _(MESH / TASK SHADERS · VIRTUALIZED GEOMETRY)_
- **Four more multipliers.**  _(SHADING, TEXTURE & DISPATCH EFFICIENCY)_
  - VRS 3.0
  - Sampler Feedback Streaming
  - XeAVX-2048 · Raster Path
  - XeAPO
- **Where the 5× comes from.**  _(RASTER COMPOUNDING)_
- **XMX5**  _(AI MATRIX ACCELERATION · GENERATION 5)_
- **RTU5**  _(RAY TRACING · GENERATION 5)_
- **Traversal stays on RTU5. The rest runs on dedicated silicon.**  _(RTU5 · BVH OFFLOAD PIPELINE)_
  - Kache Kore Prune Array
  - Persistent Hierarchy Residency
  - Photonic Ray Mesh
- **Closed-form math, moved to dedicated silicon.**  _(FIXED-RESOLVER ADDITIONS)_
  - Free Motion Vectors
  - SH Probe Resolver
  - Silhouette Fixed Resolver
  - GI-Proxy Decimated BLAS
- **Unified Memory**  _(MEMORY ARCHITECTURE · KACHE KORE + ZAM)_
- **Two new tiers. Two bumps.**  _(GPU CACHE HIERARCHY)_
- **Intel 04A + FOveros 2.0**  _(PROCESS NODE · MULTI-TILE PHOTONIC FABRIC)_
- **E1080 ×4, to scale.**  _(ELEMENTALIST · CROSS-REFERENCE)_
- **A real-time GPU, next to an offline accelerator.**  _(CROSS-REFERENCE · BOLT ZEUS)_

### Tiles

#### `Intel/Eventide/Tile/BionzXR/`
Title: BionzXR — Eventide Deep Dive

- **Camera-Grade. Codec-Complete.**  _(MEDIA ENGINE · QUICKSYNC BIONZXR · INTEL × SONY · INTEL 06E)_
- **BionzXR Heritage**
- **QuickSync Reimagined**
- **Codec Support Matrix**
- **Sony Camera Integration**
- **VRV1 & VRV2: Latency-Optimized Codecs**
  - VRV1
  - VRV2
- **Power & Process Technology**
- **Intel 06E**
- **42 mm²**
- **Core Use Cases**
  - Cinema Capture & Edit
  - Live Streaming
  - VR Content Creation
  - Professional Photography Tethering

#### `Intel/Eventide/Tile/Display/`
Title: Display — Eventide Deep Dive

- **One Controller. Six Displays. No Limits.**  _(UNIFIED DISPLAY ENGINE · INTEL 14A-E)_
- **16K@1200Hz**
- **The No-MUX Architecture**
- **Architecture Diagram**
- **Real-World Examples**
- **iDP 1.0: Intel Display Protocol Evolution**
- **The 16K Math**
- **Target Devices: Sony XCDLED & Future Micro-LED**
- **Output Interfaces: Specification Comparison**
- **96-Bit Color: RGB + MCY Spectral Correction**
- **Why MCY Matters for Micro-LED**
- **HDR & Variable Refresh Rate**
- **Use Cases & Real-World Scenarios**
  - Multi-Monitor Workstation
  - 16K Micro-LED Display
  - VR Headset Output
  - Content Creation Studio

#### `Intel/Eventide/Tile/GNA/`
Title: GNA — Eventide Deep Dive

- **The Engine That Never Sleeps**  _(AUDIO INTELLIGENCE · GNA 5.0 · INTEL 14A-E)_
- **What Is GNA?**
- **The Klangkerne Pipeline**
- **Specifications & Compatibility**
- **Always-On Audio AI in Action**
- **Neural Noise Cancellation**
- **Wake-Word Detection**
- **Speaker ID & Separation**
- **Acoustic Context Awareness**

#### `Intel/Eventide/Tile/HNPU/`
Title: HNPU — Eventide Deep Dive

- **256 TOPS. On the World's Most Advanced Node.**  _(AI COMPUTE · HNPU · INTEL 04A)_
- **Tile-Array NPU Architecture**
- **Precision Modes & Effective Throughput**
- **HNPU × XeSS 5.0 Pipeline**
- **Hardware Thread Director: Escalation Model**
- **Primary Use Cases**
  - On-Device LLM Inference
  - XeSS 5.0 Real-Time Upscaling
  - Background Diffusion & Generative AI
  - Real-Time Transcription & Translation
- **Generation-on-Generation: vs Lunar Lake NPU 4.0**

#### `Intel/Eventide/Tile/IO/`
Title: IO — Eventide Deep Dive

- **Every Wire. Every Protocol. One Tile.**  _(I/O CONTROLLER · INTEL 14A-E)_
- **Thunderbolt 6: The Next-Gen Fabric**
- **THUNDERBOLT 5**
- **THUNDERBOLT 6**
- **PCIe 6.0: The Backbone**
- **Intel Need Technologies: QoS by Design**
- **Full Interface Specifications**
- **Security & DMA Protection**
- **INTEL VT-D & IOMMU**
- **Real-World Use Cases**

#### `Intel/Eventide/Tile/IPU/`
Title: IPU — Eventide Deep Dive

- **201 Megapixels. Zero Compromise.**  _(IMAGE PROCESSING UNIT · IPU 8.2 · INTEL × SONY · INTEL 14A-E)_
- **Thunderbolt 5**
- **AI-Assisted**
- **RAW ISP Pipeline Architecture**
- **Sony Native Integration & Thunderbolt 5**
  - Native USB-C Tunneling
  - Sub-100ms End-to-End
  - Beyond USB3 Capture Cards
  - α7 IV Series & Beyond
- **LPNPU Scene Classification & Adaptive ISP**
  - AI-assisted imaging: real-time scene understanding optimizes ISP parameters on the fly.
  - Subject & Lighting Detection
  - Per-Scene Denoising
  - Blur Risk Assessment
  - Automatic Color Correction
- **Technical Specifications**
- **Primary Use Cases**
  - Optimized workflows for photography, videography, and machine vision.
  - Professional Photography
  - Video Production & Monitoring
  - Machine Vision & Scientific Imaging

#### `Intel/Eventide/Tile/KillerS1/`
Title: KillerS1 — Eventide Deep Dive

- **Eight Bands. One Intelligence.**  _(WIRELESS · KILLER SIGNALBOOST S1 · INTEL × OPPO · INTEL 14A-E)_
- **<30ms**
  - Intel Killer × OPPO SignalBoost
  - Intel Killer: Gaming Network Intelligence
  - OPPO SignalBoost: Hardware Signal Excellence
  - WiFi 7 (802.11be) & Multi-Link Operation
  - Why MLO Matters for Gaming
  - Bluetooth Core 6.2: A New Era of Low-Latency Wireless Gaming
  - Bluetooth Core 6.2 Specifications vs. 5.4
  - Dual-Mode WiFi 7 + Bluetooth 6.2 Coexistence
  - Gaming-Optimized Bluetooth Latency
  - Coexistence & Interference Avoidance Architecture
  - Audio Codec Support & Quality Tiers
  - Bluetooth 6.2 Mesh for Multi-Device Scenarios
  - Dual-Chip Configuration: Eventide Standard vs. X500 Class
  - Intel SONAR: WiFi Signal as Presence Radar
  - Passive Radar via WiFi Doppler Shift
  - 5G Integration: Sub-6 & mmWave Dual-Mode
  - Killer Intelligence Center: Software Control
  - Complete Specifications Reference
  - Optimized Use Cases

#### `Intel/Eventide/Tile/Klangkerne/`
Title: Klangkerne — Eventide Deep Dive

- **Klangkerne™**  _(AUDIO ENGINE · INTEL × BANG & OLUFSEN · INTEL 14A-E + 04A)_
- **Ray traced. In silicon.**
- **7.2 mm²**
- **One tile. Two dies. Four power domains.**  _(ARCHITECTURE OVERVIEW)_
- **The shortest distance between app and ear.**  _(SIGNAL PATH)_
- **Legacy PC Audio**
- **Klangkerne Direct Path**
- **Copenhagen tuning. Silicon fidelity.**  _(BANG & OLUFSEN'S CONTRIBUTION)_
- **Rays above. Waves below.**  _(TIEFTON — MODAL CORRECTION)_
- **2.1 million triangles in. 8,400 out.**  _(ACOUSTIC ASSET PIPELINE)_
- **Dolby Atmos & DTS:X. Rendered, not routed.**  _(SPATIAL FORMATS)_
- **The field is computed. Hallraum makes it true.**  _(HALLRAUM — OUTPUT FIDELITY STAGE)_
- **Hardware-direct. By design.**  _(SONICA™ AUDIO INTERFACE)_
- **Four ways to trace a room. One draws 118 milliwatts.**  _(MEASURED)_
- **Zero watts. By absence.**
- **6.5 milliseconds, accounted for.**  _(LATENCY BUDGET)_
- **Two deep dives from here.**  _(GO DEEPER)_
- _INTEL TECHNOLOGY · SONORAL™_
  - The SoRT microarchitecture
- _OPEN SPECIFICATION · ACOUSTX_
  - The API the industry can keep
- **Every number justified.**  _(FULL SPECIFICATIONS)_
- **Where it matters.**  _(DESIGNED FOR)_

#### `Intel/Eventide/Tile/LPNPU/`
Title: LPNPU — Eventide Deep Dive

- **88 TOPS. Under One and a Half Watts.**  _(ALWAYS-ON INTELLIGENCE · LPNPU · INTEL 06E)_
- **Three Foundational Roles**
- **Always-On Inference**
- **Hardware Thread Director Co-Pilot**
- **System Intelligence Layer**
- **Wake-on-Voice Execution Stack**
- **WiFi SONAR: Presence Sensing**
- **Doppler-Shift Presence Detection**
  - SONAR Specifications
- **Power Advantage vs. CPU Inference**
- **Primary Use Cases**
  - Wake-on-Voice
  - SONAR Presence
  - Predictive App Dispatch
  - Background Noise Suppression

#### `Intel/Eventide/Tile/MFX/`
Title: MFX — Eventide Deep Dive

- **Streaming Without the Tax.**  _(LP MEDIA ENGINE · MFX QUICKSYNC · INTEL 14A-E)_
- **AV2**
- **Decode-First**
- **Architecture**
- **Decode Codec Support**
- **Power Efficiency Comparison**
- **Key Use Cases**
- **Streaming Playback**
- **Video Calls**
- **Background Processing**

#### `Intel/Eventide/Tile/PSM/`
Title: PSM — Eventide Deep Dive

- **Security Beneath the Software**  _(PLATFORM SECURITY & MANAGEMENT · PSM TILE · INTEL 14A-E)_
- **Dual**
- **TPM 2.1**
- **CSME 2.0**
- **vPro®**
- **Dual Root of Trust Architecture**
  - EGP Path (Alloy OS)
  - Pluton Path (Windows)
- **Eventide Guardian Protocol (EGP)**
  - INTEL-DEVELOPED SILICON ROOT OF TRUST
- **Core Functions**
  - On-Tile Key Vault
  - Secure Boot Chain
  - Per-App Attestation
  - Anti-Rollback
  - Measurement Cache
  - Attestation Binding
- **Microsoft Pluton 2.1**
  - HARDWARE TPM 2.1 FOR WINDOWS ECOSYSTEMS
- **Key Capabilities**
- **Intel Converged Security & Management Engine (CSME 2.0)**
  - OUT-OF-BAND MANAGEMENT & HARDWARE DRM
- **Core Functions**
  - Active Management Technology (AMT)
  - Hardware DRM Root
  - Secure Firmware Loading
  - CSME Power Domain
- **Intel vPro & Threat Detection Technology (TDT)**
  - XEON 500 VPRO CERTIFICATION & AI-ASSISTED THREAT DETECTION
- **Threat Detection Technology (TDT)**
- **Detection Coverage**
- **vPro Platform Requirements**
- **Additional Security Features**
  - Intel Boot Guard
  - Intel CET (Control-Flow Enforcement)
  - Intel Key Locker
  - VT-d (IOMMU)
  - Intel SGX-NG (Next-Gen)
  - NIST SP800-193 FPR
- **PSM Tile Specification**
- **Key Use Cases**
  - Enterprise Fleet Management
  - Hardware-Attested AI Inference
  - Secure Content Pipeline (DRM)

#### `Intel/Eventide/Tile/ZAM/`
Title: ZAM — Eventide Deep Dive

- **Z-ANGLE MEMORY**  _(MEMORY ARCHITECTURE · INTEL Z-ANGLE MEMORY · DEEP DIVE)_
- **Z-Angle Memory**
- **Memory Controller Tile**
- **DDR6 / LPDDR6X**
- **Unified Memory**
- **DirectStorage 2.0**

### Technologies

#### `Intel/Eventide/Technology/AcoustX/`
Title: AcoustX — Open Acoustic Ray-Tracing Specification

- **AcoustX**
- **Two headers. One contract.**
- **The same engine sound, both ways.**
- **Recompile first. Believe later.**
- **Recompile against compat.h**
- **Ship it**
- **Adopt listener.h per feature**
- **Full native**
- **Compat vs. native, measured.**

#### `Intel/Eventide/Technology/Sonoral/`
Title: Sonoral™ — Eventide Deep Dive

- **Sonoral™**  _(INTEL TECHNOLOGY · ACOUSTIC COMPUTE)_
- **96M ray-steps/s**
- **Five blocks. One deadline.**  _(SORT MICROARCHITECTURE)_
- **Seven resolvers. Zero shaders.**  _(FIXED RESOLVER ROSTER)_
- **Distance Attenuation**
- **Doppler**
- **Material Coefficient Fetch**
- **UTD Edge Diffraction**
- **Woodworth ITD / Head-Shadow ILD**
- **Source Directivity**
- **Ambisonic / HOA Encode**
- **One cache. One exception.**  _(MEMORY HIERARCHY)_
- **The full table, on the record.**  _(DEEP BENCHMARKS)_
- **What it can't do. Written down.**  _(DESIGN DEBTS)_
- **Geometric acoustics fails below ~200 Hz**
- **The acoustic BLAS is a bake-time cost**
- **The HRTF individualization ceiling**

#### `Intel/Eventide/Technology/ThreadDirector/`
Title: Thread Director — Eventide Deep Dive

- **Intelligence That Never Waits.**  _(DEDICATED SCHEDULER SILICON · HARDWARE THREAD DIRECTOR · AFFINITY™)_
- **<100ns**
- **A Scheduler Tick Is An Eternity.**  _(THE PROBLEM WITH SOFTWARE)_
- **Five Core Classes. One Unified Intelligence.**  _(5-CLASS HETEROGENEOUS ARCHITECTURE)_
- **UHP · Solar Eclipse**
- **DP · Sunset Cove**
- **SPE · Venusmont**
- **UHE · Lunar Eclipse**
- **LPE · Darkmont**
- **A Sixth Class. MESH/BVH.**  _(SIXTH THREAD CLASS · GPU-COUPLED RT / BVH DISPATCH)_
- **Top-Tree Rebuild / Resort**
- **Leaf-Level Bounding-Box Refit**
- **Per-Title Tuning, Now On The GPU.**  _(GPU EXTENSION OF INTEL APO · DYNAMIC TUNING TECHNOLOGY)_
- **Hardware Arbitration Architecture**  _(SILICON PLACEMENT)_
- **Hardware Scheduling Pipeline**  _(CONTINUOUS DECISION LOOP)_
  - Thread Classification
  - LPNPU / GNA Prediction
  - Thermal, Power & AFFINITY Check
  - Core Selection & Dispatch
  - Observe, Learn, Migrate
- **Prediction, Not Reaction.**  _(SEEING THE FUTURE)_
  - Frame Classification
  - Hint & History Learning
  - Flow Analysis
  - Budget Awareness
- **LPNPU Co-Pilot Mode**  _(AI-ASSISTED DISPATCH)_
- **Why a scheduler needs an NPU**
- **Co-Pilot Benefits**
- **One Chip. Every Identity.**  _(SYSTEM AFFINITY™ · HARDWARE-ENFORCED POWER IDENTITY)_
- **Three Power Contexts. Three Profile Sets.**
  - ON BATTERY
  - ON ADAPTER
  - IN THE DOCK
- **The 4,000× Envelope — Same Physical Silicon**
- **Not A Throttle. A Philosophy.**
- **A Day In The Life · Core™ Xeon® 9 599HKX**
- **Hardware vs. Software Scheduling**  _(SILICON VS SOFTWARE)_
- **Performance Benefits**  _(MEASURED IMPACT)_
- **<100ns**
- **Core Capabilities**  _(FEATURE MATRIX)_
  - 5-Class Core Arbitration
  - AFFINITY™ Enforcement
  - Thermal Budget Management
  - V8 HyperBOOST Sequencing
  - GPU/NPU Escalation
  - Tile Sleep / Wake Orchestration
  - System Quiescence
  - Performance Telemetry
- **Technical Specifications**  _(DATA SHEET)_

### Families

#### `Intel/Eventide/Family/Atom500/`
Title: Atom 500 — Eventide Family Overview

- **Eventide, rescaled for your pocket.**  _(PRODUCT FAMILY · PHONE · MAINSTREAM)_
- _TILE COMPOSITION_
- _BUILT FROM_

#### `Intel/Eventide/Family/AtomUltra500/`
Title: Atom Ultra 500 — Eventide Family Overview

- **Two radios. One phone.**  _(PRODUCT FAMILY · PHONE · FLAGSHIP)_
- _TILE COMPOSITION_
- _BUILT FROM_

#### `Intel/Eventide/Family/Core500/`
Title: Core 500 — Eventide Family Overview

- **Fanless by design. Nothing to spare.**  _(PRODUCT FAMILY · ESSENTIAL / MAINSTREAM)_
- _TILE COMPOSITION_
- _BUILT FROM_

#### `Intel/Eventide/Family/CoreI500/`
Title: Core i500 — Eventide Family Overview

- **The classic tier. No LP complexity.**  _(PRODUCT FAMILY · MID TO ENTHUSIAST)_
- **UHP+DP**
- **DDR6**
- _TILE COMPOSITION_
- _BUILT FROM_

#### `Intel/Eventide/Family/CoreUltra500/`
Title: Core Ultra 500 — Eventide Family Overview

- **The everyday Eventide flagship.**  _(PRODUCT FAMILY · HIGH TO ENTHUSIAST)_
- _TILE COMPOSITION_
- _BUILT FROM_

#### `Intel/Eventide/Family/CoreXeon500/`
Title: Core Xeon 500 — Eventide Family Overview

- **No compromise. Mobile supercomputer.**  _(PRODUCT FAMILY · X500 · ULTIMATE)_
- _TILE COMPOSITION_
- _BUILT FROM_

### SKU template (one sample per family; all SKUs share the spec-engine layout)

#### `Intel/Eventide/SKU/A9-598VXL/`
Title: Intel® Atom™ 9 598VXL Processor — Eventide Deep Dive

- **Intel® Atom™ 9 598VXL Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _LP ISLAND TILE_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — LPNPU_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

#### `Intel/Eventide/SKU/C9-595V/`
Title: Intel® Core™ 9 595V Processor — Eventide Deep Dive

- **Intel® Core™ 9 595V Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- **~8 MB + 3 GB**
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _LP ISLAND TILE_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — HNPU_
- _AI — LPNPU_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

#### `Intel/Eventide/SKU/I9-597T/`
Title: Intel® Core™ i9 597T Processor — Eventide Deep Dive

- **Intel® Core™ i9 597T Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- **~12 MB + 4 GB**
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _COMPUTE TILE — SOLAR ECLIPSE + SUNSET COVE + VENUSMONT_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

#### `Intel/Eventide/SKU/P9-599HF/`
Title: Intel® Atom™ Ultra 9 599HF Processor — Eventide Deep Dive

- **Intel® Atom™ Ultra 9 599HF Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _LP ISLAND TILE_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — LPNPU_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

#### `Intel/Eventide/SKU/U9-597V/`
Title: Intel® Core™ Ultra 9 597V Processor — Eventide Deep Dive

- **Intel® Core™ Ultra 9 597V Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- **~20 MB + 4 GB**
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _COMPUTE TILE — SOLAR ECLIPSE + SUNSET COVE + VENUSMONT_
- _LP ISLAND TILE_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — HNPU_
- _AI — LPNPU_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

#### `Intel/Eventide/SKU/X9-599HKX/`
Title: Intel® Core™ Xeon® 9 599HKX Processor — Eventide Deep Dive

- **Intel® Core™ Xeon® 9 599HKX Processor**  _(INTEL CORPORATION · EVENTIDE ARCHITECTURE · 2028)_
- **~56 MB + 4 GB**
- _ESSENTIALS_
- _SUPPLEMENTAL INFORMATION_
- _CPU SPECIFICATIONS_
- _COMPUTE TILE — SOLAR ECLIPSE + SUNSET COVE + VENUSMONT_
- _LP ISLAND TILE_
- _CACHE SPECIFICATIONS_
- _MEMORY SPECIFICATIONS_
- _GRAPHICS — ELEMENTALIST GPU TILE_
- _GRAPHICS — ARC DRUID (LP)_
- _GRAPHICS — 2DKANVAS (2D)_
- _DISPLAY ENGINE_
- _AI — HNPU_
- _AI — LPNPU_
- _AI — GNA (AUDIO NPU)_
- _AUDIO — KLANGKERNE_
- _AUDIO — SORT (SOUND RAY TRACING)_
- _AUDIO — SONORAL™ & ACOUSTX™ PLATFORM_
- _MEDIA & IMAGING_
- _EXPANSION OPTIONS_
- _WIRELESS & CONNECTIVITY_
- _SECURITY & MANAGEABILITY_
- _ADVANCED TECHNOLOGIES_
- _PACKAGE SPECIFICATIONS_
- _POWER & AFFINITY™_

## 4. Intel pages outside Eventide

None. `Intel/` contains only `Eventide/`. Other site pages that mention Intel in their text (e.g. home page, Sony/ILCE-0, Sony/XCD-LED, Sony/CRT-VR, Aerospace/STARSCRAMMER, BangOlufsen/wH105) are not Intel pages. The Intel graphics driver V2 page is planned (see FUTURE-V2-PAGES.md) but does not exist in the repo yet.
