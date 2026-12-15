# Intel 06E (NewGen efficiency node): V2 research pass

Status: research draft, Dec 15 2026. Owner thread: "Design the 06E process node V2". Not reviewed by the coordinator yet.
Scope: the node itself. Downstream pages are listed in section 7 and are NOT edited here.

Labels used throughout: **[G]** grounded (public precedent with a number), **[E]** extrapolated (our arithmetic on grounded numbers), **[S]** speculative (NewGen invention, needs the listed conditions to hold).

## 1. What V1 says about 06E

| Claim | Where in the repo | Note |
|---|---|---|
| "0.6 nm-class", FinFlex GAA, efficiency-first | `Sony/XCD-LED`, `Intel/Eventide/CPU/LunarEclipse`, `Darkmont` | Name implies ~6 Å. No silicon channel exists at that scale (Si lattice constant is 0.543 nm). Treat the name as branding unless a physical gate-length story is added. |
| +54% PPW vs 14A, +22% IPC (Darkmont on 06E vs Panther Lake E-core) | XCD-LED footnote, Darkmont | Source of the IPC figure is V1 Darkmont. Not reproduced here. |
| Gate leakage < 0.3 nA/µm | XCD-LED footnote | Gate leakage only. Sub-threshold leakage, the main standby term, is not stated anywhere. |
| Model: 60× logic, 9.2× SRAM, 0.10 energy/op vs 22 nm | `docs/v2/intel/eventide/floorplan/tiles_x9.json` → `nodes.06E` (flagged `grounded: false`) | The three numbers that drive every 06E area in the X9 floorplan. |
| Tiles on 06E | `tiles_x9.json`: LP Island (16 UHE + 16 LPE), Druid D390 LP, LPNPU 88 TOPS, BionzXR (8 cores); E1080 SRAM base die | See section 7. |

## 1b. V1 framing (verbatim)

Framing and exact words matter as much as the specs. Quotes below are copied from origin/main as of Dec 15 2026. Paths are relative to the repo root. HTML tags and entities are stripped; the words are unchanged.

### Headlines and taglines
- `Sony/ILCE-0/index.html` (node card, ~line 1224–1226): "Intel 06E · efficiency node · α0 SoC" / "0.6 nm" / **"06E — world's #2 node"** / "Optimized for sustained high-throughput workloads at minimal thermal output. Ideal for cameras where the ISP must run continuously without throttling."
- `Sony/ILCE-0/index.html` (~line 1219): the same card gives 04A **"04A — world's most advanced"**, "Reserved for Intel's own x86 CPUs and discrete GPUs. Highest transistor density ever achieved in volume silicon manufacturing."
- `Sony/ILCE-0/index.html` (~line 1233, spec footnote): "Intel's 06E at 0.6nm effective gate pitch represents a generational leap beyond what any third-party foundry currently ships." Note: this sits against "world's #2 node" on the same page (see 1c).
- `Sony/ILCE-0/index.html` (~line 1355): **"INTEL 0.6nm 06E EFFICIENT NODE · SONY × INTEL CO-DESIGN"**.
- `Sony/ILCE-0/index.html` (~line 1210): "The SoC is built on Intel's proprietary 0.6…" (sentence continues in the page).
- `Sony/ILCE-0/index.html` (~lines 1596, 2550): "Process node Intel 0.6nm 06E efficient architecture". Line ~2633: "Intel 06E · 0.6nm · exclusive co-development".
- `Intel/Eventide/CPU/LunarEclipse/index.html` (hero ~lines 223–232): eyebrow **"Low Power Island · Intel 06E · UHE Core · Architecture Deep Dive"**, badge **"Intel 06E · 0.6nm-class FinFlex GAA"**, stats "+68% PPW vs Panther Lake LP-E", "≥ PTL P-Core ST Performance", "4.8 GHz Max Turbo", "1.2W – 8W TDP Range", "Compute Tile Optional — LP Island Handles All Typical Work". Subhead (line ~225): "Last-generation P-core performance. E-core power consumption." and "a core that makes the Compute Tile an optional upgrade, not the baseline."
- `Intel/Eventide/CPU/Darkmont/index.html` (hero ~lines 196–223): eyebrow **"Low Power Island · Intel 06E · LPE Core"**, title **"DARKMONT — LOW POWER EFFICIENCY"**, lead "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps.", stats "0.18W / CORE", "INTEL 06E LP ISLAND", "PTL E-CORE REBIN", "−80mV UNDERVOLT BIN", "SUB-µW IDLE / CLUSTER", tag **"LOWEST POWER x86 CORE IN PRODUCTION"**.
- `Intel/Eventide/index.html` (~line 1204, 1338, 1347, 1354): node tag "Intel 06E · 0.6nm"; "Process generation 0.6nm-class FinFlex GAA, efficiency-biased Vt"; "Tiles built on 06E Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU". Line ~1468: "LP ISLAND INTEL 06E · UHE+LPE". Line ~1624: "— LOW POWER ISLAND · INTEL 06E —".
- `Intel/Eventide/index.html` (~line 1907): "The always-on Low Power NPU (88 TOPS, Intel 06E)…". Line ~3259: "Always-On Neural Processor · Intel 06E · LP Island". Line ~3294: "8-Core Camera-Grade Transcoder · Intel 06E · Co-developed with Sony Semiconductor" (BionzXR).
- `Intel/Eventide/GPU/Druid/index.html` (line ~2345 on Eventide index): "Xe4E Architecture · Intel 06E · Efficiency LP iGPU"; "A purpose-built efficiency variant of the Xe4 desktop architecture, re-fabbed on Intel 06E." Druid page (line ~2738 on Eventide index): "Druid · Xe4E · Intel 06E · LP Mobile".
- `BangOlufsen/wH105/index.html` (lines ~1821, 1855): "AON node Intel 06E (0.6 nm)" and "Efficiency node Intel 06E". Line ~2790: the SilCa cell "managed independently by the 06E efficiency core".
- `Sony/XCD-LED/index.html` (line ~1212): "Fabrication — Intel 06E (FinFlex GAA, 0.6nm-class)"; line ~1237 footnote: "Intel 06E (FinFlex GAA) — 0.6nm-class, efficiency-first, +54% PPW vs 14A, +22% IPC, <0.3nA/µm gate leakage."

### Process-level claims (verbatim)
- `Intel/Eventide/GPU/Druid/index.html` (section "BLOCK 04 — Intel 06E Process Node", ~lines 726–764): "Intel 06E is not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel." / **"The headline metric is −35% power per transistor compared to Intel 04A at equivalent logic density."** / "At standby, the 06E die achieves leakage current below TSMC N5 — a node two full generations older — while delivering higher performance density when active." / "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic."
- `Intel/Eventide/GPU/Druid/index.html` (Process Parameters table, ~lines 810–830): "Node class Efficiency-optimized", "Power vs 04A −35% per transistor", "Leakage Below TSMC N5 at standby", "Vt variants Multi-Vt (high-Vt dominant)", "ABB Adaptive Body Bias", "Metallization Shared upper pitch with 04A", "Cross-die bond FOveros 2.0 (no bridge chip)", "Standby draw <50mW (full Xe4E die)", "Co-designed with Intel 04A team".
- `Intel/Eventide/CPU/LunarEclipse/index.html` (~line 274): "The Intel 06E process node is the foundation for this. Purpose-designed for efficiency-first operation — FinFlex GAA architecture, efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm — it provides +54% performance per watt over Intel 14A at node level."
- `Intel/Eventide/CPU/LunarEclipse/index.html` (~line 331): "Multi-Vt adaptive body biasing (ABB) … reverse-biases the transistor body terminals to increase the effective threshold voltage … combined with the 06E node's inherently low leakage floor (<0.3 nA/µm), is what enables the UHE core's <0.2W gate-off idle power and sub-nanosecond clock gating transit…"
- `Intel/Eventide/CPU/LunarEclipse/index.html` (~line 451): "The +68% PPW improvement … The 06E node's process-level efficiency (+54% PPW over 14A) accounts for the majority of this gap…"
- `Intel/Eventide/CPU/Darkmont/index.html` (~lines 241, 338, 485): "Darkmont is rebinned onto Intel 06E"; "At the same voltage and frequency, Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake's 14A node."; "the 06E rebin delivers −72% minimum power per core and −60% system idle power…"
- `Intel/Eventide/index.html` (~line 2357): "Process Intel 06E · −35% power/transistor vs 04A".

### Words to keep consistent (V2)
- "0.6 nm" / "0.6nm-class" / "0.6nm-class FinFlex GAA"; "efficiency node"; "Low Power Island"; "−35% power per transistor vs 04A"; "+54% PPW over 14A"; "<0.3 nA/µm"; "below TSMC N5 at standby"; "co-designed with the 04A team"; "LOWEST POWER x86 CORE IN PRODUCTION".

## 1c. V1 inconsistencies to resolve before V2 copy
1. **Rank (reading agreed with coordinator):** ILCE-0 says "06E — world's #2 node" and, in the footnote, "a generational leap beyond what any third-party foundry currently ships". These do not conflict. 06E is #2 behind Intel's own 04A and still ahead of every foundry. Record that reading in V2 copy.
2. **Density/power comparator (V1 canon):** Druid's "−35% power per transistor vs 04A" is V1 canon and should win. 06E runs at a lower Vdd with low-leakage devices, so per-transistor power beats 04A even with less density. Express it on the energy curve (decision 4.6): 06E's efficiency point sits below 04A's. The `tiles_x9.json` model gives 06E 0.10 energy/op and 04A 0.08, so the model is the wrong way round at the energy-per-op level. Reconcile the fp.py per-op figures with the curve before any page quotes them.
3. **Leakage comparator:** Lunar gives "<0.3 nA/µm" (a number). Druid gives "below TSMC N5" (a comparison, no number). Use the number where a number exists.
4. **Gen-on-gen:** Darkmont's +22% IPC is "over Panther Lake's 14A node", while Lunar's +54% PPW is "over 14A" at node level. Keep the basis (node, per core, or product) in every line.
5. **Node name:** "0.6nm" is used on every page. The Druid text says 06E is "developed in parallel" with 04A, and Eventide says 06E and 04A "share the same metallization pitch". This is the bond-compatible metal rule in section 4.7.
6. **Druid standby:** "<50mW (full Xe4E die)" is a number on the Druid page only. No other page uses it.

## 1d. V2 core framing (proposed, pending coordinator and Francis)

**Headline (Francis, Dec 15):** 06E is the world's first node built from the ground up for efficiency. Intel's A-series and TSMC's N-series are generational lineages that began and stay performance-first. Intel went back to the drawing board for 06E.

Reconciling the V1 lines under this headline:
- "#2 node" (ILCE-0): #2 in density, behind 04A (model: 85× logic and 12.3× SRAM for 04A, 60× and 9.2× for 06E). #1 in efficiency-first design.
- "beyond any third-party foundry" (ILCE-0): still true under this headline, because it is about efficiency design, not density.
- "developed in parallel" and "shared upper metal pitch with 04A" (Druid): the clean-sheet story is about the device and power choices. The metal pitch is a shared constraint for bonding (4.7), so the story should not claim a fully separate back end.

**Precedent check (the claim needs this to be defensible).** Intel's 22FFL (IEDM 2017) was built for low power, with an ultra-low-leakage family ("sub-1 pA/µm", up to 75× leakage cut) and a 0.7 V supply. It is described as a "relaxed 14nm process", so it was derived from 14nm, not drawn from scratch. GlobalFoundries 22FDX (FD-SOI) is also low-power-first, but on a different substrate. So "first built from the ground up for efficiency" holds only if it is defined as: no performance-first ancestor, with efficiency as the first design goal at every layer. Fine print (coordinator decision): the headline stays as Francis wrote it. The claim is scoped to leading-edge nodes. 22FFL was derived from 14nm, and 22FDX is a planar FD-SOI mainstream node. 06E is the first leading-edge GAA node drawn clean-sheet for efficiency. Use this distinction in any page footnote that backs the headline.

## 4A. Clean-sheet choices (what an efficiency-first node does differently)

Each choice is labelled G (grounded precedent), E (extrapolated), or S (speculative).

1. **Device and Vt menu [G, V1 canon].** V1 Druid: "high-Vt variants", "longer gate lengths where timing closure permits". A clean-sheet menu is high-Vt by default, with a few low-Vt cells for timing. The 22FFL precedent shows three families (high-performance, low-power, ultra-low-power) on one node, so a three-tier menu is grounded in one shipped node.
2. **Vdd range [E].** V1 claims "lowest operating voltage". The 4.6 energy curve should show the Vdd range the device is designed for, not only one point. The clean-sheet choice is to design the SRAM and logic to the same low Vdd, so no level shifters sit between them.
3. **Leakage [G precedent, V1 number].** V1 gives "<0.3 nA/µm" (Lunar) and "below TSMC N5 at standby" (Druid). 22FFL reached "sub-1 pA/µm" on its ultra-low-leakage family, so the V1 number is in range of one shipped precedent. Use the number in V2, with the comparison as a footnote.
4. **SRAM cell for low Vmin, a 06E signature [S, coordinator ruling Dec 15].** A bitcell drawn for one shared low Vdd, with no assist circuits and no separate array rail, makes low-Vdd operation the cell's own property rather than a fix added later. Must be true, all three:
   - the cell is about 0.010 µm² (section 3), so the 9.2× figure holds;
   - it holds read and write stability with no assist at the shared low Vdd, which needs an Vmin number that is not in any source yet;
   - the cell's extra transistors (an 8T-type read port, for example) do not cost the area budget. An 8T cell is larger than 6T, so an 8T-type cell cannot meet the 9.2× figure unless the 6T cell can be made assist-free. That trade-off is the open question for the floorplan.
   22FFL's HCC SRAM Vmin of about 440–490 mV (with HCC-LL about 720 mV) shows what a low-Vmin cell costs in practice.
5. **Metal stack [E].** Shared upper pitch with 04A (V1) is a bonding constraint (4.7), not a clean-sheet choice. A clean-sheet choice is a lower-capacitance lower stack for the efficiency logic, with the upper pitch fixed for bonding. Must be true: the lower-stack capacitance saving has to be measured against the bond pitch plan.
6. **Body bias [G, V1 canon].** V1 Lunar and Druid use multi-Vt ABB. 22FDX and FD-SOI use body bias as a main tool, so the technique is grounded. The back-gate version in 4.4 is S.

## 2. Precedent, grounded

- **Intel 18A RibbonFET (GAA)** [G]: 4 nanoribbons per device. Eight logic Vt (4 NMOS, 4 PMOS) across a 180 mV range by dipole work-function tuning. 18A vs Intel 3 at 1.1 V: +25% speed, −36% power, ~1.3× density (article says "about 30%", ~28% less area). At 0.75 V: +18% speed, −38% energy. Source: Tom's Hardware 18A technical article (fetched Oct 27 2026).
- **Intel 18A-P** [G]: +9% performance at the same power, or −18% power at the same performance, vs 18A. "5+ logic VT pairs" (up from 4). Skew corner tightened ~30%. Contacted poly pitch and library heights unchanged, so **no density gain**. No leakage or Vmin numbers were published. Source: Tom's Hardware 18A-P article (Oct 16 2026).
- **PowerVia (Intel backside power)** [G]: +8–10% transistor density. Front-side metal RC about 12% better. Via resistance down 24–49%. Voltage droop up to 10× lower than Intel 3.
- **TSMC A16 Super Power Rail** [G]: GAA nanosheet with backside power that connects to source and drain directly. Versus N2P: +8–10% performance at the same voltage, −15–20% power at the same frequency, +7–10% density. Mass production target late 2026. Article warns of new PDN, IR-drop and thermal hot-spot problems under the wires. No leakage or low-power variant numbers given.
- **TSMC N2 SRAM** [G]: high-density bitcell about 0.0175 µm², about 38 Mb/mm².
- **Intel 18A SRAM** [G]: high-density bitcell 0.021 µm², about 31.8 Mb/mm². Intel 4 bitcell 0.024 µm². So the 18A cell is only about 14% smaller than Intel 4.
- **Hybrid bonding pitch** [G]: TSMC SoIC 9 → 6 µm (2023 → 2025), 4.5 µm targeted for 2029. Intel Foveros Direct 9 µm Cu–Cu in production, a second generation targets 3 µm. Research: wafer-to-wafer 200 nm, die-to-wafer 1 µm (CEA-Leti, ECTC 2026). HBM hybrid bonding not expected before HBM4E/HBM5 (~2027 to end of decade). Hybrid bonding can cut thermal resistance more than 20% vs thermo-compression (Samsung claim, GTC March). Die-to-wafer throughput about 1,600–2,000 placements/hour.
- **AMD V-Cache** [G]: SRAM die hybrid-bonded onto a logic die (the closest shipping precedent for an SRAM base die under logic).
- **SRAM Vmin** [G, qualitative]: SRAM Vmin is usually the limit on low-voltage logic, because bitcell read/write stability and variability set the minimum array voltage. Standard fixes are separate array supply rails and assist circuits. Techniques are published; no 2026 Vmin number for GAA was found in this pass.

## 3. Checking the V1 model (tiles_x9.json → nodes)

Anchors: 22 nm SRAM density from CACTI 7 is 1.08 mm²/MB, which is about 7.4 Mb/mm².

| Node | SRAM shrink (model) | SRAM density implied | Check |
|---|---|---|---|
| N4P | 4.4× | ~33 Mb/mm² | No direct check here |
| N3B | 4.6× | ~34 Mb/mm² | No direct check here |
| 14A-E | 4.4× | ~33 Mb/mm² | Extrapolated |
| 18A | (not in table) | 31.8 Mb/mm² → **4.3×** | [G] |
| N2 | (not in table) | 38 Mb/mm² → **5.1×** | [G] |
| **06E** | **9.2×** | **~68 Mb/mm²** | **[E] see below** |

**SRAM [E].** 9.2× needs about 68 Mb/mm². That is 1.8× N2's density and 2.1× the model's own 14A-E figure (4.4×) in one node. Our own Intel 4 → 18A bitcell step was only 1.14×. Using 0.092 µm² for the 22 nm 6T cell (from memory of the Intel 22 nm IEDM 2012 paper, **not yet verified**), 9.2× implies a bitcell of about **0.010 µm²**, roughly 43% smaller than N2's 0.0175 µm² and 2.1× smaller than 18A's 0.021 µm². That is the single most aggressive number in the model. It is not impossible in principle, but no shipping node is near it. Verify the 22 nm cell figure before using this in a page.

**Logic [E].** 60× logic vs 22 nm. 14A-E is 16×, so 06E asks for 3.75× logic density in one step. The only grounded density step in this pass is 18A vs Intel 3 at about 1.3×. No logic transistor-density (MTr/mm²) figure for N2, 18A or A16 was retrieved in this pass, so the 60× cannot yet be checked. Next step: get MTr/mm² figures for N2, 18A, A16 and 22 nm and recompute.

**Energy/op [E].** 0.10 vs 22 nm. The chain in the model is N4P 0.40 → N3B 0.33 → 14A-E 0.22 → 06E 0.10. The last step is a 55% cut (0.45×). Grounded single-node cuts are −38% energy at 0.75 V (18A vs Intel 3), −36% power at 1.1 V, −18% (18A-P), and −15–20% (A16 vs N2P). So the 06E step is about 1.5× the best grounded cut and about 3× a typical one.

**Energy reconciliation (coordinator ruling Dec 15).** Quote energy at each node's own operating point. 04A is 0.08 per op at nominal Vdd. 06E at its efficiency point is 0.65 × 04A per switch (V1's −35%), so about 0.052. The nominal-Vdd point stays about 0.10 on the curve. The always-on tiles in the floorplan take the efficiency-point factor 0.65. Caveat for the coordinator: V1 states −35% as "power per transistor" at equivalent logic density. Applying it to energy per switch assumes the same activity and frequency. Confirm that before the factor goes into the floorplan.

**Energy must be quoted at a voltage.** Dynamic energy scales as C·V². Going 0.22 → 0.10 with capacitance at about 0.8× needs V² to fall to about 0.57×, so Vdd near 0.75 × the 14A-E operating point (for example about 0.55–0.6 V if 14A-E is about 0.75 V). That is a near-threshold-adjacent point. The 0.10 is physically coherent only as an **efficiency-point number at a stated low Vdd and frequency**, not as a peak-performance number. This is the central physics item for the coordinator.

## 4. V2 innovations

Each entry says what is grounded and what must be true.

### 4.1 Vt ladder for always-on logic [G techniques, S application]
Use 18A-P-style multi-Vt pairs (5+ pairs) with an ultra-low-Vt pair reserved for LP Island and LPNPU, and a high-Vt pair for standby-gated blocks.
- Grounded: 8 Vt via dipole work-function tuning on 18A; 5+ pairs on 18A-P.
- Must be true: the ultra-low-Vt pair must keep sub-threshold leakage at or below the V1 gate-leakage claim. That needs a published sub-threshold figure, which no source gives yet.

### 4.2 Split-rail SRAM base die [G technique, S application]
Run the hybrid-bonded SRAM base die (E1080 L1/SLM, L2, cold registers, GRF-L4) on its own array rail, held at or above Vmin, while logic runs lower.
- Grounded: separate array supply and assist circuits are standard SRAM practice.
- Must be true: an array Vmin at the target voltage, and the die-to-die power transfer cost across the bond. This is the constraint that decides whether the energy figure is real.

### 4.3 Backside power for the always-on island [G technique, S placement]
Use PowerVia / Super Power Rail for LP Island, Druid LP, LPNPU and BionzXR, where low-voltage IR droop matters most.
- Grounded: up to 10× lower droop (Intel), and +8–10% density.
- Must be true: a PDN that handles the thermal hot spots A16 warns about, since always-on blocks are the ones that run warm when they are not supposed to.

### 4.4 Back-gate bias through the backside metal [S]
Use the backside power network as a back-gate plane to set Vt per block at run time, the way FD-SOI does with body bias.
- Grounded precedent: FD-SOI body bias and back-gated SRAM papers (research only).
- Must be true: a buried conductive plane or a backside gate contact on GAA that does not short the power rails. No shipping GAA node has this. This is the most speculative item and is the one that would buy the most energy headroom.

### 4.5 Three-pitch hybrid bonding plan for the SRAM base die [G roadmap]
Plan the base-die bond at 9 µm (Foveros Direct, now) and 6 µm (SoIC, now), and reserve 3–4.5 µm for the 06E-II refresh.
- Numbers, per die area, using bond density = 1/pitch²:
  - 305 mm² base die at 9 µm: about 3.8 M connections
  - at 6 µm: about 8.5 M
  - at 4.5 µm: about 15 M
  - at 3 µm: about 34 M
- Must be true: the connection budget is set by what the logic die needs to read from L2 and GRF-L4. The coordinator should check whether 9 µm already meets the Elementalist bandwidth figure. If it does, the 3 µm plan is a cost item, not a need.

### 4.6 Publish energy as a curve, not a point [honesty item]
Replace the single 0.10 with an energy-per-op curve over Vdd (0.5 / 0.6 / 0.75 / 0.9 V) with stated frequency and activity. It will make the physics checkable and is how the grounded nodes are quoted.

### 4.7 Stacking role of 06E [G precedent for the packaging, E for the 06E fit, S for "anything stacks"]
Stacking is part of how the X9 gets its density, so 06E has to be a valid stacking partner, not only a flat tile.

Grounded packaging facts (Intel Foveros roadmap, fetched Dec 15 2026):
- Foveros Direct 3D 1st gen: Cu–Cu hybrid bond, 9 µm, about 12,300 pads/mm² (shipping in Clearwater Forest).
- Foveros Direct 3D 2nd gen: 3 µm, over 100,000 pads/mm².
- 18A-PT adds Foveros Direct 3D to the 18A-P performance profile, with a stated pitch under 5 µm. Intel says it will open 3D stacking to foundry customers, with few details.
- Clearwater Forest puts 18A compute dies on an Intel 3-T base die. This is the closest shipping case of a leading-edge logic die on an older base die.
- Direct bonding supports face-to-back and face-to-face stacks, and logic-on-logic across different process nodes in one SiP.
- Intel's own roadmap uses EMIB 3.5D for lateral links between stacked modules, and Diamond Rapids uses Foveros Direct 3D vertically with UCIe-S laterally.
- "FOveros 2.0" is NewGen's own name for the V2 packaging page, not an Intel product name. The Intel figures above are precedent for it. Its logic-on-logic reach is weaker than 04A's (see 4.7 for the stacking rules).

What 06E can do in a stack:
0. **LP Island as the stacked die (coordinator ruling Dec 15).** Per V1 (Druid), LP Island bonds directly onto the Compute Tile (04A) through FOveros 2.0. LP Island is the stacked die, not the base. Whether LP Island also gets an SRAM base die waits for the floorplan stacking study.
1. **06E as the base die.** The E1080 SRAM base die already does this (section 4.2). Clearwater Forest does the same with Intel 3-T. A 06E base die is the best fit for SRAM, L2, and the always-on logic that sits under the hot compute die.
2. **06E as the top die.** LP Island, LPNPU, and BionzXR are low-power, so they can sit on top of a larger die. The problem: a buried hot die has to shed heat through the layers above it. A low-power die on top of hot logic blocks that path. So a top-die 06E is only safe if its heat path is clear, or if its power is low enough that the extra thermal resistance is affordable. This must be checked with the HotSpot stacks in `floorplan-x9/out/*/hotspot_*`.
3. **06E as a same-node pair.** Two 06E dies can bond face-to-face for a split LP Island. This has no grounded precedent for logic at 3–9 µm.

Constraints specific to 06E:
- **Bond-compatible metal stack.** The top metal of the 06E die must match the bond pad pitch and the pad layer of the partner. A 9 µm bond can use the existing 06E stack. A 3 µm bond needs a finer top-metal plan.
- **Backside power is a design constraint, not a conflict.** Intel 18A-PT combines PowerVia backside power with Foveros Direct, so the bond pads go through backside TSVs or pads that are interleaved with the power grid. The cost is pad area shared with power. Any 06E die with backside power (4.3) must reserve that area in its bond plan.
- **Cooling order.** The hottest die sits nearest the cold plate, and a cooler 06E die sits away from it. The thermal limit is set by the heat path, not by a published stack height.
- **Thermal.** No stack-height limit is published. Thermal sets the limit. Stacking raises power density ("pushes power density dramatically higher"). Direct bonding helps heat spread ("more continuous thermal paths"), but buried heat is named as a challenge. A >20% resistance cut vs thermo-compression is a Samsung claim, not an Intel number.

Downstream: any stacked 06E tile (E1080 base die, LP Island as a top die, X9 hub) changes the HotSpot results in `floorplan-x9`. The thermal limits in the X9 floorplan (w0 through w6) need a re-run before the stacking role is final.

## 5. What has to come true, in order of risk
1. Array Vmin at the target voltage for the 68 Mb/mm² SRAM (sections 3 and 4.2). Highest risk.
2. Logic density 3.75× over 14A-E in one step (section 3). No grounded precedent.
3. Energy 0.10 at a stated Vdd (section 3). Possible only as a low-voltage efficiency number.
4. Back-gate bias (4.4). Speculative, high payoff.
5. Hybrid bond pitch at 3–4.5 µm for the 2029-era refresh (4.5).
6. Name: "0.6 nm-class" needs a story or a rename.
7. Stacking: bond-compatible metal, the backside-power conflict with face-to-back bonding, and the thermal path under a stacked hot die (4.7). Needs HotSpot re-runs.

## 6. Open questions (answered by the coordinator, Dec 15)
- Name: keep "0.6 nm" (V1 canon on every page).
- Energy framing: resolved in section 3 (efficiency-point factor 0.65 for always-on tiles).
- SRAM base die on LP Island: deferred to the floorplan stacking study.
- Stacking thermal rule (hot tier nearest the cold plate): passed on to the floorplan study.
- Headline fine print: confirmed (section 1d).

Still open:
- Whether an assist-free low-Vdd SRAM cell can be drawn at about 0.010 µm² (4A.4).
- The V1 −35% basis (power per transistor vs energy per switch), see section 3.

Historical list (before the rulings):
- Should 06E keep the "0.6 nm-class" name, or move to a name that is not a physical length?
- Is 0.10 energy/op meant as a low-voltage efficiency point (as this doc assumes) or as a peak number?
- Is the E1080 base die the only SRAM base die on 06E, or should the LP Island get one too?

## 7. Downstream impacts (for the coordinator)
Pages and tiles that depend on the 06E figures. Not edited here.
- `docs/v2/intel/eventide/floorplan/tiles_x9.json`: new efficiency-point factor 0.65 (vs 04A, per switch) for always-on 06E tiles (LP Island, Druid, LPNPU, BionzXR). Nominal-Vdd point stays 0.10. The 06E node row and the tiles on it (LP Island 16+16, Druid, LPNPU, BionzXR). All areas recompute if 9.2× or 60× move.
- `docs/v2/intel/eventide/packaging/floorplan-x9/fp.py` and `floorplan-x9.md`: the 06E/04A table and every area and HotSpot result (sets, A–F, Cs).
- `Intel/Eventide/CPU/Darkmont/index.html` (V1 page): "+22% IPC", "−72% min power", "06E −80mV" claims, cache sizes and the 06E vs 14A efficiency bars.
- `Intel/Eventide/CPU/LunarEclipse/index.html` (V1 page): "Intel 06E · 0.6nm-class FinFlex", "06E-DVFS".
- `Sony/XCD-LED/index.html` (footnote and fabrication block): "+54% PPW vs 14A", "<0.3 nA/µm gate leakage", "+22% IPC".
- `BangOlufsen/wH105/index.html`: "AON node: Intel 06E (0.6 nm)" and "Efficiency node: Intel 06E". The SilCa cell is managed by the 06E efficiency core.
- Elementalist V2 (E1080 base die on 06E, hybrid bond, L2/GRF-L4 placement) and Eventide X9 floorplan.
- Intel graphics driver V2 (Druid and E1080 power states depend on the Vt and rail choices in 4.1 and 4.2).
- Any page that claims "0.6 nm" or the 06E energy figure.
- Any V2 stacked product (E1080, X9 hub, Clearwater-style base dies): the 06E stacking role in 4.7 sets which dies can sit on which.

## 8. Sources
- Intel 18A-PT and Foveros roadmap (fetched Dec 15 2026): https://www.tomshardware.com/uk/pc-components/cpus/intel-foundry-roadmap-update-new-18a-pt-variant-that-enables-3d-die-stacking-14a-process-node-enablement and https://tomshardware.com/tech-industry/semiconductors/analyzing-intels-emib-and-foveros-advanced-packaging-roadmaps-how-intel-plans-to-scale-chips-in-every-direction (fetched Dec 15 2026 unless noted)
- Intel 18A technical article: https://www.tomshardware.com/tech-industry/semiconductors/intel-details-18a-process-technology-boosts-performance-by-25-percent-or-lowers-power-consumption-by-36-percent
- Intel 18A-P article: https://www.tomshardware.com/tech-industry/semiconductors/intel-details-18a-p-process-node-touts-higher-performance-lower-power-and-better-thermals-9-percent-more-performance-thermal-conductivity-improved-by-50-percent
- TSMC A16 update: https://www.tomshardware.com/tech-industry/tsmc-1-6nm-update-tangible-improvements-but-new-challenges-emerge
- N2 vs 18A SRAM: https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density
- Hybrid bonding roadmap 2026: https://www.tomshardware.com/uk/tech-industry/semiconductors/hybrid-bonding-roadmap-examined
- Intel Foveros Direct brief (not fetched in full): https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2025-11/foveros-direct-3d-tech-brief.pdf
- Intel 22 nm IEDM 2012 (cell size to verify): https://www.doi.org/10.1109/IEDM.2012.6478969
