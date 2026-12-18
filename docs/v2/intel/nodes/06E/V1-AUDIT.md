# Intel 06E: V1 audit (verbatim)

Status: audit, Dec 18 2026. Requested by Francis through the coordinator (Dec 18 11:04 UTC): re-read V1, quote every V1 technology and fact word for word, and check that the V2 docs carry each one unless V2 explicitly supersedes it. Not merged; for review.

Rule used for "covered": only Francis's decisions and the approved roster count (DECISIONS.md, DEC16.md, TECH-STACK.md, approved Dec 16 02:31 PH). Proposed-only items (ELECTRICAL.md §7h, CLOCK-MESH-DRUID.md) are rejected for now and do not count as coverage.

## Method

- Source: `origin/main`, every page under `Intel/` plus every other page that contains "06E". Text taken from the HTML with tags, scripts and styles stripped and whitespace collapsed; words are unchanged.
- Pages that mention 06E: `Intel/Eventide/index.html` (hub, 29 lines), `CPU/LunarEclipse` (24), `CPU/Darkmont` (19), `GPU/Druid` (12), `Tile/BionzXR` (5), `Technology/ThreadDirector` (3), `Tile/LPNPU` (2), `CPU/SolarEclipse` (1), `Tile/MFX` (1), all 107 `SKU/*` pages, `Sony/ILCE-0`, `Sony/XCD-LED`, `BangOlufsen/wH105`.
- Pages read that do not mention 06E: all six `Family/*` pages, `CPU/SunsetCove`, `CPU/Venusmont`, `GPU/Elementalist`, `GPU/2DKanvas`, `Technology/AcoustX`, `Technology/Sonoral`, and tiles `Display`, `GNA`, `HNPU`, `IO`, `IPU`, `KillerS1`, `Klangkerne`, `PSM`, `ZAM`.
- There is no standalone V1 06E page. The node is defined by the hub's node card and the Druid page's "Process Node" block.

Status key: **Covered** (V2 carries it, file named) · **Superseded** (V2 replaces it, replacement named) · **Partial** (in research notes only, or carried with a wording problem) · **GAP** (not in V2) · **Owner** (a core or tile fact; the core or tile doc owns it, listed so nothing is lost).

## A. Node definition: hub node card (`Intel/Eventide/index.html`)

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| A1 | "Intel 06E · 0.6nm" | Covered: README §1b; ROUND2 (name is a marketing node name). |
| A2 | "Efficiency-First Node" / "Ground-up design for Performance Per Watt, not raw clocks" | Covered: V2 headline "The world's first node built from the ground up for efficiency" (DECISIONS). |
| A3 | "Process generation" — "0.6nm-class FinFlex GAA, efficiency-biased Vt" | FinFlex GAA: **Partial**. The name is dropped (DECISIONS, "FinFlex dropped, since it is TSMC's name"), and the roster's device is RibbonFET 2 + Inversa, but no V2 line says "RibbonFET 2 / Inversa supersede V1's FinFlex GAA". Efficiency-biased Vt: **Partial**, README only; roster has a Multi-Vt set and an ultra-low-leakage family but not the words "efficiency-biased". |
| A4 | "Design philosophy" — "IPC and PPW maximized; frequency ceiling deliberately soft-capped" | IPC and PPW: Covered (DECISIONS "Efficiency and IPC first"). Soft-capped ceiling: **GAP**. |
| A5 | "Leakage control" — "Ultra-low standby leakage: <0.3nA/µm gate leakage" | **Partial**. DECISIONS restates it as standby Ioff (300 pA/µm). LOW-VOLTAGE-0.2V.md and ELECTRICAL.md §3 use ≤1 pA/µm at 0.30 V, 25 °C. No line says the 1 pA/µm figure supersedes V1's 300 pA/µm, and V1's "gate leakage" label vs V2's subthreshold Ioff is not reconciled in a decided record. |
| A6 | "Clock network" — "Multi-Vt adaptive body biasing; resonant clock mesh" | Covered: TECH-STACK (ABB, Resonant clock mesh); DECISIONS. See GAP list item 1 for an ABB wording error. |
| A7 | "Power delivery" — "PowerVia 1.5 backside PDN; granular per-cluster DVFS" | PowerVia 1.5: Superseded by PowerDirect (DECISIONS, with lineage line). Per-cluster DVFS: Covered (TECH-STACK "06E-DVFS"). |
| A8 | "Idle power state" — "Clockgate + power gate in <1ns; sub-µW idle per cluster" | Covered: TECH-STACK "Cluster power gating". |
| A9 | "IPC advantage" — "+22% IPC uplift vs 14A at same frequency" | Covered: DECISIONS ("+22% at equal voltage and frequency"). |
| A10 | "Tiles built on 06E" — "Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU" | Covered: TECH-STACK rows. V2 adds Thread Director cores and IPU 8.2 (Francis, Dec 15). |
| A11 | "+54%" "PPW vs Intel 14A" | Covered: DECISIONS (baseline question still with Francis). |
| A12 | "−61%" "Idle leakage vs 14A" | Covered: DECISIONS. |
| A13 | "+22%" "IPC vs 14A node" | Covered (as A9). |
| A14 | Hub, Druid card: "Process" — "Intel 06E · −35% power/transistor vs 04A" | **Partial**. README §1b and §3 carry it; DECISIONS and TECH-STACK do not state it as a node figure. |
| A15 | Hub: "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a photonic tile interconnect simultaneously." / "Every tile is assigned its optimal manufacturing process" | **GAP** in 06E docs (package-level claim; owner is the hub, but 06E docs should cite it). |
| A16 | Hub: "LP ISLAND" "INTEL 06E · UHE+LPE"; "— LOW POWER ISLAND · INTEL 06E —"; "Real-time assignment across UHP, DP, SPE (04A) and UHE, LPE (06E) based on instruction class, priority, and thermal head[room]" | Covered: README tiles; TECH-STACK. |
| A17 | Hub, Druid card: "Adaptive clock stepping adjusts voltage-frequency per-core every 100μs." | **Partial**. V2 micro steps (~1 MHz, Francis card Dec 17) are finer, but no line says they supersede V1's 100 µs stepping. Only TECH-PROPOSALS mentions 100 µs. |

## B. Node definition: Druid page "Process Node" block (`Intel/Eventide/GPU/Druid/index.html`)

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| B1 | "re-engineered from the transistor level for Intel 06E — the most power-efficient process node Intel has ever built." | **GAP**. Not carried and not marked superseded by the V2 headline. |
| B2 | "Intel 06E is not a derivative of Intel 04A — it is a purpose-designed efficiency process node developed in parallel." | **Partial**: README §1b/§3 only. |
| B3 | "Where 04A optimizes for peak transistor performance (highest drive current, fastest switching speed, maximum frequency ceiling), 06E optimizes for the opposite end of the design space: minimum leakage current, lowest operating voltage, and smallest power-per-transistor at moderate frequencies." | **Partial**: spirit in TECH-STACK intro; not quoted. |
| B4 | "The Xe4E core, the UHE Lunar Eclipse CPU core, the LPNPU, and the LP Island’s supporting logic are all fabricated on 06E, forming Eventide’s always-on efficiency substrate." | Covered (tiles). "always-on efficiency substrate": **GAP** as a phrase. |
| B5 | "The headline metric is −35% power per transistor compared to Intel 04A at equivalent logic density." | **Partial** (as A14). "at equivalent logic density" is not in V2. |
| B6 | "high-threshold-voltage (high-Vt) transistor variants, longer gate lengths where timing closure permits, and Intel’s Adaptive Body Bias (ABB) technique that dynamically adjusts the transistor substrate voltage to minimize leakage during low-activity periods." | Covered: TECH-STACK "Ultra-low-leakage family" (cites V1 Druid), "Adaptive body bias". |
| B7 | "At standby, the 06E die achieves leakage current below TSMC N5 — a node two full generations older — while delivering higher performance density when active." | **Partial**: README says use the number with the comparison as a footnote; no decided record carries "below TSMC N5" or "higher performance density when active". |
| B8 | "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic." | Shared pitch: Covered (TECH-STACK "Shared upper metal pitch"). "without impedance-matching bridge logic": **Partial** (README/ROUND2 only). |
| B9 | "Data flows between the 04A and 06E dies at full fabric speed, with no protocol translation or bandwidth penalty — a level of cross-node integration that is only possible when both process nodes are designed within the same foundry ecosystem." | **GAP**. |
| B10 | Stat tiles: "−35%" "power vs 04A"; "Always-on" "GPU-switch safe"; "< N5" "standby leakage" | −35%, < N5: Partial (above). "GPU-switch safe": **GAP**. |
| B11 | "GEN-ON-GEN vs INTEL 04A (COMPUTE NODE)": "Power per transistor −35%"; "Standby leakage < N5"; "Die area efficiency +20%" | "Die area efficiency +20%": **GAP**. |
| B12 | "Intel 06E — Process Parameters": "Node class Efficiency-optimized"; "Power vs 04A −35% per transistor"; "Leakage Below TSMC N5 at standby"; "Vt variants Multi-Vt (high-Vt dominant)"; "ABB Adaptive Body Bias"; "Uses LP Island, Xe4E, LPNPU, UHE, LPE"; "Metallization Shared upper pitch with 04A"; "Cross-die bond FOveros 2.0 (no bridge chip)"; "Standby draw <50mW (full Xe4E die)"; "Co-designed with Intel 04A team" | Uses, metallization, ABB, <50 mW: Covered (TECH-STACK). "high-Vt dominant": Partial (README only; roster says "ladder"). "no bridge chip", "Co-designed with Intel 04A team": **Partial** (README only). |

## C. 06E on the core pages

### Lunar Eclipse (`CPU/LunarEclipse`)

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| C1 | "Intel 06E · 0.6nm-class FinFlex GAA"; table "Process node" "Intel 06E · 0.6nm-class FinFlex" | As A3. |
| C2 | "Purpose-designed for efficiency-first operation — FinFlex GAA architecture, efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm — it provides +54% performance per watt over Intel 14A at node level alone." | As A3, A5, A11. |
| C3 | "the +68% PPW figure over Panther Lake LP-E cores reflects both the node improvement and the microarchitectural improvement compounding together." / "The 06E node's process-level efficiency (+54% PPW over 14A) accounts for the majority of this gap, with the architectural improvements of the UHE microarchitecture (wider pipeline, resonant clock mesh, per-cluster DVFS, multi-Vt ABB) contributing the remaining delta." | Owner: Lunar Eclipse doc. 06E docs do not say the mesh, DVFS and ABB are counted inside V1's +68% (relevant to double counting). **GAP** (cross-reference). |
| C4 | "On the 06E node, Intel reports that the resonant mesh reduces clock network power by approximately 30% compared to a conventional mesh at equivalent frequency" / "RESONANT CLOCK MESH · −30% clock power vs conventional · LC oscillator energy recycle" / "the resonant mesh uses on-die inductors that form LC oscillator circuits with the intrinsic capacitance of the clock network" | Covered: TECH-STACK. "on-die inductors" is not stated: minor **GAP**. |
| C5 | "the ABB circuitry reverse-biases the transistor body terminals to increase the effective threshold voltage, reducing sub-threshold leakage. When frequency ramps up for turbo, the bias reverses to lower the threshold voltage" / "MULTI-Vt ADAPTIVE BODY BIASING · dynamic leakage control · <0.3 nA/µm standby" | **Wrong in V2**: TECH-STACK says "Forward body bias … raises the threshold at light load, and reverse bias lowers it for bursts", the reverse of V1 and of device physics. See GAP 1. |
| C6 | "is what enables the UHE core's <0.2W gate-off idle power and sub-nanosecond clock gating transitions." / "Idle power (gate off)" "<0.2W" | Owner: Lunar Eclipse. Not in 06E docs. |
| C7 | "the 06E island allows individual UHE clusters to operate at independent voltage-frequency points" / "Per-cluster · multi-Vt ABB" / "06E-DVFS" (ISA/feature chip) | Covered: TECH-STACK "06E-DVFS". |
| C8 | "Sub-Nanosecond Power Gating" "<1ns clock-gate and power-gate transitions." | Covered (A8). |
| C9 | "AVX-512 excluded — 06E efficiency tradeoff." | Covered: TECH-STACK "AVX-512 exclusion". |
| C10 | "narrower than the compute tile cores' 8 and 10-wide decoders (reflecting the 06E node's efficiency-first bias toward leaner decode circuitry)" / "6-wide" | Covered as an open item (DECISIONS "Decode width versus scheduler window"). |
| C11 | "V8 HyperBOOST is not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island." | **GAP**. 06E docs never state that 06E has no GaNSi substrate or that V8 is excluded. |
| C12 | "at 1.2W, the UHE already delivers meaningful performance because the 06E node's efficiency floor is dramatically lower" / "The 06E efficiency floor changes what “all-day battery” means." / "TDP operating range" "1.2W – 8W" | Owner: Lunar Eclipse. |
| C13 | "Base clock 1.6 GHz", "Max turbo 4.8 GHz" | Covered: DECISIONS (V2 max turbo 5.0 GHz; V1 values kept as record). |
| C14 | "48 KB L0 extra-LLC and 128 KB private L1 feeding a 3 MB private L2"; "8 MB LP Island L3 (shared with LPE cores on the same 06E tile)" | L1/L2: Covered (TECH-STACK). 48 KB L0 and 8 MB L3: Covered in the Arctic Wolf row for L3 only; L0 is **Owner** (L0 cache doc). |

### Darkmont (`CPU/Darkmont`)

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| C15 | "Darkmont is rebinned onto Intel 06E with a certified −80mV undervolt bin" / "UNDERVOLT BIN" "−80mV certified" / "Not user-applied — factory-validated for stable sub-watt operation on Intel 06E." | Covered: TECH-STACK (−80 mV row). |
| C16 | "extracting the full benefit of Intel 06E’s low-leakage transistor library" | **Partial**: roster has "Efficiency cells" and the ULL family, but no "low-leakage transistor library" wording. |
| C17 | "At the same voltage and frequency, Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake’s 14A node. This improvement comes entirely from 06E’s superior transistor characteristics: lower interconnect resistance, tighter gate control, and reduced parasitic capacitance." | +22%: Covered. The three stated causes: **GAP**. |
| C18 | "ARCHITECTURE BASE" "PTL E-Core (Darkmont) rebin"; "Darkmont’s pipeline is architecturally identical to the Panther Lake E-core" | **Partial / conflict**: TECH-STACK names the LPE core "Arctic Wolf (LPE, V1 Darkmont)" (Francis approved the row). No line says Arctic Wolf supersedes the V1 PTL Darkmont rebin. |
| C19 | "Node efficiency (06E vs 14A)" "+48%" | **GAP / V1 conflict**: hub and Lunar Eclipse say +54%. Not recorded in V2. |
| C20 | "Min power / core −72%"; "System idle draw −60%"; "MIN POWER / CORE 0.18W"; "SYSTEM ACTIVE DRAW 1–5W (LPE island)"; "IDLE POWER sub-µW / cluster"; "POWER GATE LATENCY <1ns"; "Gate-off leakage sub-µW"; "BASE CLOCK 0.8 GHz", "MAX TURBO 3.0 GHz" | Gating and sub-µW: Covered. Others: Owner (Darkmont doc). |
| C21 | "PROCESS NODE" "Intel 06E (Low Power)"; "DARKMONT LPE · PTL E-CORE REBIN · INTEL 06E −80mV" | Covered. |

### Other core and technology pages

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| C22 | Solar Eclipse: "The LPNPU co-pilot — the always-on 88 TOPS neural inference engine on Intel 06E — runs a lightweight on-chip AI model that continuously classifies inbound thread characteristics and predicts their dispatch class before they become runnable." | Covered: TECH-STACK "LPNPU". |
| C23 | Thread Director: "Efficiency-first cores on Intel 06E. Background tasks and light interactive work land here, preserving thermal headroom for the performance tiles." / "16 cores · Intel 06E · Low power" / "16 cores · Intel 06E · Always-on" | Covered: README tiles (16 UHE + 16 LPE). |

## D. 06E on the tile pages

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| D1 | BionzXR: "Media Engine · QuickSync BionzXR · Intel × Sony · Intel 06E" | Covered: TECH-STACK. |
| D2 | BionzXR: "Same as LPNPU and LPE island. The 06E node was chosen for BionzXR because video encode workloads exhibit memory bandwidth patterns and thermal headroom characteristics that scale better on 06E than on 04A — particularly during burst encode sessions (8K240 AV2 sustained for >30 seconds)." | **GAP**: the reason for the 06E placement is not in V2. |
| D3 | BionzXR: "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups — critical for real-time ProRes RAW @ 6K120 workflows where buffer underruns are fatal." | Covered: TECH-STACK (copper link to the IPU 8.2 L3). |
| D4 | BionzXR: "BionzXR occupies ~3.2% of total AP die area. Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode. Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader." | Owner: BionzXR doc. |
| D5 | MFX: "BionzXR is a 06E tile with 8 high-performance cores engineered for encode intensity and advanced computational workloads." | Covered: TECH-STACK. |
| D6 | LPNPU: "Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak" | 88 TOPS: Covered. "<1.4W": Owner. "2DKR tile" on the LP Island: **V1 conflict, not recorded**. The hub puts 2DKR on 14A-E, and DECISIONS says "V1 places 2DKR on 14A-E" without noting this page. |
| D7 | Hub, Druid card: "Per-shader power gating — each EU powers off completely when idle, not just clock-gated." / "3W sustained active floor." | Owner: Druid doc. |

## E. 06E on other companies' pages

| # | V1 text (verbatim) | V2 status |
|---|---|---|
| E1 | ILCE-0: "Intel contributed the QuickSync hardware encode engine, the AIBOOST NPU architecture, and the 06E process node itself." / "a three-year joint silicon engineering program between Sony Imaging Products and Intel's Custom Foundry division" | **GAP**: Intel Custom Foundry and the Sony co-design program are not in 06E docs. |
| E2 | ILCE-0: "The SoC is built on Intel's proprietary 0.6nm 06E efficient node — the second most advanced process node on earth, behind only Intel's own 0.4nm 04A performance node." / "06E — world's #2 node" | Covered: README §1b, ROUND2 (#2 in density). |
| E3 | ILCE-0: "Optimized for sustained high-throughput workloads at minimal thermal output. Ideal for cameras where the ISP must run continuously without throttling." | Covered: README §1b. |
| E4 | ILCE-0: "Intel's 06E at 0.6nm effective gate pitch represents a generational leap beyond what any third-party foundry currently ships." | Covered: ROUND2 (marked for a V1 page fix: 0.6 nm is a name, not a pitch). |
| E5 | ILCE-0: "INTEL 0.6nm 06E EFFICIENT NODE · SONY × INTEL CO-DESIGN"; "Intel 0.6nm 06E efficient architecture"; "Intel 06E · 0.6nm · exclusive co-development"; "The computational headroom provided by Intel's 06E node enables a fundamentally new approach" | Covered: README §1b (except "exclusive co-development" framing, **Partial**). |
| E6 | XCD-LED: "Fabrication — Intel 06E (FinFlex GAA, 0.6nm-class)" / "MEMS actuator bodies. Shutter pivot mechanisms, electrostatic drive circuits, and electrical traces fab'd on 06E — proven, reliable, efficiency-biased process appropriate for high-cycle mechanical components." | **GAP**: 06E docs do not list MEMS fabrication (actuator bodies, pivots, electrostatic drive) as a 06E capability. |
| E7 | XCD-LED: "Sub-µW idle per shutter cluster. 06E's <0.3nA/µm gate leakage and <1ns power gate mean electrostatic shutter drive circuits consume essentially zero power when shutters are held open" / "06E's +22% IPC advantage over 14A means the shutter timing controller handles 250kHz BFI sequencing" | Leakage, gating, IPC: Covered (A5, A8, A9). |
| E8 | XCD-LED footnote: "Intel 06E (FinFlex GAA) — 0.6nm-class, efficiency-first, +54% PPW vs 14A, +22% IPC, <0.3nA/µm gate leakage. Process characterizations per Eventide generation documentation." | Covered (as A3, A5, A9, A11). |
| E9 | wH105: "AON node" "Intel 06E (0.6 nm)"; "Efficiency node" "Intel 06E" | Covered: README §1b. |
| E10 | wH105: "Firmware delivered to the 06E efficiency core during standby. No USB. No interruption." / "Each ear cup contains its own SilCa cell, managed independently by the 06E efficiency core." | Covered: README §1b, SECURITY.md. |

## F. 06E on the SKU pages (107 pages)

| # | V1 text (verbatim) | Where | V2 status |
|---|---|---|---|
| F1 | "Lithography (Efficiency — LP Island)" "Intel 06E (0.6nm-class FinFlex GAA)" "· LP Island cores, Arc Druid, BionzXR, LPNPU" | all 107 | Covered (tiles); FinFlex as A3. |
| F2 | "Lithography (Primary — Compute)" "Not present on this line" "· Atom carries no 04A silicon — efficiency-first 06E only" | 49 pages: all A3/A5/A7/A9 and P3/P5/P7/P9 SKUs | **GAP**: 06E docs do not record that these lines run entirely on 06E with no 04A compute tile. |
| F3 | "Process Node" "Intel 06E (0.6nm-class FinFlex GAA)" (LPE row); "Intel® Arc® Druid D390" "Process Node" "Intel 06E"; "LPNPU (Always-On NPU)" "Process Node" "Intel 06E" | SKU spec tables | Covered. |
| F4 | BionzXR core counts: "1 core (Intel 06E) — co-developed with Sony Semiconductor" (25 P SKUs), "2 cores" (U3), "3 cores" (U5), "4 cores" (U7, U9), "8 cores" (X7, X9) | SKU media rows | Owner: BionzXR and SKU docs. |

## G. V1 conflicts found (V1 disagrees with itself)

1. Node PPW vs 14A: "+54%" (hub, Lunar Eclipse, XCD-LED) vs "+48%" (Darkmont "Node efficiency (06E vs 14A)").
2. 2DKR placement: hub lists 2DKR on 14A-E; the LPNPU page says the LPNPU runs "on the same LP Island as the LPE cores and 2DKR tile".
3. Leakage label: "<0.3nA/µm gate leakage" (hub, XCD-LED) vs "standby leakage under 0.3 nA/µm" (Lunar Eclipse) vs "<0.3 nA/µm standby" (Lunar Eclipse diagram).
4. Process wording: "0.6nm-class FinFlex GAA" (hub, SKUs, Lunar Eclipse hero) vs "0.6nm-class FinFlex" (Lunar Eclipse table) vs "Intel 06E (Low Power)" (Darkmont) vs "0.6nm effective gate pitch" (ILCE-0).

## H. Gap list (to fix in V2 docs)

1. **ABB direction is reversed in TECH-STACK.md.** V2 says forward bias raises the threshold at light load and reverse bias lowers it. V1 (Lunar Eclipse) and device physics say reverse bias raises the threshold at light load and the bias reverses for turbo. Fix the wording to match V1.
2. **FinFlex GAA supersession not stated.** Add one line: RibbonFET 2 with Inversa replaces V1's "FinFlex GAA"; the FinFlex name is dropped (decided).
3. **Leakage figure supersession not stated.** V1 "<0.3 nA/µm" (300 pA/µm) vs V2 ≤1 pA/µm at 0.30 V, 25 °C. Record that V2 tightens it, and settle V1's "gate leakage" label.
4. **"Frequency ceiling deliberately soft-capped"** (hub): add.
5. **"−35% power per transistor vs 04A at equivalent logic density"** (Druid, hub): add to the decided node figures, not README only.
6. **"Below TSMC N5 at standby", "a node two full generations older", "higher performance density when active"** (Druid): add.
7. **"Die area efficiency +20%" vs 04A** (Druid): add.
8. **"the most power-efficient process node Intel has ever built"** (Druid): add or mark superseded by the V2 headline.
9. **Cross-node bond facts** (Druid): "without impedance-matching bridge logic", "no bridge chip", "full fabric speed, with no protocol translation or bandwidth penalty", "same foundry ecosystem", "Co-designed with Intel 04A team", "developed in parallel": add to the roster.
10. **"Always-on" / "GPU-switch safe"** (Druid stat tile): add.
11. **"Multi-Vt (high-Vt dominant)" and "efficiency-biased Vt"**: put the words in the roster's Multi-Vt row.
12. **+22% IPC causes** (Darkmont): "lower interconnect resistance, tighter gate control, and reduced parasitic capacitance": add.
13. **"06E’s low-leakage transistor library"** (Darkmont): name it in the roster.
14. **No GaNSi on 06E; V8 HyperBOOST excluded from the 06E LP Island** (Lunar Eclipse): add.
15. **Resonant mesh uses on-die inductors** (Lunar Eclipse): add to the mesh row.
16. **V1 +68% PPW already includes the mesh, per-cluster DVFS and multi-Vt ABB** (Lunar Eclipse): add a double-count note.
17. **Druid "Adaptive clock stepping adjusts voltage-frequency per-core every 100μs."**: record that the ~1 MHz micro steps supersede it (or keep it).
18. **Darkmont rebin vs Arctic Wolf**: state that Arctic Wolf supersedes V1's "PTL E-Core (Darkmont) rebin", or rename the row back to Darkmont. Francis approved an Arctic Wolf row; the supersession line is missing.
19. **BionzXR placement reason** (memory bandwidth, thermal headroom, 8K240 AV2 for >30 s): add.
20. **06E-only SKU lines** (all A and P SKUs: "efficiency-first 06E only"): add.
21. **MEMS on 06E** (XCD-LED: actuator bodies, shutter pivots, electrostatic drive, traces): add as a 06E capability.
22. **Intel Custom Foundry / Sony co-design / "exclusive co-development"** (ILCE-0): add.
23. **Eventide's "three distinct in-house Intel process nodes"** (hub): cite.
24. **V1 conflicts G1 (+54% vs +48%) and G2 (2DKR placement)**: record for Francis; neither is in V2.
25. **"always-on efficiency substrate"** (Druid): add the phrase to the node description.

Items marked Owner belong to the core and tile docs. They are listed so the matching threads can check them; this audit does not check those docs.
