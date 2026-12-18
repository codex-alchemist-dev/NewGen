# V1 audit: Eventide V2 new-page pitches (Dec 18 2026)

Status: **ALL PITCHES REJECTED (Francis, Dec 18 2026).** No new rounds. This file is the verbatim V1 audit Francis asked for. It quotes every V1 fact the ten pitches touch, word for word, and gives the page each quote comes from. Then it lists each place the pitches missed or contradicted V1, and every V1 technology each pitch must carry. Where V2 supersedes a V1 technology, the replacement is named.

**Pages read.** These are the V1 pages on `main`:
- **Hub:** `Intel/Eventide/index.html`.
- **Cores:** Darkmont, Lunar Eclipse, Solar Eclipse, Sunset Cove, Venusmont.
- **GPUs:** 2D Kanvas, Druid, Elementalist.
- **Technology pages:** Thread Director, Sonoral, AcoustX.
- **Tiles:** BionzXR, Display, GNA, HNPU, IO, IPU, Killer S1, Klangkerne, LPNPU, MFX, PSM, ZAM.
- **Families:** all six family pages.
- **SKUs:** all 107 SKU pages.
- **Partner lineage:** `Sony/XCD-LED`.

**How to read a page reference.** `[TD]` = Technology/ThreadDirector, `[Disp]` = Tile/Display, `[Hub]` = Intel/Eventide, and so on. Each SKU page is named by its SKU. Quotes are exact, including V1's own spacing around bold text ("to zero ."). The flowing text was extracted from the HTML, so a line break in the page can show as one space.

---

## A. V1 facts by pitch (verbatim)

### Pitch 1: Xe-sync (V1 basis: Display tile, I/O tile, hub)
- [Disp] "A unified display architecture that decouples rendering from presentation. Any GPU can output to any display simultaneously—without MUX switching, without latency, without compromise."
- [Disp] "6 Simultaneous Displays 16K@1200Hz Max Resolution (iDP) 96-bit Color Depth (MCY)"
- [Disp] "Both the LPiGPU (Low-Power Integrated GPU) and HPiGPU (High-Performance Discrete GPU) connect to a unified display fabric via PCIe 6.0 ×16×3."
- [Disp] "Intel Display Protocol 1.0 is an evolution of the eDP standard, purposefully designed for high-bandwidth display delivery over PCIe 6.0."
- [Disp] "delivering approximately 256 GB/s per ×16 lane . Three independent lanes sum to ~ 768 Gbps raw PCIe bandwidth dedicated to display delivery alone."
- [Disp] "Three independent 16-lane PCIe 6.0 modules, 768 Gbps aggregate theoretical peak."
- [Disp] "16384 × 9600 × 1200 Hz × 96 bits/pixel = ~4.7 Terabits per second (Tbps) PCIe 6.0 ×16×3 theoretical peak: ~786 Gbps. At extreme specifications like 16K@1200Hz, VRV2 visually-lossless compression bridges the gap"
- [Disp] "Sony XCDLED (Direct In-Array Color micro-LED) … native RGB with independent cyan and yellow subpixels—requires 96-bit color transport"; "Sony's XCDLED technology adds native cyan and yellow subpixels, forming a 5-channel display."
- [Disp] "Eventide's iDP 1.0 supports 96-bit color : 32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow MCY correction channels ."
- [Disp] "VRR Standard Full Adaptive Sync VESA Adaptive Sync (DP), HDMI VRR, and iDP native VRR. No upper refresh cap."
- [Disp] "Micro-LED VRR XCD-LED DIAC Direct In-Array Color micro-LED with VRR support via iDP 1.0."
- [Disp] "Independent per-Display: Each of the six possible displays can operate on its own HDR mode and VRR curve."
- [Disp] "Dual high-refresh (1200 Hz) stereo output for next-generation VR. iDP 1.0 ×16×3 provides bandwidth for per-eye 8K@1200Hz + full VRR."
- [Disp] output table: "DP 2.1b UHBR20 16K (16384×9600) 480 Hz"; "eDP 1.6 8K (7680×4320) 144 Hz"; "HDMI 2.2 10K (10240×4320) 120 Hz".
- [Hub] "Codec signal transport (VRV1/VRV2) allows resolutions that would exceed PCIe 6.0 ×16×3 raw bandwidth to be carried compressed without quality loss."
- [IO] "1 Display Tunnels (iDP / DP 2.1) Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs."
- [IO] "Thunderbolt 6 with DP 2.1 UHBR20 unlocks true 16K@60Hz or 12K@120Hz over a single cable."
- [Sony/XCD-LED] "Native Resolution 15360 × 9600 16K (16:10) — 18-inch diagonal"; "Native Refresh Rate 250 kHz"; "RGBMCY 7-PRIMARY" (banner) and "6-PRIMARY RGBMCY COLOR SYSTEM" (body); "10-bit native per layer → 20-bit tandem"; "AV2 / eDP2.5 / PCIe 6.0".

### Pitch 2: Refresh on Demand (V1 basis: Thread Director, hub, 2D Kanvas)
- [TD] "🖥️ Refresh On Demand The display pipeline drops below the industry's 1Hz floor — to zero . The panel simply does not refresh until content changes. A static page costs the display engine nothing at all."
- [TD] "🌙 System Quiescence Coordinates refresh-on-demand (0Hz display) and the tickless OS idle state — the whole machine goes still between events, and wakes before you notice it was gone."
- [TD] "⏸️ The OS Stops Ticking On NewGen's custom OS, the kernel itself goes fully tickless: between events the system literally stops , with the GNA standing watch."
- [TD] "Display Refresh-On-Demand Coordination ✓ ✗" (HW Thread Director against OS scheduler).
- [Hub] "the display drops below the industry 1Hz floor to true refresh-on-demand, and the OS itself stops ticking until the next event."
- [Hub] "SUPERSAVER Battery · maximum quiescence LPNPU + GNA managed Active silicon LPE cores only All other tiles Full power-cut Display 0Hz refresh-on-demand OS kernel Fully tickless (event-driven)"
- [2DKR] "Under static desktop (no movement), power drops below 100 milliwatts"; "Static desktop <0.1W"; "120Hz scroll smoothing <0.5W"; "Peak (all 16 layers, 8K, HDR) ~0.8W".
- [TD] "input latency is a budget line the Thread Director refuses to cut — at 0.5W or 2,000W."

### Pitch 3: Gaming (V1 basis: hub, Elementalist, Druid, HNPU, Klangkerne, Sonoral)
- [Hub] "XeSS 5.0 upscaling, XeFG 3.0 frame generation, Xe-MFG 2.0 multi-frame generation, and the new XeLL Pro+ latency compensation system."
- [HNPU] "XeSS 5.0 Support Native neural upscaling pipeline, dedicated HNPU path Frame Rate Impact ~0.5–1.2 ms per frame (independent of GPU load)".
- [Elem] "For XeSS 5.0 it generates whole intermediate frames from a temporal neural network at native resolution."
- [Elem] "L2 per tile 12 MB L3 per tile 24 MB (new) L3 total (×4) 96 MB Kache Kore bLLC (L4) 4 GB Kache Kore latency ~8 ns".
- [Elem] "BVH structure 4-wide (BVH4)"; "4.2× / 6.7× raw / effective, single tile vs RTX 5090".
- [Hub] "Shader generation Xe5 · 5th-gen unified shader · 2.2× IPC over Xe2".
- [Druid] "Min active 3W (single EU) Max active 22W (D390, full load)"; "3W sustained active floor per-shader power gating"; "+58% PPW vs B390 (Panther Lake)".
- [Druid] "~553 TOPS at D390 (INT4) GPU-coupled burst AI 3-5W during inference"; "RTU4 can render them at mobile TDPs (10–15W)".
- [Klangkerne] "Motion-to-ear latency 6.5 ms full-RT · 2.9 ms raw".
- [Sonoral] "Motion-to-ear latency 62 ms 41 ms 18 ms 6.4 ms" (CPU / GPU compute / GPU RTU-shared / SoRT).

### Pitch 4: Efficiency (V1 basis: Thread Director, hub, Darkmont, Lunar Eclipse, families, SKUs)
- [TD] "SUPERSAVER 0.5 – 5W CASUAL 1 – 12W BALANCED (capped) 15 – 45W"; "PERFORMANCE 55 – 175W UNLEASHED 300 – 2,000W"; "ONE PHYSICAL CHIP · EVERY PROFILE · NO SKU SWAP · 4,000× DYNAMIC RANGE".
- [TD] "A Day In The Life · Core™ Xeon® 9 599HKX Battery · Supersaver 0.8W Reading on the train LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and Druid all power-cut. The OS ticks only when you do. → Battery · Casual 6W Video call + notes UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio. Still no compute tile."
- [TD] "🔌 True Tile Power-Cut FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely . … Off means off."
- [Hub] "Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's sustained operational envelope without touching the UHE or Compute Tile."
- [Darkmont] "1–5W System Active Draw LPE island only"; "0.18W Min Power / Core"; "IDLE POWER sub-µW / cluster".
- [Darkmont] "🔄 Background Sync ~0.3W 📧 Email Checking ~0.2W 🎵 Music Playback ~0.4W ⏰ Clock / Timers ~0.18W 🎙️ Wake-on-Voice ~0.5W 🔔 Notifications ~0.2W 🌡️ Thermal Management ~0.18W 📊 System Telemetry ~0.25W".
- [Hub, Lunar] "TDP operating range 1.2W – 8W"; "Process node PPW (06E vs 14A) +54%"; "Idle power (gate-off) <0.2W".
- [Atom500 family] "0.05W Idle floor".
- [ZAM] "ZAM draws approximately 75% less power than an…" (GDDR7); "Kache Kore™ 4 GB bLLC at ~8 ns access time masks the latency".
- [Atom500 family] "LPDDR6X primary memory — no ZAM, no DDR6"; [CoreI500 family] "Conventional DDR6 — no Z-Angle Memory".

### Pitch 5: Accelerator tile (V1 basis: Xeon SKU pages, core pages)
- [X7/X9 SKU pages, all 6] "Intel® QuickAssist Technology (QAT) Hardware-accelerated cryptography and lossless compression, offloaded from the compute tiles."; "Intel® Dynamic Load Balancer (DLB) Hardware work-queue balancing across cores for packet-processing and event-driven workloads."; "Intel® Data Streaming Accelerator (DSA) Hardware-accelerated data movement and transformation, offloading memcpy-class operations."; "Intel® In-Memory Analytics Accelerator (IAA) Hardware-accelerated analytics primitives — filtering, compression, decompression for in-memory databases."
- QAT, DSA, IAA and DLB appear on no other V1 SKU page (counted over all 107).
- [Solar Eclipse] "TSX-NI CET ENQCMD CLDEMOTE"; [Sunset Cove] "CET ENQCMD TSX-NI CLDEMOTE". ENQCMD appears on no other core page (Darkmont, Lunar Eclipse, Venusmont).

### Pitch 6: Sensor hub (V1 basis: Darkmont, Thread Director, LPNPU, GNA, Killer S1)
- [Darkmont] "The Hardware Thread Director classifies incoming work and routes background tasks, system telemetry, notification polling, audio playback, and ambient sensor processing to the LPE island."
- [TD] "The GNA handles continuous, microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does."
- [GNA] "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor"; "Sub-mW Idle Power GMM + DNN Dual Pipeline HW Offload Zero CPU Cost 14A-E Process Node".
- [LPNPU] "Three Foundational Roles 01 Always-On Inference … 02 Hardware Thread Director Co-Pilot … 03 System Intelligence Layer"; "88 TOPS Peak <1.4W Peak Power 344 TOPS Combined <0.3W Idle".
- [LPNPU] "the LPNPU detects human presence within a ~3m radius—without requiring new hardware".
- [KillerS1] "Bluetooth Core 6.2 … (controller, headset, smartwatch, body-worn sensors)"; "Intel SONAR is a novel use of WiFi signals as a proximity radar ."
- [CoreI500 family] "No Low Power Island — classic always-on design"; "No NPU — HNPU and LPNPU both disabled".

### Pitch 7: Memory tagging (V1 basis: core pages, PSM, SKU pages)
- [Darkmont] "🛡️ CET Shadow Stack Full Control-flow Enforcement Technology. Hardware ROP/JOP mitigation even on the lowest-power core — no security compromise."
- [PSM] "Cryptography Intel Key Locker, CET, SGX-NG, VT-d, Boot Guard FIPS 140-3 Level 2".
- [every SKU page] "Intel® Total Memory Encryption — Multi-Key Full-memory AES-XTS encryption across ZAM and DDR6 paths, keyed per boot; multi-key variant isolates VM/container memory domains." (This includes the Atom and Atom Ultra pages, whose memory is LPDDR6X.)
- [ZAM] "Inline ECC correction at Xeon 500 class".

### Pitch 8: LLM context engine (V1 basis: hub, HNPU, ZAM, Sunset Cove, Elementalist, SKU pages)
- [Hub] "Kache Kore™ 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."
- [SKU pages] Kache Kore per SKU: C3 0.5 GB, C5 1 GB, C7 2 GB, C9 3 GB; U3 2 GB, U5–U7 3 GB, U9 4 GB; X7 3 GB, X9 4 GB; I3–I9 1–4 GB; Atom and Atom Ultra "no L4 bLLC on this line".
- [HNPU] "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads."; "INT2 256T … INT4 180T … INT8 120T"; "32 MB Scratchpad SRAM".
- [HNPU] "Level 1: LPNPU Always-on, low-power background AI. … Power budget: ~0.3–0.5 W continuous. → Level 2: HNPU Primary inference engine. LLM chat, Copilot+, XeSS upscaling, local AI agents. … Power budget: ~6–12 W sustained. → Level 3: GPU XMX5".
- [ZAM] "For AI workloads, unified memory means the HNPU can access the same model weights the CPU prepared without any data movement ."
- [ZAM] "5–6 TB/s Total Bandwidth"; "2–3 TB/s per controller bandwidth"; "Up to 2 TB Unified".
- [Sunset Cove] "P-SMT + AMX + 6 MB L2 + Kache Kore™ bLLC create an optimal local inference environment."
- [Atom500 family] "No HNPU — the 04A-node NPU complex has no home on this die"; [Core500 family] "HNPU present in a low-power configuration".

### Pitch 9: Vision and XR tile (V1 basis: IPU, BionzXR, Elementalist, Display)
- [IPU] "The IPU 8.2 partners with the APU's LPNPU … Within 40ms of sensor readout, the LPNPU classifies".
- [BionzXR] "VRV1 ✓ ✓ 8K120 stereo VR-optimized AV1 VRV2 ✓ ✓ 8K120 stereo VR-optimized AV2"; "developers building volumetric capture systems and live XR experiences have a stable target from launch."
- [Elem] "stereo BVH caching that re-traverses one structure for both eyes in VR."
- [Disp] the VR headset output quoted under pitch 1.

### Pitch 10: Post-quantum engine (V1 basis: PSM, hub)
- [PSM] "Microsoft Pluton 2.1 EGP (In-House) Dual Root of Trust TPM 2.1 Microsoft Pluton CSME 2.0".
- [PSM] "On-tile AES-256 key vault Secure boot measurement chain Per-app hardware attestation tokens Anti-rollback firmware enforcement Isolated from Pluton domain".
- [PSM] "Compliance vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ Government deployable".
- [Hub] "Pluton 2.1 · Hardware TPM 2.1".
- [every SKU page] "Intel® Threat Detection Technology (TDT) NPU + hardware performance-monitor anomaly detection on the PSM tile".

---

## B. Where the pitches missed or contradicted V1

| # | Pitch | What the pitch says | What V1 says | Kind |
|---|---|---|---|---|
| 1 | Xe-sync | "V1 gives VRR one line on the Display tile" | V1 has a whole "HDR & Variable Refresh Rate" block: Adaptive Sync, HDMI VRR, iDP native VRR, XCD-LED DIAC VRR, and a per-display VRR curve | Understated V1 |
| 2 | Xe-sync | Link rates of ×16 = 1.02 Tbps and ×48 = 3.07 Tbps (64 Gb/s per lane) | "~ 768 Gbps" / "~786 Gbps" for ×16×3, and "approximately 256 GB/s per ×16 lane" | Contradicts V1's stated figures. The pitch did not quote or reconcile them. |
| 3 | Xe-sync | 16K at 1200 Hz, 96-bit = 18.12 Tbps | "~4.7 Terabits per second (Tbps)" | V1 arithmetic gives 18.1 Tbps, so V1 is wrong. The pitch differed silently instead of flagging it. |
| 4 | Xe-sync | Options on PCIe 7.0 | PCIe 6.0 only, everywhere in V1 | Beyond V1. It was flagged as conflict C4, but never stated as a V1 contradiction. |
| 5 | Xe-sync | iDP-Pack and iDP-Light as link coding | V1 names VRV1/VRV2 as the codec transport, and DP 2.1b, eDP 1.6 and HDMI 2.2 as fallbacks | New names next to V1's VRV2. The fallbacks were never carried. |
| 6 | Xe-sync | "XCD-LED's native 60 bits (6 primaries × 10-bit)" | Display page: "5-channel display" (RGB + C + Y). XCD-LED page: "6-PRIMARY" and "7-PRIMARY" | Picked one V1 version without flagging the conflict |
| 7 | Xe-sync | 16384 × 9600 panel, 1200 Hz maximum | XCD-LED page: "15360 × 9600", "Native Refresh Rate 250 kHz", link "eDP2.5 / PCIe 6.0" | Partner lineage missed |
| 8 | Xe-sync | Panels named LPiGPU/HPiGPU nowhere | V1's no-MUX story ("any GPU can output to any display") and LPiGPU/HPiGPU naming | V1 technology not carried |
| 9 | Refresh on Demand | Static display path ≈ 41 µW | "A static page costs the display engine nothing at all." | The V2 figure must be stated as superseding V1 (41 µW for panel TCON plus hold; the display engine itself is cut). The pitch did not say so. |
| 10 | Refresh on Demand | 2DKR retained 0.26 mW; desktop day 0.10 Wh | "Static desktop <0.1W"; "<100 milliwatts" | V2 supersedes the V1 figure but never names it |
| 11 | Refresh on Demand / Xe-sync | Keypress path "key events to an LPE core" (X3b) | i500: "No Low Power Island" | Family miss (see FAMILY-AUDIT) |
| 12 | Gaming | Druid low end "from 0.5 W to about 9 W", Atom A3 at 3 W | Druid: "Min active 3W (single EU)", "3W sustained active floor" | V2 goes below V1's floor without naming what supersedes it. Atom memory is LPDDR6X (FAMILY-AUDIT). |
| 13 | Gaming | XeSS Quality fps on a Druid laptop | XeSS 5.0 runs on a "dedicated HNPU path", ~0.5–1.2 ms per frame. Atom, Atom Ultra and i500 have no HNPU. | Which unit runs XeSS was never stated. V1 puts it on the HNPU. |
| 14 | Gaming | Klangkerne head turn ≈ 0.36 ms | Klangkerne "6.5 ms full-RT · 2.9 ms raw"; Sonoral SoRT "6.4 ms" | The superseded V1 figures are not named |
| 15 | Gaming | 512 MB L3 "replacing V1's 24 MB tile L3" | The V1 hierarchy also has "L0d per Xe5-core 16 KB (new) L1 per Xe5-core 192 KB" and the KPA in the L3 | Partial carry: L0d, L1 and KPA are not stated |
| 16 | Efficiency | Video call on LPE only, with BionzXR encode | Day In The Life: "Casual 6W Video call + notes UHE cores wake, MFX decodes, IPU cleans up the camera feed". The hub says calls stay on LPE. | V1 conflicts with itself, and the pitch followed one side unflagged. The pitch uses no UHE line and no IPU line. |
| 17 | Efficiency | Chip idle in milliwatts | Darkmont lists per-task system draws ("Wake-on-Voice ~0.5W", "System Telemetry ~0.25W"); Atom "0.05W Idle floor"; Lunar "<0.2W" idle | The V1 figures are never named as superseded |
| 18 | Efficiency | AFFINITY described as a 0.5–15 W laptop curve | V1 AFFINITY: "SUPERSAVER 0.5 – 5W CASUAL 1 – 12W BALANCED (capped) 15 – 45W …", "4,000× DYNAMIC RANGE" | The V1 profile set is not carried in full |
| 19 | Efficiency | Memory lever, ZAM floor "on every family" | Atom LPDDR6X, i500 DDR6 | Family miss (see FAMILY-AUDIT) |
| 20 | Accelerator | "DSA on every SKU" with ENQCMD submission | ENQCMD exists only on Solar Eclipse and Sunset Cove. Darkmont, Lunar and Venusmont lack it, and Atom and Core 500 have neither core. | Contradiction: there is no ENQCMD path on the LP-only families |
| 21 | Sensor hub | "Intel lineage that V1 Eventide left out … no platform sensor path" | V1 routes "ambient sensor processing to the LPE island" (Darkmont), and the GNA classifies "sensor streams" (TD) | Contradicts V1. V1 has a sensor path (GNA + LPE). The hub must be framed as replacing or extending it. |
| 22 | Memory tagging | "V1 has CET … and TME-MK … and nothing for data-memory safety" | V1 also has Key Locker, SGX-NG, VT-d, Boot Guard and TDT. TME-MK text says "across ZAM and DDR6 paths", even on LPDDR6X Atom pages. | Incomplete V1 list; V1 TME-MK wording conflicts with Atom memory |
| 23 | LLM | "V1 describes Kache Kore as a 4 GB bLLC that caches model weights" | V1 says Kache holds "hot working sets", textures and shader constants. Weights appear only for the HNPU via ZAM and for Elementalist's L1 AI SRAM. | Paraphrase not in V1 |
| 24 | LLM | "about the size of Kache Kore (4 GB, V1)" | SKU pages: 0.5–4 GB by SKU, none on Atom | Wrong for most SKUs |
| 25 | LLM | LPNPU assistant ~0.45 mW; "V1 gives the LPNPU three [roles]" | Roles are correct. V1 budget: LPNPU "~0.3–0.5 W continuous", "<0.3W Idle"; HNPU "~6–12 W sustained". | The superseded V1 power figures are not named |
| 26 | LLM | 8B decode on the HNPU, 70B on X9 | HNPU "INT2 256T … INT4 180T … INT8 120T", "32 MB Scratchpad SRAM"; ZAM "5–6 TB/s" | V1 TOPS and bandwidth figures not quoted next to the V2 claims |
| 27 | Vision/XR | "no V1 tile produces pose" | Correct. V1 XR material is BionzXR "live XR experiences", VRV1/VRV2 8K120 stereo, and stereo BVH caching. | Correct, but the IPU's LPNPU scene classification ("within 40ms") is not carried |
| 28 | PQC | "TPM 2.0 library v1.85" | V1 PSM and hub: "TPM 2.1", "Hardware TPM 2.1" | Contradicts V1's TPM version |
| 29 | PQC | "Government deployable" cited | V1 also lists "FIPS 140-3 Level 2", "NIST SP800-193", "EAL 3+", "Dual Root of Trust" | Compliance list not carried |

**V1 conflicts inside the V1 pages (for Francis):**
- The Display "5-channel" text against XCD-LED's "6-PRIMARY" and "7-PRIMARY".
- The Display "~4.7 Tbps" figure against the arithmetic (18.1 Tbps).
- The Display link figures "256 GB/s per ×16" against "768 Gbps" for ×16×3.
- TD "UHE cores wake" for a call against the hub's "Zoom calls … without touching the UHE".
- The i500 family page ("No NPU") against the i500 SKU pages (4–5 TOPS, LPNPU Wake on Voice, TDT "NPU +").
- TME-MK "across ZAM and DDR6 paths" printed on the LPDDR6X Atom pages.
- Every SKU page's memory tooltip says "Z-Angle Memory".

---

## C. V1 technologies each pitch must carry (Francis, Dec 18: "all docs need to have their V1 technologies (unless superceded) written in")

| Pitch | V1 technology to carry | Status in V2 | Replaced by (if superseded) |
|---|---|---|---|
| 1 | Unified Display Engine, no-MUX fabric, LPiGPU/HPiGPU to any display | Missing | — |
| 1 | iDP 1.0 over PCIe 6.0 ×16×3 | Carried (figures contradict, row B2) | — |
| 1 | VRV1 / VRV2 codec transport | Partly (VRV2 6:1 used once) | iDP-Pack / iDP-Light are proposed **additions**, not replacements |
| 1 | DP 2.1b UHBR20, eDP 1.6, HDMI 2.2, TB6 16K@60 | Missing | — |
| 1 | 96-bit RGB+MCY colour | Carried as open conflict C7 | — |
| 1 | HDR10+ Ultra, Dolby Vision 2, per-display HDR mode | Missing | — |
| 1 | Adaptive Sync, HDMI VRR, iDP native VRR, XCD-LED DIAC VRR, per-display VRR curve | Partly | Xe-sync XS1–XS10 extend it |
| 1 | I/O "Frame-locked and preemptive" display tunnels, <100 µs | Carried (D23) | — |
| 2 | Refresh On Demand, System Quiescence, tickless OS with the GNA standing watch | Carried, except the GNA watch is missing | — |
| 2 | 2DKR static desktop <0.1 W | Superseded, not named | 2DKR V2 retained 0.26 mW |
| 3 | XeSS 5.0 (HNPU path, 0.5–1.2 ms), XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ | Named; the HNPU path is missing | — |
| 3 | Elementalist L0d 16 KB, L1 192 KB, L2 12 MB, L3 24 MB + KPA, Kache 4 GB | L3 only | L3 24 MB → 512 MB stacked L3 (KEPT) |
| 3 | RTU5 BVH4, stereo BVH caching, PHR, SBP, Photonic Ray Mesh | BVH4 → BVH8 named elsewhere only | BVH4 → BVH8 (Elementalist V2) |
| 3 | Druid 3 W floor / 22 W max, XMX4E ~553 TOPS, RTU4 | Missing | The 3 W floor → Druid V2 low end (to name) |
| 3 | Klangkerne 6.5 / 2.9 ms; SoRT 6.4 ms motion-to-ear | Missing | → Klangkerne V2 ≈ 0.36 ms (to name) |
| 4 | AFFINITY profiles (Supersaver, Casual, Balanced, Performance, Unleashed), 4,000× range | Supersaver only | — |
| 4 | True Tile Power-Cut, "Off means off" | Missing | — |
| 4 | Darkmont per-task draws, 0.18 W/core, sub-µW cluster idle; Lunar 1.2–8 W, <0.2 W idle; Atom 0.05 W idle floor | Partly | → V2 milliwatt ledgers (to name per item) |
| 4 | Day In The Life (all four rows) | Row 1 only | — |
| 4 | ZAM −75% vs GDDR7; Kache ~8 ns | Missing | — |
| 4 | Nodes: 04A, 06E (+54% PPW vs 14A, −61% idle leakage, +22% IPC), 14A-E | 06E only | 06E +54% → 2.96× (KEPT) |
| 4 | Core architectures: Solar Eclipse, Sunset Cove, Venusmont, Lunar Eclipse, Darkmont | Lunar and Darkmont only | — |
| 5 | QAT, DSA, IAA, DLB (Xeon only in V1); ENQCMD on UHP/DP; AMX | Carried; scope wrong (row B20) | DSA scope → every SKU (Francis, PR 396) |
| 6 | GNA 5.0 sensor streams; LPE ambient sensor processing; LPNPU's three roles, SONAR, Wake-on-Voice; Killer BT 6.2 body-worn sensors | Partly; the sensor path is denied (row B21) | — |
| 7 | CET shadow stack on every core, Key Locker, SGX-NG, VT-d, Boot Guard, TME-MK, TDT, inline ECC | CET, TME-MK and ECC only | — |
| 8 | Kache Kore bLLC (sizes per SKU), HNPU 256 TOPS with precision table, 32 MB scratchpad, escalation levels 1–3, ZAM 5–6 TB/s, Sunset Cove AMX local inference | Partly | — |
| 9 | IPU 8.2 with LPNPU scene classification, BionzXR VRV1/VRV2 stereo 8K120, stereo BVH, Display VR stereo 8K@1200 | Partly | — |
| 10 | PSM dual root (EGP + Pluton 2.1), TPM 2.1, CSME 2.0, AES-256 vault, FIPS 140-3 L2, SP800-193, EAL 3+, Government deployable | Partly; TPM version contradicts | TPM 2.1 → TPM 2.0 lib v1.85 (14A-E S2): **to confirm with Francis** |

Elementalist, the process nodes and the core architectures appear here only where a pitch touches them. Their full V1 carry-in belongs to their own V2 docs.

---

## D. For Francis: V1 arithmetic and self-conflicts (listed, no recommendation)

1. **16K link rate (Display tile).** V1: "16384 × 9600 × 1200 Hz × 96 bits/pixel = ~4.7 Terabits per second (Tbps)". The product of those factors is 18.12 Tbps. (computed)
2. **PCIe link figures (Display tile).** V1: "delivering approximately 256 GB/s per ×16 lane . Three independent lanes sum to ~ 768 Gbps raw PCIe bandwidth"; "768 Gbps aggregate theoretical peak"; "PCIe 6.0 ×16×3 theoretical peak: ~786 Gbps". Three × 256 GB/s is 768 GB/s (6.1 Tbps), not 768 Gbps, and the page gives both 768 and 786 Gbps. (computed)
3. **XCD-LED primaries.** Display tile: "forming a 5-channel display". Sony XCD-LED page: "RGBMCY 7-PRIMARY" (banner) and "6-PRIMARY RGBMCY COLOR SYSTEM" (body).
4. **XCD-LED resolution, refresh and link.** Display tile: "16K (16384×9600)", "1200 Hz", iDP 1.0. Sony XCD-LED page: "15360 × 9600", "Native Refresh Rate 250 kHz", "AV2 / eDP2.5 / PCIe 6.0".
5. **96-bit colour layout (Display tile).** V1: "32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow MCY correction channels", and per channel: "R 32-bit Precision", "G 32-bit Precision", "B 32-bit Precision", "C 16-bit Correction", "Y 16-bit Correction". 32 + 16 + 16 = 64 bits; 3 × 32 + 16 + 16 = 128 bits. Neither sum is 96. (computed)
6. **Video call silicon.** Thread Director: "Casual 6W Video call + notes UHE cores wake, MFX decodes, IPU cleans up the camera feed". Hub: "Video playback, Zoom calls, web browsing, and background tasks are all within the LPE's sustained operational envelope without touching the UHE or Compute Tile."
7. **Core i500 NPU.** Family page: "No NPU — HNPU and LPNPU both disabled". i500 SKU pages: "5 TOPS AI (NPU)" (4–5 TOPS), "Wake on Voice Yes (LPNPU-powered; always-on)", and TDT "NPU + hardware performance-monitor anomaly detection".
8. **Core i500 Kache Kore.** i500 SKU pages: 1–4 GB "shared LLC in front of DDR6". The family page does not mention Kache Kore.
9. **TME-MK on Atom.** Every Atom 500 and Atom Ultra 500 SKU page: "Full-memory AES-XTS encryption across ZAM and DDR6 paths". The same pages: "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line".
10. **Memory tooltip.** Every SKU page, Atom and i500 included, carries the tooltip "Z-Angle Memory — Intel's on-package, FOveros-stacked memory subsystem." next to the memory type.
11. **TPM version.** V1 PSM and hub: "TPM 2.1". 14A-E tech roster S2 (V2): TPM 2.0 library v1.85.

## E. V1 wording restored in PITCHES.md (Dec 18)

- Pitch 1 link figures: V1's "768 Gbps aggregate theoretical peak" is now quoted; the computed rows are marked as not matching it.
- Pitch 6 sensor path: V1's Darkmont and Thread Director sensor quotes replace "left out" and "no platform sensor path".
- Pitch 8 Kache Kore: V1's hub wording replaces "caches model weights"; size given as V1 hub 4 GB and SKU pages 0.5–4 GB, none on Atom.
- Pitch 10 TPM: V1's "TPM 2.1" is now quoted; the roster's TPM 2.0 library v1.85 is listed in §D.

