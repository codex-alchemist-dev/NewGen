# FOveros 2.0: verbatim V1 audit (Dec 18)

Requested by the coordinator after Francis reopened the locked work (Dec 18). All V1 text below is quoted word for word from `main` (commit e240fba), with its page. Labels and values from spec tables are given as "Label | Value". Nothing here is a V2 proposal.

Method: every file on `main` that contains "FOveros", "Foveros", "FiberOptic", "photonic", "Lightmatter", "optical", "PAM-8" or "laser" was read. That is the Eventide hub, five CPU core pages, two GPU pages, three Technology pages, three Tile pages, all 107 SKU pages, the tile catalog and glossary scripts, and the site-level data. The six Family pages (Atom500, AtomUltra500, Core500, CoreI500, CoreUltra500, CoreXeon500) are short stubs with no FOveros or interconnect text. CSS and JS code comments (spec-engine, tile-sizes, eventide-sku-model) are code, not page copy; they are noted only where they state a fact.

## 1. Identity and partner lineage

| V1 text (verbatim) | Page |
|---|---|
| FOveros 2.0 | `Intel/Eventide/index.html` (process section) |
| FiberOptic-VEROS Photonic Interconnect | `Intel/Eventide/index.html` |
| World-first photonic tile interconnect in a consumer package | `Intel/Eventide/index.html` |
| Co-developed with \| Lightmatter USA (photonic interconnect IP) | `Intel/Eventide/index.html` |
| Photonic Tile Interconnect · Co-developed with Lightmatter USA | `Intel/Eventide/index.html` (showcase) |
| Badges: "FOveros 2.0", "Photonic", "Lightmatter USA", "Silicon Photonic IP", "World-First Consumer", "PAM-8 · 1310nm" | `Intel/Eventide/index.html` (showcase) |
| FOveros 2.0 — FiberOptic-VEROS — is the result of a deep engineering collaboration between Intel and Lightmatter USA, the photonic interconnect IP company. | `Intel/Eventide/index.html` |
| Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program. | `Intel/Eventide/index.html` (footer) |
| "FOveros 2.0": "Intel's photonic tile-to-tile interconnect, co-developed with Lightmatter (USA). Replaces copper die-to-die links with on-package optical signaling." | `Intel/Eventide/assets/tile-catalog.js`, `scripts/eventide-glossary.js` (shown as the help text on every SKU page) |
| "name": "Lightmatter USA" … "bringsShort": "Photonic interconnect — Foveros 2.0 fiber-optic tile fabric, photonic memory links." | `data/divisions.json` (also inlined in `index.html`) |
| "spearheadRemark": "Foveros 2.0 riding actual photons between tiles instead of electrons through copper — that's not a faster bus, that's a different physics budget for everything built on top of it." (fictional pastiche, as the site footer states) | `data/quotes.json` |
| "subpages": ["/Lightmatter/Foveros2", "/Lightmatter/PhotonicMemory"] (no such pages exist on `main`) | `data/quotes.json` |
| NewGen didn't begin as twelve companies. It began as one: Intel, and Eventide. … the first wall was moving data fast enough between tiles once Eventide's architecture actually worked, which is why Lightmatter was the second name ever added to the roster. | `index.html` (site root) |
| The photon leaves a scene, hits a Sony hexa-stacked sensor, rides an Intel Eventide iDP link across Lightmatter photonic fabric, gets scheduled by Hardware Thread Director, and lands on a six-primary display — capture to glass, no committee in between. | `index.html` (site root) |

## 2. Hub: FOveros 2.0 specification block

Page: `Intel/Eventide/index.html`, process section.

| Label | Value (verbatim) |
|---|---|
| Interconnect medium | Silicon photonic waveguides; on-package optical mesh |
| Bandwidth (tile-to-tile) | Up to 448 Tbps aggregate photonic bandwidth |
| Latency vs copper | ~70% lower tile-to-tile signaling latency vs Foveros 1.0 copper |
| Signal power | ~0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth |
| Modulation | PAM-8 silicon photonic ring modulators; 1310nm wavelength |
| Electrical fallback | Hybrid copper+photonic; copper used for low-latency control paths |
| GPU multi-tile sync | Enables 4× E1080 tiles to present as single render device via hardware arbitration |
| Stat tiles | 448 \| Tbps photonic BW · −70% \| Tile-to-tile latency · ×31 \| Signal efficiency vs Cu |

Same page, 04A block (bond named, not FOveros): "3D stacking | Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond"; "Power delivery | PowerVia 2.0 backside PDN + Hybrid Bonding".

## 3. Hub: showcase and other mentions

Page: `Intel/Eventide/index.html`.

- "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper. Light replaces wire. The result: 448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain over equivalent electrical links. And because photons travel faster through the waveguide medium than electrons through copper at scale, tile-to-tile signaling latency drops by ~70%. This is what makes the 4× E1080 GPU multi-tile configuration possible — and what makes Kache Kore™ an effective bLLC for the entire SoC at once."
- Stats: "448 | Tbps aggregate photonic bandwidth"; "−70% | Tile-to-tile latency vs Cu Foveros 1.0"; "×31 | Signal efficiency vs copper at bandwidth"; "0.08 | pJ/bit (vs ~2.5 pJ/bit electrical)".
- Diagram: "ON-PACKAGE PHOTONIC MESH — FOVEROS 2.0" linking COMPUTE (INTEL 04A · UHP+DP+SPE), KACHE KORE™ (L4 4GB bLLC), ARC E1080 (×4 TILES · XE5), LP ISLAND (INTEL 06E · UHE+LPE), HNPU + LPNPU (344 TOPS TOTAL), MEDIA + I/O (BIONZXR + IPU); caption "PAM-8 ring modulators · 1310 nm wavelength | Copper hybrid fallback for low-latency control paths".
- "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a photonic tile interconnect simultaneously."
- "FOveros 2.0 photonic arbitration + HW Thread Director allow four discrete Arc E1080 tiles to present as a single render device to drivers and games — unified command queues, unified framebuffer. Impossible with copper interconnects at this scale."
- "Complexity is managed by the dedicated Thread Director tile and FOveros 2.0 photonic scheduling bus, not software."
- "Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path." Also "· Shared across all APU tiles via photonics".
- "Up to four tiles fused via FOveros 2.0 photonic fabric into one GPU"; "Intel 04A · FOveros 2.0 photonic · up to ×4 tiles"; "Up to ×4 FOveros tiles, unified as a single render device."; "Four tiles on the X500 via FOveros 2.0 deliver ~20× RTX 5090 raster performance and ~67,830 combined AI TOPS."
- Memory: "Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)"; badge "FOveros 2.0 Photonic Fabric"; "Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted"; "Zettascale Attached Memory Controllers · FOveros 2.0 Photonic Interconnect · Intel × Lightmatter"; "Eventide's memory subsystem is built around Lightmatter's photonic fabric and Intel's ZAM (Zettascale Attached Memory) architecture — a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile"; "All tiles — CPU, GPU, NPU, audio, display — share this unified memory space via the photonic fabric"; "Interconnect | Lightmatter photonic FOveros 2.0 fabric".
- Tile mosaic: "INTEL × LIGHTMATTER", "PHOTONIC FABRIC"; "Every tile in the Eventide Tile Mosaic is interconnected by the Lightmatter photonic FOveros 2.0 fabric — providing coherent, low-latency access to the ZAM unified memory pool from CPU, GPU, NPU, audio, display, and I/O domains simultaneously."
- AFFINITY: "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing)".
- SKU overview label (template): "FOveros RAM".

## 4. CPU core pages

- `Intel/Eventide/CPU/LunarEclipse/index.html`: "Kache Kore™ access | Full — FOveros 2.0 photonic"; "L2 misses are first served by the 8 MB LP Island shared L3 before reaching the FOveros 2.0 photonic fabric. This is a critical architectural decision: it means UHE cores do not pay a memory bandwidth or latency penalty when their working sets exceed the private caches compared to what the Compute Tile cores experience."; "the FOveros 2.0 fabric, while faster than any off-die interconnect, still draws more power per access than the on-die L2."; "FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency."; "This flat cache access model — where every core in the system, regardless of tile, sees the same bLLC latency through the photonic fabric — is what allows the Thread Director to make clean dispatch decisions without worrying about cache residency. A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level, because the bLLC is shared and the coherency protocol operates at the system level through the photonic fabric."; card "FOveros 2.0 Photonic Access | Full-bandwidth photonic fabric connection to Kache Kore™ bLLC. No memory penalty despite being on a separate tile and process node."
- `Intel/Eventide/CPU/Darkmont/index.html`: "KACHE KORE ACCESS | via FOveros 2.0"; "before reaching the 4 GB Kache Kore™ bLLC via FOveros 2.0 photonic fabric, ensuring that even cache-miss-heavy background tasks don't need to wake the Compute Tile for DRAM bandwidth."; card "FOveros 2.0 Photonic Access | Full-bandwidth photonic fabric to Kache Kore bLLC. Background tasks get same memory hierarchy as Compute Tile cores."
- `Intel/Eventide/CPU/SolarEclipse/index.html`: "reduces the frequency of FOveros 2.0 photonic fabric accesses to Kache Kore™ — which, while fast, are not zero latency."; "Accessed via FOveros 2.0 photonic fabric at roughly 70% lower latency than DDR6 DRAM, the bLLC eliminates most DRAM round-trips for hot working sets."
- `Intel/Eventide/CPU/SunsetCove/index.html`: "L2 misses are absorbed first by the 12 MB Compute Tile shared L3 before reaching the photonic fabric."; "Shared across all CPU + GPU + NPU tiles via photonic fabric".
- `Intel/Eventide/CPU/Venusmont/index.html`: "L2 misses first reach the 12 MB Compute Tile shared L3 (48 MB total across 4 tiles) before exiting through the FOveros 2.0 photonic fabric to the Kache Kore™ 4 GB bLLC"; diagram "KACHE KORE™ bLLC · 4 GB · APU-WIDE SHARED FOveros 2.0 photonic · −70% latency vs DRAM".

## 5. GPU pages

`Intel/Eventide/GPU/Elementalist/index.html`:
- "joined over FOveros 2.0 photonic fabric and built on Intel 04A."
- "The Xe5 GPU tiles are built on Intel 04A, the same node as the Eventide Compute Tile, and joined by FOveros 2.0 — a second-generation photonic interconnect that binds up to four GPU tiles into a single coherent device: one memory space, one command queue, over on-package silicon photonic waveguides. Unlike organic substrate interconnects that measure latency in nanoseconds and bandwidth in hundreds of GB/s, FOveros 2.0 uses on-package silicon photonic waveguides to deliver sub-2-nanosecond tile-to-tile latency at over 3.2 TB/s aggregate bisection bandwidth. The operating system and application see one GPU, one memory space, one command queue. Shader work distribution across tiles, cross-tile L2 cache coherency, and synchronized display output are all handled in hardware by the FOveros tile controller — with zero driver overhead. This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics."
- Block title: "PROCESS NODE · MULTI-TILE PHOTONIC FABRIC | Intel 04A + FOveros 2.0".
- "FOVEROS 2.0 SPECIFICATIONS": Interconnect | silicon photonic; Tiles per device | up to 4; Tile-to-tile latency | <2 ns; Bisection BW | 3.2 TB/s; Cache coherency | hardware; Work distribution | hardware; PCIe presentation | single device; Driver overhead | zero; Compatible tiles | Xe5 GPU only.
- "Photonic Ray Mesh extends Foveros 2.0's tile arbitration — already unifying the raster framebuffer and command queue across ×4 E1080 tiles — to ray and BVH-node dispatch, so all four tiles trade work as one coherent RT engine. On the existing fabric: 448 Tbps, −70% latency vs copper, 0.08 pJ/bit."; "the Photonic Ray Mesh lets four tiles trade ray and node work as one engine over the photonic fabric."; "Multi-tile RT | Photonic Ray Mesh"; simulator readout "Photonic fabric | 448 Tbps | −70% latency vs copper · 0.08 pJ/bit"; "Idle tiles absorb neighbours' overflow over the photonic fabric."
- Memory: "with hardware cache coherency across tiles via FOveros 2.0. When a tile's L2 misses, the request hits Kache Kore at ~8 ns latency … before falling through to Intel Z-Angle Memory (ZAM) mounted directly on the FOveros 2.0 photonic substrate."; "L2 · 12 MB/tile, 48 MB across ×4 … Per-tile shared cache, coherent across tiles via Foveros 2.0."; "Coherency | HW via FOveros"; diagram "FOveros 2.0 | zero-copy · <8 ns".
- "ZAM is FOveros-mounted on-package memory at 5–6 TB/s".

`Intel/Eventide/GPU/Druid/index.html`:
- "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic. Data flows between the 04A and 06E dies at full fabric speed, with no protocol translation or bandwidth penalty — a level of cross-node integration that is only possible when both process nodes are designed within the same foundry ecosystem."
- "Cross-die bond | FOveros 2.0 (no bridge chip)".

## 6. Technology pages

`Intel/Eventide/Technology/ThreadDirector/index.html`:
- "It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency."
- "The Thread Director lives inside the FOveros 2.0 interconnect fabric — a smart mux/demux layer between cache, cores, GPU command queues, and I/O. It receives telemetry from every tile and makes dispatch decisions before the OS scheduler even sees a runnable thread."
- Latency table: "Full tile power-gate (FOveros 2.0) | <1 µs | Hardware rail cut; dark photonic links leak nothing".
- Block list: "FOveros 2.0 Photonic Bus". Spec row: "Interconnect | FOveros 2.0 Photonic".
- "True Tile Power-Cut: FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely. And because the interconnects are fiber-optic, a dark link leaks nothing. No standby current, no residual burn. Off means off."
- "Tile-Level Power Cut (FOveros 2.0) | Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions. Dark fiber-optic links leak nothing while tiles sleep." (comparison row "Tile-Level Power Cut (FOveros 2.0) | ✓ | ✗").
- "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns, no PCIe-equivalent round trip — where RTU5 reads them for intersection."

`Intel/Eventide/Technology/Sonoral/index.html`: "Foveros 2.0 on Klangkerne"; "Hybrid-bond handoff — 0.02 ms. The parametric IR crosses the Foveros 2.0 bond into the Klangkerne base die."

`Intel/Eventide/Technology/AcoustX/index.html`: diagram label "SoRT die · Foveros 2.0 · Eventide".

## 7. Tile pages

`Intel/Eventide/Tile/KillerS1/index.html`: "Package | FOveros 2.0 Photonic Substrate"; "Interconnect | Lightmatter photonic fabric · unified memory"; "all converge in a single FOveros 2.0-integrated tile on Intel 14A-E."

`Intel/Eventide/Tile/Klangkerne/index.html`: "Foveros 2.0 · ASSI 2.0"; "Stack height · Foveros 2.0"; "An 18 mm² Klangkerne base die on Intel 14A-E, and a 7.2 mm² SoRT ray-tracing die on Intel 04A, joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch. Total height added to the package: thirty-eight microns."; "Foveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch."; "The hybrid-bond handoff — the entire cost of moving the parametric IR from the SoRT die to the Klangkerne base die — is 0.02 ms. Foveros 2.0 at 0.4 µm pitch makes the two dies, for scheduling purposes, one."

`Intel/Eventide/Tile/ZAM/index.html`:
- "Intel Z-Angle Memory chips, mounted directly on the FOveros 2.0 photonic substrate, deliver bandwidth that dwarfs anything in the discrete GPU world."; badge "FOveros 2.0 Substrate-Mounted".
- "The chips mount directly on the FOveros 2.0 photonic substrate rather than through a traditional DIMM socket. This photonic-proximity mounting eliminates the electrical signalling losses of socketed memory, reduces parasitic capacitance, and enables the memory controller to drive the I/O links at maximum frequency without signal-integrity margin penalties."; "ZAM draws approximately 75% less power than an equivalent-bandwidth GDDR7 configuration because the short photonic-proximity signal paths require far less drive current."
- "ZAM CHIP SPECIFICATIONS: Mounting | FOveros 2.0 substrate".
- "The controller tile connects to the ZAM stacks through the FOveros 2.0 photonic substrate, using silicon photonic waveguides rather than electrical traces. Memory requests travel at the speed of light through on-package optical interconnects with sub-nanosecond signalling overhead."; "Photonic link | FOveros 2.0 substrate"; "CONTROLLER TILE SPECIFICATIONS: Substrate link | FOveros 2.0 photonic … Coherency | HW via FOveros".
- "Eventide's FOveros 2.0 photonic fabric implements hardware cache coherency across all tiles. When the CPU writes to an address, the GPU's view of that address is automatically updated through the coherency protocol — no memcpy, no staging buffer, no driver intervention."; "The coherency protocol operates over FOveros 2.0's photonic interconnect at sub-2 ns signalling latency, making coherency transactions effectively invisible to the execution pipeline."; "CPU–GPU data sharing | HW coherency | FOveros 2.0 photonic | All tiles"; "UNIFIED MEMORY ARCHITECTURE: Coherency | HW via FOveros 2.0; Coherency latency | <2 ns signalling".

## 8. Tile catalog (shown on tile and SKU panels)

`Intel/Eventide/assets/tile-catalog.js`:
- Elementalist: "A repeatable high-performance graphics tile. Multiple instances present as one logical GPU via FOveros 2.0."; "On multi-tile SKUs, up to four Elementalist tiles are stitched into a single logical render device over the FOveros 2.0 photonic interconnect — invisible to the OS and to games."
- ZAM: node "Foveros-mounted"; "Intel's on-package, FOveros-stacked memory subsystem — the primary memory for every Eventide SKU, with optional DDR6 expansion."; "ZAM chips mount directly on the FOveros 2.0 substrate in a vertical stack, dramatically shortening the memory path versus off-package DIMMs."
- Klangkerne/SoRT: "SoRT — a separate sound-ray-tracing die — is hybrid-bonded directly on top of Klangkerne via Foveros 2.0; the two are physically stacked but function as independent tiles with independent specs."; "The hybrid-bond handoff … costs just 0.02ms — Foveros 2.0 makes the two dies, for scheduling purposes, one."; "A 7.2mm² dedicated sound-ray-tracing die, stacked on Klangkerne via a 0.4µm-pitch Foveros 2.0 hybrid bond"; "Adds only 38 microns of package height over Klangkerne's base die, bonded at 0.4µm pitch".
- Kache Kore: "The physical and logical center of the package — a shared L4/bLLC cache interposer that every other tile connects through over FOveros 2.0."; "Kache Kore sits at the physical center of the Eventide package. Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile."
- Glossary: "ZAM": "Z-Angle Memory — Intel's on-package, FOveros-stacked memory subsystem."; "SoRT": "Sound Ray Tracing — a dedicated die stacked on the Klangkerne audio tile via Foveros 2.0, computing hardware-accelerated acoustic reflection and diffraction."
- Code comments (not page copy): `tile-sizes.js` "ZAM is 'Foveros-mounted'", "Core's ZAM is a tall Foveros TSV die-stack"; `eventide-sku-model.js` "Atom's LPDDR6X is Foveros-stacked directly on the Atom package".

## 9. SKU pages (107 pages, deduplicated)

| V1 text (verbatim) | Label | SKUs |
|---|---|---|
| FOveros 2.0 Photonic | header badge | all 107 (A3–A9, C3–C9, I3–I9, P3–P9, U3–U9, X7, X9) |
| Intel FOveros 2.0 (FiberOptic-VEROS) — photonic; co-developed with Lightmatter (USA) | Package Interconnect | all 107, Atom included |
| FOveros 2.0 · Photonic tile-to-tile interconnect, co-developed with Lightmatter (USA), replacing copper die-to-die links with on-package optical signaling. | capability card | all 107 |
| FOveros 2.0 photonic · direct link to Kache Kore™ and Thread Director | Tile-to-Fabric Interconnect | 46 (I, U, X families) |
| Intel® Z-Angle Memory (ZAM) · FOveros-mounted on-package memory | Primary Memory Type | 38 (C, U, X) |
| Vertical-stack, TSV-interconnected chips mounted directly on the FOveros 2.0 substrate | ZAM Architecture | 38 (C, U, X) |
| Hardware cache coherency across all tiles via FOveros 2.0 · <2ns signalling · zero-copy CPU↔GPU↔NPU | Memory Coherency | 38 (C, U, X) |
| Arc® Elementalist E1080 — … This SKU carries 4 instances, presented to the OS as a single logical GPU over FOveros 2.0. (2 / 1 instance variants on other X and U SKUs; E580, E770, E980 variants on U3, U5, U7) | GPU section intro | X7, X9, U |
| 4× E1080 appear as a single render device via FOveros 2.0 + Thread Director (2× on X7/X9 variants) | Multi-Tile Presentation | X9 (4×), X7/X9 (2×) |
| SoRT (Sound Ray Tracing) — hybrid-bonded on top · see dedicated SoRT section | Stacked Die | all 107 |
| Foveros 2.0 hybrid bond · 0.4µm pitch · +38µm package height | Bond to Klangkerne | all 107 |
| 0.02 ms (SoRT parametric IR → Klangkerne convolution engine) | Hybrid-Bond Handoff Latency | all 107 |

## 10. V1 technology checklist against the V2 docs

"Covered" means a V2 doc (TECH-ROSTER, DECISIONS, FOVEROS-2-V2, LEDGER, OPERATING-RANGE, SECURITY) carries it. "Superseded" names the V2 replacement and its decision. "GAP" means V2 does not carry it.

| # | V1 technology or fact | V2 status |
|---|---|---|
| 1 | FOveros 2.0 = FiberOptic-VEROS Photonic Interconnect | Covered (roster row 1, naming rule N3). Full V1 name not in the roster row |
| 2 | Co-developed with Lightmatter USA; Silicon Photonic IP; Intel-Lightmatter joint photonic development program | Partly: roster row 1 cites "Lightmatter photonic fabric". GAP: no partner-lineage section (see G14) |
| 3 | Silicon photonic waveguides; on-package optical mesh | Covered (row 1, D9) |
| 4 | Up to 448 Tbps aggregate | Superseded: 1 Pbps (P10), V1 value kept in the change table |
| 5 | ~70% lower tile-to-tile latency vs Foveros 1.0 copper | Comparator kept (P7). GAP: no V2 latency headline replaces or restates it in the roster (G10) |
| 6 | ~0.08 pJ/bit vs ~2.5 pJ/bit; ×31 | Superseded: 10 fJ/bit target (D4); ledger 4.9 / 6.5 / 9.7 fJ/bit (LEDGER.md). V1 basis kept (C4) |
| 7 | PAM-8 silicon photonic ring modulators; 1310 nm | Superseded in part: 16-QAM primary, PAM-8 fallback (N5, post-lock, after P6). 1310 nm and ring modulators kept (rows 6, 28) |
| 8 | Hybrid copper+photonic; copper for low-latency control paths | Covered (D9, row 1). Note: row 11 uses the copper rail as an overflow fallback, a different role from V1's control paths |
| 9 | 4× E1080 as a single render device via hardware arbitration; unified command queues, unified framebuffer | Pointer only (P11: full claim on the Elementalist thread). GAP in this folder (G2) |
| 10 | FOveros tile controller: hardware work distribution, cross-tile L2 coherency, synchronized display output, zero driver overhead, single PCIe device, Xe5 GPU only | GAP (G1) |
| 11 | Sub-2 ns tile-to-tile latency (Elementalist) | Partly: "<2 ns" appears only as coherency signalling (row 25). GAP for the tile-to-tile figure (G15) |
| 12 | 3.2 TB/s aggregate bisection | Superseded: 16 TB/s GPU bisection on X9 (P8) |
| 13 | Photonic scheduling bus; TD woven into the fabric at sub-100 ns | Covered (row 26, C1) |
| 14 | TD as a "smart mux/demux layer between cache, cores, GPU command queues, and I/O" with telemetry from every tile | GAP (G5) |
| 15 | Kache Kore "directly connected to every tile on the SoC via FOveros 2.0 photonic short-path"; every tile attaches directly, not through a neighbour | GAP as V1 canon (G7). Row 3 (Kache Circuit Hub) is a V2 addition, not this V1 fact |
| 16 | Flat bLLC access: every core sees the same bLLC latency; no bandwidth penalty for LP Island cores; migration with no bLLC coherency penalty | GAP (G6) |
| 17 | Fabric draws more power per access than on-die L2 | GAP (G6) |
| 18 | Hardware cache coherency, <2 ns signalling, zero-copy CPU↔GPU↔NPU | Covered (rows 19, 25; C2) |
| 19 | Zero-copy, <8 ns to Kache Kore | Covered (row 19) |
| 20 | Photonic Ray Mesh | Covered (row 20) |
| 21 | ZAM mounted on the FOveros 2.0 photonic substrate; photonic-proximity mounting; controller-to-ZAM silicon photonic waveguides with sub-nanosecond signalling overhead; "photonic memory links" | GAP (G3) |
| 22 | Full tile power-gate <1 µs, hardware rail cut, dark links leak nothing, proactive wake from LPNPU predictions; "doesn't clock-gate idle tiles" | Partly: row 22 (Dark Links). GAP for <1 µs power-cut and LPNPU wake (G4) |
| 23 | AFFINITY: "FOveros 2.0 cuts power to entire tiles" | Covered in part (rows 21, 22) |
| 24 | Cross-die bond 04A↔06E, no bridge chip, shared metallization pitch, full fabric speed | Covered (row 27, C3). Naming superseded: plain copper Foveros (N3) |
| 25 | SoRT on Klangkerne: hybrid bond 0.4 µm, ASSI 2.0 signalling, +38 µm, 0.02 ms handoff | Covered in part (rows 8, 18). Superseded: plain copper Foveros (N3); two 2-high SoRT stacks, about 80 µm per stack (N2). GAP: ASSI 2.0 name and the 0.02 ms handoff are not in the roster (G12, G13) |
| 26 | Killer S1: "FOveros 2.0-integrated tile"; package "FOveros 2.0 Photonic Substrate" | Covered (row 1 basis) |
| 27 | Every SKU (107, Atom included) lists FOveros 2.0 photonic as the package interconnect | GAP: V2 docs never state per-family coverage; Atom, i500 and Core 500 are not mentioned (G9) |
| 28 | "Tile-to-Fabric Interconnect: direct link to Kache Kore™ and Thread Director" (I, U, X) | GAP (G8) |
| 29 | "photons travel faster through the waveguide medium than electrons through copper at scale" | Kept as V1 wording (C5) |
| 30 | "World-first photonic tile interconnect in a consumer package"; "Impossible with copper interconnects at this scale" | Framing only. Not carried in V2 docs; headline wording is Francis's call |
| 31 | Lightmatter "photonic memory links"; iDP link across Lightmatter photonic fabric; Lightmatter second on the NewGen roster | GAP (G14) |

## 11. Gaps (V1 content missing from the V2 docs, not superseded)

Status Dec 18 (coordinator approval): all fifteen are written into TECH-ROSTER.md as rows 30–44.

- G1. FOveros tile controller (Elementalist): hardware shader work distribution, cross-tile L2 coherency, synchronized display output, zero driver overhead, single PCIe device, Xe5 GPU only.
- G2. Multi-tile GPU hardware arbitration: unified command queues and unified framebuffer across 4× E1080 (hub, Elementalist). P11 points to the Elementalist thread; this folder has no row.
- G3. ZAM photonic mounting and memory link: photonic-proximity mounting, controller-to-ZAM silicon photonic waveguides, sub-nanosecond signalling overhead, "photonic memory links".
- G4. Tile power-cut: "<1 µs" full tile power-gate, hardware rail cut, proactive wake from LPNPU predictions, no clock-gating of idle tiles.
- G5. Thread Director inside the fabric as a "smart mux/demux layer between cache, cores, GPU command queues, and I/O", taking telemetry from every tile.
- G6. Flat bLLC access across tiles (same latency for every core; no LP Island penalty; migration with no bLLC coherency penalty), and the note that a fabric access costs more power than an on-die L2 access.
- G7. Kache Kore at the physical center, with every tile attached directly over FOveros 2.0 ("photonic short-path"), not through a neighbour.
- G8. SKU "Tile-to-Fabric Interconnect: direct link to Kache Kore™ and Thread Director".
- G9. Family coverage: all 107 SKUs, Atom through Xeon, list FOveros 2.0 photonic as the package interconnect.
- G10. A V2 latency headline that restates or replaces V1's "−70%" (P7 keeps the comparator only).
- G11. The V1 "×31" and "~2.5 pJ/bit electrical" comparison has no V2 counterpart line in the roster (C4 keeps the V1 basis).
- G12. ASSI 2.0 signalling (Klangkerne; 04A 3D stacking) is not named in the roster.
- G13. The 0.02 ms SoRT-to-Klangkerne handoff is not in the roster.
- G14. Partner lineage: Lightmatter USA as photonic interconnect IP, "Silicon Photonic IP", the joint development program, "photonic memory links", iDP over the photonic fabric, Lightmatter as the second NewGen company.
- G15. Elementalist's sub-2 ns tile-to-tile latency as a stated figure (only coherency signalling carries "<2 ns" in V2).

## 12. V1 internal conflicts (on Francis's list in DECISIONS.md; not resolved here)

1. The "−70%" comparator differs by page: the hub says "vs Foveros 1.0 copper"; Lunar Eclipse and Solar Eclipse say "roughly 70% lower than DDR6 DRAM round-trip latency"; Venusmont says "−70% latency vs DRAM".
2. Bandwidth: the hub gives 448 Tbps aggregate; Elementalist gives "over 3.2 TB/s aggregate bisection bandwidth" (25.6 Tbps).
3. Casing: V1 itself writes "Foveros 2.0" (lower-case o) for the photonic fabric in several places (Elementalist "Foveros 2.0's tile arbitration", "coherent across tiles via Foveros 2.0"; Thread Director "over Foveros 2.0 — zero-copy"; divisions.json "Foveros 2.0 fiber-optic tile fabric"), and "FOveros 2.0" for the copper Druid cross-die bond. Quoted as written.
4. Elementalist calls FOveros 2.0 "a second-generation photonic interconnect". DECISIONS N1 records that Eventide has no gen 1 or gen 2.
5. Tile power-cut timing: Thread Director gives "<1 µs" in its table and "in microseconds" in its comparison row.

## 13. V2 entries whose V1 basis was not found

Status Dec 18: N1's V1 citation is struck and the basis is on Francis's list; row 18 is corrected to SoRT-only; C5's citation now points at the hub.

1. DECISIONS N1: "V1's integrated laser stands (per chiplet, as V1 describes it)". No V1 Eventide page, SKU page, tile catalog, glossary or site data on `main` mentions a laser (search for "laser" finds only `Media/NewGenLogo.svg`). The decision is Francis's; its V1 premise is not in V1.
2. TECH-ROSTER row 18 states 38 µm as the "total height the photonic and hybrid-bond layers add to the package". V1's 38 µm is only the SoRT-on-Klangkerne stack height.
3. DECISIONS C5 cites `data/quotes.json` for "photons travel faster". quotes.json says "riding actual photons between tiles instead of electrons through copper"; the "faster" wording is on the hub only.
