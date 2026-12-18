# I/O tile V1 framing (verbatim)

Read in depth on Dec 18 2026 for the per-tile V2. Full extracted page text: `V1-PAGE-TEXT.txt` (from `Intel/Eventide/Tile/IO/index.html`). Quotes below are exact.

## Identity and hero (tile page)
- Eyebrow: "Intel Collaboration" · "I/O Controller · Intel 14A-E"
- Headline: **"Every Wire. Every Protocol. One Tile."**
- Lede: "All wired connectivity from a single isolated tile — Thunderbolt 6, PCIe 6.0, NVMe 3.0, USB4 Gen 5, and 2.5GbE — with Intel Need Technologies ensuring bandwidth is always allocated to what matters most."
- Stat row: "160 Gbps Thunderbolt 6 Symmetric" · "240 Gbps Bandwidth Boost Unidirectional" · "24 GB/s NVMe 3.0 Sequential Read" · "4 × Thunderbolt 6 Ports"

## Thunderbolt 6: "The Next-Gen Fabric"
- "Thunderbolt 6 represents a generational leap from Thunderbolt 5. Built on the USB4 v2 foundation, TB6 delivers 160 Gbps symmetric bandwidth — doubling the 80 Gbps of TB5 and increasing the bandwidth-boosted ceiling to 240 Gbps unidirectional when display-intensive downstream devices demand asymmetric allocation."
- Comparison: TB5 "80 Gbps symmetric", "120 Gbps Boost (unidirectional)", "PCIe Gen 4 tunnelling (32 Gbps per ×4)", "DP 2.0 UHBR13.5 support", "USB4 v1.0 base". TB6 "160 Gbps symmetric", "240 Gbps Boost (unidirectional)", "PCIe Gen 5 tunnelling (64 Gbps per ×4)", "DP 2.1 UHBR20 tunnel", "USB4 v2.0 base".
- "Four TB6 ports allow daisy-chaining and parallel tunnelling of multiple high-bandwidth protocols. Each port supports full backward compatibility with Thunderbolt 3, 4, 5, and USB4 v1.0 devices — a critical advantage for installed base adoption."
- "Bandwidth Boost is the game-changer: when an external display with iDP or DP 2.1 UHBR20 is connected, the I/O tile dynamically allocates up to 240 Gbps unidirectional to that port, ensuring zero display tearing or latency spikes even under saturated PCIe/storage load."

## PCIe 6.0: "The Backbone"
- "PCIe 6.0 introduces PAM4 (Pulse Amplitude Modulation 4-level) signalling and achieves 64 GT/s per lane — a full 2× bandwidth jump over PCIe 5.0. Within the I/O tile, PCIe 6.0 ×4 configurations deliver up to ~24 GB/s sequential throughput, unlocking the next generation of high-speed NVMe SSDs and memory-attached devices."
- "Role in the I/O ecosystem: PCIe 6.0 feeds both the NVMe subsystem (for ultra-fast storage) and high-bandwidth peripherals (external accelerators, media interfaces). A separate lane pool from the TB6 controller ensures that NVMe reads never starve due to competing TB6 traffic."
- "The Eventide I/O tile also reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel that bypasses contention with storage and general I/O, keeping frame rates locked to the display refresh rate even under peak system load."

## Intel Need Technologies: "QoS by Design"
- "Intel Need Technologies is a proprietary QoS (Quality-of-Service) framework built into the I/O Controller tile. When bandwidth becomes contested — all four TB6 ports active, simultaneous NVMe write, external GPU demand, and audio streaming — Need Technologies enforces a latency-critical priority stack that prevents any single workload from degrading user experience."
- Tier 1 "Display Tunnels (iDP / DP 2.1)": "Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs."
- Tier 2 "Audio Streams (Klangkerne Protocol)": "Jitter-protected. Zero-dropout guarantee for USB Audio and Thunderbolt audio bridging."
- Tier 3 "Storage (NVMe / PCIe SSDs)": "Scheduled reads/writes. Preemptable only by Tiers 1–2, ensuring predictable I/O latency."
- Tier 4 "PCIe Peripherals (GPUs, Accelerators)": "Best-effort allocation. Competing high-speed devices share remaining bandwidth fairly."
- Tier 5 "USB Bulk Transfer (Mass Storage, Hubs)": "Background. Fills remaining capacity; preemptable at any time by higher tiers."
- "This hierarchical model ensures that real-time workloads never interfere with user perception. The Eventide PSM (Power & Security Management) tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits."

## Full Interface Specifications (table rows)
- "Thunderbolt 6 · 160 Gbps (sym) / 240 Gbps (boost) · ×2 physical lanes (PAM4) · 4 · USB4 v2 / DP 2.1 UHBR20 / PCIe Gen 5"
- "PCIe 6.0 · 64 GT/s per lane · ×4 (NVMe) / variable · 2 (independent) · NVMe 3.0 / High-BW Peripherals"
- "NVMe 3.0 · ~24 GB/s sequential · PCIe 6.0 ×4 · 2 · M.2 2280 / U.2 Form-Factor"
- "USB4 Gen 5 · 80 Gbps · ×2 physical lanes · 2 (shared with TB6) · USB 3.2 Gen 2x2 / Alt Mode"
- "Intel 2.5GbE · 2.5 Gbps · ×1 lane (PCIe Gen 3) · 1 · Ethernet 802.3bz"
- "DisplayPort (via TB6) · DP 2.1 UHBR20 · 80 Gbps aggregated · 2 (simultaneous) · iDP over TB6 tunnel"

## Security & DMA Protection
- "Intel VT-d & IOMMU" · "VT-d Remapping": "Direct Memory Access (DMA) remapping isolates each TB6 port and PCIe device to a separate IOMMU domain. Rogue peripherals cannot read/write host memory."
- "TB6 DMA Security": "All Thunderbolt 6 devices must pass Intel DMA Security Certification. The I/O tile controller enforces whitelist validation and rate-limiting on each TB6 port."
- "Per-Port Isolation": "Each TB6 and PCIe port has its own VT-d domain context. If one port is compromised, the others remain isolated."
- "PSM Coordination": "The PSM tile monitors for DMA abuse (excessive memory access, latency anomalies) and can hot-disable a port or enforce stricter rate-limits in real-time."
- "Intel vPro Active Management Technology (AMT) extends security to the I/O layer. The PSM tile and I/O Controller communicate over a dedicated, encrypted channel, enabling out-of-band threat detection, remote diagnostics, and secure port management even when the main OS is offline."

## Real-World Use Cases
- "External GPU": "160 Gbps TB6 bandwidth delivers 80+ Gbps sustained to a Thunderbolt eGPU enclosure, avoiding the PCIe bottleneck of traditional docking. Real-time 3D rendering stays smooth even with simultaneous NVMe writes."
- "24 GB/s External SSD": "PCIe 6.0 ×4 directly routes to hot-swap NVMe slots. Video editors working with 6K RAW footage achieve near-internal-drive throughput, with Need Technologies protecting from stalls during display or audio streaming."
- "16K Display via iDP/TB6": "Thunderbolt 6 with DP 2.1 UHBR20 unlocks true 16K@60Hz or 12K@120Hz over a single cable. The Bandwidth Boost feature ensures zero frame drops even if the GPU is saturating PCIe lanes."
- "Daisy-Chain Studio Peripherals": "Four TB6 ports support daisy-chaining multiple audio interfaces, MIDI controllers, and video capture cards. Klangkerne QoS keeps audio latency locked at <1 ms regardless of downstream congestion."

## Surrounding V1 pages
- Hub I/O card: "Platform I/O Controller · Intel 14A-E" · "Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE · Intel 14A-E" · "The centralised I/O tile governing all wired external connectivity." · "The TB6 controller carries Intel Need Technologies — the platform's QoS arbitration" · "TB6 Ports: Up to 4× TB6 / USB4 Gen 5 ports" · "Ethernet: Intel 2.5GbE on-package" · "TB6 Compat.: Backward compat. TB4, TB5, USB4, USB-C".
- Hub 14A-E card: "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic".
- Hub BionzXR: "Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5." SKU IPU rows: "native USB-C / Thunderbolt sensor ingestion" (32 to 201 MP).
- Display tile: "iDP is tunnelled over three independent PCIe 6.0 ×16 lanes"; "iDP 1.0 over PCIe 6.0 ×16×3 is the native path; DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges".
- PSM tile: "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."; "I/O Memory Management Unit. DMA devices are restricted to assigned memory ranges, preventing rogue devices from reading arbitrary RAM."
- SKU pages (107): "Thunderbolt 6 · 160 Gbps symmetric / 240 Gbps boost; supports Intel×Sony eDP 2.0 tunnel" (99; 8 say "Thunderbolt 6 (host, optional)"); "Thunderbolt Ports: Up to 4"; "USB4 Gen 4×2 (80 Gbps), USB 3.2 Gen 2×2" (95) or "USB4 Gen 3×2 (40 Gbps)" (12); "Max # of PCI Express Lanes" 16 / 28 / 64; "PCIe 6.0 NVMe · ~24 GB/s sustained via I/O tile" (58) or "UFS 5.0 · ~7 GB/s sustained · phone tiers use on-board UFS, not an NVMe slot" (49); "Intel® Volume Management Device (VMD): Hardware-level NVMe RAID and hot-plug management via the I/O tile."; "Intel DirectStorage 2.0: Staged data path from DDR6 through ZAM to the Kache Kore bLLC for fast asset streaming."

## What V2 must keep (the tile's whole point)
One isolated tile for every wire, Need Technologies' five tiers in V1 order, every V1 stat (160 / 240 Gbps, 24 GB/s, 4 ports), backward compatibility, per-port VT-d isolation, PSM coordination. V2 adds detail and raises ceilings; it does not change what the tile is.
