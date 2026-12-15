# Dossier 18 — The hub page, section by section (everything not covered by a tile dossier)

Source: `main` @ e240fba, `Intel/Eventide/index.html` (298 KB; text extract `HUB.txt`). The hub's only script loads `SKU/skus.json` and builds two SKU selectors; there are no data arrays in script (charts are inline SVG). Deep links: 29 `data-deepdive-path` targets (5 CPU, 6 Family, 3 GPU, 3 Technology, 12 Tile).

## A. Section order of the hub (as shipped)
1. Hero — "Intel® Core™ Architecture · Generation Eventide · 2028" / "EVENTIDE" / "Core Ultra 500 / Xeon 500 Series"
2. Silicon Foundation — "Four process nodes. One package." (04A, 06E, 14A-E, FOveros 2.0) → dossier 17
3. Core Architecture — "Five core types. One unified vision." (5 core cards) → CPU research thread
4. Feature cards — Kache Kore™ · V8 HyperBOOST 1.0 · Turbo Boost Max 5.0 · Thread Director Tile · Sonoral™ · AcoustX
5. Decorative "L3 CACHE CONTENTS · 96MB" hex dump
6. Kache Kore™ — "How Intel Beats x3D" → dossier 13
7. Thread Director — "Unified Intelligence." → dossier 14
8. Core Architecture Comparison — 3 charts (PPW, clocks/W, IPC/W)
9. Graphics Architecture — "Three GPU architectures. One for everything." (Elementalist, Druid, 2DKR)
10. XeSS 5.0 suite — "NEXT IN AI RENDERING"
11. Arc 1000 Series tiers — "The Arc 1000 Series. A new tier is born."
12. Arc GPU Lineup — "Choose your performance tier." (E1080, D390, E770…E310, D380, D310)
13. Platform Architecture · Tile Mosaic — "Every function. Its own silicon." (12 tile cards) → dossiers 1–12
14. Unified Platform Fabric — "All tiles. One fabric. Zero boundaries." / "TILE COUNT 12 DISTINCT SILICON DOMAINS"
15. Product Family — "One generation. Four tiers. Zero compromise." + SKU Suffix Reference
16. Product Family · Phone — "One architecture. Now in your pocket." + Atom Suffix Reference
17. AFFINITY™ System → dossier 15
18. SKU Selector (Core lines) + SKU Selector · Phone (Atom)
19. Legal footer

## B. Hero (verbatim)
"The most architecturally ambitious APU Intel has ever built. Eventide doesn't iterate — it redefines the boundary between compute, graphics, AI, signal processing, and power at the process node level. A spiritual successor to Lunar Lake's efficiency ethos and Panther Lake's performance ambition, Eventide collapses six specialized silicon eras into a single, vertically integrated package."
Badges: "Intel 04A · 0.4nm" · "Intel 06E · 0.6nm" · "Intel 14A-E" · "FOveros 2.0 Photonic" · "V8 HyperBOOST" · "Arc Elementalist Xe5" · "256 TOPS NPU" · "World-First AV2 Encode".
Notes: "six specialized silicon eras" is never enumerated. Subtitle names only Core Ultra 500 / Xeon 500 (not Core 500, Core i500, Atom).

## C. Feature cards (verbatim)
- "V8 HyperBOOST 1.0 — Octets of UHP cores fire in Ford Mustang V8 offset sequence. Hardware Thread Director pre-schedules burst windows. Sustains effective 10 GHz throughput for frequency-bound tasks within thermal budget."
- "Turbo Boost Max 5.0 — Next evolution of Intel's binning-based boost algorithm. Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data."
- Firing order (TD section): "coordinates the 1-4-6-3-8-5-7-2 offset sequence". (Real-world check, web-verified Dec 15: Coyote 5.0 (2011–22) **1-5-4-8-6-3-7-2** ([AA1Car](https://www.aa1car.com/library/ford_firing_orders.htm); one site, rerev.com, lists Coyote as 1-3-7-2-6-5-4-8, the 4.6 Modular order); Godzilla 7.3 **1-5-4-8-6-3-7-2** ([DieselHub](https://www.dieselhub.com/gas/ford-7.3-gas-v8.html)); Voodoo 5.2 flat-plane **1-5-4-8-3-7-2-6**; 4.6 Modular / 351 / 5.0 EFI **1-3-7-2-6-5-4-8**; 289/302 **1-5-4-2-6-3-7-8**. V1's **1-4-6-3-8-5-7-2 matches none of them.** Nearest is Coyote/Godzilla 1-5-4-8-6-3-7-2: same first cylinder, same last pair "7-2", shared "6-3" adjacency, and both alternate banks. No AA1Car entry contains V1's order. Ford numbering conversion to GM convention does not produce it either.)
- Lineage: Ford (NewGen member) → V8 HyperBOOST; Mustang logo/outline SVGs in `Media/`.
Inconsistency: hub "Octets of UHP cores" (plural, i.e. every 8-core group) vs catalog/glossary "all 8 UHP cores" (one octet). X9 has 32 UHP = 4 octets.

## D. Core Architecture Comparison (verbatim headers)
"Thread Director Analytics · Architecture Efficiency" / "Core Architecture Comparison." / "Five core classes, five distinct power envelopes…" / charts "PERFORMANCE PER WATT · ALL CORE CLASSES", "CLOCKS PER WATT · FREQUENCY vs POWER", "IPC PER WATT · INSTRUCTIONS PER CYCLE". (Chart values are inline SVG; core analysis belongs to the CPU thread.)

## E. Graphics Architecture (hub-level only; GPU deep dives belong to the CPU/GPU/SKU thread)
Verbatim: "Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition."
Hub-level inconsistencies worth carrying:
1. **E1080 per-tile XMX TOPS**: "1,760 units · ~16,958 TOPS/tile" and "×4 … ~67,830 TOPS" — 4×16,958 = 67,832 ✓; but per-unit = 9.64 TOPS, while E770 384 units ~3,700 → 9.64 ✓ consistent.
2. **E1080 is "~5× RTX 5090 raster" per tile at 2.5 GHz** while the smaller E770 boosts to 3.3 GHz and only "rivals RTX 5090" with 48 Xe5-cores; 220/48 = 4.6 × (2.5/3.3) = 3.5× E770 → ~3.5× a 5090, not 5×.
3. **2DKR "~4 mm²"** (hub) vs catalog render 5.6×6.6 mm ×1.96 ≈ **72 mm²** — 18× bigger in the die map.
4. **XeSS "Acceleration: HNPU XMX5 units"** — XMX5 is a GPU unit (see HNPU dossier).
5. **Frame-gen multipliers**: XeFG 3.0 "Up to 2× per frame", "w/ XeSS combined Up to 7× effective fps"; Xe-MFG 2.0 "4× (with XeSS 5.0)"; badge "4× Frame Multiplier". XeSS "Up to 3.5× framerate" × FG 2× = 7× ✓, but MFG "4× with XeSS" is *lower* than FG+XeSS 7× though MFG is "the most aggressive frame gen Intel has shipped".
6. **"DirectX 13"** listed as API (doesn't exist today; fictional future API — fine, but flag).
7. **D390 "~553 TOPS"** XMX4E on a 3–22 W iGPU = ≥25 TOPS/W at 22 W, vs HNPU ~35 TOPS/W — plausible.
8. Arc tiers text: "300 Entry · 500 Midrange · 700 High End · 1000 Elementalist" — but E-series SKUs include E310/E380/E390 (300-tier) and E560/E580 (500-tier) which are all Elementalist, so "1000 = Elementalist" ≠ "Elementalist = 1000 only".

## F. Tile Mosaic + fabric (verbatim)
"Platform Architecture · Tile Mosaic" / "Every function. Its own silicon." / "Eventide is not a monolithic processor. It is an orchestrated mosaic of purpose-built tiles — each manufactured on the process node optimal for its function, each operating independently or in concert. From always-on neural inference to 16K display output to zero-latency audio — this is what it means to build a complete platform from the silicon up." Chips: "Intel 04A · 06E · 14A-E" · "FOveros 2.0 Photonic Fabric" · "12 Discrete Tile Domains" · "Multi-Collab Engineering". Group headings: "◆ AI Compute Tiles" · "◆ Media & Codec Tiles" · "◆ Vision & Imaging" · "◆ Audio" · "◆ Display Engine" · "◆ Memory Subsystem" · "◆ Connectivity Tiles" · "◆ Platform Security & Management". Fabric: "Unified Platform Fabric" / "All tiles. One fabric. Zero boundaries." / "…No discrete architecture compromises. Full deep-dives on each tile follow." / "TILE COUNT 12 DISTINCT SILICON DOMAINS".
**Count check**: the 12 = HNPU, LPNPU, BionzXR, MFX, IPU, Klangkerne, GNA, Display, ZAM MC, Killer S1, I/O, PSM (ancillary mosaic only). The catalog defines **19 tile types** (adds Compute, LP Island, Druid, Elementalist, 2DKanvas, SoRT, Thread Director, Kache Kore; ZAM is memory). "12 distinct silicon domains" undercounts the package; the "Unified Platform Fabric" text says "Every tile in the Eventide Tile Mosaic", so the 12 is self-consistent only within the mosaic.

## G. Product Family (verbatim headers and cards)
"Product Family" / "One generation. Four tiers. Zero compromise." / "Eventide is a unique one-off generation — not a platform. Each tier is purpose-engineered for a specific use profile, from the ultra-portable Core 500 to the no-limits Core Xeon 500."
- **Core 500 — Essential / Mainstream**: No Compute Tile · No High-Performance iGPU · Low Power Island (UHE + LPE) · LPiGPU (Arc Druid) only · LPNPU AI (88 TOPS) · 2DKR, MFX QuickSync · HNPU (low config) · No BionzXR cores · "Fanless designs; ultra-thin; extreme battery life."
- **Core i500 — Mid to Enthusiast**: Compute Tile (UHP + DP only) · No SPE cores · No Low Power Island · LPiGPU only (no E1080) · No NPU (AI disabled) · 2DKR, MFX QuickSync, IPU · No BionzXR · F-suffix: no GPU at all · "Classic Intel performance tier; gaming + workstation without LP complexity."
- **Core Ultra 500 — High to Enthusiast / U500**: Single Compute Tile · Limited SPE cores · Full Low Power Island · Up to ×1 Arc E1080 · LPiGPU (Arc Druid) · HNPU 256 TOPS + LPNPU · BionzXR (up to 4 cores) · Full Affinity system · "The everyday Eventide experience. Flagship laptop tier."
- **Core Xeon 500 — X500 · Ultimate**: Up to 4× Compute Tiles · 288+ SPE cores · Full Low Power Island · Up to 4× Arc E1080 · LPiGPU (Arc Druid) · HNPU 256 T + LPNPU 88T · 8× BionzXR cores · Full Affinity + vPro + Pluton · "No-compromise. Mobile supercomputer."
**Suffix reference (Core)**: U Ultra-low power mobile · H Mobile standard TDP · HX Mobile with higher end GPU · HK Unlocked mobile · HKX Unlocked mobile with higher end GPU · F No iGPU (i-SKU primarily) · V Efficiency-specialised (LNL-style) · X Higher end GPU.
Inconsistencies:
1. "**Four tiers**" vs **six** families (plus Atom 500, Atom Ultra 500 in the next section).
2. **Core i500 "LPiGPU only"** but "No Low Power Island" — Druid lives in the LP cluster; also skus.json gives Core i500 Kache 1–4 GB and DDR6 only.
3. **Core i500 "No NPU (AI disabled)"** vs Copilot+ claims and TD co-pilot dependence.
4. **Suffix "T"** exists in skus.json and in the selector's filter list but is **missing from the Suffix Reference**; suffix **"X"** is in the reference but no SKU uses it alone.
5. "**unique one-off generation — not a platform**" vs repeated "platform" language elsewhere (Display: "platform's I/O"; footer "Eventide Wireless Platform").

## H. Phone family (verbatim)
"Product Family · Phone" / "One architecture. Now in your pocket." / "Intel Atom returns as Eventide's phone/mobile SoC tier — the same LP Island, Arc Druid and Thread Director architecture as Core 500, rescaled for a phone chassis. No Compute Tile, no Elementalist GPU, no Kache Kore — just 2DKR-first efficiency and, on Atom Ultra 500, a signature dual-Killer-S1 8-band WiFi bonding trick. Unlike the rest of Eventide, Atom bins by clock as well as core count: an 8-tier ladder running from the LPE-only Atom 500 A3 floor (2.6 GHz, no Lunar Eclipse cores at all) up to the Atom Ultra 500 P9 flagship (5.0 GHz) — with a dedicated 7-core config (P7, 2 UHE + 5 LPE) tuned for foldables along the way."
Cards: see LP Island dossier for core counts. Atom suffixes U/UL/UXL/V/VL/VXL (Atom 500), H/HL/HXL/DX/DXL/DXXL/HF (Atom Ultra).
Inconsistencies:
1. **"A3 floor (2.6 GHz, no Lunar Eclipse cores at all)"** — the 2.6 GHz is a UHE clock range in the Atom card ("0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz)"); an LPE-only SKU's top clock would be Darkmont's (≤3.0 GHz).
2. **Foldable**: "P7: 7-core foldable config (2 UHE + 5 LPE)" vs suffix "HF Foldable — 9-core 3+6 (Atom Ultra 9 only)". Two foldable configs.
3. **"Signature dual-ISP WiFi bonding"** — "ISP" (= image signal processor elsewhere) used for Wi-Fi chips; DX described as "Flagship dual-ISP".
4. Memory ranges vs skus.json (see ZAM addendum): 8–24 / 12–28 GB in hub vs up to 48 / 56 GB in data.
5. Atom 500 "QuickSync MFX camera pipeline (2 cores, compact)" — MFX page never mentions camera work.

## I. SKU selectors (verbatim)
"SKU Selector" / "Eventide SKU Library" / "Filter Eventide SKUs by product family, series, suffix, and target price range. Select any SKU card to inspect a detailed summary, then open its full deep-dive specification sheet." Price "$85 to $10,999" (Core lines). Phone: "Atom SKU Library", "$85 to $500". Overview label: "**FOveros RAM**" (memory row); cache line "L0 · L1 · L2 · L3 · N GB bLLC"; V8 tag "⚡ V8 HyperBOOST · 10.00 GHz" / "V8 HyperBOOST not available". Data: 107 SKUs (Atom Ultra 25, Atom 24, Core i500 20, Core Ultra 20, Core 500 12, Xeon 6); top MSRP X9-599HKX $9,480. Slider max label "$10,999" > highest MSRP.

## J. Legal footer (verbatim)
"Intel, the Intel logo, Core, Core Ultra, Xeon, Arc, Thunderbolt, Killer, vPro, QuickSync, Thread Director, PowerVia, Foveros, and Turbo Boost are trademarks of Intel Corporation or its subsidiaries. Sony, BionzXR are trademarks of Sony Group Corporation. Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program. Killer SignalBoost S1 developed in collaboration with OPPO Semiconductor Division and Intel Wireless Products Group. Specifications subject to change. Performance numbers represent theoretical maximums under ideal conditions. Eventide SKU Library · Intel Corporation 2028 · All rights reserved."
Notes: B&O, Ford, Microsoft (Pluton), Dolby, DTS, Apple (ProRes), Steam Audio not in the trademark line. Footer year 2028 vs Klangkerne/Sonoral/AcoustX footers "NewGen Conglomerate · 2026" + "Not a real product".

## K. Open questions for the hub as a whole
1. Family count wording (four Core tiers + two Atom tiers = six).
2. "12 distinct silicon domains" vs 19 tile types.
3. Missing suffix "T"; unused "X".
4. Year: 2028 (hub) vs 2026 (GNA timeline, audio pages).
5. Name the "six specialized silicon eras".
