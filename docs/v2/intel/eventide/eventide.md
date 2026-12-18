> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](families/V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide hub: V2 content (rounds 1–2, PROPOSED)

Status: PROPOSED. Round 1, Dec 17 2026. Docs only, product voice. This file holds content, not a page plan. Page planning belongs to Francis.
Scope (Francis, relayed Dec 17): hub and the six family pages. The SKU tree is out of scope until all tiles lock.
Source of truth for V1 wording: `Intel/Eventide/index.html` (visible text), `scripts/generate-eventide-family-pages.js`, `scripts/eventide-sku-model.js` (tier table, read-only).

## V1 framing (verbatim)

Quotes are from `Intel/Eventide/index.html` unless marked otherwise. Every V2 line below keeps V1's point.

- Title: "Intel Eventide — Next-Generation Processor Architecture"
- Lead: "The most architecturally ambitious APU Intel has ever built. Eventide doesn't iterate — it redefines the boundary between compute, graphics, AI, signal processing, and power at the process node level."
- Section: "Four process nodes. / One package." The body reads: "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a photonic tile interconnect simultaneously."
- Section: "Every function. / Its own silicon." Body: "Eventide is not a monolithic processor. It is an orchestrated mosaic of purpose-built tiles."
- Tile count: "12 / DISTINCT SILICON DOMAINS"
- Product Family section: "Eventide is a unique one-off generation — not a platform." and "Four tiers. Zero compromise."
- Core architecture: "the most segmented core architecture in x86 history"
- Thread Director: "Dedicated silicon scheduler tile." and "sub-100ns latency"
- AFFINITY™ envelopes: "🔋 On Battery 0.5W – 45W envelope"; "🔌 On Adapter 15W – 175W envelope"; "🧊 Docked Up to 2,000W envelope"
- Kache Kore™: "4 GB bLLC — 40× AMD V-Cache size"
- Memory: "Up to 2 TB (ZAM + DDR6)"

## V1 technology roster (every V1 technology, with V2 status)

Francis's rule (Dec 18): every V2 doc must carry every V1 technology unless V2 supersedes it, and then it must name the replacement. All V2 *proposals* are rejected, so the status column shows only two things: **V1, kept** or **superseded by a Francis decision**. Copied from [families/V1-AUDIT.md](families/V1-AUDIT.md) section 7, where the quotes are.

| V1 technology (hub ref) | V1 role, short | V2 status |
|---|---|---|
| Intel 04A, 0.4 nm GAA, GaNSi gate (V1 hub L52-72) | Compute, Kache Kore, iGPU, HNPU | V1, kept (node locked, Francis) |
| Intel 06E, 0.6 nm (V1 hub L10) | Low Power Island, Druid, BionzXR, LPNPU, UHE/LPE | V1, kept (locked) |
| Intel 14A-E (V1 hub L11, L116) | MFX, IPU 8.2, 2DKR, vPro/Pluton, network IO, SmartSound, Wake-on-Voice, display logic | V1, kept (most locked node) |
| FOveros 2.0 photonic, with Lightmatter USA (V1 hub L12, L127, L148) | Photonic tile interconnect | V1, kept (locked) |
| UHP Solar Eclipse (V1 hub L566) | 04A P-class core | V1, kept |
| DP Sunset Cove (V1 hub L568) | 04A core | V1, kept |
| SPE Venusmont (V1 hub L570) | 04A core | V1, kept |
| UHE Lunar Eclipse (V1 hub L572) | 06E, "Next-Gen Lunar Lake Heir" (V1 hub L320) | V1, kept |
| LPE Darkmont (V1 hub L357, L574): "0.18W / core", "1–5W active" | 06E E-core | **Superseded: Arctic Wolf** (Francis), at about 0.15 W per running core (Francis, Dec 17, PR 397). The V1 0.18 W is kept only as a quoted clash. |
| V8 HyperBOOST, Ford Mustang 1-4-6-3-8-5-7-2 firing (V1 hub L13, L208, L392, L557) | UHP octet burst firing, effective 10 GHz | V1, kept |
| TBM 5.0 (V1 hub L212, L557) | Max Turbo, feeds V8 firing windows | V1, kept |
| Hardware Thread Director tile (V1 hub L193-200, L554-560) | Hardware scheduling; powers tiles down in µs, wakes them below OS visibility | V1, kept. Rule: HWTD gates every feature (Francis). |
| System AFFINITY (V1 hub L542, L1611-1649): Battery 0.5–45 W, Adapter 15–175 W, Docked up to 2,000 W; Supersaver "0Hz refresh-on-demand", "LPNPU + GNA managed" | Envelope instruction to HWTD | V1, kept. The laptop curve is the 0.5–15 W dynamic curve (Francis); AFFINITY only instructs HWTD. |
| Kache Kore L4, "4 GB bLLC" (V1 hub L72, L165, L857) | SoC-wide last-level cache | **Sizes superseded by the Francis Dec 17 card:** Core 500 2–12, i500 4–12, Ultra 8–12, Xeon 12/16 GB. Atom: none (V1). |
| L3 24 MB per Compute Tile | CPU L3 | V1, kept (Francis) |
| ZAM memory + ZAM controller (V1 hub L1323-1343): "Up to 1 TB ZAM", "5–6 TB/s effective" | Main memory on ZAM families | **X9 capacity superseded: 2 TB (256 GB × 8)** (Francis). Access cell: IGZO M1 (Francis, Dec 18). Atom: LPDDR6X; i500: DDR6 (V1 family pages). |
| Arc Elementalist Xe5, E1080 lineup (V1 hub L14, L1516) | Performance iGPU | V1, kept. Francis: Elementalist on every Core Ultra part. |
| Arc Druid Xe4E, D390/D380/D310 (V1 hub L97, L702, L873-893): "3W sustained active floor", "full (no shutdown)" | Low-power iGPU | **Always-on behaviour superseded:** Druid may power off with no 3D; HWTD cuts its rail (Francis). Own Xe4E ISA kept. |
| 2DKR / 2DKanvas (V1 hub L40, L732): "<1W active · <0.1W idle" | 2D desktop renderer | V1, kept |
| XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ (V1 hub L745-790) | Upscaling, frame generation, latency | V1, kept |
| HNPU, "256 TOPS NPU" (V1 hub L15, L33) | Main NPU | V1, kept (family pages: Core Ultra up to 256, Xeon 256, Core 500 low-power config, Atom/i500 none) |
| LPNPU, "88 TOPS, <1.4W, always-on", "never sleeps" (V1 hub L580, L1144) | Always-on prediction | V1, kept (none on i500, per the family page) |
| GNA 5.0 audio AI path, "sub-milliwatt" (V1 hub L1259-1265) | Audio AI | V1, kept (none on i500, per the family page) |
| QuickSync BionzXR, 8-core transcoder with Sony Semiconductor (V1 hub L1161-1163) | High-performance media | V1, kept. "World-First AV2 Encode" (V1 hub L16). |
| MFX QuickSync (V1 hub L1192-1194) | Always-on low-power decode | V1, kept |
| IPU 8.2 (V1 hub L39, L116) | Camera pipeline | V1, kept (Core 500 SKU: not present, open) |
| Klangkerne audio engine with Bang & Olufsen (V1 hub L1228-1235) | Audio DSP | V1, kept |
| SoRT acoustic ray tracing, AcoustX, Sonoral API (V1 hub L397-400) | Silicon on Klangkerne; driver; open API | V1, kept |
| SmartSound, Wake-on-Voice (V1 hub L116, L1155) | 14A-E always-on audio | V1, kept |
| Display Engine, iDP, "16K@1200Hz" (V1 hub L1275-1294) | Display | V1, kept |
| Killer × OPPO SignalBoost S1, up to 2 chips, integrated 5G modem (V1 hub L1364-1386) | Wi-Fi, cellular | V1, kept |
| IO: Thunderbolt 6 (160 Gbps), PCIe 6.0, USB4 Gen 5, NVMe 3.0, 2.5GbE (V1 hub L1404-1407) | IO tile | V1, kept |
| PSM: EGP, CSME 2.0 (AMT, DRM), Silicon Security Engine, Microsoft Pluton 2.1, vPro, Intel TDT AI (V1 hub L1439-1468) | Security | V1, kept |
| Low Power Island, UHE+LPE (V1 hub L97) | Low-power cluster | V1, kept (none on i500, per the family page) |

## Partner lineage (V1, verbatim; restored from the V1 audit, Dec 18)

| Partner | V1 text (hub line) | What it carries |
|---|---|---|
| Lightmatter USA | "Lightmatter USA (photonic interconnect IP)" (L127); "Photonic Tile Interconnect · Co-developed with Lightmatter USA" (L148) | FOveros 2.0 photonic interconnect |
| Sony Semiconductor | "High-Performance Media · Intel × Sony · 06E" (L1161); "8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor" (L1163) | QuickSync BionzXR, camera pipeline |
| Bang & Olufsen | "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen" (L1230) | Klangkerne audio, with SoRT stacked on it |
| OPPO / BBK | "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips" (L1366); "integrated 5G modem" (L1370) | Killer S1 Wi-Fi and 5G |
| Ford Mustang | "a Ford Mustang V8 cylinder-offset firing pattern" (L208); "Octets of UHP cores fire in Ford Mustang V8 offset sequence" (L392) | V8 HyperBOOST 1-4-6-3-8-5-7-2 |
| Microsoft | "Pluton 2.1 is also included" (L1448) | PSM, alongside EGP and CSME 2.0 |

## V1 conflicts found (for the coordinator, not resolved here)

Working defaults for conflicts 4, 5, 6 and 8, and the other open non-node questions, are in [families/DEFAULTS.md](families/DEFAULTS.md) (PROPOSED, Dec 18).

1. **"Four process nodes" vs "three distinct in-house Intel process nodes".** The hero says four, the body says three (04A, 06E, 14A-E) plus the photonic interconnect. V2 uses the three-node wording.
2. **L3 size.** The CPU pages say "12 MB / tile · 48 MB total (4 tiles)". The hub's decorative block is labelled "L3 CACHE CONTENTS · 96MB". Francis decided 24 MB per Compute Tile (X9 = 96 MB), which matches the hub label. The CPU pages need the same update in their own round.
3. **Kache Kore size.** Hub text says "4 GB" everywhere. The SKU model varies it per tier (0.5–4 GB). Francis decided new sizes per family (see below), which supersede both.
4. **Atom ZAM.** Hub and family text say "no ZAM". The V1 Atom SKU pages say "on-package Z-Angle Memory loses its usual advantage", and the SKU model sets ZAM on every A- and P-line tier. The hub says "no ZAM" and the SKU pages say ZAM is present. **Closed (Francis, Dec 18): the SKU pages were generated and partly wrong; the family pages win. No ZAM on Atom; LPDDR6X 8–24 / 12–28 GB.**
5. **Atom Ultra P7 core count.** Hub and family text say "P7: 7-core (2 UHE + 5 LPE)". The SKU model builds P7 as 2 UHE + 8 LPE = 10 cores. **Closed (Francis, Dec 18): family pages win, P7 = 7 cores.**
6. **Core 500 stat.** The family page says "2 Cores present (UHE + LPE)". The tier table has 4 to 9 cores per SKU (2–4 UHE, 2–5 LPE).
7. **Core Ultra E1080 claim.** Hub: "Up to ×1 Arc E1080 (X-suffix only)". The SKU model puts E1080 only on U9 X-suffix (U9-595HX). U3, U5 and U7 X-suffix parts carry E580, E770 and E980. **Superseded in round 2:** Francis directed an Elementalist on every Core Ultra part (Dec 17). E980 is retired, and U7-575HX carries E1070 (`elementalist/sku-pass.md` §6).
8. **LPNPU TOPS.** Hub and V1 text say "LPNPU 88 TOPS" for the always-on NPU. The V1 Core Ultra SKU pages list 20 / 24 / 28 / 32 TOPS (U3 / U5 / U7 / U9); every other LPNPU part lists 88. **Closed (Francis, Dec 18): family pages win, LPNPU 88 TOPS on every family that has one.** HNPU likewise follows the family text: Core Ultra up to 256, Xeon 256, Core 500 low-power configuration.
9. **Name.** V1 "Darkmont" is now Arctic Wolf in V2 (Francis, Dec 16). V1 quotes keep the V1 name.

## V2 technologies that roll up to the hub (PROPOSED unless marked Francis)

Node headlines (approved by Francis, `docs/v2/intel/nodes/HEADLINES.md`):
- 04A: "The world's first process node below half a nanometre."
- 06E: "The world's first node built from the ground up for efficiency."
- 14A-E: "The battle-proven backbone of every Eventide package."
- FOveros 2.0: "The world-first photonic tile interconnect in a consumer package."

Hub-level items:
- **FOveros 2.0 photonic fabric.** V2 lists 1 Pbps aggregate and about 10 fJ/bit (ledger closes at about 8.3 fJ with athermal rings). V1 says 448 Tbps and 0.08 pJ/bit. Lanes: 16-QAM primary, PAM-8 fallback, comb-fed coherent receiver (Francis, Dec 16). Trim material: Sb₂Se₃ (Francis, Dec 16). Locked.
- **Tile power and clocks (Francis, Dec 16–17).** Micro steps on the per-island regulators for 04A and 06E: voltage about 1–2 mV, current about 10 mA per island, clock about 1 MHz (Francis confirmed Dec 17). Power and clocks fully dynamic, with every chip idling below 1 W (Francis, Dec 16).
- **Director cores (Francis, date not recorded).** HWTD runs as scalable director cores: one on Atom, about eight on X9, with one root and spares. Other families' counts are open.
- **Kache Kore (Francis, Dec 16–17).** SRAM hot tier on 04A, IGZO capacity tiers on 06E, with Kache central. Per-family sizes below.
- **L3 (Francis, Dec 16).** 24 MB per Compute Tile, so X9 = 96 MB.
- **CPU caches (Francis, Dec 16).** L0 instruction buffer at V1 size: UHP 96 KB, DP 128 KB. L1 256 KB (UHP) and 512 KB (DP). L2 unchanged.
- **ZAM (Francis, Dec 16).** 06E-M long-retention cells, at least 10× JEDEC retention. Active power-down states.
- **Reliability.** 30-year life on the mission profile, floor 20 years, at most 0.1% cumulative failure (3.8 FIT chip-wide). Split: 04A 1.2, 06E 1.2, 14A-E 0.8, FOveros 2.0 0.6 (Francis, Dec 16).
- **Temperature.** Self-heating limit Tj ≤ 105 °C, enforced by HWTD. External range −55 °C to 125 °C (Francis, Dec 16).
- **Diamond heat channel.** CVD diamond carrier under the 04A backside power network (Francis card, Dec 16, roster item 36).
- **Density.** 85× breakdown closed as backside routing plus a shorter 2D-CFET cell (Francis card, Dec 16). Recorded as 5.0–6.0× beyond N2 against 4.5× needed.

## Kache Kore sizes by family (decided, Francis card, Dec 17)

Rule: V2 = min(4 × V1, 12 GB) for non-X9 SKUs. X9 = 16 GB. Atom and Atom Ultra have no Kache Kore.

| Family | V1 | V2 |
|---|---|---|
| Core 500 | 0.5–3 GB | 2–12 GB |
| Core i500 | 1–4 GB | 4–12 GB |
| Core Ultra 500 | 2–4 GB | 8–12 GB |
| Core Xeon 500 | 3–4 GB | 12–16 GB |
| Atom 500 / Atom Ultra 500 | none | none |

## Family pages (content per family)

- [Families overview](families/families.md)
- [Core 500](families/core-500.md)
- [Core i500](families/core-i500.md)
- [Core Ultra 500](families/core-ultra-500.md)
- [Core Xeon 500](families/core-xeon-500.md)
- [Atom 500](families/atom-500.md)
- [Atom Ultra 500](families/atom-ultra-500.md)
- [Round 2 roll-up across families](families/ROUND-2-ROLLUP.md)
- [Round 3 idle ledger and ≤0.1 W stretch](families/IDLE-LEDGER.md)
- [Active-use ledger (rounds 4–4i): browse, video, call, and the phone battery life check](families/ACTIVE-LEDGER.md). On Display V2's round 10 panel rows with refresh on demand (office rows at about 3 frames/s, video at 24 fps, 200 nits), a 16" U7 laptop on 70 Wh gets about 111 h browsing, 106 h 4K video and 87 h of video calls with no V1 change (14"/99 Wh: 191 / 174 / 143 h; batteries assumed; round 4i). The whole laptop draws 0.52–0.80 W, and the panel is 54–75% of it, so brightness sets the hours: browse on 16"/70 Wh is 178 h at 100 nits and 71 h at 350 nits. That compares with about 38 h of video on a flagship phone.

## Round 2: hub-level figures from the tile V2 rounds (PROPOSED)

- **Druid can shut off (Francis, Dec 17, verbatim):** "druid does NOT have to stay awake… It can shut off when no 3d acceleration is needed." The hub's V1 D390 line "Always-on in Eventide" no longer holds for V2. HWTD cuts Druid's rail whenever there is no 3D work, and 2D Kanvas carries the desktop.
- **"Every function. Its own silicon." in numbers:**
  - 2D Kanvas: desktop under 1 W in every measured case, under 0.16 W at 4K120 with 4 layers. Desktop day (8 h) vs a Druid that HWTD cuts every frame: 4K 0.10 vs 0.43 Wh (4.5×), 16K 1.12 vs 7.69 Wh (6.9×). Page load 10.7 vs 29.1 mJ (2.7×; 6.6× with the Q5 split). `[2DKR r12 · C]`
  - Display: 0 W of panel drive on a static desktop (refresh on demand). A 16" 4K panel draws about 0.40 W for video and 0.47 W for office work (Display round 10); a still screen still costs its light.
  - MFX: AV1 8K120 decode at 1.0 W (V1). 4K60 decode at about 93 mW with no V1 change (Media round 5, M1).
  - LPNPU: listening and presence on an always-on Sentinel core at about 22 µW (V1: "<0.3W Idle" for the tile).
  - SoRT: about 85× V1's acoustic rays at V1's power.
- **Idle ([IDLE-LEDGER.md](families/IDLE-LEDGER.md), rounds 3h–3l deep idle):** with Display at 0 Hz and every V1 always-on feature kept (Wi-Fi connected, Bluetooth, SONAR, wake on voice, CSME reachable), and each family's own V1 memory booked (ZAM on Core 500, Core Ultra and Xeon; LPDDR6X on package for Atom and Atom Ultra; conventional DDR6 on the board for a Core i500 laptop, per its family page), the ZAM families and Atom idle at **6.2–19.7 mW at 40 °C**; a 32 GB Core i500 laptop idles at about **0.2 W**, almost all DDR6 self-refresh (round 3l). The ZAM families stay at 6.6–13.8 mW at 85 °C, because ZAM's IGZO access cell (M1, adopted by Francis Dec 18) turns refresh into a guard band; Atom and Atom Ultra reach about 90 mW at 85 °C on commodity LPDDR6X refresh; i500's DDR6 datasheet bound at 85 °C is about 3.3 W. `[this doc · A, built from tagged tile figures]`
- **AI on the package:** HNPU 256 TOPS INT2 (about 512 with 2:4 sparsity), LPNPU 88, GNA 0.5. Elementalist E1080 ×4 adds 306 PF FP4 dense / 593 PF sparse.
- **Graphics (Elementalist):** headline wording is under Francis's V2 headline reorientation and is not restated here. X9: about 30× RTX 5090 raster typical, about 45× compute-bound, about 40× ray tracing.
- **Memory:** ZAM bandwidth is one figure per family (ZAM report ed. 2, PR 790; the per-suffix ratios were SKU-only and are withdrawn): stack peaks U3/U5 10.5, U7 21, U9 31.5, X7 31.5, X9 42 TB/s (5.25 TB/s per stack); Core 500 stays at the hub's 5–6 TB/s, power-capped. V1's "5–6 TB/s" and "Up to 2 TB" stand as the hub figures (X9 2 TB unchanged). Kache latency: the tile page's ~8 ns (the SKU pages' 9 / 12 ns are dropped). Atom, Atom Ultra and Core i500 have no ZAM (V1).
- **Photonic fabric:** about 1 Pbps aggregate, about 16 TB/s tile bisection (Elementalist V2), against V1's 448 Tbps.
