# Eventide hub + families: V1 audit (verbatim)

Status: AUDIT, Dec 18 2026. Not merged (coordinator: "don't merge"). Every V2 proposal in the hub and families docs is **REJECTED** (Francis, Dec 18, 11:03 UTC). This file only records what V1 says and where the V2 work missed it. It proposes nothing.

## 1. Sources and method

- V1 is read from `origin/main`, never from v2-docs. Pages:
  - Hub: `Intel/Eventide/index.html`.
  - Six family pages: `Intel/Eventide/Family/{Atom500,AtomUltra500,Core500,CoreI500,CoreUltra500,CoreXeon500}/index.html`.
  - 107 SKU pages: `Intel/Eventide/SKU/*/index.html`.
- `v1-audit/extract_v1.py` writes each page's visible text, with scripts and styles removed:
  - `v1-hub-visible.txt` (1,789 lines), cited as **hub L&lt;n&gt;**.
  - `v1-family-*.txt`, cited as **F-&lt;family&gt; L&lt;n&gt;**.
  - `v1-sku-fields.json` (one SKU per line, every labelled field), cited as **SKU &lt;model&gt;**.
- Sections 2 to 4 are verbatim: quoted text is copied, never reworded. Sections 5 to 7 are this thread's findings, and each one points back to a quote.
- Precedence (Francis, Dec 18): where the pages conflict, the V1 **family page wins over the SKU pages**. The hub family cards were read alongside the family pages, and conflicts between them are listed in section 6.
- Partner lineage is quoted where V1 states it: Lightmatter, Sony, Bang & Olufsen, OPPO/BBK, Ford Mustang and Microsoft Pluton.

## 2. V1 hub, verbatim (`Intel/Eventide/index.html`)

Line numbers are lines of [v1-audit/v1-hub-visible.txt](v1-audit/v1-hub-visible.txt), the page's visible text (scripts and styles removed), made by `v1-audit/extract_v1.py`. Lines that hold only chart axis ticks or decorative hex dumps are left out; nothing else is reworded.

### Hub: Identity and banner

> L2: Intel® Core™ Architecture · Generation Eventide · 2028
> L4: Core Ultra 500 / Xeon 500 Series
> L5: The most architecturally ambitious APU Intel has ever built. Eventide doesn't iterate — it redefines the
> L6: boundary between compute, graphics, AI, signal processing, and power at the process node level.
> L7: A spiritual successor to Lunar Lake's efficiency ethos and Panther Lake's performance ambition,
> L8: Eventide collapses six specialized silicon eras into a single, vertically integrated package.
> L9: Intel 04A · 0.4nm
> L10: Intel 06E · 0.6nm
> L11: Intel 14A-E
> L12: FOveros 2.0 Photonic
> L13: V8 HyperBOOST
> L14: Arc Elementalist Xe5
> L15: 256 TOPS NPU
> L16: World-First AV2 Encode

### Hub: Process nodes (Silicon Foundation)

> L47: Four process nodes.
> L48: One package.
> L49: Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a
> L50: photonic tile interconnect simultaneously. Every tile is assigned its optimal manufacturing process —
> L51: delivering performance, efficiency, and cost advantages that no monolithic design could achieve.
> L52: Intel 04A
> L53: Half-Nanometer Performance Node
> L54: The most advanced transistor node Intel has ever mass-produced
> L56: 0.4nm-class GAA w/ GaNSi gate material
> L58: Gate-All-Around nanosheet, 4-stack
> L60: Thermal conductivity 3× Si, near-zero tunnelling at sub-0.5nm
> L62: Ruthenium local interconnect, MoSi² contact
> L64: PowerVia 2.0 backside PDN + Hybrid Bonding
> L66: Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond
> L68: 0.35V min operating; sub-threshold Vt control ±2mV
> L70: GaNSi substrate lateral thermal spreading; peak 850 W/m·K
> L72: Compute, Kache Kore™, iGPU (Arc E1080), HNPU
> L74: Perf/mm² vs 14A
> L76: Active power vs 14A
> L78: Max clock headroom
> L79: Intel 06E
> L80: Efficiency-First Node
> L81: Ground-up design for Performance Per Watt, not raw clocks
> L83: 0.6nm-class FinFlex GAA, efficiency-biased Vt
> L85: IPC and PPW maximized; frequency ceiling deliberately soft-capped
> L87: Ultra-low standby leakage: <0.3nA/µm gate leakage
> L89: Multi-Vt adaptive body biasing; resonant clock mesh
> L91: PowerVia 1.5 backside PDN; granular per-cluster DVFS
> L93: Clockgate + power gate in <1ns; sub-µW idle per cluster
> L95: +22% IPC uplift vs 14A at same frequency
> L97: Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU
> L99: PPW vs Intel 14A
> L101: Idle leakage vs 14A
> L103: IPC vs 14A node
> L104: Intel 14A-E
> L105: Extended Mature Node
> L106: Battle-proven 14A for cost-optimal, reliable ancillary tiles
> L108: 14A architecture, extended yield variant (14A-E)
> L110: 3rd-gen RibbonFET with Backside Power Delivery
> L112: Wider design rules for higher yield; SRAMs optimized for density
> L114: Most cost-efficient node on package; reduces BOM on non-critical tiles
> L116: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic
> L122: Tile yield rate

### Hub: FOveros 2.0 (Intel × Lightmatter)

> L123: FOveros 2.0
> L124: FiberOptic-VEROS Photonic Interconnect
> L125: World-first photonic tile interconnect in a consumer package
> L126: Co-developed with
> L127: Lightmatter USA (photonic interconnect IP)
> L129: Silicon photonic waveguides; on-package optical mesh
> L131: Up to 448 Tbps aggregate photonic bandwidth
> L133: ~70% lower tile-to-tile signaling latency vs Foveros 1.0 copper
> L135: ~0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth
> L137: PAM-8 silicon photonic ring modulators; 1310nm wavelength
> L139: Hybrid copper+photonic; copper used for low-latency control paths
> L141: Enables 4× E1080 tiles to present as single render device via hardware arbitration
> L155: FOveros 2.0 —
> L156: FiberOptic-VEROS
> L157: — is the result of a deep engineering collaboration between Intel and
> L158: Lightmatter USA
> L159: , the photonic interconnect IP company.
> L160: Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper.
> L161: Light replaces wire. The result: 448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain
> L162: over equivalent electrical links. And because photons travel faster through the waveguide medium
> L163: than electrons through copper at scale, tile-to-tile signaling latency drops by ~70%.
> L164: This is what makes the 4× E1080 GPU multi-tile configuration possible — and what makes
> L165: Kache Kore™ an effective bLLC for the entire SoC at once.
> L193: FOveros 2.0 photonic arbitration + HW Thread Director allow four discrete Arc E1080 tiles
> L194: to present as a single render device to drivers and games — unified command queues,
> L195: unified framebuffer. Impossible with copper interconnects at this scale.

### Hub: Core architecture: five core types

> L197: Five core types.
> L198: One unified vision.
> L199: Eventide introduces the most segmented core architecture in x86 history — each core type purpose-built for
> L200: a specific performance regime. Complexity is managed by the dedicated Thread Director tile and FOveros 2.0
> L201: photonic scheduling bus, not software.
> L204: SOLAR ECLIPSE
> L205: Ultra High Performance · P-core Evolution
> L206: The UHP is Intel's fastest-clocking x86 core ever. Built wide for heat dispersion, it sacrifices peak IPC density
> L207: in favor of raw frequency headroom. V8 HyperBOOST allows octets of UHP cores to fire in sequential bursts using
> L208: a Ford Mustang V8 cylinder-offset firing pattern, sustaining effective 10 GHz workloads across thermally aware
> L209: hardware scheduling windows. No SMT — threads are power, not sharing.
> L211: 2.4 GHz
> L213: 6.0 GHz
> L215: 10 GHz
> L217: ~8–40ms / cycle
> L219: None
> L223: 8-wide decode
> L225: 96 KB/core
> L227: 4 MB/core
> L229: 8-core V8 firing
> L242: SUNSET COVE
> L243: Dense Performance · SMT P-Core
> L244: The DP core is the IPC workhorse of Eventide — the highest IPC uplift of any core in this generation's lineup.
> L245: It reintroduces Hyper-Threading to the P-core class (removed since Lion Cove) with a new 2-thread-per-core
> L246: implementation featuring disjoint execution ports, minimizing thread contention. While it cannot match the UHP's
> L247: raw clock ceiling, its instruction throughput per mm² is unmatched in the x86 landscape.
> L249: 2.1 GHz
> L251: 5.2 GHz
> L253: 2T / core (P-SMT)
> L257: 10-wide decode
> L259: 720 entries
> L261: 128 KB/core
> L263: 6 MB/core
> L265: 20 (dual-thread aware)
> L269: Not supported
> L280: VENUSMONT
> L281: SPammable E-Core · Extreme Density
> L282: Nine SPE cores fit in the same die footprint as a single UHP core. Designed for massively parallel
> L283: workloads traditionally requiring server infrastructure: scientific compute, AI data prep, parallel
> L284: compilation, simulation. The X500 SKU can house hundreds of SPE cores across four compute tiles,
> L285: delivering server-grade thread counts in a mobile chassis.
> L287: 9× per UHP footprint
> L289: 1.8 GHz
> L291: 3.6 GHz
> L295: 4-wide decode
> L297: 24 KB/core shared
> L299: 2 MB / 9-SPE cluster
> L303: 288+ cores
> L305: Per-core fine gate
> L307: AVX-512, VNNI2
> L309: HW Thread Director
> L319: LUNAR ECLIPSE
> L320: Ultra High Efficiency · Next-Gen Lunar Lake Heir
> L321: The UHE is the spiritual successor to the Lunar Lake efficiency core — but now manufactured on Intel 06E,
> L322: a purpose-built efficiency node. The result is a core that meets or exceeds last-generation P-core performance
> L323: while operating at dramatically lower voltages. As in Lunar Lake's philosophy, the system preferentially
> L324: delegates all workloads to UHE cores before escalating to the Compute Tile. The Low Power Island
> L325: can sustain all typical productivity, browsing, streaming, and communication tasks indefinitely with
> L326: the Compute tile fully powered off.
> L328: 1.6 GHz
> L330: 4.8 GHz
> L332: ≥ PTL P-core (ST)
> L334: 1.2W – 8W
> L338: 3 MB/core
> L340: Kache Kore™ L4
> L346: <0.2W (gate off)
> L355: DARKMONT
> L356: Low Power Efficiency · Rebinned E-Core on 06E
> L357: Darkmont takes the last-generation E-core architecture from Panther Lake and rebins it onto Intel 06E,
> L358: achieving a dramatic reduction in operating power. At slight undervolting, LPE cores operate in fractions
> L359: of a watt — enabling a world-first scenario where the system draws as little as 1–5W total under active
> L360: light use. Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's
> L361: sustained operational envelope without touching the UHE or Compute Tile.
> L363: 0.8 GHz
> L365: 3.0 GHz
> L367: 0.18W / core
> L369: 1–5W active
> L373: PTL E-core, 06E rebin
> L375: 1 MB / 4-core cluster
> L379: BG tasks, video, calls
> L381: −80mV bin

### Hub: Platform technologies strip

> L389: Kache Kore™
> L390: 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets.
> L391: V8 HyperBOOST 1.0
> L392: Octets of UHP cores fire in Ford Mustang V8 offset sequence. Hardware Thread Director pre-schedules burst windows. Sustains effective 10 GHz throughput for frequency-bound tasks within thermal budget.
> L393: Turbo Boost Max 5.0
> L394: Next evolution of Intel's binning-based boost algorithm. Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data.
> L395: Thread Director Tile
> L396: Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency.
> L397: Sonoral™
> L398: Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile. Hardware BVH traversal, UTD diffraction and binaural rendering at 0.0% frame cost — 118mW for what costs a CPU 1.8W.
> L399: AcoustX
> L400: The open, royalty-free acoustic ray-tracing API (acx.dll / libacx.so). listener.h for native listener-out rendering; compat.h recompiles Steam-Audio-era titles at 94% lower power. Sonoral is the first conformant implementation.
> L401: L3 CACHE CONTENTS · 96MB · 1,572,864 CACHE LINES · 64B/LINE

### Hub: Kache Kore

> L477: AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike —
> L478: a dedicated 4 GB
> L479: beyond-Last-Level Cache
> L480: tile built on Intel 04A, directly connected
> L481: to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's
> L482: cache at a scale that functions as
> L483: cache-latency DRAM
> L484: for the entire APU.
> L485: The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data.
> L486: Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared
> L487: across CPU, GPU, and NPU simultaneously.
> L498: 4 GB
> L499: bLLC — 40× AMD V-Cache size
> L505: · HW Thread Director dynamically routes hot data
> L507: bLLC on Intel 04A
> L508: ×40
> L509: vs AMD 3D V-Cache size
> L510: 100%
> L511: APU-unified (CPU + GPU + NPU)
> L512: −70%
> L513: DRAM round-trips for hot worksets
> L515: 1% low frametime stability
> L516: Near-eliminated stutter
> L517: Open world streaming
> L518: Full zone held in bLLC
> L519: GPU framebuffer caching
> L520: bLLC reduces VRAM pressure
> L521: AI model inference
> L522: Model weights cached in bLLC

### Hub: Thread Director and AFFINITY link

> L526: The Hardware Thread Director is not firmware. It is
> L527: dedicated silicon
> L528: — a purpose-built scheduling
> L529: tile that operates independently of all CPU cores, making real-time arbitration decisions at sub-100ns latency.
> L530: With Eventide's 5-class heterogeneous core architecture (UHP, DP, SPE, UHE, LPE) spanning two process nodes,
> L531: software schedulers simply cannot respond fast enough. The Thread Director tile monitors every core's thermal
> L532: headroom, instruction profile, and priority class simultaneously, and reassigns threads in hardware without OS
> L533: intervention.
> L534: A new capability in Eventide: the HW Thread Director now operates in
> L535: co-pilot mode with the LPNPU
> L536: .
> L537: The always-on Low Power NPU (88 TOPS, Intel 06E) runs a lightweight on-chip AI scheduling model that
> L538: predicts workload class in advance — feeding predictive dispatch decisions to the Thread Director
> L539: before threads even become runnable. The result: smarter core selection, fewer thermal missteps,
> L540: and better sustained performance over time.
> L541: The Thread Director is also the enforcement engine behind
> L542: System AFFINITY™
> L543: —
> L544: Eventide's hardware power identities. The same physical chip glides at 0.5W on battery and, on high-end
> L545: SKUs, scales to a 2,000W monster in its dock, with the Thread Director holding smoothness constant across
> L546: the entire range.
> L550: 5-Class Core Arbitration
> L551: Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head
> L552: 🧠
> L553: LPNPU Co-Pilot (AI-Assisted Scheduling)
> L554: Always-on LPNPU runs predictive workload classification — pre-routes threads to optimal core class before scheduling window opens
> L555: ⚡
> L556: V8 HyperBOOST Sequencer
> L557: Pre-schedules UHP burst firing windows using TBM 5.0 thermal data — coordinates the 1-4-6-3-8-5-7-2 offset sequence
> L558: 💡
> L559: Tile Sleep / Wake Orchestration
> L560: Powers down entire compute tiles in microseconds. Wakes GPU, NPU, BionzXR tiles on-demand — below OS visibility
> L561: 🔀
> L562: GPU Escalation + NPU Offload
> L563: Identifies AI and graphics tasks in CPU instruction stream; offloads to HNPU or Arc E1080 without driver round-trip
> L580: The LPNPU (88 TOPS, <1.4W, always-on) runs Intel's on-chip workload prediction model.
> L581: It classifies upcoming instruction patterns and feeds pre-routing signals to the Thread Director —
> L582: allowing proactive core preparation before threads become runnable.
> L583: Scheduling latency
> L584: <100ns hardware
> L585: Core classes managed
> L586: 5 (UHP, DP, SPE, UHE, LPE)
> L587: Process node
> L588: Intel 14A-E (scheduler logic)
> L589: LPNPU AI assist
> L590: Yes — predictive dispatch
> L591: OS dependency
> L592: None — fully hardware-native

### Hub: Graphics: Elementalist, Druid, 2D Kanvas

> L670: Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance,
> L671: Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition.
> L672: Each operates on dedicated silicon — freeing every transistor to do exactly what it was designed for.
> L674: Elementalist
> L675: Xe5 Architecture · Intel 04A · Performance iGPU
> L676: The fifth-generation Xe architecture — the widest shader core, deepest wave dispatch, and first native-FP64
> L677: execution unit Intel has ever shipped. XMX5 matrix acceleration with sub-byte INT2/FP4 precision. RTU5 ray
> L678: tracing with BVH4 traversal and VR stereo BVH caching. Up to four tiles fused via FOveros 2.0 photonic
> L679: fabric into one GPU — the first iGPU to decisively surpass dedicated desktop flagships.
> L680: Shader generation
> L681: Xe5 · 5th-gen unified shader · 2.2× IPC over Xe2
> L682: AI compute
> L683: XMX5 · INT2 / FP4 / INT8 / FP8 / BF16 native
> L684: Ray tracing
> L685: RTU5 · BVH4 · ReSTIR · VR stereo BVH
> L686: Process
> L687: Intel 04A · FOveros 2.0 photonic · up to ×4 tiles
> L698: Druid
> L699: Xe4E Architecture · Intel 06E · Efficiency LP iGPU
> L700: A purpose-built efficiency variant of the Xe4 desktop architecture, re-fabbed on Intel 06E.
> L701: Per-shader power gating — each EU powers off completely when idle, not just clock-gated.
> L702: Adaptive clock stepping adjusts voltage-frequency per-core every 100μs. XMX4E GPU matrix acceleration for high-throughput Windows AI workloads. Hardware RTU4 ray tracing at LP TDPs. 3W sustained active floor.
> L704: Xe4E · per-shader power gating · 3W floor
> L706: XMX4E · GPU-coupled · ~553 TOPS (D390)
> L708: RTU4 · hardware BVH · area-light sampling
> L710: Intel 06E · −35% power/transistor vs 04A
> L715: +58%
> L717: +280%
> L719: −62%
> L721: 2D Kanvas Renderer
> L722: 2DKR · Intel 14A-E · Dedicated 2D Silicon
> L723: Purpose-built silicon for all desktop GUI composition. Zero 3D ALUs. Zero shaders. Zero Z-buffers.
> L724: The 2DKR handles every pixel you see when you're not gaming — windows, taskbar, overlays, scrolling —
> L725: at sub-millisecond latency and under a watt. During gaming, it renders all 2D overlays with zero GPU
> L726: overhead, freeing the Arc Elementalist and Druid entirely for 3D workloads.
> L728: Modernised Blitter Engine · scanline pipeline
> L730: None — pure 2D acceleration
> L732: <1W active · <0.1W idle · 0W GPU overhead
> L734: Intel 14A-E · ~4 mm²
> L736: Desktop composition · game overlays · API routing
> L739: −85%
> L741: −92%

### Hub: XeSS 5.0 suite

> L747: Eventide's Xe5 architecture and 256-TOPS HNPU combine to deliver Intel's most advanced AI rendering
> L748: suite yet — XeSS 5.0 upscaling, XeFG 3.0 frame generation, Xe-MFG 2.0 multi-frame generation,
> L749: and the new XeLL Pro+ latency compensation system. Together they transform raw GPU performance
> L750: into the highest-quality, lowest-latency gaming experience on any mobile platform.
> L757: 5th-gen AI upscaler powered by HNPU XMX5. Near-native image quality at Performance preset. Temporal stability improvements rival native rendering in motion clarity and fine detail.
> L761: Up to 3.5× framerate
> L763: HNPU XMX5 units
> L769: AI frame interpolation generating synthetic frames between rendered frames. 3rd-gen model improves motion handling and ghosting elimination by 60% vs XeFG 2.0.
> L770: Multiplier
> L771: Up to 2× per frame
> L772: w/ XeSS combined
> L773: Up to 7× effective fps
> L781: Generates multiple AI frames per single rendered output. Combined with XeSS 5.0, achieves up to 4× frame multiplication — the most aggressive frame gen Intel has shipped.
> L783: 4× (with XeSS 5.0)
> L785: HNPU + Xe5 XMX5
> L787: 30 fps for quality
> L793: Anti-latency system with hardware frame warp. Reads mouse and controller input at the hardware level, shifts the completed frame in the direction of motion before it reaches the display, then runs an HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders — eliminating the perceptual lag introduced by frame generation entirely.
> L794: Frame shift
> L795: Input-driven motion warp
> L796: Edge regen
> L797: HNPU AI border inpainting
> L798: Effective latency
> L799: ≤ native w/ 4× MFG

### Hub: Arc 1000 Series and GPU lineup

> L807: 300
> L808: Entry Level
> L809: Everyday computing, streaming, and light gaming for thin-and-light platforms.
> L810: 500
> L811: Midrange
> L812: Capable 1440p gaming and strong AI assist for mainstream performance laptops.
> L813: 700
> L814: High End
> L815: 4K gaming and ray tracing headroom. Near-dedicated GPU performance for premium content creation.
> L816: 1000
> L817: Elementalist · Xe5 · Enthusiast
> L818: The first Arc tier to decisively surpass dedicated desktop flagships. Xe5 shader architecture,
> L819: XMX5 matrix acceleration, and RTU5 ray tracing on Intel 04A — the world's most advanced
> L820: mobile node. Up to ×4 FOveros tiles, unified as a single render device.
> L828: E-series carries Elementalist Xe5 from the flagship ×4-tile E1080 down to the budget E310.
> L829: D-series carries Druid Xe4E for thermally-constrained LP mobile platforms.
> L831: E1080
> L832: Elementalist · Xe5 · Intel 04A · Up to ×4 Tiles
> L833: Purpose-built for multi-tile iGPU. A single E1080 tile delivers ~5× the raster performance
> L834: of the RTX 5090 desktop. Four tiles on the X500 via FOveros 2.0 deliver ~20× RTX 5090
> L835: raster performance and ~67,830 combined AI TOPS.
> L837: 220 · 112,640 shaders
> L839: 1,760 units · ~16,958 TOPS/tile
> L841: 7,040 units · ~67,830 TOPS
> L853: 2.5 GHz
> L855: ×4 · single render device
> L857: Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)
> L861: DirectX 13, Vulkan 1.4, OpenCL 3.1
> L871: D390
> L872: Druid · Xe4E · Intel 06E · LP Mobile
> L873: The flagship Druid efficiency GPU. RTX 5060M-class raster at 22W peak. Always-on in
> L874: Eventide — handling sub-threshold GPU tasks without waking Elementalist tiles, keeping the
> L875: system responsive at near-zero power cost.
> L877: 14 · 3,584 shaders
> L879: 112 units · ~553 TOPS
> L881: 56 units
> L883: 2.4 GHz
> L885: 3W – 22W (adaptive)
> L887: RTX 5060M equivalent
> L889: +58% performance-per-watt
> L891: Standby · low-activity · full (no shutdown)
> L893: DirectX 13, Vulkan 1.4, OpenCL 3.1
> L904: E770
> L905: Elementalist · Xe5 · rivals RTX 5090
> L907: 48
> L911: 384 · ~3,700 TOPS
> L923: 3.3 GHz
> L927: E750
> L928: Elementalist · Xe5 · RTX 5080 tier
> L930: 22
> L934: 176 · ~1,696 TOPS
> L946: 3.2 GHz
> L950: E580
> L951: Elementalist · Xe5 · RTX 5070Ti tier
> L953: 18
> L957: 144 · ~1,387 TOPS
> L969: 3.1 GHz
> L973: E560
> L974: Elementalist · Xe5 · RTX 5070 tier
> L976: 12
> L980: 96 · ~925 TOPS
> L992: 3.0 GHz
> L996: E390
> L997: Elementalist · Xe5 · RTX 5060Ti tier
> L999: 10
> L1003: 80 · ~771 TOPS
> L1015: 2.9 GHz
> L1019: E380
> L1020: Elementalist · Xe5 · RTX 5060 tier
> L1022: 8
> L1026: 64 · ~617 TOPS
> L1038: 2.8 GHz
> L1042: E310
> L1043: Elementalist · Xe5 · RTX 5050 tier
> L1045: 6
> L1049: 48 · ~462 TOPS
> L1061: 2.7 GHz
> L1066: D380
> L1067: Druid · Xe4E · RTX 5050M tier
> L1069: 10
> L1073: 80 · ~395 TOPS
> L1077: 2W – 15W
> L1081: D310
> L1082: Druid · Xe4E · Budget Mobile
> L1084: 6
> L1088: 48 · ~237 TOPS
> L1092: 1W – 8W

### Hub: Tile mosaic

> L1108: Eventide is not a monolithic processor. It is an orchestrated mosaic of purpose-built tiles — each
> L1109: manufactured on the process node optimal for its function, each operating independently or in concert.
> L1110: From always-on neural inference to 16K display output to zero-latency audio — this is what it means
> L1111: to build a complete platform from the silicon up.
> L1112: Intel 04A · 06E · 14A-E
> L1113: FOveros 2.0 Photonic Fabric
> L1114: 12 Discrete Tile Domains
> L1115: Multi-Collab Engineering
> L1479: TILE COUNT
> L1480: 12
> L1481: DISTINCT SILICON DOMAINS

### Hub: HNPU and LPNPU

> L1119: Neural Processing Unit · Intel 04A · Compute Tile
> L1120: The flagship neural processor in the Eventide lineup. Built on Intel's most advanced node,
> L1121: the HNPU delivers 256 TOPS with full INT2 through FP32 precision coverage and 32 MB of
> L1122: tightly-coupled on-die scratchpad SRAM for model weight staging. Handles Copilot+ AI features,
> L1123: real-time XeSS 5.0, LLM inference, and heavy background AI workloads — coordinated with the
> L1124: LPNPU by the Hardware Thread Director.
> L1126: 256 TOPS
> L1128: INT2/4/8, FP8, BF16, FP16, FP32
> L1130: 32 MB scratchpad
> L1132: OpenVINO 5.0, ONNX, TFLite, PyTorch
> L1134: Intel 04A
> L1143: Always-On Neural Processor · Intel 06E · LP Island
> L1144: Eventide's always-on intelligence layer. Running at under 1.4W peak, the LPNPU never sleeps —
> L1145: monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director with
> L1146: predictive AI task dispatch, and running SONAR presence detection from WiFi signal analysis.
> L1147: Combined system TOPS reach 344 across both NPUs.
> L1149: 88 TOPS
> L1151: < 1.4W at full TOPS
> L1153: INT4, INT8, FP8, BF16
> L1155: Wake-on-Voice · SONAR · TD Co-Pilot
> L1157: Intel 06E
> L1159: 344 TOPS COMBINED

### Hub: Media: BionzXR (Intel × Sony), MFX

> L1161: High-Performance Media · Intel × Sony · 06E
> L1162: QuickSync BionzXR
> L1163: 8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor
> L1164: The world's first camera-grade media engine integrated in a consumer mobile processor.
> L1165: Co-engineered between Intel QuickSync and Sony Semiconductor's BionzXR imaging silicon
> L1166: teams — the same BIONZ lineage found in Sony's α-series and Cinema Line cameras — the
> L1167: BionzXR Cores bring broadcast-grade transcoding directly to the APU package.
> L1168: Delivers
> L1169: world-first AV2 hardware encode
> L1170: , full ProRes hardware encode
> L1171: at 8K120, AV1 decode at 8K240, and native VRV1/VRV2 for VR video pipelines.
> L1172: Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately
> L1173: stream or encode RAW frames with zero software overhead.
> L1174: Cores (X500)
> L1175: 8× BionzXR cores
> L1179: 8K120 ProRes · 8K240 AV1
> L1181: AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2
> L1183: All encode + VP8, MPEG-4, VC-1
> L1185: Sony USB-C / TB5 plug-and-play RAW ISP
> L1187: Intel 06E
> L1191: LP Media Engine · Intel 14A-E
> L1192: MFX QuickSync
> L1193: Low-Power Decode Engine · Intel 14A-E · LP Island
> L1194: Always-on low-power decode for streaming, playback, and background media tasks.
> L1195: Offloads BionzXR from routine decode work, freeing the full codec engine for encode
> L1196: and capture pipelines. Runs the entire video decode stack at up to 35% lower power
> L1197: than the previous-generation QuickSync on Panther Lake.
> L1199: AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8
> L1201: H.265, AV1, H.264
> L1203: −35% vs PTL QuickSync
> L1205: Intel 14A-E

### Hub: IPU 8.2 (Intel × Sony)

> L1207: Image Processing Unit · Intel × Sony · 14A-E
> L1208: Intel IPU 8.2
> L1209: 201MP Camera Pipeline · Intel 14A-E · Sony Native Integration
> L1210: Eventide's Image Processing Unit supports up to 201 megapixel camera input, with
> L1211: Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5. The ISP
> L1212: pipeline includes RAW demosaic, multi-frame HDR tone mapping, multi-band noise
> L1213: reduction, and lens distortion correction — all with LPNPU co-processing for
> L1214: real-time scene classification and computational photography.
> L1216: Up to 201 MP
> L1218: Sony USB-C / TB5 native
> L1220: RAW demosaic · HDR · NR · Lens correction
> L1222: LPNPU real-time scene AI
> L1224: Intel 14A-E

### Hub: Audio: Klangkerne (Intel × B&O), GNA 5.0

> L1228: Audio Engine · Intel × Bang & Olufsen · 14A-E
> L1229: Klangkerne™
> L1230: Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen
> L1231: The first fully vertically integrated audio stack on a consumer APU.
> L1232: Where every prior PC audio solution stacked Intel silicon → Realtek codec →
> L1233: WinAPI/DirectSound with multiplying latency at each handoff, the Klangkerne
> L1234: collapses that chain to a single in-package tile, co-engineered with
> L1235: Bang & Olufsen's acoustic DSP and tuning teams.
> L1236: Built on Intel 14A-E, the Klangkerne implements the
> L1237: Intel × B&O Sound API
> L1238: —
> L1239: a purpose-built audio runtime exposing hardware-direct pathways to the
> L1240: Eventide OS, with WinAPI and DirectSound compatibility headers for Windows
> L1241: installations. Supports Dolby Atmos, DTS:X, B&O Beosonic spatial sound tuning,
> L1242: and multi-zone audio routing.
> L1244: Vertically integrated — no external codec
> L1248: Dolby Atmos · DTS:X · B&O Beosonic
> L1250: Intel × B&O Sound API (native OS)
> L1252: WinAPI · DirectSound (Windows mode)
> L1254: Latency · Efficiency · Sound Excellence
> L1259: GNA 5.0 · Audio AI Path
> L1260: GNA 5.0
> L1261: Gaussian & Neural Accelerator · Intel 14A-E
> L1262: The Klangkerne works in tight coupling with the GNA 5.0 to deliver a completely
> L1263: hardware-offloaded audio intelligence pipeline. GNA handles always-on speech recognition,
> L1264: acoustic noise suppression, speaker identification, and wake-word detection — all at
> L1265: sub-milliwatt power, with results fed directly to the Klangkerne for immediate audio
> L1266: response without CPU involvement.
> L1268: Speech · Noise · Wake-Word · Speaker ID
> L1270: Direct hardware path to Klangkerne
> L1272: Zero — fully offloaded
> L1274: Intel 14A-E

### Hub: Display Engine

> L1276: Unified Display Controller · 14A-E
> L1277: Eventide Display Engine
> L1278: Unified Multi-GPU Display Controller · Intel 14A-E · No MUX Required
> L1279: The Eventide Display Engine unifies all display output from every GPU tier —
> L1280: Elementalist, Druid, and 2DKR — through a single centralised controller tile.
> L1281: No GPU-to-GPU frame copies, no MUX switch, no awkward GPU ownership per display.
> L1282: Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU,
> L1283: desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention.
> L1284: The flagship output interface is
> L1285: iDP 1.0
> L1286: (Intel Display Protocol,
> L1287: an in-house eDP derivative over PCIe 6.0 ×16×3), capable of 16K at 1200Hz
> L1288: on a single cable — the backbone of the Sony XCDLED display ecosystem.
> L1289: Codec signal transport (VRV1/VRV2) allows resolutions that would exceed
> L1290: PCIe 6.0 ×16×3 raw bandwidth to be carried compressed without quality loss.
> L1292: Unified — no MUX, no GPU-GPU copy
> L1294: Up to 16K@1200Hz · PCIe 6.0 ×16×3
> L1296: Up to 96-bit (RGB+MCY)
> L1298: DP 2.1b UHBR20
> L1300: eDP 1.6
> L1302: HDMI 2.2
> L1304: 6 simultaneous native
> L1306: Up to 2× iDP ports
> L1308: Full VRR · XCD-LED DIAC · HDR10+ Ultra · Dolby Vision 2
> L1310: VRV1 / VRV2 over iDP for >raw bandwidth resolutions
> L1312: Intel 14A-E

### Hub: Memory: ZAM controller (Intel × Lightmatter)

> L1322: Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted
> L1323: ZAM Memory Controller
> L1324: Zettascale Attached Memory Controllers · FOveros 2.0 Photonic Interconnect · Intel × Lightmatter
> L1325: Eventide's memory subsystem is built around Lightmatter's photonic fabric and Intel's
> L1326: ZAM (Zettascale Attached Memory) architecture — a near-memory solution combining
> L1327: compute logic with DRAM stacks on the FOveros 2.0 base tile, delivering bandwidth
> L1328: fundamentally beyond conventional LPDDR or HBM solutions.
> L1329: Base configurations ship with 2× dual-channel ZAM controllers for 5–6 TB/s effective
> L1330: bandwidth. Higher SKUs add a third DDR6/LPDDR6X dual-channel controller for
> L1331: capacity-prioritised workloads, bringing maximum unified memory to 2 TB.
> L1332: All tiles — CPU, GPU, NPU, audio, display — share this unified memory space via
> L1333: the photonic fabric, with the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency.
> L1335: 2× dual-channel (base) · 3× (higher SKU)
> L1337: 5–6 TB/s effective
> L1339: Up to 1 TB ZAM
> L1341: Dual-channel · DDR6-9600+ / LPDDR6X-10400
> L1343: Up to 1 TB DDR6
> L1345: Up to 2 TB (ZAM + DDR6)
> L1347: 4 GB L4 — masks ZAM latency
> L1349: Yes — Xeon 500 class inline ECC
> L1351: Lightmatter photonic FOveros 2.0 fabric

### Hub: Killer SignalBoost S1 (Intel × OPPO/BBK)

> L1365: Killer SignalBoost S1
> L1366: Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips
> L1367: The result of Intel Killer's gaming-intelligence stack meeting OPPO Semiconductor's
> L1368: signal engineering expertise. The S1 delivers quad-band WiFi 7 per chip, with
> L1369: dual-chip configurations giving Eventide X500-class systems eight simultaneous
> L1370: frequency bands, 360° Intel LinkBoost antenna coverage, and an integrated 5G modem.
> L1371: The OPPO-derived
> L1372: AI LinkBoost
> L1373: and the Intel
> L1374: Killer Prioritization Engine
> L1375: work in tandem:
> L1376: hardware-level gaming traffic prioritisation combined with dynamic multi-band
> L1377: signal optimisation — maintaining consistent <30ms gaming latency even under
> L1378: maximum network contention.
> L1380: WiFi 7 (802.11be) · Quad-band per chip
> L1382: 2× S1 — 8 total bands
> L1384: Up to 11.5 Gbps combined
> L1386: 5G Sub-6 + mmWave · 4G LTE · VoLTE
> L1388: Bluetooth Core 6.2
> L1390: WiFi-signal proximity detection · LPNPU-powered
> L1392: Intel 14A-E

### Hub: I/O controller

> L1403: I/O Controller
> L1404: Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE · Intel 14A-E
> L1405: The centralised I/O tile governing all wired external connectivity. Houses the
> L1406: Thunderbolt 6 controller (160 Gbps symmetric), the PCIe 6.0 root complex,
> L1407: USB4 Gen 5 (80 Gbps), NVMe 3.0 storage interface, and Intel 2.5GbE Ethernet —
> L1408: all coordinated from a single tile on Intel 14A-E. Thunderbolt 6's
> L1409: Bandwidth Boost mode delivers up to 240 Gbps unidirectional for display-intensive
> L1410: workloads, and PCIe 6.0 ×4 feeds NVMe at up to ~24 GB/s sequential read.
> L1411: The TB6 controller carries Intel Need Technologies — the platform's QoS arbitration
> L1412: framework that prioritises latency-critical tunnels (display, audio) over
> L1413: PCIe/USB bulk transfers when bandwidth is contested.
> L1415: Thunderbolt 6 · 160 Gbps sym · 240 Gbps boost
> L1417: Up to 4× TB6 / USB4 Gen 5 ports
> L1419: PCIe 6.0 root complex (storage / peripherals)
> L1421: NVMe 3.0 · PCIe 6.0 ×4 · ~24 GB/s
> L1423: USB4 Gen 5 (80 Gbps) · USB 3.2 Gen 2×2
> L1425: Intel 2.5GbE on-package
> L1427: Backward compat. TB4, TB5, USB4, USB-C
> L1429: Intel 14A-E

### Hub: PSM tile

> L1438: PSM Tile
> L1439: Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E
> L1440: Eventide's Platform Security & Management tile consolidates all hardware-rooted
> L1441: security, management, and power control functions onto a dedicated 14A-E tile —
> L1442: isolating the security domain entirely from compute paths.
> L1443: The tile implements Intel's
> L1444: Eventide Guardian Protocol (EGP)
> L1445: ,
> L1446: an in-house alternative to Microsoft Pluton providing a silicon root of trust
> L1447: with on-tile key management, attestation, and anti-rollback firmware validation
> L1448: — purpose-built for the Eventide OS security model. Pluton 2.1 is also included
> L1449: for Windows ecosystem compatibility.
> L1450: The CSME 2.0 provides out-of-band management (Intel AMT), hardware DRM,
> L1451: and secure boot chain, while the Silicon Security Engine handles
> L1452: on-tile certification authority and FW signing.
> L1454: Eventide Guardian Protocol (EGP)
> L1456: Silicon RoT · On-tile key vault · Anti-rollback · Attestation
> L1458: Pluton 2.1 · Hardware TPM 2.1
> L1460: CSME 2.0 · AMT · Hardware DRM · Secure Boot
> L1462: Silicon Security Engine · On-tile CA · FW signing
> L1464: Yes — Xeon 500 class; HW-rooted vPro
> L1466: Intel VT-d · DMA remapping · CET shadow stack
> L1468: Intel TDT AI · MITRE ATT&CK / ATLAS mapped
> L1470: Platform PUNIT · all-tile sleep/wake sequencing
> L1472: Intel 14A-E

### Hub: Unified platform fabric

> L1474: All tiles. One fabric. Zero boundaries.
> L1475: Every tile in the Eventide Tile Mosaic is interconnected by the Lightmatter photonic FOveros 2.0
> L1476: fabric — providing coherent, low-latency access to the ZAM unified memory pool from CPU,
> L1477: GPU, NPU, audio, display, and I/O domains simultaneously. No discrete architecture compromises.
> L1478: Full deep-dives on each tile follow.

### Hub: Product family (hub cards)

> L1482: Product Family
> L1483: One generation.
> L1484: Four tiers. Zero compromise.
> L1485: Eventide is a unique one-off generation — not a platform. Each tier is purpose-engineered for a specific
> L1486: use profile, from the ultra-portable Core 500 to the no-limits Core Xeon 500.
> L1487: Core 500
> L1488: Essential / Mainstream
> L1489: No Compute Tile
> L1490: No High-Performance iGPU
> L1491: Low Power Island (UHE + LPE)
> L1492: LPiGPU (Arc Druid) only
> L1493: LPNPU AI (88 TOPS)
> L1494: 2DKR, MFX QuickSync
> L1495: HNPU (low config)
> L1496: No BionzXR cores
> L1497: Fanless designs; ultra-thin; extreme battery life.
> L1498: Core
> L1499: i
> L1500: 500
> L1501: Mid to Enthusiast
> L1502: Compute Tile (UHP + DP only)
> L1503: No SPE cores
> L1504: No Low Power Island
> L1505: LPiGPU only (no E1080)
> L1506: No NPU (AI disabled)
> L1507: 2DKR, MFX QuickSync, IPU
> L1508: No BionzXR
> L1509: F-suffix: no GPU at all
> L1510: Classic Intel performance tier; gaming + workstation without LP complexity.
> L1511: Core Ultra 500
> L1512: High to Enthusiast / U500
> L1513: Single Compute Tile
> L1514: Limited SPE cores
> L1515: Full Low Power Island
> L1516: Up to ×1 Arc E1080
> L1517: LPiGPU (Arc Druid)
> L1518: HNPU 256 TOPS + LPNPU
> L1519: BionzXR (up to 4 cores)
> L1520: Full Affinity system
> L1521: The everyday Eventide experience. Flagship laptop tier.
> L1522: Core Xeon 500
> L1523: X500 · Ultimate
> L1524: Up to 4× Compute Tiles
> L1525: 288+ SPE cores
> L1526: Full Low Power Island
> L1527: Up to 4× Arc E1080
> L1528: LPiGPU (Arc Druid)
> L1529: HNPU 256 T + LPNPU 88T
> L1530: 8× BionzXR cores
> L1531: Full Affinity + vPro + Pluton
> L1532: No-compromise. Mobile supercomputer.
> L1533: SKU Suffix Reference
> L1534: U
> L1535: Ultra-low power mobile
> L1536: H
> L1537: Mobile standard TDP
> L1538: HX
> L1539: Mobile with higher end GPU
> L1540: HK
> L1541: Unlocked mobile
> L1542: HKX
> L1543: Unlocked mobile with higher end GPU
> L1544: F
> L1545: No iGPU (i-SKU primarily)
> L1546: V
> L1547: Efficiency-specialised (LNL-style)
> L1548: X
> L1549: Higher end GPU

### Hub: Phone family (hub cards)

> L1550: Product Family · Phone
> L1551: One architecture.
> L1552: Now in your pocket.
> L1553: Intel Atom returns as Eventide's phone/mobile SoC tier — the same LP Island, Arc Druid and Thread Director
> L1554: architecture as Core 500, rescaled for a phone chassis. No Compute Tile, no Elementalist GPU, no Kache Kore —
> L1555: just 2DKR-first efficiency and, on Atom Ultra 500, a signature dual-Killer-S1 8-band WiFi bonding trick.
> L1556: Unlike the rest of Eventide, Atom bins by clock as well as core count: an 8-tier ladder running from the
> L1557: LPE-only Atom 500 A3 floor (2.6 GHz, no Lunar Eclipse cores at all) up to the Atom Ultra 500 P9 flagship
> L1558: (5.0 GHz) — with a dedicated 7-core config (P7, 2 UHE + 5 LPE) tuned for foldables along the way.
> L1559: Atom 500
> L1560: Mainstream Phone
> L1561: No Compute Tile, no Elementalist GPU
> L1562: 0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE)
> L1563: A3: LPE-only floor SKU — no UHE cores at all
> L1564: Compact LPiGPU (Arc Druid) + 2DKR compositor
> L1565: LPNPU AI (88 TOPS, always-on)
> L1566: No HNPU, no Kache Kore, no BionzXR
> L1567: LPDDR6X primary memory (8-24 GB)
> L1568: QuickSync MFX camera pipeline (2 cores, compact)
> L1569: Single, compact Killer S1 (4 bands)
> L1570: Everyday mainstream phones; extreme battery life.
> L1571: Atom Ultra 500
> L1572: Flagship Phone
> L1573: No Compute Tile, no Elementalist GPU
> L1574: 2× Lunar Eclipse (UHE, 4.3-5.0 GHz) + 5-8× Darkmont (LPE)
> L1575: P7: 7-core foldable config (2 UHE + 5 LPE)
> L1576: Bigger LPiGPU (Arc Druid) class + 2DKR
> L1577: LPNPU AI (88 TOPS, always-on)
> L1578: No HNPU, no Kache Kore
> L1579: LPDDR6X primary memory (12-28 GB)
> L1580: Single BionzXR core (tiny) + QuickSync MFX
> L1581: DX suffix: full-size dual Killer S1 (8 bands)
> L1582: Signature dual-ISP WiFi bonding; the top phone tier.
> L1583: Atom Suffix Reference
> L1584: U
> L1585: Ultra-low power (Atom 500)
> L1586: UL
> L1587: Ultra-low power, +RAM tier (Atom 500)
> L1588: UXL
> L1589: Ultra-low power, max RAM tier (Atom 500)
> L1590: V
> L1591: Efficiency-specialised (Atom 500)
> L1592: VL
> L1593: Efficiency-specialised, +RAM tier (Atom 500)
> L1594: VXL
> L1595: Efficiency-specialised, max RAM tier (Atom 500)
> L1596: H
> L1597: Standard TDP (Atom Ultra 500)
> L1598: HL
> L1599: Standard TDP, +RAM tier (Atom Ultra 500)
> L1600: HXL
> L1601: Standard TDP, max RAM tier (Atom Ultra 500)
> L1602: DX
> L1603: Flagship dual-ISP (Atom Ultra 500 only)
> L1604: DXL
> L1605: Flagship dual-ISP, +RAM tier (Atom Ultra 500 only)
> L1606: DXXL
> L1607: Flagship dual-ISP, max RAM tier (Atom Ultra 500 only)
> L1608: HF
> L1609: Foldable — 9-core 3+6 (Atom Ultra 9 only)

### Hub: AFFINITY System

> L1610: Intelligent Power Management
> L1611: The AFFINITY™ System
> L1612: Eventide's AFFINITY™ System is
> L1613: dynamic and user-choosable at the same time
> L1614: — the AI and the
> L1615: human share the wheel. Profiles are generated in real-time by the Hardware Thread Director working in tandem
> L1616: with the system AI (LPNPU co-pilot model); on NewGen's custom OS, users can pin, tailor, or hand-tune any
> L1617: profile and the HW-TD + LPNPU keep refining it at runtime. Enforcement happens in silicon — sub-millisecond
> L1618: transitions, wake vetoes, envelope caps.
> L1619: AFFINITY is also
> L1620: context-aware
> L1621: : the machine carries a completely different profile set
> L1622: depending on whether it runs on battery, on a power adapter, or docked. And it is
> L1623: not a TDP throttle
> L1624: — profiles optimize for
> L1625: smoothness first
> L1626: , combining OS, hardware,
> L1627: and software tuning: 2D Kanvas keeps scrolling silky while GPUs sleep, FOveros 2.0 cuts power to entire tiles
> L1628: (dark fiber-optic interconnects leak nothing), the display drops below the industry 1Hz floor to true
> L1629: refresh-on-demand, and the OS itself stops ticking until the next event. Even the monstrous Core™ Xeon® 9 can
> L1630: AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine.
> L1631: 🔋 On Battery
> L1632: 0.5W – 45W envelope
> L1633: Supersaver + Efficiency first; Balanced capped. LP Island leads, compute and GPU tiles power-cut.
> L1634: 🔌 On Adapter
> L1635: 15W – 175W envelope
> L1636: Balanced and Performance unlock full turbo residency and sustained all-core work.
> L1637: 🧊 Docked
> L1638: Up to 2,000W envelope
> L1639: Specialized cooling + power-delivery dock: V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed —
> L1640: up to 2,000W on the top Core™ Xeon® 9.
> L1641: SUPERSAVER
> L1642: Battery · maximum quiescence
> L1643: LPNPU + GNA managed
> L1644: Active silicon
> L1645: LPE cores only
> L1646: All other tiles
> L1647: Full power-cut
> L1648: Display
> L1649: 0Hz refresh-on-demand
> L1650: OS kernel
> L1651: Fully tickless (event-driven)
> L1652: 2DKR
> L1653: Sole display renderer
> L1654: Typical TDP
> L1655: 0.5–5W
> L1656: EFFICIENCY
> L1657: Battery · casual daily use
> L1658: LPNPU solo managed
> L1659: Compute Tile
> L1660: Full shutdown
> L1661: UHE + LPE
> L1662: Primary; background tasks
> L1663: Arc E1080
> L1664: Full shutdown
> L1665: Arc Druid
> L1666: Ultra-low standby
> L1667: 2DKR
> L1668: Primary display renderer
> L1669: Typical TDP
> L1670: 1–12W
> L1671: BALANCED
> L1672: Intelligent AI-driven arbitration
> L1673: HW-TD + LPNPU managed
> L1674: UHP cores
> L1675: Boost on-demand only
> L1676: V8 HyperBOOST
> L1677: Disabled
> L1678: Low Power Island
> L1679: UHE primary; LPE overflow
> L1680: Arc E1080
> L1681: 1 tile; others sleep
> L1682: HNPU
> L1683: Shared HNPU + LPNPU
> L1684: Typical TDP
> L1685: 15–45W
> L1686: PERFORMANCE
> L1687: Max throughput · plugged in
> L1688: HW-TD + LPNPU managed
> L1689: UHP cores
> L1690: All active; max turbo
> L1691: V8 HyperBOOST
> L1692: Off on battery; dock unlocks
> L1693: DP + SPE
> L1694: All active; full SMT
> L1695: Arc E1080
> L1696: 1–2 tiles; scalable
> L1697: HNPU
> L1698: Full 256 TOPS
> L1699: Typical TDP
> L1700: 55–95W
> L1701: UNLEASHED
> L1702: Docked · all cores · all GPUs
> L1703: HW-TD + System AI profile
> L1704: UHP cores
> L1705: All active; V8 HyperBOOST
> L1706: DP + SPE
> L1707: All active; full SMT
> L1708: Arc E1080
> L1709: All 4 tiles; 20× RTX 5090
> L1710: LP Island
> L1711: Active (assist)
> L1712: HNPU + LPNPU
> L1713: Full 344 TOPS
> L1714: Envelope
> L1715: Up to 2,000W (X9 · dock)
> L1716: ⚡ COOLING + POWER-DELIVERY DOCK REQUIRED · TOP CORE™ XEON® 9 REACHES FULL 2,000W

### Hub: Footer (partner credits)

> L1785: Intel, the Intel logo, Core, Core Ultra, Xeon, Arc, Thunderbolt, Killer, vPro, QuickSync, Thread Director, PowerVia, Foveros, and Turbo Boost are trademarks of Intel Corporation or its subsidiaries.
> L1786: Sony, BionzXR are trademarks of Sony Group Corporation. Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program.
> L1787: Killer SignalBoost S1 developed in collaboration with OPPO Semiconductor Division and Intel Wireless Products Group.
> L1788: Specifications subject to change. Performance numbers represent theoretical maximums under ideal conditions.
> L1789: Eventide SKU Library · Intel Corporation 2028 · All rights reserved.

## 3. V1 family pages, verbatim (`Intel/Eventide/Family/*/index.html`)

### Atom 500 (`Intel/Eventide/Family/Atom500/`)

> F1: Atom 500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · Phone · Mainstream
> F4: Eventide,
> F5: rescaled for your pocket.
> F6: The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore.
> F7: 2.6-4.0
> F8: GHz clock ladder (A3→A9)
> F9: 0.05W
> F10: Idle floor
> F11: 88T
> F12: LPNPU AI
> F13: Tile Composition
> F14: No Compute Tile, no Elementalist GPU, no Kache Kore
> F15: 0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)
> F16: A3 is LPE-only — no UHE cores at all, the floor of the whole Atom stack
> F17: Arc® Druid LP iGPU + 2DKanvas frame-level routing
> F18: LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU
> F19: No HNPU — the 04A-node NPU complex has no home on this die
> F20: LPDDR6X primary memory — no ZAM, no DDR6
> F21: BionzXR + QuickSync ISP camera pipeline
> F22: Single Killer S1 tile — quad-band WiFi 7
> F23: Built From
> F24: Lunar Eclipse (UHE)
> F26: Darkmont (LPE)
> F28: Arc Druid
> F30: 2DKanvas
> F32: Thread Director
> F34: Everyday mainstream phones — extreme battery life, from the LPE-only budget floor up to A9.

### Atom Ultra 500 (`Intel/Eventide/Family/AtomUltra500/`)

> F1: Atom Ultra 500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · Phone · Flagship
> F4: Two radios.
> F5: One phone.
> F6: Atom's flagship tier adds a bigger Arc Druid class, UHE clocks up to 5.0GHz, and the signature DX suffix: dual Killer S1 controllers running independent quad-band WiFi 7 MLO stacks — 8 bands total.
> F7: 5.0
> F8: GHz peak (P9 flagship)
> F9: 7
> F10: cores on P7 (foldable)
> F11: 8
> F12: WiFi 7 bands, DX suffix
> F13: Tile Composition
> F14: No Compute Tile, no Elementalist GPU, no Kache Kore
> F15: 2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)
> F16: P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables
> F17: Bigger Arc® Druid class than Atom 500 + 2DKanvas
> F18: LPNPU AI, 88 TOPS always-on
> F19: No HNPU on this line
> F20: LPDDR6X primary memory, higher capacity than Atom 500
> F21: BionzXR + QuickSync ISP camera pipeline
> F22: DX suffix: 2× Killer S1 controllers, independent quad-band MLO — 8 bands total, phone appears as two devices
> F23: Built From
> F24: Killer S1
> F26: Arc Druid
> F28: 2DKanvas
> F30: Thread Director
> F32: Darkmont (LPE)
> F34: The top phone tier — dual-ISP WiFi bonding is the signature, headline feature.

### Core 500 (`Intel/Eventide/Family/Core500/`)

> F1: Core 500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · Essential / Mainstream
> F4: Fanless by design.
> F5: Nothing to spare.
> F6: The entry point into Eventide — LP Island only, Arc Druid iGPU, and a die small enough to go fanless.
> F7: 0
> F8: Compute Tiles
> F9: 2
> F10: Cores present (UHE + LPE)
> F11: 88T
> F12: LPNPU AI
> F13: Tile Composition
> F14: No Compute Tile — LP Island only
> F15: No high-performance iGPU (no Elementalist)
> F16: Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)
> F17: Arc® Druid low-power iGPU + 2DKanvas compositor
> F18: LPNPU AI, 88 TOPS always-on
> F19: HNPU present in a low-power configuration
> F20: No BionzXR media cores
> F21: Z-Angle Memory (ZAM), on-package, fanless
> F22: Built From
> F23: Lunar Eclipse (UHE)
> F25: Darkmont (LPE)
> F27: Arc Druid
> F29: 2DKanvas
> F31: ZAM
> F33: Fanless ultra-thin designs, extreme battery life, everyday computing.

### Core i500 (`Intel/Eventide/Family/CoreI500/`)

> F1: Core i500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · Mid to Enthusiast
> F4: The classic tier.
> F5: No LP complexity.
> F6: A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM. Gaming and workstation performance without the efficiency architecture.
> F7: 1
> F8: Compute Tile
> F9: UHP+DP
> F10: Core mix, no SPE
> F11: DDR6
> F12: Conventional memory
> F13: Tile Composition
> F14: Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only
> F15: No SPE (Venusmont) cores in the Compute Tile
> F16: No Low Power Island — classic always-on design
> F17: Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)
> F18: No NPU — HNPU and LPNPU both disabled
> F19: 2DKanvas, MFX QuickSync, IPU camera pipeline
> F20: No BionzXR
> F21: Conventional DDR6 — no Z-Angle Memory
> F22: Built From
> F23: Solar Eclipse (UHP)
> F25: Sunset Cove (DP)
> F27: Arc Druid
> F29: MFX Tile
> F31: IPU Tile
> F33: Classic Intel performance tier — gaming and workstation without LP Island complexity.

### Core Ultra 500 (`Intel/Eventide/Family/CoreUltra500/`)

> F1: Core Ultra 500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · High to Enthusiast
> F4: The everyday
> F5: Eventide flagship.
> F6: Everything, at once — Compute Tile, full LP Island, Elementalist GPU, BionzXR, and the complete AFFINITY™ system.
> F7: 1
> F8: Compute Tile + full LP Island
> F9: 1×
> F10: Arc E1080 (X-suffix)
> F11: 256T
> F12: HNPU AI
> F13: Tile Composition
> F14: Single Compute Tile with limited SPE cores
> F15: Full Low Power Island — UHE + LPE
> F16: Up to ×1 Arc® Elementalist E1080 (X-suffix only)
> F17: Arc® Druid LP iGPU always present
> F18: HNPU up to 256 TOPS + LPNPU always-on
> F19: BionzXR media cores (up to 4)
> F20: Full AFFINITY™ power system, Supersaver → Unleashed
> F21: Z-Angle Memory + optional DDR6 expansion
> F22: Built From
> F23: Solar Eclipse (UHP)
> F25: Venusmont (SPE)
> F27: Elementalist GPU
> F29: Arc Druid
> F31: Thread Director
> F33: The everyday Eventide experience. Flagship laptop tier.

### Core Xeon 500 (`Intel/Eventide/Family/CoreXeon500/`)

> F1: Core Xeon 500 — Eventide Family Overview
> F2: ← Back to Overview
> F3: Product Family · X500 · Ultimate
> F4: No compromise.
> F5: Mobile supercomputer.
> F6: Up to 4× Compute Tiles, 4× Arc E1080, 288+ SPE cores. The top of the Eventide stack — vPro, Pluton, full AFFINITY™.
> F7: 4×
> F8: Compute Tiles (max)
> F9: 4×
> F10: Arc E1080 (max)
> F11: 2000W
> F12: Unleashed, docked
> F13: Tile Composition
> F14: Up to 4× Compute Tiles
> F15: 288+ SPE (Venusmont) cores
> F16: Full Low Power Island
> F17: Up to 4× Arc® Elementalist E1080
> F18: Arc® Druid LP iGPU always present
> F19: HNPU 256 TOPS + LPNPU 88 TOPS
> F20: 8× BionzXR media cores
> F21: Full AFFINITY™ + vPro + Pluton, up to 2,000W docked
> F22: Built From
> F23: Solar Eclipse (UHP)
> F25: Venusmont (SPE)
> F27: Elementalist GPU
> F29: Kache Kore
> F31: Killer S1
> F33: No-compromise. Mobile supercomputer, OEM/SI workstation channel.

## 4. V1 SKU pages, verbatim field values (`Intel/Eventide/SKU/*/index.html`, 107 pages)

Francis (Dec 18): the SKU pages were generated and partly miss the intent; where they differ from the family pages, the family pages win. They are quoted here so every V1 statement is on record. Each value is the page's own text; `[n]` is how many SKU pages in the family carry it. Per-SKU values: [v1-audit/v1-sku-fields.json](v1-audit/v1-sku-fields.json).

### Atom 500: 24 SKU pages (A3-533U, A3-534V, A3-535UL, A3-536UXL, A3-537VL, A3-538VXL, A5-553U, A5-554V, A5-555UL, A5-556UXL, A5-557VL, A5-558VXL, A7-573U, A7-574V, A7-575UL, A7-576UXL, A7-577VL, A7-578VXL, A9-593U, A9-594V, A9-595UL, A9-596UXL, A9-597VL, A9-598VXL)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Atom™ 500 Series Processors (Eventide) [24] |
| Vertical Segment | Mobile (U — Ultra-Low-Power) [12] · Mobile (V — Efficiency / Always-Connected) [12] |
| Launch Date | Q4 2028 [12] · Q2 2028 [12] |
| Total Tiles on Package | 13 [24] |
| Recommended Customer Price | 24 distinct values, from “$161 USD” to “$348 USD” |
| Use Conditions | Phone / Tablet [24] |
| Total Physical Cores | 6 [6] · 7 [6] · 8 [12] |
| Total Logical Threads | 6 [6] · 7 [6] · 8 [12] |
| Compute Tiles | 0 [24] |
| Total UHP Cores (Solar Eclipse) | Not present [24] |
| Total DP Cores (Sunset Cove) | Not present [24] |
| Total SPE Cores (Venusmont) | Not present [24] |
| Total UHE Cores (Lunar Eclipse) | Not present · this Atom tier is LPE-only [6] · 1 [6] · 2 [6] · 3 [6] |
| Total LPE Cores (Darkmont) | 6 [18] · 5 [6] |
| UHP Base / Max Turbo | — [24] |
| UHP V8 HyperBOOST (peak) | — [24] |
| LPE Base / Max Turbo | 0.8 GHz / 2.3 GHz [4] · 0.8 GHz / 2.4 GHz [2] · 0.8 GHz / 2.7 GHz [12] · 0.8 GHz / 2.6 GHz [3] · 0.8 GHz / 2.8 GHz [3] |
| Processor Base Power | 1W [12] · 2W [12] |
| Maximum Turbo Power | 2W [12] · 3W [12] |
| L3 (LP Island, shared) | 8 MB [24] |
| Integrated LP iGPU | Arc® Druid D310 · see dedicated Graphics — Arc Druid section [6] · Arc® Druid D330 · see dedicated Graphics — Arc Druid section [6] · Arc® Druid D360 · see dedicated Graphics — Arc Druid section [6] · Arc® Druid D390 · see dedicated Graphics — Arc Druid section [6] |
| Integrated Media Engine | QuickSync BionzXR, 0 cores · see Media & Imaging section [24] |
| Integrated NPU | LPNPU, 88 TOPS · see AI — LPNPU section [24] |
| Minimum Assured Power (Supersaver) | 0.05W [24] |
| L3 (Compute Tile, shared) | Not present [24] |
| Kache Kore™ L4 / bLLC | Not present · phone-scale package has no room for the bLLC interposer — LPDDR6X is the primary memory tier instead [24] |
| Kache Kore™ Round-Trip Latency | Not applicable [24] |
| Primary Memory Type | LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line [24] |
| Max LPDDR6X Capacity | 8 distinct values, from “12 GB” to “8 GB” |
| LPDDR6X Speed | LPDDR6X-8600 [6] · LPDDR6X-9000 [6] · LPDDR6X-9400 [6] · LPDDR6X-9800 [6] |
| ECC Memory Support | In-band ECC (LPDDR6X) [24] |
| DirectX Support | DirectX 12 Ultimate (FL 12_1) [24] |
| Max Displays Supported | 2 simultaneous native [24] |
| QuickSync BionzXR Cores | Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only [24] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · the primary media block on this line — decode-focused [24] |
| IPU Version | Intel IPU 8.2 (Intel 14A-E) [24] |
| Max Camera Input | 48 MP — native USB-C / Thunderbolt sensor ingestion [6] · 64 MP — native USB-C / Thunderbolt sensor ingestion [6] · 96 MP — native USB-C / Thunderbolt sensor ingestion [6] · 128 MP — native USB-C / Thunderbolt sensor ingestion [6] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [24] |
| Thunderbolt Ports | Up to 4 [24] |
| WiFi Chips | 1× X1 chip (4 bands) [24] |
| Cellular | 5G Sub-6 / mmWave, 4G LTE, VoLTE [24] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [24] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [24] |
| Intel® vPro® Eligibility | Hardware-rooted manageability and security platform for business-class systems. [24] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [24] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [24] |
| Package Size | 12mm × 10mm [24] |
| Thermal Solution Specification | OEM-specified [24] |
| Max Operating Temperature | 105°C [24] |
| T Junction Max | 105°C [24] |
| UHE Base / Max Turbo | 7 distinct values, from “1.6 GHz / 3 GHz” to “1.6 GHz / 3.7 GHz” |

### Atom Ultra 500: 25 SKU pages (P3-533H, P3-534DX, P3-535HL, P3-536HXL, P3-537DXL, P3-538DXXL, P5-553H, P5-554DX, P5-555HL, P5-556HXL, P5-557DXL, P5-558DXXL, P7-573H, P7-574DX, P7-575HL, P7-576HXL, P7-577DXL, P7-578DXXL, P9-593H, P9-594DX, P9-595HL, P9-596HXL, P9-597DXL, P9-598DXXL, P9-599HF)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Atom™ Ultra 500 Series Processors (Eventide) [25] |
| Vertical Segment | Mobile (H — Standard Power) [12] · Phone (DX — Dual-ISP Flagship) [12] · Phone (HF — Foldable) [1] |
| Launch Date | Q4 2028 [12] · Q2 2028 [13] |
| Total Tiles on Package | 14 [13] · 15 [12] |
| Recommended Customer Price | 25 distinct values, from “$543 USD” to “$994 USD” |
| Use Conditions | Phone / Tablet [25] |
| Total Physical Cores | 7 [6] · 8 [6] · 10 [12] · 9 [1] |
| Total Logical Threads | 7 [6] · 8 [6] · 10 [12] · 9 [1] |
| Compute Tiles | 0 [25] |
| Total UHP Cores (Solar Eclipse) | Not present [25] |
| Total DP Cores (Sunset Cove) | Not present [25] |
| Total SPE Cores (Venusmont) | Not present [25] |
| Total UHE Cores (Lunar Eclipse) | 2 [18] · 4 [6] · 3 [1] |
| Total LPE Cores (Darkmont) | 5 [6] · 6 [13] · 8 [6] |
| UHP Base / Max Turbo | — [25] |
| UHP V8 HyperBOOST (peak) | — [25] |
| UHE Base / Max Turbo | 11 distinct values, from “1.6 GHz / 4.1 GHz” to “1.6 GHz / 5.1 GHz” |
| LPE Base / Max Turbo | 0.8 GHz / 2.8 GHz [4] · 0.8 GHz / 3 GHz [8] · 0.8 GHz / 2.9 GHz [9] · 0.8 GHz / 3.1 GHz [4] |
| Processor Base Power | 3W [9] · 4W [6] · 5W [6] · 7W [3] · 6W [1] |
| Maximum Turbo Power | 5W [9] · 7W [6] · 9W [6] · 12W [3] · 10W [1] |
| L3 (LP Island, shared) | 8 MB [25] |
| Integrated LP iGPU | Arc® Druid D330 · see dedicated Graphics — Arc Druid section [6] · Arc® Druid D360 · see dedicated Graphics — Arc Druid section [6] · Arc® Druid D390 · see dedicated Graphics — Arc Druid section [13] |
| Integrated Media Engine | QuickSync BionzXR, 1 core · see Media & Imaging section [25] |
| Integrated NPU | LPNPU, 88 TOPS · see AI — LPNPU section [25] |
| Minimum Assured Power (Supersaver) | 0.05W [25] |
| L3 (Compute Tile, shared) | Not present [25] |
| Kache Kore™ L4 / bLLC | Not present · phone-scale package has no room for the bLLC interposer — LPDDR6X is the primary memory tier instead [25] |
| Kache Kore™ Round-Trip Latency | Not applicable [25] |
| Primary Memory Type | LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line [25] |
| Max LPDDR6X Capacity | 9 distinct values, from “12 GB” to “56 GB” |
| LPDDR6X Speed | LPDDR6X-8600 [6] · LPDDR6X-9000 [6] · LPDDR6X-9400 [6] · LPDDR6X-9800 [7] |
| ECC Memory Support | In-band ECC (LPDDR6X) [25] |
| DirectX Support | DirectX 12 Ultimate (FL 12_1) [25] |
| Max Displays Supported | 2 simultaneous native [25] |
| QuickSync BionzXR Cores | 1 core (Intel 06E) — co-developed with Sony Semiconductor [25] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · ~35% lower power than BionzXR for sustained playback [25] |
| IPU Version | Intel IPU 8.2 (Intel 14A-E) [25] |
| Max Camera Input | 64 MP — native USB-C / Thunderbolt sensor ingestion [6] · 96 MP — native USB-C / Thunderbolt sensor ingestion [6] · 128 MP — native USB-C / Thunderbolt sensor ingestion [6] · 160 MP — native USB-C / Thunderbolt sensor ingestion [7] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [25] |
| Thunderbolt Ports | Up to 4 [25] |
| WiFi Chips | 1× X1 chip (4 bands) [13] · 2× X1 chips (8 bands total) [12] |
| Cellular | 5G Sub-6 / mmWave, 4G LTE, VoLTE [25] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [25] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [25] |
| Intel® vPro® Eligibility | Hardware-rooted manageability and security platform for business-class systems. [25] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [25] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [25] |
| Package Size | 12mm × 10mm [25] |
| Thermal Solution Specification | OEM-specified [25] |
| Max Operating Temperature | 105°C [25] |
| T Junction Max | 105°C [25] |

### Core 500: 12 SKU pages (C3-533U, C3-534H, C3-535V, C5-553U, C5-554H, C5-555V, C7-573U, C7-574H, C7-575V, C9-593U, C9-594H, C9-595V)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Core™ 500 Series Processors (Eventide) [12] |
| Vertical Segment | Mobile (U — Ultra-Low-Power) [4] · Mobile (H — Standard Power) [4] · Mobile (V — Efficiency / Always-Connected) [4] |
| Launch Date | Q4 2028 [6] · Q2 2028 [6] |
| Total Tiles on Package | 14 [12] |
| Recommended Customer Price | 11 distinct values, from “$197 USD” to “$409 USD” |
| Use Conditions | Tablet / Laptop [12] |
| Total Physical Cores | 4 [3] · 6 [3] · 8 [3] · 9 [3] |
| Total Logical Threads | 4 [3] · 6 [3] · 8 [3] · 9 [3] |
| Compute Tiles | 0 [12] |
| Total UHP Cores (Solar Eclipse) | Not present [12] |
| Total DP Cores (Sunset Cove) | Not present [12] |
| Total SPE Cores (Venusmont) | Not present [12] |
| Total UHE Cores (Lunar Eclipse) | 2 [3] · 3 [3] · 4 [6] |
| Total LPE Cores (Darkmont) | 2 [3] · 3 [3] · 4 [3] · 5 [3] |
| UHP Base / Max Turbo | — [12] |
| UHP V8 HyperBOOST (peak) | — [12] |
| UHE Base / Max Turbo | 1.6 GHz / 4.3 GHz [4] · 1.6 GHz / 4.6 GHz [4] · 1.6 GHz / 4.2 GHz [4] |
| LPE Base / Max Turbo | 0.8 GHz / 2.7 GHz [4] · 0.8 GHz / 2.8 GHz [4] · 0.8 GHz / 2.6 GHz [4] |
| Processor Base Power | 3W [2] · 5W [4] · 4W [2] · 6W [2] · 8W [1] · 9W [1] |
| Maximum Turbo Power | 5W [2] · 9W [4] · 7W [2] · 10W [2] · 14W [1] · 15W [1] |
| L3 (LP Island, shared) | 8 MB [12] |
| Integrated LP iGPU | Arc® Druid D310 · see dedicated Graphics — Arc Druid section [3] · Arc® Druid D330 · see dedicated Graphics — Arc Druid section [3] · Arc® Druid D360 · see dedicated Graphics — Arc Druid section [3] · Arc® Druid D390 · see dedicated Graphics — Arc Druid section [3] |
| Integrated Media Engine | QuickSync BionzXR, 0 cores · see Media & Imaging section [12] |
| Integrated NPU | LPNPU, 88 TOPS · see AI — LPNPU section [12] |
| Minimum Assured Power (Supersaver) | 0.5W [12] |
| L3 (Compute Tile, shared) | Not present [12] |
| Kache Kore™ L4 / bLLC | 0.5 GB · shared cache interposer at the physical center of the package [3] · 1 GB · shared cache interposer at the physical center of the package [3] · 2 GB · shared cache interposer at the physical center of the package [3] · 3 GB · shared cache interposer at the physical center of the package [3] |
| Kache Kore™ Round-Trip Latency | 12 ns typical [12] |
| Primary Memory Type | Intel® Z-Angle Memory (ZAM) · FOveros-mounted on-package memory [12] |
| ZAM Controllers | 2× dual-channel ZAM controllers, 2–3 TB/s each [12] |
| Max ZAM Capacity | 32 GB + inline ECC [3] · 40 GB + inline ECC [3] · 56 GB + inline ECC [3] · 72 GB + inline ECC [3] |
| ZAM Bandwidth | 3,713 GB/s aggregate [4] · 4,125 GB/s aggregate [4] · 3,575 GB/s aggregate [4] |
| DDR6 / LPDDR6X Support | Not present on this line — ZAM only (on-package) [12] |
| Max DDR6 Capacity | Not applicable [12] |
| DDR6 Speed | Not applicable [12] |
| Max Total Memory | 32 GB unified (ZAM only) [3] · 40 GB unified (ZAM only) [3] · 56 GB unified (ZAM only) [3] · 72 GB unified (ZAM only) [3] |
| ECC Memory Support | Yes — inline ECC correction on both ZAM and DDR6 paths [12] |
| DirectX Support | DirectX 12 Ultimate (FL 12_1) [12] |
| Max Displays Supported | 2 simultaneous native [12] |
| QuickSync BionzXR Cores | Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only [12] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · the primary media block on this line — decode-focused [12] |
| IPU Version | Not present · no camera pipeline on Core 500 [12] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [12] |
| Thunderbolt Ports | Up to 4 [12] |
| WiFi Chips | 1× X1 chip (4 bands) [12] |
| Cellular | 5G Sub-6 / mmWave, 4G LTE, VoLTE [12] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [12] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [12] |
| Intel® vPro® Eligibility | Hardware-rooted manageability and security platform for business-class systems. [12] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [12] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [12] |
| Package Size | 35mm × 30mm [12] |
| Thermal Solution Specification | OEM-specified [12] |
| Max Operating Temperature | 105°C [12] |
| T Junction Max | 105°C [12] |

### Core i500: 20 SKU pages (I3-533H, I3-534HX, I3-535HK, I3-536F, I3-537T, I5-553H, I5-554HX, I5-555HK, I5-556F, I5-557T, I7-573H, I7-574HX, I7-575HK, I7-576F, I7-577T, I9-593H, I9-594HX, I9-595HK, I9-596F, I9-597T)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Core™ i-500 Series Processors (Eventide) [20] |
| Vertical Segment | Mobile (H — Standard Power) [4] · Mobile (HX — High Performance) [4] · Mobile (HK — Unlocked) [4] · Desktop (F — Requires Discrete Graphics) [4] · Desktop (T — Power-Optimized) [4] |
| Launch Date | Q4 2028 [10] · Q2 2028 [10] |
| Total Tiles on Package | 13 [16] · 12 [4] |
| Recommended Customer Price | 8 distinct values, from “$246 USD” to “$510 USD” |
| Use Conditions | Laptop [20] |
| Total Physical Cores | 6 [5] · 10 [5] · 12 [5] · 16 [5] |
| Total Logical Threads | 8 [5] · 14 [5] · 16 [5] · 24 [5] |
| Compute Tiles | 1 [20] |
| Total UHP Cores (Solar Eclipse) | 4 [5] · 6 [5] · 8 [10] |
| Total DP Cores (Sunset Cove) | 2 [5] · 4 [10] · 8 [5] |
| Total SPE Cores (Venusmont) | Not present · Core i500 Compute Tile is UHP + DP only [20] |
| Total UHE Cores (Lunar Eclipse) | Not present · no LP Island on Core i500 [20] |
| Total LPE Cores (Darkmont) | Not present [20] |
| UHP Base / Max Turbo | 2.4 GHz / 5.7 GHz [4] · 2.4 GHz / 5.9 GHz [8] · 2.4 GHz / 5.8 GHz [4] · 2.4 GHz / 5.2 GHz [4] |
| UHP V8 HyperBOOST (peak) | 9.5 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.8 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.9 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.7 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 8.6 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] |
| Processor Base Power | 17 distinct values, from “14W” to “72W” |
| Maximum Turbo Power | 17 distinct values, from “115W” to “99W” |
| L3 Total (all tiles) | 12 MB [20] |
| L3 (Compute Tile, shared) | 12 MB per tile · 12 MB total (1 tile) [20] |
| Kache Kore™ L4 / bLLC | 1 GB · shared cache interposer at the physical center of the package [5] · 2 GB · shared cache interposer at the physical center of the package [5] · 3 GB · shared cache interposer at the physical center of the package [5] · 4 GB · shared cache interposer at the physical center of the package [5] |
| Kache Kore™ Round-Trip Latency | 9 ns typical [20] |
| Primary Memory Type | DDR6 / LPDDR6X (conventional, off-package) — no ZAM on this line [20] |
| Max DDR6 Capacity | 256 GB [20] |
| DDR6 Speed | DDR6-7800 / LPDDR6X-8600 [4] · DDR6-8200 / LPDDR6X-9000 [5] · DDR6-8600 / LPDDR6X-9400 [5] · DDR6-9000 / LPDDR6X-9800 [5] · DDR6-9400 / LPDDR6X-10200 [1] |
| ECC Memory Support | In-band ECC (DDR6) [20] |
| DirectX Support | DirectX 12 Ultimate (FL 12_1) [16] |
| Max Displays Supported | 2 simultaneous native [20] |
| QuickSync BionzXR Cores | Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only [20] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · the primary media block on this line — decode-focused [20] |
| IPU Version | Intel IPU 8.2 (Intel 14A-E) [20] |
| Max Camera Input | 32 MP — native USB-C / Thunderbolt sensor ingestion [5] · 48 MP — native USB-C / Thunderbolt sensor ingestion [5] · 64 MP — native USB-C / Thunderbolt sensor ingestion [10] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [20] |
| Thunderbolt Ports | Up to 4 [20] |
| WiFi Chips | 1× X1 chip (4 bands) [12] · — [8] |
| Cellular | Not present [20] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [20] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [12] · Not present [8] |
| Intel® vPro® Eligibility | Hardware-rooted manageability and security platform for business-class systems. [20] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [20] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [20] |
| Package Size | 35mm × 30mm [20] |
| Thermal Solution Specification | OEM-specified [16] · Unleashed dock (liquid-assisted) or OEM cooler [4] |
| Max Operating Temperature | 105°C [12] · 100°C [8] |
| T Junction Max | 105°C [12] · 100°C [8] |

### Core Ultra 500: 20 SKU pages (U3-533U, U3-534H, U3-535HX, U3-536HK, U3-537V, U5-553U, U5-554H, U5-555HX, U5-556HK, U5-557V, U7-573U, U7-574H, U7-575HX, U7-576HK, U7-577V, U9-593U, U9-594H, U9-595HX, U9-596HK, U9-597V)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Core™ Ultra 500 Series Processors (Eventide) [20] |
| Vertical Segment | Mobile (U — Ultra-Low-Power) [4] · Mobile (H — Standard Power) [4] · Mobile (HX — High Performance) [4] · Mobile (HK — Unlocked) [4] · Mobile (V — Efficiency / Always-Connected) [4] |
| Launch Date | Q4 2028 [10] · Q2 2028 [10] |
| Total Tiles on Package | 17 [16] · 18 [4] |
| Recommended Customer Price | 19 distinct values, from “$271 USD” to “$800 USD” |
| Use Conditions | Premium Laptop / Premium Tablet [20] |
| Total Physical Cores | 21 [5] · 32 [5] · 43 [5] · 56 [5] |
| Total Logical Threads | 23 [5] · 34 [5] · 45 [5] · 60 [5] |
| Compute Tiles | 1 [20] |
| Total UHP Cores (Solar Eclipse) | 2 [5] · 4 [5] · 6 [5] · 8 [5] |
| Total DP Cores (Sunset Cove) | 2 [15] · 4 [5] |
| Total SPE Cores (Venusmont) | 9 [5] · 18 [5] · 27 [5] · 36 [5] |
| Total UHE Cores (Lunar Eclipse) | 4 [20] |
| Total LPE Cores (Darkmont) | 4 [20] |
| UHP Base / Max Turbo | 2.4 GHz / 5.4 GHz [4] · 2.4 GHz / 5.7 GHz [4] · 2.4 GHz / 5.9 GHz [8] · 2.4 GHz / 5.3 GHz [4] |
| UHP V8 HyperBOOST (peak) | 9 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.5 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.8 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 9.9 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] · 8.8 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [4] |
| UHE Base / Max Turbo | 1.6 GHz / 4.3 GHz [4] · 1.6 GHz / 4.6 GHz [4] · 1.6 GHz / 4.7 GHz [4] · 1.6 GHz / 4.8 GHz [4] · 1.6 GHz / 4.2 GHz [4] |
| LPE Base / Max Turbo | 0.8 GHz / 2.7 GHz [4] · 0.8 GHz / 2.8 GHz [4] · 0.8 GHz / 2.9 GHz [4] · 0.8 GHz / 3 GHz [4] · 0.8 GHz / 2.6 GHz [4] |
| Processor Base Power | 14 distinct values, from “10W” to “9W” |
| Maximum Turbo Power | 16 distinct values, from “11W” to “9W” |
| L3 Total (all tiles) | 12 MB [20] |
| L3 (LP Island, shared) | 8 MB [20] |
| Integrated LP iGPU | Arc® Druid D310 · see dedicated Graphics — Arc Druid section [5] · Arc® Druid D330 · see dedicated Graphics — Arc Druid section [5] · Arc® Druid D360 · see dedicated Graphics — Arc Druid section [5] · Arc® Druid D390 · see dedicated Graphics — Arc Druid section [5] |
| Integrated Media Engine | QuickSync BionzXR, 2 cores · see Media & Imaging section [5] · QuickSync BionzXR, 3 cores · see Media & Imaging section [5] · QuickSync BionzXR, 4 cores · see Media & Imaging section [10] |
| Integrated NPU | LPNPU, 20 TOPS · see AI — LPNPU section [5] · LPNPU, 24 TOPS · see AI — LPNPU section [5] · LPNPU, 28 TOPS · see AI — LPNPU section [5] · LPNPU, 32 TOPS · see AI — LPNPU section [5] |
| Minimum Assured Power (Supersaver) | 0.5W [20] |
| L3 (Compute Tile, shared) | 12 MB per tile · 12 MB total (1 tile) [20] |
| Kache Kore™ L4 / bLLC | 2 GB · shared cache interposer at the physical center of the package [5] · 3 GB · shared cache interposer at the physical center of the package [10] · 4 GB · shared cache interposer at the physical center of the package [5] |
| Kache Kore™ Round-Trip Latency | 9 ns typical [20] |
| Primary Memory Type | Intel® Z-Angle Memory (ZAM) · FOveros-mounted on-package memory [20] |
| ZAM Controllers | 2× dual-channel ZAM controllers, 2–3 TB/s each [20] |
| Max ZAM Capacity | 64 GB + inline ECC [5] · 128 GB + inline ECC [5] · 256 GB + inline ECC [5] · 512 GB + inline ECC [5] |
| ZAM Bandwidth | 3,713 GB/s aggregate [4] · 4,125 GB/s aggregate [4] · 4,813 GB/s aggregate [4] · 5,088 GB/s aggregate [4] · 3,575 GB/s aggregate [4] |
| DDR6 / LPDDR6X Support | 3rd dual-channel controller — Core Ultra 500 / Xeon 500 only [20] |
| Max DDR6 Capacity | 1 TB [20] |
| DDR6 Speed | DDR6-7800 / LPDDR6X-8600 [4] · DDR6-8200 / LPDDR6X-9000 [5] · DDR6-8600 / LPDDR6X-9400 [5] · DDR6-9000 / LPDDR6X-9800 [5] · DDR6-9400 / LPDDR6X-10200 [1] |
| Max Total Memory | Up to 1.1 TB unified (ZAM + DDR6) [10] · Up to 1.3 TB unified (ZAM + DDR6) [5] · Up to 1.5 TB unified (ZAM + DDR6) [5] |
| ECC Memory Support | Yes — inline ECC correction on both ZAM and DDR6 paths [20] |
| DirectX Support | DirectX 12 Ultimate (FL 12_1) [16] · DirectX 12 Ultimate (FL 12_2) [4] |
| Max Displays Supported | 2 simultaneous native [16] · 4 [4] |
| QuickSync BionzXR Cores | 2 cores (Intel 06E) — co-developed with Sony Semiconductor [5] · 3 cores (Intel 06E) — co-developed with Sony Semiconductor [5] · 4 cores (Intel 06E) — co-developed with Sony Semiconductor [10] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · ~35% lower power than BionzXR for sustained playback [20] |
| IPU Version | Intel IPU 8.2 (Intel 14A-E) [20] |
| Max Camera Input | 64 MP — native USB-C / Thunderbolt sensor ingestion [5] · 96 MP — native USB-C / Thunderbolt sensor ingestion [5] · 128 MP — native USB-C / Thunderbolt sensor ingestion [5] · 160 MP — native USB-C / Thunderbolt sensor ingestion [5] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [20] |
| Thunderbolt Ports | Up to 4 [20] |
| WiFi Chips | 1× X1 chip (4 bands) [20] |
| Cellular | 5G Sub-6 / mmWave, 4G LTE, VoLTE [20] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [20] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [20] |
| Intel® vPro® Eligibility | Hardware-rooted manageability and security platform for business-class systems. [20] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [20] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [20] |
| Package Size | 35mm × 30mm [20] |
| Thermal Solution Specification | OEM-specified [16] · Unleashed dock (liquid-assisted) or OEM cooler [4] |
| Max Operating Temperature | 105°C [20] |
| T Junction Max | 105°C [20] |

### Core Xeon 500: 6 SKU pages (X7-577HX, X7-578HK, X7-579HKX, X9-597HX, X9-598HK, X9-599HKX)

| Field | V1 values (verbatim) |
|---|---|
| Product Collection | Intel® Core™ Xeon® 500 Series Processors (Eventide) [6] |
| Vertical Segment | Mobile (HX — High Performance) [2] · Mobile (HK — Unlocked) [2] · Mobile (HKX — Overclocked, Unlocked, Xtreme) [2] |
| Launch Date | Q4 2028 [3] · Q2 2028 [3] |
| Total Tiles on Package | 20 [2] · 19 [1] · 24 [2] · 22 [1] |
| Recommended Customer Price | $5,240 USD [1] · $5,340 USD [1] · $6,040 USD [1] · $8,680 USD [1] · $8,080 USD [1] · $9,480 USD [1] |
| Use Conditions | Workstation Laptop / Workstation [6] |
| Total Physical Cores | 204 [3] · 376 [3] |
| Total Logical Threads | 216 [3] · 400 [3] |
| Compute Tiles | 2 [3] · 4 [3] |
| Total UHP Cores (Solar Eclipse) | 16 [3] · 32 [3] |
| Total DP Cores (Sunset Cove) | 12 [3] · 24 [3] |
| Total SPE Cores (Venusmont) | 144 [3] · 288 [3] |
| Total UHE Cores (Lunar Eclipse) | 16 [6] |
| Total LPE Cores (Darkmont) | 16 [6] |
| UHP Base / Max Turbo | 2.4 GHz / 5.9 GHz [4] · 2.4 GHz / 6 GHz [2] |
| UHP V8 HyperBOOST (peak) | 9.8 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [2] · 9.9 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [2] · 10 GHz · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled on battery [2] |
| UHE Base / Max Turbo | 1.6 GHz / 4.7 GHz [2] · 1.6 GHz / 4.8 GHz [4] |
| LPE Base / Max Turbo | 0.8 GHz / 2.9 GHz [2] · 0.8 GHz / 3 GHz [4] |
| Processor Base Power | 34W [1] · 38W [1] · 45W [1] · 41W [1] · 47W [1] · 55W [1] |
| Maximum Turbo Power | 95W [1] · 87W [1] · 116W [1] · 146W [1] · 129W [1] · 176W [1] |
| L3 Total (all tiles) | 24 MB [3] · 48 MB [3] |
| L3 (LP Island, shared) | 8 MB [6] |
| Integrated LP iGPU | Arc® Druid D390 LP · see dedicated Graphics — Arc Druid section [6] |
| Integrated Media Engine | QuickSync BionzXR, 8 cores · see Media & Imaging section [6] |
| Integrated NPU | LPNPU, 88 TOPS · see AI — LPNPU section [6] |
| Minimum Assured Power (Supersaver) | 0.5W [6] |
| L3 (Compute Tile, shared) | 12 MB per tile · 24 MB total (2 tiles) [3] · 12 MB per tile · 48 MB total (4 tiles) [3] |
| Kache Kore™ L4 / bLLC | 3 GB · shared cache interposer at the physical center of the package [3] · 4 GB · shared cache interposer at the physical center of the package [3] |
| Kache Kore™ Round-Trip Latency | 9 ns typical [6] |
| Primary Memory Type | Intel® Z-Angle Memory (ZAM) · FOveros-mounted on-package memory [6] |
| ZAM Controllers | 2× dual-channel ZAM controllers, 2–3 TB/s each [6] |
| Max ZAM Capacity | 1 TB + inline ECC [3] · 2 TB + inline ECC [3] |
| ZAM Bandwidth | 4,813 GB/s aggregate [2] · 5,088 GB/s aggregate [2] · 5,500 GB/s aggregate [2] |
| DDR6 / LPDDR6X Support | 3rd dual-channel controller — Core Ultra 500 / Xeon 500 only [6] |
| Max DDR6 Capacity | 1 TB [6] |
| DDR6 Speed | DDR6-8600 / LPDDR6X-9400 [1] · DDR6-9000 / LPDDR6X-9800 [3] · DDR6-9400 / LPDDR6X-10200 [2] |
| Max Total Memory | Up to 2 TB unified (ZAM + DDR6) [3] · Up to 3 TB unified (ZAM + DDR6) [3] |
| ECC Memory Support | Yes — inline ECC correction on both ZAM and DDR6 paths [6] |
| DirectX Support | DirectX 12 Ultimate (FL 12_2) [6] |
| Max Displays Supported | 4 [4] · 6 [2] |
| QuickSync BionzXR Cores | 8 cores (Intel 06E) — co-developed with Sony Semiconductor [6] |
| MFX QuickSync (Low-Power) | AV2, AV1, H.266, H.265, H.264, VP9 decode · ~35% lower power than BionzXR for sustained playback [6] |
| IPU Version | Intel IPU 8.2 (Intel 14A-E) [6] |
| Max Camera Input | 201 MP — native USB-C / Thunderbolt sensor ingestion [6] |
| Intel® Gaussian & Neural Accelerator | Yes (GNA 5.0) · see AI — GNA section [6] |
| Thunderbolt Ports | Up to 4 [6] |
| WiFi Chips | 2× X1 chips (8 bands total) [6] |
| Cellular | 5G Sub-6 / mmWave, 4G LTE, VoLTE [6] |
| Intel® Wake on Voice | Yes (LPNPU-powered; always-on) [6] |
| Intel® Wake on Wi-Fi (SONAR) | Yes [6] |
| Intel® vPro® Eligibility | Hardware-rooted vPro for Xeon-class manageability and fleet security. [6] |
| Microsoft Pluton 2.1 | Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root. [6] |
| Intel® Gaussian & Neural Accelerator (GNA) | Milliwatt-class always-on audio inference — see AI — GNA section. [6] |
| Package Size | 58.5mm × 51mm [6] |
| Thermal Solution Specification | Datacenter liquid / air, OEM-specified [6] |
| Max Operating Temperature | 105°C [6] |
| T Junction Max | 105°C [6] |


## 5. Where the V2 hub and families work missed or contradicted V1

Each row gives the V1 quote, then what the V2 docs did. The quotes are in sections 2 to 4. "Fixed" means a later round already corrected it, but it is listed because it happened.

| # | V1 says (verbatim, ref) | V2 hub/families work did | Kind |
|---|---|---|---|
| M1 | "an integrated 5G modem" (hub L1370); "5G Sub-6 + mmWave · 4G LTE · VoLTE" (hub L1386; SKU Cellular on Atom, Atom Ultra, Core 500, Ultra, Xeon; i500 "Not present") | No modem anywhere: the IDLE-LEDGER, ACTIVE-LEDGER, phone hours and family docs never booked cellular idle or active power. | Miss |
| M2 | SKU AFFINITY Supersaver: "0.5W … ~140h on a 70Wh battery"; Efficiency C9 1.7 W ~41.2 h, I9-594HX 1.8 W ~38.9 h, U7-574H 2.4 W ~29.2 h, U9-595HX 3.1 W ~22.6 h, X9-599HKX 5.7 W ~12.3 h; phones 0.05 W ~370 h, 0.3 W ~61.7 h on 18.5 Wh | V2 hours (111 to 191 h, whole laptop including the panel) were never set against V1's package-only hours, and the basis difference was never stated. | Miss |
| M3 | Darkmont "0.18W / core" min operating power, "1–5W active" LPE-only system draw (hub L359-369) | ACTIVE-LEDGER books Arctic Wolf at about 0.15 W per running core. This is a Francis decision (Dec 17, PR 397) that supersedes V1 Darkmont. The clash is quoted in ACTIVE-LEDGER §4b. | Superseded (Francis), clash quoted |
| M4 | Partners: "Lightmatter USA (photonic interconnect IP)" (hub L127, L148); Sony (BionzXR, IPU); "Co-developed with Bang & Olufsen" (hub L1230); "Intel® Killer™ × OPPO SignalBoost S1" (hub L1366); "Ford Mustang V8 cylinder-offset firing pattern" (hub L208, L392); "Pluton 2.1 is also included" (hub L1448) | The hub doc `eventide.md` names none of them. | Miss |
| M5 | Full V1 technology set (nodes, five core architectures, Elementalist, XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 / XeLL, V8 HyperBOOST, TBM 5.0, Sonoral/AcoustX, and the others in section 7) | The hub doc only listed V2 additions, so V1 technologies were left out instead of carried in. | Miss (Francis rule, Dec 18) |
| M6 | 14A-E tiles carry "SmartSound, Wake-on-Voice" (hub L116); "Wake-on-Voice · SONAR · TD Co-Pilot" (hub L1155) | Round 3m gave Core i500 a new IO-tile microcontroller as its always-on home. V1's 14A-E SmartSound/Wake-on-Voice path was never checked first. | Miss |
| M7 | Atom 500 hub card: "No HNPU, no Kache Kore, no BionzXR" (hub L1566); SKU: "Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only"; the family page lists BionzXR | V2 DEFAULTS chose "present" from the family page alone. The 2-against-1 split was not raised as a question. | Contradiction (open) |
| M8 | Druid D390 "Always-on in Eventide" (hub L873), "Standby · low-activity · full (no shutdown)" (hub L891), "3W sustained active floor" (hub L702); Atom SKU "Min 0.3W standby, max ~3W active" | The idle ledgers book Druid fully cut. Francis's Dec 17 ruling covers this, but the docs never quoted the V1 behaviour they supersede. | Superseded, not cited |
| M9 | SKU package sizes: Atom/Atom Ultra 12×10 mm; Core/i500/Ultra 35×30 mm; Xeon 58.5×51 mm | DEFAULTS row 9 (package) ignored them. | Miss |
| M10 | Atom SKU UHE counts: A9 3 UHE, P9-598DXXL 4 UHE, P7-574DX 2+8; hub "0-2× Lunar Eclipse (UHE …) + 6-8× Darkmont" (hub L1562) | V2 family docs used the hub range and never noted the SKU counts above it. | Miss |
| M11 | "LPNPU + GNA managed", "LPE cores only", "0Hz refresh-on-demand", "Typical TDP 0.5–5W" (AFFINITY Supersaver, hub L1632-1649) | V2 idle/active treated refresh on demand and the LP-only mode as new. They are V1 AFFINITY Supersaver behaviour. | Re-proposed V1 |
| M12 | "On Battery 0.5W – 45W envelope", "On Adapter 15W – 175W", "Docked Up to 2,000W" | V2 docs used the Francis 0.5–15 W dynamic curve without quoting the V1 envelopes it sits inside. | Not cited |
| M13 | 2DKR "<1W active · <0.1W idle · 0W GPU overhead" (hub L732); LPNPU "88 TOPS, <1.4W, always-on" (hub L580), "never sleeps" (hub L1144); GNA "sub-milliwatt power" (hub L1265) | The ledgers used tile-thread V2 figures without listing these V1 ceilings beside them. | Not cited |
| M14 | i500 SKU pages: GNA 5.0 "5 TOPS AI (NPU)", "Wake on Voice Yes (LPNPU-powered)"; Desktop F "Requires Discrete Graphics", no Wi-Fi, 2DKanvas only, Tj 100 °C; T "Power-Optimized" | The F and T suffixes were never covered in the i500 doc. (GNA/LPNPU on i500 follows the family page, which wins.) | Miss |
| M15 | Kache Kore "4 GB" (hub); SKU latencies 9 and 12 ns; tooltip "~8ns" | V2 took ~8 ns from the tile page and did not list the 9/12 ns SKU values. | Not cited |
| M16 | Round 3k built family figures from SKU pages before the family-page ruling | Fixed in PR 780 (family pages win). | Fixed |
| M17 | Atom/Atom Ultra use LPDDR6X, no ZAM, no Kache (family pages, SKU pages) | Early pitches assumed ZAM on Atom, and Atom LPDDR6X was left out of idle. Fixed in rounds 3k/3l. | Fixed |
| M18 | i500 has no NPU or GNA (family page) | Round 3l put the always-on home on the GNA. Fixed in round 3m (and see M6). | Fixed |

## 6. Conflicts inside V1 (hub vs family vs SKU), with the rule applied

| # | Hub | SKU pages | Family page | Which wins |
|---|---|---|---|---|
| C1 | "DirectX 13, Vulkan 1.4, OpenCL 3.1" (hub L861) | "DirectX 12 Ultimate (FL 12_1/12_2)" | — | Hub (SKU is generated) |
| C2 | "6 simultaneous native" displays (hub L1304) | "2 simultaneous native" on most parts; 4 or 6 on HX/Xeon | — | Open |
| C3 | vPro "Yes — Xeon 500 class" (hub L1464) | vPro eligibility on all SKUs | — | Open |
| C4 | "12 Discrete Tile Domains" (hub L1114) | Tile totals 12 to 24 | — | Open |
| C5 | "KILLER X1" banner (hub L43) | "X1 chip" | Killer S1 (hub L1366) | S1 (tile section) |
| C6 | Elementalist "Up to ×1 Arc E1080" (X-suffix only) (hub L1516); lineup E1080/E770/E750/E580/E560/E390/E380/E310 | U3-535HX E580, U5-555HX E770, U7-575HX **E980** (not in the hub lineup), U9-595HX E1080, X7 E1080 ×2/×1/×2, X9 E1080 ×4/×2/×4 | — | Open (Francis decided Elementalist on every Core Ultra part) |
| C7 | Druid lineup D390/D380/D310 (hub L1066) | D310/D330/D360/D390 | — | Open (on the Druid list) |
| C8 | "Up to 1 TB ZAM" (hub L1339) | — | — | X9 2 TB (Francis decision) |
| C9 | "2× dual-channel ZAM controllers for 5–6 TB/s effective" (hub L1329) | 2–3 TB/s per controller | — | V2 per-family bandwidth (ZAM PR 790), rejected with the rest |
| C10 | HNPU sits in the "Compute Tile" | HNPU peaks C9 32, U3 84, U5 140, U7-574H 156, U7-575HX 182, U9 224, X9 256 TOPS | Core 500 "low-power config"; Core 500 has no Compute Tile | Family page |
| C11 | — | Core 500: "IPU Not present · no camera pipeline on Core 500" | — | Open |
| C12 | Atom 500 "no BionzXR" (hub L1566) | "Not present" | Lists BionzXR | Family page (by the rule) but 2-against-1, open |


## 7. V1 technology roster and V2 status

Francis's rule (Dec 18): every V2 doc must carry every V1 technology unless V2 supersedes it, and then it must name the replacement. All V2 *proposals* are rejected, so the status column shows only two things: **V1, kept** or **superseded by a Francis decision**. The same roster is copied into [../../eventide.md](../../eventide.md).

| V1 technology (hub ref) | V1 role, short | V2 status |
|---|---|---|
| Intel 04A, 0.4 nm GAA, GaNSi gate (hub L52-72) | Compute, Kache Kore, iGPU, HNPU | V1, kept (node locked, Francis) |
| Intel 06E, 0.6 nm (hub L10) | Low Power Island, Druid, BionzXR, LPNPU, UHE/LPE | V1, kept (locked) |
| Intel 14A-E (hub L11, L116) | MFX, IPU 8.2, 2DKR, vPro/Pluton, network IO, SmartSound, Wake-on-Voice, display logic | V1, kept (most locked node) |
| FOveros 2.0 photonic, with Lightmatter USA (hub L12, L127, L148) | Photonic tile interconnect | V1, kept (locked) |
| UHP Solar Eclipse (hub L566) | 04A P-class core | V1, kept |
| DP Sunset Cove (hub L568) | 04A core | V1, kept |
| SPE Venusmont (hub L570) | 04A core | V1, kept |
| UHE Lunar Eclipse (hub L572) | 06E, "Next-Gen Lunar Lake Heir" (hub L320) | V1, kept |
| LPE Darkmont (hub L357, L574): "0.18W / core", "1–5W active" | 06E E-core | **Superseded: Arctic Wolf** (Francis), at about 0.15 W per running core (Francis, Dec 17, PR 397). The V1 0.18 W is kept only as a quoted clash. |
| V8 HyperBOOST, Ford Mustang 1-4-6-3-8-5-7-2 firing (hub L13, L208, L392, L557) | UHP octet burst firing, effective 10 GHz | V1, kept |
| TBM 5.0 (hub L212, L557) | Max Turbo, feeds V8 firing windows | V1, kept |
| Hardware Thread Director tile (hub L193-200, L554-560) | Hardware scheduling; powers tiles down in µs, wakes them below OS visibility | V1, kept. Rule: HWTD gates every feature (Francis). |
| System AFFINITY (hub L542, L1611-1649): Battery 0.5–45 W, Adapter 15–175 W, Docked up to 2,000 W; Supersaver "0Hz refresh-on-demand", "LPNPU + GNA managed" | Envelope instruction to HWTD | V1, kept. The laptop curve is the 0.5–15 W dynamic curve (Francis); AFFINITY only instructs HWTD. |
| Kache Kore L4, "4 GB bLLC" (hub L72, L165, L857) | SoC-wide last-level cache | **Sizes superseded by the Francis Dec 17 card:** Core 500 2–12, i500 4–12, Ultra 8–12, Xeon 12/16 GB. Atom: none (V1). |
| L3 24 MB per Compute Tile | CPU L3 | V1, kept (Francis) |
| ZAM memory + ZAM controller (hub L1323-1343): "Up to 1 TB ZAM", "5–6 TB/s effective" | Main memory on ZAM families | **X9 capacity superseded: 2 TB (256 GB × 8)** (Francis). Access cell: IGZO M1 (Francis, Dec 18). Atom: LPDDR6X; i500: DDR6 (V1 family pages). |
| Arc Elementalist Xe5, E1080 lineup (hub L14, L1516) | Performance iGPU | V1, kept. Francis: Elementalist on every Core Ultra part. |
| Arc Druid Xe4E, D390/D380/D310 (hub L97, L702, L873-893): "3W sustained active floor", "full (no shutdown)" | Low-power iGPU | **Always-on behaviour superseded:** Druid may power off with no 3D; HWTD cuts its rail (Francis). Own Xe4E ISA kept. |
| 2DKR / 2DKanvas (hub L40, L732): "<1W active · <0.1W idle" | 2D desktop renderer | V1, kept |
| XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ (hub L745-790) | Upscaling, frame generation, latency | V1, kept |
| HNPU, "256 TOPS NPU" (hub L15, L33) | Main NPU | V1, kept (family pages: Core Ultra up to 256, Xeon 256, Core 500 low-power config, Atom/i500 none) |
| LPNPU, "88 TOPS, <1.4W, always-on", "never sleeps" (hub L580, L1144) | Always-on prediction | V1, kept (none on i500, per the family page) |
| GNA 5.0 audio AI path, "sub-milliwatt" (hub L1259-1265) | Audio AI | V1, kept (none on i500, per the family page) |
| QuickSync BionzXR, 8-core transcoder with Sony Semiconductor (hub L1161-1163) | High-performance media | V1, kept. "World-First AV2 Encode" (hub L16). |
| MFX QuickSync (hub L1192-1194) | Always-on low-power decode | V1, kept |
| IPU 8.2 (hub L39, L116) | Camera pipeline | V1, kept (Core 500 SKU: not present, open) |
| Klangkerne audio engine with Bang & Olufsen (hub L1228-1235) | Audio DSP | V1, kept |
| SoRT acoustic ray tracing, AcoustX, Sonoral API (hub L397-400) | Silicon on Klangkerne; driver; open API | V1, kept |
| SmartSound, Wake-on-Voice (hub L116, L1155) | 14A-E always-on audio | V1, kept |
| Display Engine, iDP, "16K@1200Hz" (hub L1275-1294) | Display | V1, kept |
| Killer × OPPO SignalBoost S1, up to 2 chips, integrated 5G modem (hub L1364-1386) | Wi-Fi, cellular | V1, kept |
| IO: Thunderbolt 6 (160 Gbps), PCIe 6.0, USB4 Gen 5, NVMe 3.0, 2.5GbE (hub L1404-1407) | IO tile | V1, kept |
| PSM: EGP, CSME 2.0 (AMT, DRM), Silicon Security Engine, Microsoft Pluton 2.1, vPro, Intel TDT AI (hub L1439-1468) | Security | V1, kept |
| Low Power Island, UHE+LPE (hub L97) | Low-power cluster | V1, kept (none on i500, per the family page) |
