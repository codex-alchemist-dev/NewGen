# Dossier 17 — FOveros 2.0 (FiberOptic-VEROS) + the three process nodes (04A, 06E, 14A-E)

Source: `main` @ e240fba. Hub "Silicon Foundation" (`HUB.txt:18-167`), Elementalist §06 (`GPU_Elementalist.txt:536-575`, §Photonic Ray Mesh :375-386), Druid 06E chapter (`GPU_Druid.txt:184-241`), TD latency ladder, ZAM coherency, catalog glossary, Klangkerne (ASSI 2.0 bond).
Naming rule (Francis): **FOveros 2.0** = FiberOptic-VEROS. Plain "Foveros" only for Intel's real copper Foveros. Note V1 itself spells it "Foveros 2.0" on Klangkerne, ZAM, Killer, catalog and parts of Elementalist/TD.

## 1. What they are
- **FOveros 2.0**: Intel × Lightmatter on-package silicon-photonic tile interconnect; "every tile-to-tile data path"; copper kept for low-latency control. Enables 4× E1080 as one GPU and Kache as an SoC-wide bLLC; dark links leak nothing (tile power-cut).
- **Intel 04A** "Half-Nanometer Performance Node" (0.4nm-class GAA, GaNSi gate material) — Compute, Kache Kore, E1080, HNPU (+ SoRT, TD per their pages).
- **Intel 06E** "Efficiency-First Node" (0.6nm-class FinFlex GAA) — LP Island, Druid, BionzXR, LPNPU.
- **Intel 14A-E** "Extended Mature Node" (14A high-yield variant) — ancillary tiles.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Hub section title | "Silicon Foundation" / "Four process nodes. One package." |
| Hub lede | "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a photonic tile interconnect simultaneously. Every tile is assigned its optimal manufacturing process — delivering performance, efficiency, and cost advantages that no monolithic design could achieve." |
| 04A card | "Intel 04A" / "Half-Nanometer Performance Node" / "The most advanced transistor node Intel has ever mass-produced"; stats "+62% Perf/mm² vs 14A" · "−48% Active power vs 14A" · "+38% Max clock headroom" |
| 06E card | "Intel 06E" / "Efficiency-First Node" / "Ground-up design for Performance Per Watt, not raw clocks"; stats "+54% PPW vs Intel 14A" · "−61% Idle leakage vs 14A" · "+22% IPC vs 14A node" |
| 14A-E card | "Intel 14A-E" / "Extended Mature Node" / "Battle-proven 14A for cost-optimal, reliable ancillary tiles"; stats "Mature High-yield baseline" · "Min BOM contribution" · ">98% Tile yield rate" |
| FOveros card | "FOveros 2.0" / "FiberOptic-VEROS Photonic Interconnect" / "World-first photonic tile interconnect in a consumer package"; stats "448 Tbps photonic BW" · "−70% Tile-to-tile latency" · "×31 Signal efficiency vs Cu" |
| FOveros feature band | "Photonic Tile Interconnect · Co-developed with Lightmatter USA" · chips "FOveros 2.0 / Photonic" · "Lightmatter USA / Silicon Photonic IP" · "World-First Consumer" · "PAM-8 · 1310nm" |
| FOveros prose | "FOveros 2.0 — FiberOptic-VEROS — is the result of a deep engineering collaboration between Intel and Lightmatter USA, the photonic interconnect IP company. Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper. Light replaces wire. The result: 448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain over equivalent electrical links. And because photons travel faster through the waveguide medium than electrons through copper at scale, tile-to-tile signaling latency drops by ~70%." |
| Diagram | "ON-PACKAGE PHOTONIC MESH — FOVEROS 2.0": COMPUTE (INTEL 04A · UHP+DP+SPE) ⟺ KACHE KORE™ (L4 4GB bLLC) ⟺ ARC E1080 (×4 TILES · XE5); LP ISLAND (INTEL 06E · UHE+LPE) ⟺ HNPU + LPNPU (344 TOPS TOTAL) ⟺ MEDIA + I/O (BIONZXR + IPU) |
| Multi-tile box | "4× E1080 MULTI-TILE UNIFICATION — FOveros 2.0 photonic arbitration + HW Thread Director allow four discrete Arc E1080 tiles to present as a single render device to drivers and games — unified command queues, unified framebuffer. Impossible with copper interconnects at this scale." |
| Elementalist §06 | "a second-generation photonic interconnect… sub-2-nanosecond tile-to-tile latency at over 3.2 TB/s aggregate bisection bandwidth… This is not SLI. This is not CrossFire. This is one GPU, built from four tiles, with single-GPU programming semantics." |
| TD / AFFINITY | "Hardware rail cut; dark photonic links leak nothing" · "Off means off." |
| Footer | "Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program." |

## 3. Specs
**FOveros 2.0** — Partner Lightmatter USA; medium silicon photonic waveguides, on-package optical mesh; up to 448 Tbps aggregate; ~70 % lower latency vs Foveros 1.0 copper; ~0.08 pJ/bit vs ~2.5 pJ/bit electrical (×31); PAM-8 silicon photonic ring modulators, 1310 nm; hybrid copper+photonic (copper for control); 4× E1080 single device. Elementalist: <2 ns tile-to-tile; 3.2 TB/s bisection; vs EMIB −65 % latency, +4× bisection, +2× max tiles; "Compatible tiles: Xe5 GPU only". ZAM: coherency <2 ns; TD: tile power-gate <1 µs.
**04A** — 0.4nm-class GAA w/ GaNSi gate; 4-stack GAA nanosheet; GaNSi "Thermal conductivity 3× Si, near-zero tunnelling at sub-0.5nm"; Ru local interconnect, "MoSi² contact"; PowerVia 2.0 + hybrid bonding; ASSI 2.0 0.4 µm pitch hybrid bond; 0.35 V min, ±2 mV Vt control; "GaNSi substrate lateral thermal spreading; peak 850 W/m·K".
**06E** — 0.6nm-class FinFlex GAA, efficiency-biased Vt; frequency soft-capped; <0.3 nA/µm gate leakage; multi-Vt ABB, resonant clock mesh; PowerVia 1.5, per-cluster DVFS; clock+power gate <1 ns, sub-µW idle per cluster; "+22% IPC uplift vs 14A at same frequency". Druid page: −35 % power/transistor vs 04A; "Below TSMC N5 at standby"; +20 % die-area efficiency; shared upper metal pitch with 04A → direct bond "FOveros 2.0 (no bridge chip)".
**14A-E** — 14A extended-yield; "3rd-gen RibbonFET with Backside Power Delivery"; wider rules, dense SRAM; >98 % tile yield.

## 4. Connections
Every tile. Thread Director "lives inside the FOveros 2.0 interconnect fabric". Kache Kore is the hub of the mesh (catalog). ZAM mounted on the "FOveros 2.0 photonic substrate".

## 5. Lineage
Foveros 1.0 (copper; Lakefield, Meteor Lake), EMIB; Lightmatter Passage (real photonic interposer, the real-world precedent).

## 6. Inconsistencies & errors
1. **"Four process nodes"** headline vs "three distinct in-house Intel process nodes and a photonic tile interconnect" — FOveros is counted as a node.
2. **Bandwidth scale**: hub 448 Tbps (= 56 TB/s) aggregate vs Elementalist 3.2 TB/s bisection (25.6 Tbps). Not contradictory (aggregate vs GPU bisection) but never reconciled; GPU gets ~6 % of the fabric. (V2 decisions: ~1 Pbps fabric, 16 TB/s GPU bisection, 10 fJ/bit.)
3. **Latency baseline**: hub −70 % vs "Foveros 1.0 copper"; Elementalist −65 % vs "EMIB (prior gen)".
4. **"Compatible tiles: Xe5 GPU only"** (Elementalist) vs hub "every tile-to-tile data path".
5. **Physics of the latency claim — V1 holds up.** "Photons travel faster through the waveguide… than electrons through copper at scale": on-chip/on-package copper is RC-limited (repeated wires ≈ 50 ps/mm), while light in a SiN waveguide (group index ~2) travels at ≈ 7 ps/mm, so the optical signal genuinely arrives sooner over tile-to-tile distances. Wording nit only: it's the *signal* that is faster, not the electrons (which drift at mm/s). Additional latency win from fewer retiming stages. (Corrected after coordinator review; earlier draft wrongly called this backwards by comparing against ideal transmission lines.)
6. **Hybrid bonds called FOveros**: SoRT-on-Klangkerne (ASSI 2.0 hybrid bond) and 06E↔04A "direct bond… no bridge chip" are copper bonds labelled FOveros 2.0.
7. **Node tile lists vs tile pages**: 04A list omits Thread Director (TD page/catalog say 04A) and SoRT; 14A-E list says "vPro/Pluton" (= PSM), "Network I/O", "SmartSound, Wake-on-Voice", "Display partial logic" but omits Klangkerne, GNA, Killer S1 and the ZAM controller by name; hub TD card says 14A-E.
8. **"+22% IPC vs 14A node"** — IPC is a microarchitecture property, not a node one.
9. **GaNSi thermal**: "3× Si" (≈450 W/m·K) vs "peak 850 W/m·K" (≈5.7× Si). Real GaN is ~130–230 W/m·K (verify).
10. **"FinFlex"** is TSMC's FinFET cell-mixing brand; "FinFlex GAA" on an Intel node mixes vocabularies.
11. **Real-world node fact**: Darkmont page says "Panther Lake's 14A node"; Panther Lake is on Intel **18A** (real world, verify). Hub compares 04A/06E "vs 14A" — fine as Eventide's internal baseline.
12. **"Kache… Intel 04A — cost-efficient at 0.4nm"** conflicts with 14A-E being the cost node.

## 7. Derived
- 448 Tbps × 0.08 pJ/bit = **35.8 W** at full aggregate load (vs 1.12 kW electrical at 2.5 pJ/bit).
- 448 Tbps at PAM-8 (3 bit/symbol) ≈ 149 Tbaud total; at 112 Gbaud/λ that's ~1,330 wavelengths·lanes.
- 2.5/0.08 = 31.25 ✓ (×31).

## 8. Open questions
1. Is FOveros 2.0 the name for the whole package technology (photonic + hybrid bonds) or only the photonic links?
2. Which tiles are photonic peers vs bonded stacks?
3. Which latency baseline (Foveros 1.0 or EMIB)?
4. Reconcile 448 Tbps aggregate with 3.2 TB/s GPU bisection (V2 already moved to ~1 Pbps / 16 TB/s).
5. Final node assignment per tile (TD, SoRT, memory controller, GNA, Klangkerne).

## Web-check addendum (Dec 15 night)
- Panther Lake is on **Intel 18A** ([Intel newsroom](https://newsroom.intel.com/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a)). §6.11 confirmed for the Darkmont page wording only.
- GaN bulk κ ≈ **130–230 W/m·K** at 300 K ([TU Wien, Vitanov](https://www.iue.tuwien.ac.at/phd/vitanov/node55.html)). GaNSi "3× Si / peak 850 W/m·K" needs a composite story (e.g. diamond in the stack) to hold. §6.9 is now backed by a source.
