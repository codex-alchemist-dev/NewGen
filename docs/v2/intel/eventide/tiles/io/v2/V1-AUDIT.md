# I/O tile: verbatim V1 audit (Dec 18)

**Status:** On Dec 18 (11:03 UTC) Francis rejected every V2 proposal from this thread: *"imma reject ALL of your proposals for now. this does not inspire confidence that ANY of your threads ever even analyzed their V1s"*. Every IO V2 item (IO-A to IO-S) is now **REJECTED**. The decisions Francis made himself still stand; they are listed in §4.

This audit re-reads every V1 page that mentions the I/O tile. Each fact below is quoted word for word from the live V1 site on `main`, with its page and section. §5 lists every place the V2 work missed or contradicted V1.

Precedence (Francis, Dec 18): the SKU pages were generated and are partly wrong, so where they conflict with a family page, the family page wins.

Pages read in full: `Intel/Eventide/Tile/IO`, the hub `Intel/Eventide/` (14A-E node, FOveros 2.0, I/O Controller, PSM, Unified Platform Fabric, AFFINITY), `Tile/Display`, `Tile/ZAM` (DirectStorage 2.0), `Technology/ThreadDirector`, `Tile/PSM`, `Tile/IPU`, `Tile/BionzXR`, `Tile/Klangkerne`, `GPU/Elementalist`, all six `Family/*` pages and all 107 `SKU/*` pages (I/O fields, tabulated).

---

## 1. The I/O tile page (`Tile/IO`)

**Header**
- "Intel Collaboration"
- "I/O Controller · Intel 14A-E"
- "Every Wire. Every Protocol. One Tile."
- "All wired connectivity from a single isolated tile — Thunderbolt 6, PCIe 6.0, NVMe 3.0, USB4 Gen 5, and 2.5GbE — with Intel Need Technologies ensuring bandwidth is always allocated to what matters most."
- Stat row: "160 Gbps Thunderbolt 6 Symmetric" · "240 Gbps Bandwidth Boost Unidirectional" · "24 GB/s NVMe 3.0 Sequential Read" · "4 × Thunderbolt 6 Ports"

**Thunderbolt 6: The Next-Gen Fabric**
- "Thunderbolt 6 represents a generational leap from Thunderbolt 5. Built on the USB4 v2 foundation , TB6 delivers 160 Gbps symmetric bandwidth — doubling the 80 Gbps of TB5 and increasing the bandwidth-boosted ceiling to 240 Gbps unidirectional when display-intensive downstream devices demand asymmetric allocation."
- TB5 column: "80 Gbps symmetric" · "120 Gbps Boost (unidirectional)" · "PCIe Gen 4 tunnelling (32 Gbps per ×4)" · "DP 2.0 UHBR13.5 support" · "USB4 v1.0 base"
- TB6 column: "160 Gbps symmetric" · "240 Gbps Boost (unidirectional)" · "PCIe Gen 5 tunnelling (64 Gbps per ×4)" · "DP 2.1 UHBR20 tunnel" · "USB4 v2.0 base"
- "Four TB6 ports allow daisy-chaining and parallel tunnelling of multiple high-bandwidth protocols. Each port supports full backward compatibility with Thunderbolt 3, 4, 5, and USB4 v1.0 devices — a critical advantage for installed base adoption."
- "Bandwidth Boost is the game-changer: when an external display with iDP or DP 2.1 UHBR20 is connected, the I/O tile dynamically allocates up to 240 Gbps unidirectional to that port, ensuring zero display tearing or latency spikes even under saturated PCIe/storage load."

**PCIe 6.0: The Backbone**
- "PCIe 6.0 introduces PAM4 (Pulse Amplitude Modulation 4-level) signalling and achieves 64 GT/s per lane — a full 2× bandwidth jump over PCIe 5.0. Within the I/O tile, PCIe 6.0 ×4 configurations deliver up to ~24 GB/s sequential throughput, unlocking the next generation of high-speed NVMe SSDs and memory-attached devices."
- "Role in the I/O ecosystem: PCIe 6.0 feeds both the NVMe subsystem (for ultra-fast storage) and high-bandwidth peripherals (external accelerators, media interfaces). A separate lane pool from the TB6 controller ensures that NVMe reads never starve due to competing TB6 traffic."
- "The Eventide I/O tile also reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel that bypasses contention with storage and general I/O, keeping frame rates locked to the display refresh rate even under peak system load."

**Intel Need Technologies: QoS by Design**
- "Intel Need Technologies is a proprietary QoS (Quality-of-Service) framework built into the I/O Controller tile. When bandwidth becomes contested — all four TB6 ports active, simultaneous NVMe write, external GPU demand, and audio streaming — Need Technologies enforces a latency-critical priority stack that prevents any single workload from degrading user experience."
- Tier 1, "Display Tunnels (iDP / DP 2.1)": "Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs."
- Tier 2, "Audio Streams (Klangkerne Protocol)": "Jitter-protected. Zero-dropout guarantee for USB Audio and Thunderbolt audio bridging."
- Tier 3, "Storage (NVMe / PCIe SSDs)": "Scheduled reads/writes. Preemptable only by Tiers 1–2, ensuring predictable I/O latency."
- Tier 4, "PCIe Peripherals (GPUs, Accelerators)": "Best-effort allocation. Competing high-speed devices share remaining bandwidth fairly."
- Tier 5, "USB Bulk Transfer (Mass Storage, Hubs)": "Background. Fills remaining capacity; preemptable at any time by higher tiers."
- "This hierarchical model ensures that real-time workloads never interfere with user perception . The Eventide PSM (Power & Security Management) tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits."

**Full Interface Specifications** (Interface · Speed · Lane Configuration · Max Ports · Primary Protocol)
- "Thunderbolt 6 · 160 Gbps (sym) / 240 Gbps (boost) · ×2 physical lanes (PAM4) · 4 · USB4 v2 / DP 2.1 UHBR20 / PCIe Gen 5"
- "PCIe 6.0 · 64 GT/s per lane · ×4 (NVMe) / variable · 2 (independent) · NVMe 3.0 / High-BW Peripherals"
- "NVMe 3.0 · ~24 GB/s sequential · PCIe 6.0 ×4 · 2 · M.2 2280 / U.2 Form-Factor"
- "USB4 Gen 5 · 80 Gbps · ×2 physical lanes · 2 (shared with TB6) · USB 3.2 Gen 2x2 / Alt Mode"
- "Intel 2.5GbE · 2.5 Gbps · ×1 lane (PCIe Gen 3) · 1 · Ethernet 802.3bz"
- "DisplayPort (via TB6) · DP 2.1 UHBR20 · 80 Gbps aggregated · 2 (simultaneous) · iDP over TB6 tunnel"

**Security & DMA Protection**
- "VT-d Remapping": "Direct Memory Access (DMA) remapping isolates each TB6 port and PCIe device to a separate IOMMU domain. Rogue peripherals cannot read/write host memory."
- "TB6 DMA Security": "All Thunderbolt 6 devices must pass Intel DMA Security Certification. The I/O tile controller enforces whitelist validation and rate-limiting on each TB6 port."
- "Per-Port Isolation": "Each TB6 and PCIe port has its own VT-d domain context. If one port is compromised, the others remain isolated."
- "PSM Coordination": "The PSM tile monitors for DMA abuse (excessive memory access, latency anomalies) and can hot-disable a port or enforce stricter rate-limits in real-time."
- "Intel vPro Active Management Technology (AMT) extends security to the I/O layer. The PSM tile and I/O Controller communicate over a dedicated, encrypted channel, enabling out-of-band threat detection, remote diagnostics, and secure port management even when the main OS is offline."

**Real-World Use Cases**
- External GPU: "160 Gbps TB6 bandwidth delivers 80+ Gbps sustained to a Thunderbolt eGPU enclosure, avoiding the PCIe bottleneck of traditional docking. Real-time 3D rendering stays smooth even with simultaneous NVMe writes."
- 24 GB/s External SSD: "PCIe 6.0 ×4 directly routes to hot-swap NVMe slots. Video editors working with 6K RAW footage achieve near-internal-drive throughput, with Need Technologies protecting from stalls during display or audio streaming."
- 16K Display via iDP/TB6: "Thunderbolt 6 with DP 2.1 UHBR20 unlocks true 16K@60Hz or 12K@120Hz over a single cable. The Bandwidth Boost feature ensures zero frame drops even if the GPU is saturating PCIe lanes."
- Daisy-Chain Studio Peripherals: "Four TB6 ports support daisy-chaining multiple audio interfaces, MIDI controllers, and video capture cards. Klangkerne QoS keeps audio latency locked at <1 ms regardless of downstream congestion."

## 2. Other V1 pages that mention the I/O tile

**Hub, Intel 14A-E node card**
- "Extended Mature Node" · "Battle-proven 14A for cost-optimal, reliable ancillary tiles"
- "Process generation 14A architecture, extended yield variant (14A-E)" · "RibbonFET generation 3rd-gen RibbonFET with Backside Power Delivery" · "Extension differences Wider design rules for higher yield; SRAMs optimized for density" · "Cost role Most cost-efficient node on package; reduces BOM on non-critical tiles"
- "Tiles built on 14A-E MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"

**Hub, FOveros 2.0 card**
- "FiberOptic-VEROS Photonic Interconnect" · "World-first photonic tile interconnect in a consumer package" · "Co-developed with Lightmatter USA (photonic interconnect IP)"
- "Interconnect medium Silicon photonic waveguides; on-package optical mesh" · "Bandwidth (tile-to-tile) Up to 448 Tbps aggregate photonic bandwidth" · "Latency vs copper ~70% lower tile-to-tile signaling latency vs Foveros 1.0 copper" · "Signal power ~0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth" · "Modulation PAM-8 silicon photonic ring modulators; 1310nm wavelength" · "Electrical fallback Hybrid copper+photonic; copper used for low-latency control paths"
- "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper."
- The package map pairs "MEDIA + I/O" with "BIONZXR + IPU".

**Hub, I/O Controller card ("Platform I/O Controller · Intel 14A-E")**
- "Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE · Intel 14A-E"
- "The centralised I/O tile governing all wired external connectivity. Houses the Thunderbolt 6 controller (160 Gbps symmetric), the PCIe 6.0 root complex, USB4 Gen 5 (80 Gbps), NVMe 3.0 storage interface, and Intel 2.5GbE Ethernet — all coordinated from a single tile on Intel 14A-E. Thunderbolt 6's Bandwidth Boost mode delivers up to 240 Gbps unidirectional for display-intensive workloads, and PCIe 6.0 ×4 feeds NVMe at up to ~24 GB/s sequential read."
- "The TB6 controller carries Intel Need Technologies — the platform's QoS arbitration framework that prioritises latency-critical tunnels (display, audio) over PCIe/USB bulk transfers when bandwidth is contested."
- Spec rows: "TB6 Ports Up to 4× TB6 / USB4 Gen 5 ports" · "PCIe PCIe 6.0 root complex (storage / peripherals)" · "NVMe NVMe 3.0 · PCIe 6.0 ×4 · ~24 GB/s" · "USB USB4 Gen 5 (80 Gbps) · USB 3.2 Gen 2×2" · "Ethernet Intel 2.5GbE on-package" · "TB6 Compat. Backward compat. TB4, TB5, USB4, USB-C"

**Hub, PSM card**
- "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E"
- "DMA Protection Intel VT-d · DMA remapping · CET shadow stack" · "Power Management Platform PUNIT · all-tile sleep/wake sequencing"

**Hub, Unified Platform Fabric**
- "Every tile in the Eventide Tile Mosaic is interconnected by the Lightmatter photonic FOveros 2.0 fabric — providing coherent, low-latency access to the ZAM unified memory pool from CPU, GPU, NPU, audio, display, and I/O domains simultaneously."

**Hub, AFFINITY, and the Thread Director page: the dock**
- Hub: "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing), the display drops below the industry 1Hz floor to true refresh-on-demand, and the OS itself stops ticking until the next event. Even the monstrous Core™ Xeon® 9 can AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine."
- Hub: "🧊 Docked · Up to 2,000W envelope · Specialized cooling + power-delivery dock: V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed — up to 2,000W on the top Core™ Xeon® 9." and "⚡ COOLING + POWER-DELIVERY DOCK REQUIRED · TOP CORE™ XEON® 9 REACHES FULL 2,000W"
- Thread Director: "A specialized cooling + power-delivery dock feeds the package directly — up to 2,000W on the top Core™ Xeon® 9." and "⚡ HIGH-END SKUs · DOCK PROVIDES POWER + LIQUID-ASSISTED COOLING · X9-599HKX REACHES FULL 2,000W"
- Thread Director: "The Thread Director lives inside the FOveros 2.0 interconnect fabric — a smart mux/demux layer between cache, cores, GPU command queues, and I/O. It receives telemetry from every tile and makes dispatch decisions before the OS scheduler even sees a runnable thread ."
- Thread Director, step 05: "If a thread's character changes — compute-bound turns I/O-bound — migrate it and remember the lesson."
- Thread Director: "orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency"
- Family page, Xeon 500: "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked"

**Display tile (`Tile/Display`, "Unified Display Engine · Intel 14A-E")**
- "Both the LPiGPU (Low-Power Integrated GPU) and HPiGPU (High-Performance Discrete GPU) connect to a unified display fabric via PCIe 6.0 ×16×3."
- "iDP is tunnelled over three independent PCIe 6.0 ×16 lanes —hereafter referred to as ×16×3 configuration."
- "Three independent lanes sum to ~ 768 Gbps raw PCIe bandwidth dedicated to display delivery alone." Elsewhere on the page: "PCIe 6.0 ×16×3 theoretical peak: ~786 Gbps."
- "Partnership Note: Eventide supports VESA DisplayPort 2.1b alliance standards and HDMI Forum certification for extended-reach external display scenarios. For maximum bandwidth and color fidelity, iDP 1.0 over PCIe 6.0 ×16×3 is the native path; DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges to legacy display ecosystem"
- Hub Display card: "iDP 1.0 (Intel Display Protocol, an in-house eDP derivative over PCIe 6.0 ×16×3), capable of 16K at 1200Hz" · "iDP Count Up to 2× iDP ports"

**ZAM tile, DirectStorage 2.0 (`Tile/ZAM`, section 05)**
- "Intel DirectStorage 2.0 is the vertically integrated data pipeline that eliminates every bottleneck between NVMe storage and the GPU framebuffer. The pipeline has four tiers : NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory."
- "What makes this “vertical integration” is that Intel controls every layer: the NVMe controller, the PCIe 6.0 PHY, the DDR6 memory controller, the ZAM controllers, the Kache Kore bLLC, and the GPU L2/L1 caches. Every handoff between tiers is optimised in hardware , with zero CPU staging overhead and zero driver-managed buffer copies."
- "The Hardware Thread Director coordinates the pre-fetch engine, using workload classification to predict which data will be needed next and begin staging it before the GPU requests it."
- Data-flow figure: "NVME STORAGE · PCIe 6.0 · SSD Assets · ~32 GB/s"
- "Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a third dual-channel memory controller supporting standard DDR6-9600+ or LPDDR6X-10400 memory … and as the staging buffer in the DirectStorage 2.0 pipeline"

**PSM tile (`Tile/PSM`)**
- "It provides out-of-band access, hardware DRM enforcement, and secure firmware loading for all other processor tiles — including compute, I/O, and memory controllers."
- "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."
- "VT-d (IOMMU) I/O Memory Management Unit. DMA devices are restricted to assigned memory ranges, preventing rogue devices from reading arbitrary RAM."

**IPU and BionzXR (Sony camera path over the I/O ports)**
- IPU: "Plug-and-play tethering with α7 IV, α1 II, FX3/FX6 MK II, and all Sony TB5-enabled cameras."
- IPU: "IPU 8.2 enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode."
- IPU: "Single USIC (Universal Serial Interface Controller) negotiates all framing, pipeline tuning, and metadata exchange."
- BionzXR: "When a Sony α-series camera is tethered via USB-C or Thunderbolt 5 , the IPU 8.2 and BionzXR tile establish a direct RAW pipeline." and "ProRes 8K@120fps recording directly to NVMe SSD"
- Hub: "Camera Integration Sony USB-C / TB5 plug-and-play RAW ISP"

**Klangkerne ("Audio Engine · Intel × Bang & Olufsen")**
- "First-party devices — Sony, Bang & Olufsen, OPPO, Asus — ship signed transducer profiles, handshaken over the OPPO networking tile's BT/USB negotiiation and loaded from ZAM in under 0.2 ms."
- Sonica: "enabling sub-10ms latency audio I/O"

**Elementalist**: "PCIe presentation single device" (four E1080 tiles over FOveros 2.0); "no PCIe wall".

## 3. Family and SKU pages

**Family pages** (they win over the SKU pages):
- Core i500: "Compute Tile only, no LP Island, no NPU, no ZAM" · "Solar Eclipse (UHP) + Sunset Cove (DP) only" · "No Low Power Island — classic always-on design" · "Conventional DDR6 — no Z-Angle Memory"
- Core 500: "No Compute Tile — LP Island only" · "Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)" · "Z-Angle Memory (ZAM), on-package, fanless"
- Core Ultra 500: "Single Compute Tile with limited SPE cores" · "Full Low Power Island — UHE + LPE" · "Z-Angle Memory + optional DDR6 expansion"
- Atom 500: "The Eventide architecture in a phone SoC" · "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory — no ZAM, no DDR6" · "0.05W Idle floor"
- Atom Ultra 500: "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory, higher capacity than Atom 500"
- Xeon 500: "Up to 4× Compute Tiles" · "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked"
- None of the six family pages mentions the I/O tile, Thunderbolt, PCIe, USB, NVMe, UFS or Ethernet.

**SKU pages** (107 pages, generated; tabulated by family letter: A = Atom, P = Atom Ultra, C = Core, I = i500, U = Ultra, X = Xeon)
- "Thunderbolt Version": "Thunderbolt 6 · 160 Gbps symmetric / 240 Gbps boost; supports Intel×Sony eDP 2.0 tunnel" on 99 pages. The other 8 pages are the i500 F and T parts (I3-536F, I3-537T, I5-556F, I5-557T, I7-576F, I7-577T, I9-596F, I9-597T), which read "Thunderbolt 6 (host, optional) · …".
- "Thunderbolt Ports": "Up to 4" on all 107, phones included.
- "USB Specification": "USB4 Gen 4×2 (80 Gbps), USB 3.2 Gen 2×2" on 95; on all 12 Core 500 pages, "USB4 Gen 3×2 (40 Gbps), USB 3.2 Gen 2×2".
- "PCI Express Configurations" / "Max # of PCI Express Lanes": A, P and C "1×8, 2×4" / 16; I and U "1×16, 2×8" / 28; X "1×16, 2×8, 4×4, 8×2" / 64.
- "Intel® Volume Management Device (VMD)": "Hardware-level NVMe RAID and hot-plug management via the I/O tile." on all 107, phones included.
- 58 pages: "PCIe 6.0 NVMe · ~24 GB/s sustained via I/O tile". 49 phone pages: "UFS 5.0 · ~7 GB/s sustained · phone tiers use on-board UFS, not an NVMe slot" and "UFS 5.0 → LPDDR6X hot data · no Kache Kore staging tier on this line".
- Storage path: "NVMe → DDR6 staging → ZAM runtime → Kache Kore™ bLLC hot data" (38) and "NVMe → DDR6 → Kache Kore™ bLLC hot data" (20, the i500 pages). The i500 pages also carry the tooltip "a staged data path from DDR6 through ZAM to the Kache Kore bLLC", which conflicts with the i500 family page's "no ZAM".
- "Max Camera Input … native USB-C / Thunderbolt sensor ingestion" (32 to 201 MP).
- Dock: "Unleashed requires a compatible cooling + power-delivery dock and is only exposed on unlocked SKUs" (58); "Liquid-assisted power-delivery dock required" (12); "Dock power delivery only" (12).
- "Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA" (all 107).

## 4. Decisions Francis made himself (they stand)

- Node locks (Dec 16): 14A-E, FOveros 2.0. Approved post-lock FOveros changes: comb-fed coherent receive with 16-QAM primary and PAM-8 fallback, Sb2Se3 non-volatile trim.
- 14A-E standards baseline (approved with "everything in … 14A-E", Dec 16): 10GbE on the I/O tile (S4). **Flag:** this replaces V1's "Intel 2.5GbE". It is Francis-approved, but the V2 docs never quoted the V1 line it replaces.
- Precedence rule (Dec 18): family page over SKU pages.

## 5. Where the V2 work missed or contradicted V1

**Contradictions**
1. **The dock.** V1's dock is a "specialized cooling + power-delivery dock" with "liquid-assisted cooling" that unlocks up to 2,000 W. V2's "Light Dock" invented a data-fibre dock under the same word and never mentioned V1's dock, its power delivery or its cooling.
2. **NVMe 3.0.** V1 names it "NVMe 3.0" on the tile page and the hub. V2-DESIGN dropped the name and built on "NVMe 2.3" features instead.
3. **PSM throttling.** V1 says the PSM works with Need Technologies, "dynamically throttling lower-priority I/O when the system approaches thermal limits". V2 wrote "the PSM may request, HWTD decides", which is a coordinator ruling and not V1. It was presented as a rule without quoting the V1 line it changes. (This is still a question for Francis.)
4. **Need Technologies Tier 1.** V1 Tier 1 is "Display Tunnels (iDP / DP 2.1)". V2 put keyboard, pointer and pen input into Tier 1, which changes V1's tier definition.
5. **Who carries Need Technologies.** The hub says "The TB6 controller carries Intel Need Technologies". The tile page says it is "built into the I/O Controller tile". V2's separate Need Engine "arbiter cores" ignored the hub wording.
6. **DirectStorage 2.0 was re-proposed.** V1 already specifies the four-tier pipeline, "zero CPU staging overhead and zero driver-managed buffer copies", Intel-owned "NVMe controller" and "PCIe 6.0 PHY", and HWTD-coordinated pre-fetch. V2's "Straight to the stage … no bounce copy" restated it as new. V2 also quoted the SKU tooltip ("through ZAM"), not the ZAM page, and ignored the family split: i500 has no ZAM, Core 500 has no DDR6, and Atom has neither.
7. **NVMe throughput.** The DirectStorage figure says "~32 GB/s" and the I/O tile says "~24 GB/s". V2 used 24 and never noted the 32.
8. **Port Watch and telemetry were re-proposed.** V1 already has the PSM monitoring "DMA abuse (excessive memory access, latency anomalies)", and HWTD "receives telemetry from every tile". Port Watch (IO-M) and "HWTD telemetry in" in IO-C restate V1.
9. **Deep Port Cut and idle.** V1 already has "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing)" and the PSM's "all-tile sleep/wake sequencing". The round 2 idle work never cited either.
10. **Light Dock and FOveros.** V1 FOveros 2.0 is an "on-package optical mesh" at "~0.08 pJ/bit" with "PAM-8 … 1310nm". V2 took it off the package with no V1 basis and never set its 0.42–0.65 pJ/bit against V1's 0.08 pJ/bit figure.
11. **The eGPU.** V1's eGPU is "a Thunderbolt eGPU enclosure" at "80+ Gbps sustained". V2's "12.8×" compares a fibre ×16 tunnel with a copper TB6 figure. V1 also puts up to four E1080 tiles on the package ("PCIe presentation single device"), which V2 never weighed against the need for an external GPU.

**Misses (V1 technology absent from the V2 docs)**
12. TB6 DMA Security: "Intel DMA Security Certification", "whitelist validation and rate-limiting on each TB6 port".
13. vPro AMT out-of-band I/O management ("even when the main OS is offline"). V2 reused only the "encrypted channel" for keys.
14. CSME signing of I/O tile firmware ("All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME").
15. The iDP reserved PCIe 6.0 fabric ("a private, low-latency tunnel"). The Display page's "unified display fabric via PCIe 6.0 ×16×3" (LPiGPU and HPiGPU) was left only as question A1.
16. HDMI 2.2 and DP 2.1b as V1 "fallback bridges", plus "HDMI Forum certification".
17. PCIe 6.0 "memory-attached devices", "external accelerators, media interfaces", and "×4 (NVMe) / variable" lanes.
18. "M.2 2280 / U.2 Form-Factor".
19. Backward compatibility: "Thunderbolt 3, 4, 5, and USB4 v1.0" (tile page) against "TB4, TB5, USB4, USB-C" (hub).
20. The Klangkerne name: Tier 2 is "Audio Streams (Klangkerne Protocol)" and "Klangkerne QoS keeps audio latency locked at <1 ms". V2 called it "Audio tier".
21. The 16K@60Hz / 12K@120Hz single-cable display case and "80 Gbps aggregated · 2 (simultaneous)" DisplayPort.
22. The Sony camera path: IPU "enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode", the IPU's "USIC", and SKU "native USB-C / Thunderbolt sensor ingestion". V2 kept only the TB5 naming question (A6).
23. Klangkerne's "OPPO networking tile's BT/USB negotiiation". V1 places USB device negotiation on the networking tile, which sits against "Every wire … One Tile".
24. "Intel Collaboration" lineage (header) and the 14A-E node facts ("3rd-gen RibbonFET with Backside Power Delivery", "Wider design rules", "Most cost-efficient node on package").
25. The hub's "coherent, low-latency access to the ZAM unified memory pool from … I/O domains".
26. SKU facts never carried into V2: Core 500 at "USB4 Gen 3×2 (40 Gbps)"; i500 F/T parts at "Thunderbolt 6 (host, optional)"; phones listing "Up to 4" TB6 ports, PCIe lanes and VMD. No family page contradicts these, but the phone entries look like generator output and need Francis.
27. The family-page gap: no family page says which I/O each family carries, so every per-family I/O fact in V2 rests on generated SKU pages.

**Process failure behind it:** V1-FRAMING.md quoted several of these lines (HDMI, NVMe 3.0, whitelist, U.2, memory-attached, Klangkerne Protocol), but V2-DESIGN then dropped them. The hub dock, DirectStorage 2.0, PSM firmware signing, the IPU camera path and the HWTD telemetry text were never read for this tile.
