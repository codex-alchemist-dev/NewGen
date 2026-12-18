# Display tile: verbatim V1 audit (Dec 18 2026)

Status: AUDIT. Francis rejected every unapproved V2 Display proposal on Dec 18 ("imma reject ALL of your proposals for now"). This file quotes V1 word for word, page by page, and lists every place the V2 work missed or contradicted it. Only Francis's own card picks (README §3q, HEADLINE.md) stand.

Pages read on `main` (text extracted from the HTML; quotes are verbatim):
- **[DP]** `Intel/Eventide/Tile/Display/index.html` (the tile's own page, read in full)
- **[EV]** `Intel/Eventide/index.html` (Eventide overview: Display Engine, 14A-E, I/O, AFFINITY sections)
- **[TD]** `Intel/Eventide/Technology/ThreadDirector/index.html`
- **[2DK]** `Intel/Eventide/GPU/2DKanvas/index.html`
- **[IO]** `Intel/Eventide/Tile/IO/index.html`
- **[EL]** `Intel/Eventide/GPU/Elementalist/index.html`
- **[FAM]** all six `Intel/Eventide/Family/*/index.html`
- **[SKU]** all 107 `Intel/Eventide/SKU/*/index.html` (Display Engine block; generated, family pages win)
- Lineage: **[XCD]** `Sony/XCD-LED/index.html` (read in full), **[A0]** `Sony/ILCE-0/index.html`, **[CRT]** `Sony/CRT-VR/index.html`, **[HOME]** `index.html`

## 1. V1 facts, verbatim

### 1.1 Identity [DP]
- Eyebrow: "Unified Display Engine · Intel 14A-E"
- Headline: "One Controller. Six Displays. No Limits."
- Sub-line: "A unified display architecture that decouples rendering from presentation. Any GPU can output to any display simultaneously—without MUX switching, without latency, without compromise."
- Stat row: "6 / Simultaneous Displays", "16K@1200Hz / Max Resolution (iDP)", "96-bit / Color Depth (MCY)", "∞ / No MUX Required".
- Closing: "Six displays, unlimited flexibility. The Unified Display Engine erases the false choice between discrete power and integrated efficiency."

### 1.2 No-MUX architecture [DP] [EV] [SKU]
- [DP] "The Unified Display Engine decouples the display controller from the GPU render pipeline. Both the LPiGPU (Low-Power Integrated GPU) and HPiGPU (High-Performance Discrete GPU) connect to a unified display fabric via PCIe 6.0 ×16×3. This fabric acts as a display distribution switch, allowing any GPU to render to any monitor simultaneously without arbitration, switching overhead, or latency penalties."
- [DP] Examples: "Wallpaper Engine on LPiGPU", "Video Stream + Render Preview" ("Stream 4K video via iGPU to one display while the dGPU previews 16K 3D renders on another"), "Multi-Monitor Workstation" ("Six displays connected to six outputs … all asynchronous, all real-time").
- [EV] "The Eventide Display Engine unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile. No GPU-to-GPU frame copies, no MUX switch, no awkward GPU ownership per display." "desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention."
- [SKU] "Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output — no MUX switching, no GPU-to-GPU frame copy"
- [EV] 14A-E tile list: "MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"

### 1.3 iDP 1.0 and the link [DP] [EV] [SKU]
- [DP] "Intel Display Protocol 1.0 is an evolution of the eDP standard, purposefully designed for high-bandwidth display delivery over PCIe 6.0. … iDP is tunnelled over three independent PCIe 6.0 ×16 lanes—hereafter referred to as ×16×3 configuration."
- [DP] "PCIe 6.0 employs PAM4 signalling at 64 GT/s per lane (vs. PCIe 5.0's 32 GT/s), delivering approximately 256 GB/s per ×16 lane. Three independent lanes sum to ~768 Gbps raw PCIe bandwidth dedicated to display delivery alone." Card: "Three independent 16-lane PCIe 6.0 modules, 768 Gbps aggregate theoretical peak."
- [DP] "16384 × 9600 × 1200 Hz × 96 bits/pixel = ~4.7 Terabits per second (Tbps)"; "PCIe 6.0 ×16×3 theoretical peak: ~786 Gbps. At extreme specifications like 16K@1200Hz, VRV2 visually-lossless compression bridges the gap".
- [DP] Target resolution card: "Raw 96-bit color uncompressed. See VRV2 compression for extreme specs."
- [EV] "an in-house eDP derivative over PCIe 6.0 ×16×3), capable of 16K at 1200Hz on a single cable — the backbone of the Sony XCDLED display ecosystem. Codec signal transport (VRV1/VRV2) allows resolutions that would exceed PCIe 6.0 ×16×3 raw bandwidth to be carried compressed without quality loss."
- [EV] spec rows: "iDP 1.0 Up to 16K@1200Hz · PCIe 6.0 ×16×3", "iDP Color Depth Up to 96-bit (RGB+MCY)", "DisplayPort DP 2.1b UHBR20", "eDP eDP 1.6", "HDMI HDMI 2.2", "Max Displays 6 simultaneous native", "iDP Count Up to 2× iDP ports", "VRR Full VRR · XCD-LED DIAC · HDR10+ Ultra · Dolby Vision 2", "Codec Transport VRV1 / VRV2 over iDP for >raw bandwidth resolutions", "Process Intel 14A-E".
- [DP] "Sony XCDLED (Direct In-Array Color micro-LED) represents the first commercial device targeting iDP 2× bandwidth and HDR capabilities."
- [SKU] "Display Stream Compression VESA DSC 1.2a"; "Thunderbolt 6 · 160 Gbps symmetric / 240 Gbps boost; supports Intel×Sony eDP 2.0 tunnel".
- [SKU] Display rows (generated): 2 displays "Up to 5,120×2,880 @ 240 Hz … PCIe 6.0 ×16×3 · up to 2× ports" (97 SKUs); 4 displays "Up to 7,680×4,320 @ 480 Hz" (U3/U5/U7/U9 HX, X7-577HX/578HK/579HKX, X9-598HK); 6 displays "Up to 15,360×9,600 @ 1200 Hz · in-house eDP derivative over PCIe 7.0 ×16×3" (X9-597HX, X9-599HKX). HDR row: "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)". VRR row: "Full VRR · XCD-LED DIAC".

### 1.4 Output table [DP]
| Protocol | Max Resolution | Max Refresh | Color Depth | HDR | VRR | Transport |
|---|---|---|---|---|---|---|
| iDP 1.0 | 16K (16384×9600) | 1200 Hz | 96-bit (RGB+MCY) | HDR10+ Ultra, Dolby Vision 2 | Full VRR + Adaptive Sync | PCIe 6.0 ×16×3 |
| DP 2.1b UHBR20 | 16K (16384×9600) | 480 Hz | 32-bit (RGB) | HDR10+ Ultra | VESA Adaptive Sync | DisplayPort ×2 |
| eDP 1.6 | 8K (7680×4320) | 144 Hz | 32-bit (RGB) | HDR10+ | Adaptive Sync | eDP (Integrated Panel) |
| HDMI 2.2 | 10K (10240×4320) | 120 Hz | 32-bit (RGB) | Dolby Vision, HDR10+ | HDMI VRR | HDMI Connector |
- "DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges to legacy display ecosystems."

### 1.5 Colour [DP] [XCD] [A0] [HOME]
- [DP] "Eventide's iDP 1.0 supports 96-bit color: 32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow MCY correction channels." Channel cards: "R 32-bit Precision", "G 32-bit Precision", "B 32-bit Precision", "C 16-bit Correction … Cyan spectral plane", "Y 16-bit Correction … Yellow spectral plane", "A Reserved … Alpha channel or future spectral plane".
- [DP] "These correction channels are not aftereffects; they are primary color transport planes. On conventional RGB displays (sRGB, DCI-P3), MCY channels are discarded."
- [DP] "Sony's XCDLED technology adds native cyan and yellow subpixels, forming a 5-channel display."
- [XCD] Tag row: "RGBMCY 7-PRIMARY", "20-BIT COLOR"; section "6-PRIMARY RGBMCY COLOR SYSTEM"; "Color Depth ~22-bit perceived. 10-bit native per layer → 20-bit tandem → +2-bit FRC". "The Meridian controller presents these as a unified 6-primary pixel to the rendering pipeline."
- [A0] "Dual-stack RGB + MCY · 6 spectral primaries". [HOME] "lands on a six-primary display".

### 1.6 HDR and VRR [DP] [XCD]
- [DP] "HDR10+ Ultra Peak brightness up to 10,000 nits with 10-bit precision per channel." "Dolby Vision 2 Dynamic metadata with dual-layer grading (bright + standard). XCDLED native support on iDP." "Full Adaptive Sync VESA Adaptive Sync (DP), HDMI VRR, and iDP native VRR. No upper refresh cap." "XCD-LED DIAC Direct In-Array Color micro-LED with VRR support via iDP 1.0."
- [DP] "Each of the six possible displays can operate on its own HDR mode and VRR curve. … each surface negotiates its own capabilities with the Unified Display Engine at display-attach time."
- [XCD] "Dolby Vision 2.0 HDR10+ Ultimate … Metadata-faithful. No auto-tonemapping without explicit SDR→HDR software mode (Intel/ASUS collab)."

### 1.7 Use cases [DP]
- "VR Headset Output: Dual high-refresh (1200 Hz) stereo output for next-generation VR. iDP 1.0 ×16×3 provides bandwidth for per-eye 8K@1200Hz + full VRR. Discrete GPU renders content while Integrated powers desktop UI."
- "16K Micro-LED Display: … 16K@1200Hz + 96-bit color + Dolby Vision 2 HDR. iDP 1.0 is the only mobile interface with bandwidth and color fidelity for this tier."
- "Content Creation Studio: Color-graded 16K video playback on reference monitor (HDR10+ Ultra + XCD-DIAC) …"

### 1.8 Refresh on Demand and power [TD] [EV]
- [TD] "Refresh On Demand. The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes. A static page costs the display engine nothing at all."
- [TD] "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns Frame-end detection, display tile redirect"; "Full tile power-gate (FOveros 2.0) <1 µs".
- [TD] "System Quiescence: Coordinates refresh-on-demand (0Hz display) and the tickless OS idle state"; "the kernel itself goes fully tickless: between events the system literally stops, with the GNA standing watch"; "Tile Sleep / Wake Orchestration: … proactive wake from LPNPU predictions."
- [TD] "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path." "Screen at 0Hz between page turns." Table row "Display Refresh-On-Demand Coordination".
- [EV] SUPERSAVER: "Display 0Hz refresh-on-demand", "2DKR Sole display renderer"; EFFICIENCY: "2DKR Primary display renderer".

### 1.9 Neighbours [2DK] [IO] [EV] [EL]
- [2DK] "the display controller reads directly from the overlay compositor's output buffer — eliminating the copy-to-framebuffer step"; table "Display scanout → 2DKR (final output compositing)"; "Under static desktop (no movement), power drops below 100 milliwatts"; "16-layer overlay compositor"; "re-engineered for 8K HDR composition".
- [IO] "The Eventide I/O tile also reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel"; "Display Tunnels (iDP / DP 2.1) Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs."; "when an external display with iDP or DP 2.1 UHBR20 is connected, the I/O tile dynamically allocates up to 240 Gbps unidirectional"; table "DisplayPort (via TB6) | DP 2.1 UHBR20 | 80 Gbps aggregated | 2 (simultaneous) | iDP over TB6 tunnel"; "Thunderbolt 6 with DP 2.1 UHBR20 unlocks true 16K@60Hz or 12K@120Hz over a single cable."
- [EV] XeLL Pro+: "shifts the completed frame in the direction of motion before it reaches the display, then runs an HNPU edge-regeneration pass".
- [EL] "synchronized display output are all handled in hardware by the FOveros tile controller".

### 1.10 Families [FAM]
- No family page states display count, resolution, refresh or link. Every family lists 2DKanvas: Atom "Arc® Druid LP iGPU + 2DKanvas frame-level routing"; Core 500 "Arc® Druid low-power iGPU + 2DKanvas compositor"; Core i500 "2DKanvas, MFX QuickSync, IPU camera pipeline".
- Atom: "LPDDR6X primary memory — no ZAM, no DDR6", "no Kache Kore", "0.05W Idle floor". Core 500: "Fanless by design", "Z-Angle Memory (ZAM), on-package, fanless". Core i500: "No Low Power Island — classic always-on design", "No NPU — HNPU and LPNPU both disabled", "Conventional DDR6". Core Ultra: "Z-Angle Memory + optional DDR6 expansion". Xeon: Built From "Kache Kore".

### 1.11 The XCD-LED panel [XCD] [A0] [CRT]
- [XCD] "Native Resolution 15360 × 9600 16K (16:10) — 18-inch diagonal ~1026 PPI"; "Native Refresh Rate 250kHz No interpolation."
- [XCD] "Maximum Input Signal 16K @ 125 kHz @ 10-bit — AV2 compressed over eDP 2.5 over PCIe 6.0 ×16 ×3"; "On-panel Meridian controller handles decode, dithering, layer-split, BFI/FRC, and HDR metadata processing."; "Interface eDP 2.5 over PCIe 6.0 ×16 ×3 … Not feasible over external cable — integrated panel deployment only."; "AV2 Decode On-die Full AV2 hardware decode. Required — raw 16K@125kHz@10-bit is not serviceable over any current cable standard without compression."
- [XCD] Stack: "HC GaN Backlight — UV (MCY Layer)", "MCY Quantum Dot Emission Layer", "Collimation Microlens Array (MCY)", "HC GaN Backlight — Z-Blue Optimized (RGB Layer)", "RGB Quantum Dot Emission Layer + MCY Passthrough Subpixel", "MEMS Micro-Shutter Array — 16K Native", "Dual-Mode Viewing Microlens Array". "128×64 dimming zones — zone gating is power management only, not contrast control."
- [XCD] Brightness: "Peak Brightness — Single Layer 21,000cd/m²", "Peak Brightness — Tandem 38,000cd/m²", "Single Layer — Sustain 10K cd/m²", "Panel Test Ceiling 128,000cd/m²".
- [XCD] Temporal modes: "FRC MODE Color Depth Priority Frame Rate Control operates across both emission layers at 250 kHz native … Best for: color-critical work, photography, video grading"; "BFI MODE Motion Clarity Priority … Every second frame at 250 kHz native is a complete black frame … Implemented via MEMS shutter array"; "Mutually exclusive."
- [XCD] "Sub-µW idle per shutter cluster. 06E's <0.3nA/µm gate leakage … mean electrostatic shutter drive circuits consume essentially zero power when shutters are held open"; MEMS actuator bodies on "Intel 06E"; KUROCOAT on "Intel 04A".
- [XCD] "Primary target: laptops (full spec, incl. dual-mode MLA). Camera-class SKUs: smaller panels".
- [A0] "a tandem dual-layer, dual-mode GaN–QD–MEMS light-valve panel"; rear panel "120 Hz · MEMSLV switching <0.4 ms".
- [CRT] "Intel Eventide brings the link and the scan silicon."; "Gaze in, foveated frame in, over Intel Eventide iDP. The GPU renders only what the beam will draw, cutting link bandwidth by about 10–20×."

## 2. Where the V2 work missed or contradicted V1

Severity: **X** contradicts V1, **M** misses a V1 fact, **N** V2 invention presented without V1 basis.

| # | Sev | V2 claim (where) | V1 says | Consequence |
|---|---|---|---|---|
| 1 | X | Panel hold = IGZO gain cell per subpixel (D13 In-Pixel Hold, 1,000 s), Hot-Standby TCON, keep-alive 13–74 µW (README D13, §3n, deck "keepalive", "rod") | [XCD] [A0]: the panel is a GaN–QD backlight stack gated by a "MEMS Micro-Shutter Array"; "shutter drive circuits consume essentially zero power when shutters are held open". No IGZO anywhere in V1. | The whole panel-side 0 Hz mechanism and its µW figures came from an invented panel. The hold must be re-based on V1's MEMS shutters (latched shutter state). The approved headline sub-line ("about 50 microwatts") rests on this model and needs re-checking against the MEMS basis before it is used. |
| 2 | X | Panel drive as active-matrix column writes: 15/50 pJ per write, 373 µJ per 4K frame, 16K@1200 7.96 W → 0.63 W, 86.8 ns line time, split IGZO columns (D45, §3j–3k, C15/C17) | [XCD] MEMS shutters, "Native Refresh Rate 250kHz"; [A0] "MEMSLV switching <0.4 ms". | The drive model, the C15/C17 flags and the "split columns" route all assume an IGZO LCD-style backplane. Francis's split-columns pick was made on that premise. |
| 3 | X | C8 default: "1,200 Hz is the scan rate; 250 kHz is the panel's per-subpixel modulation step" | [XCD] "Native Refresh Rate 250kHz"; "Maximum Input Signal 16K @ 125 kHz"; [DP] "16K@1200Hz" on iDP. | V2 redefined a V1 panel spec. The honest statement is a V1 conflict between the Display page (1200 Hz on iDP) and the panel (250 kHz native, 125 kHz input). |
| 4 | X | C16 / P4: "FRC off for SDR" because FRC would cost ~330 W | [XCD] FRC is a selectable mode, "Best for: color-critical work, photography, video grading", run by Meridian; BFI is the other mode. | V2 removed a V1 user mode on an invented cost model. |
| 5 | M | Link coding: DSC 3:1 / VDC-M 5:1 anchors, "iDP-Pack", "3.46:1 coding" | [XCD] "AV2 compressed over eDP 2.5", Meridian "Full AV2 hardware decode"; [EV] [DP] "VRV1/VRV2 … without quality loss"; [SKU] "VESA DSC 1.2a". | AV2 never appears in V2. V2 should code the internal panel with VRV2 and AV2 (V1), with DSC 1.2a on external outputs. |
| 6 | X | C7 default "96 bits = 6 × 16-bit channels, 60-bit panel-native" | [DP] "32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow"; cards R/G/B 32-bit, C/Y 16-bit, A reserved. [XCD] "10-bit native per layer". | V2 replaced V1's channel widths with its own. It should list V1's layout and flag its internal sum, not overwrite it. |
| 7 | X | C6 default "6-primary RGBMCY" stated as resolving V1 | [DP] "cyan and yellow subpixels, forming a 5-channel display"; [XCD] tag "RGBMCY 7-PRIMARY" and body "6-PRIMARY". | Three V1 counts (5, 6, 7). V2 only cited two. |
| 8 | M | Interface naming (C5): iDP 1.0 vs "eDP 2.5 or eDP 2.0" | [DP] "evolution of the eDP standard"; [DP]/[EV] output table "eDP 1.6"; [XCD] "eDP 2.5 over PCIe 6.0"; [SKU] "Intel×Sony eDP 2.0 tunnel" over TB6. | eDP 1.6 (the internal-panel output row) was never cited. |
| 9 | M | Six outputs with "six display cores" (D21) | [EV]/[SKU] "iDP Count Up to 2× iDP ports"; [DP] DP "DisplayPort ×2". | The six-display mix (2 iDP + DP + eDP + HDMI + TB6) was never mapped. |
| 10 | M | External monitors (E1–E5, §3l) | [IO] "iDP over TB6 tunnel", "16K@60Hz or 12K@120Hz over a single cable", 240 Gbps Bandwidth Boost; [DP] output table limits (DP 16K 480 Hz, HDMI 10K 120 Hz, eDP 8K 144 Hz). | External figures used generic monitors, not V1's own port limits. |
| 11 | X | D3 Plane Cores: the display tile composes 16 planes on scan-out (0.80 mm², the largest V2 block) | [2DK] "the display controller reads directly from the overlay compositor's output buffer"; "Display scanout → 2DKR (final output compositing)". | V2 moved final compositing into the display tile, which V1 gives to 2DKR. |
| 12 | M | HDR (D19, 4,000-nit path) | [DP] "HDR10+ Ultra … up to 10,000 nits", "Dolby Vision 2 … dual-layer grading"; [XCD] 10K sustained / 21K / 38K; [SKU] "via BionzXR tone-mapping". | Dolby Vision never named in V2; the "4,000-nit" figure has no V1 source and is below V1's sustained level. |
| 13 | N | 16-inch and 14-inch laptop panels, 4K/8K office figures, 48 lm/W | [XCD] the V1 laptop panel is "18-inch diagonal", 15360 × 9600. No V1 16- or 14-inch panel. | Laptop day figures (3.51 Wh etc.) describe panels V1 never defined. |
| 14 | X | C2/C3 framed as "V1's 4.7 Tbps is wrong / 768 Gbps is wrong" | [DP] "approximately 256 GB/s per ×16 lane" (= PCIe 6.0 ×16 bidirectional), "768 Gbps" / "~786 Gbps". | The fair wording: V1's 256 GB/s per ×16 is the two-way figure (3 × 256 GB/s = 768 GB/s); "Gbps" there reads as a unit slip; the 4.7 Tbps product is 18.1 Tbps at 16384. Present as arithmetic notes, not as V1 being broken. |
| 15 | M | VR (C9) | [DP] "Discrete GPU renders content while Integrated powers desktop UI"; [CRT] foveated iDP "cutting link bandwidth by about 10–20×". | V2 used ×0.156 (6.4×), below V1's 10–20×. |
| 16 | M | Latency path | [EV] XeLL Pro+ frame warp "before it reaches the display"; [TD] "GPU path swap … display tile redirect 100–500 ns". | Not in V2's scan-out path. |
| 17 | M | Refresh on Demand wake | [TD] "the GNA standing watch"; "proactive wake from LPNPU predictions". | V2 cited only LPNPU/HWTD; GNA's role missed. |
| 18 | N | Area "V1's 4.2 × 4.8 mm = 20.2 mm² box" | Not on any V1 page; it comes from the repo's `tile-sizes.js`. [EV] says "Display partial logic" on 14A-E. | Label as a repo layout figure, not V1. The "partial logic" split (C14) stays open. |
| 19 | N | SKU-tier display figures (round 16) and PCIe 7.0 | [SKU] generated; family pages silent. | Withdrawn in round 17; kept here for the record. |
| 20 | M | HDR auto-tonemapping | [XCD] "No auto-tonemapping without explicit SDR→HDR software mode (Intel/ASUS collab)". | V2's predictive peak budget must not tone-map on its own. |

## 3. V1 technologies the V2 docs must carry (Francis, Dec 18: every V1 technology stays unless superseded, and the replacement is named)

| V1 technology | Status in V2 |
|---|---|
| Unified Display Engine, No-MUX, any GPU → any display (Elementalist, Druid, 2DKR, LPiGPU/HPiGPU) | Kept, V1 as is |
| Unified display fabric over PCIe 6.0 ×16×3 | Kept (Francis: C4 PCIe 6.0 + coding) |
| iDP 1.0 (eDP derivative), up to 2× iDP ports, iDP over TB6 tunnel | Kept |
| iDP-Light (2 fibres) | V2 addition, Francis added it as the 16K option (supersedes nothing; PCIe 6.0 stays) |
| VRV1 / VRV2 codec transport | Kept; must be written back in as the iDP coding (V2 had replaced it with DSC/VDC-M anchors) |
| AV2 over eDP 2.5 to the XCD-LED Meridian controller | Kept; missing from V2 so far |
| VESA DSC 1.2a | Kept (external outputs) |
| DP 2.1b UHBR20, eDP 1.6, HDMI 2.2 | Kept |
| 96-bit RGB+MCY colour (R/G/B 32-bit, C/Y 16-bit, A reserved) | Kept as V1 states; V2 6 × 16-bit default withdrawn (rejected) |
| MCY discarded on RGB displays | Kept: Francis, "Ofc we still support a native rgb-only mode" (Gamut Fold dropped) |
| HDR10+ Ultra, Dolby Vision 2, per-display HDR and VRR, Full Adaptive Sync, HDMI VRR, iDP native VRR, "No upper refresh cap", XCD-LED DIAC | Kept |
| Six simultaneous displays, 16K@1200 Hz | Kept (Francis: 15360 × 9600; every family) |
| Refresh On Demand (0 Hz), Display Refresh-On-Demand Coordination by HWTD, GNA watch, tickless OS | Kept; V2 supplies the mechanism (to be re-based on MEMS hold, item 1) |
| Display partial logic on 14A-E | Kept; split still open (C14) |
| Meridian on-panel controller (decode, dithering, layer split, BFI/FRC, HDR metadata) | Kept; FRC and BFI modes stay (item 4) |
| XCD-LED stack (HC GaN backlights, QD layers, MEMS shutter, 128 × 64 zones, KUROCOAT) | Kept as the panel V2 designs against |
| Process: tile on Intel 14A-E; MEMS drive on 06E; KUROCOAT on 04A | Kept (nodes locked) |
| FOveros 2.0 tile power-gate (<1 µs) and synchronized display output | Kept |

## 4. Rejected (Francis, Dec 18)

Every V2 Display proposal not picked by Francis on a card is REJECTED for now: D1–D45 (except D17, added by Francis), E1–E5, P1–P8, all standing defaults (C5–C10, C16), the round 1–17 figures and both report decks. Still standing: Francis's picks in README §3q (C1 15360 × 9600; C4 PCIe 6.0 + coding; D17 iDP-Light as the 16K option; C15/C17 split columns; C11 every family; Panel Replay required for Xe-sync; Gamut Fold dropped for a native RGB-only mode) and HEADLINE.md. Items 1–3 above bear on the split-columns pick and the headline sub-line; they go back to Francis through the coordinator.
