# 04A V2 page content plan

Scope: the Intel 04A node page for Eventide V2. Built from a full read of the V1 Eventide page's 04A passages, the 04A tech roster (TECH-ROSTER.md, items 1–35), the cross-node comparison (NODE-COMPARISON.md), and the Elementalist V2 headline and AI records. Page voice is product voice. One TRL note goes at the bottom of the page; there are no per-spec labels.

Each section gives the headline claim, the specs with numbers, and the named technologies. Numbers marked **Blocked** cannot be derived from the current record; see the gap list.

## 1. Hero

- **Headline claim:** the most advanced transistor node Intel has ever mass-produced. (Kept, ruled Q-F1.)
- **Name:** "Intel 04A", with "Half-Nanometer Performance Node" as the full name (both names kept).
- **Specs:** process generation 0.4 nm-class; transistor architecture: four-stack gate-all-around nanosheet with GaNSi gate material; 0.25 V minimum operating voltage.
- **Named technologies:** RibbonFET 3 (2D CFET); GaNSi gate and substrate; PowerVia 2.0.

## 2. Node lineage and step

- **Claim:** 04A is the performance node of the Eventide family and the step from 14A.
- **Specs:** +62% performance per mm² vs 14A; −48% active power vs 14A; +38% max clock headroom (derivations in the internal section).
- **Named technologies:** the 14A parity set (TECH-ROSTER items 1–30, see ROUND2 doc §6).

## 3. Transistor

- **Claim:** each sheet of the transistor has its own threshold, and the switch is steeper than a conventional transistor.
- **Specs:** four-stack nanosheets; threshold control ±2 mV (V1); 0.25 V minimum; energy per operation 0.08 (X9 model); steep-slope switch at 40 mV/dec average (Dirac-Source Injection, based on Qiu et al., Science 2018).
- **Named technologies:** RibbonFET 3 (2D CFET); Dirac-Source Injection; Frame-Time Lanes; Per-sheet work-function tuning; Near-threshold operation at 0.25 V; 2D channels on the Low Power Island; Valley-logic channel.
- **Wording:** "near-zero tunnelling at sub-0.5nm" (V1) is reworded to "gate-dielectric tunnelling".

## 4. Power delivery

- **Claim:** power comes from below the transistors, so the front layers carry signal.
- **Specs:** PowerVia 2.0 backside power network; PowerDirect 2 for source and drain; front-side IR droop cut by about 10× on the 18A precedent.
- **Named technologies:** PowerVia 2.0 backside power delivery; PowerDirect 2; Backside signal routing; Per-tier power gating.

## 5. Interconnect and patterning

- **Claim:** narrow wires keep their resistance low, and the patterning is single-exposure at tight pitch.
- **Specs:** Ruthenium local interconnect at M0 (16 nm pitch, 656 Ω/µm, imec demo); MoSi₂ contact; High-NA EUV for the two-tier cell; Omni MIM 2 for decoupling.
- **Named technologies:** Ruthenium local interconnect; MoSi₂ contact; Intercalated graphene interconnect; High-NA EUV patterning; Hyper-NA EUV patterning; Omni MIM 2.

## 6. Stacking and packaging

- **Claim:** 04A stacks native logic tiers and bonds dies at 0.4 µm.
- **Specs:** two monolithic logic tiers; ASSI 2.0 hybrid bond at 0.4 µm pitch (V1 name, kept); stacked SRAM on the 06E base; 2-tier E1080 logic split.
- **Named technologies:** Native monolithic two-tier logic; Shared-gate vertical wire; ASSI 2.0 hybrid bonding at 0.4 µm; Stacked SRAM on the 06E base; Cross-node Foveros base (06E).

## 7. Thermal

- **Claim:** heat leaves the stack through a bonded diamond spreader and through channels in the tier stack.
- **Specs:** a bonded diamond spreader (CVD polycrystalline diamond, 1,500–2,000 W/m·K) brings the composite to an effective 850 W/m·K; 3× Si (450 W/m·K) is the grounded route. Inter-tier heat channels recover about 3.9 C for the CPU 2-tier and 1.5 C for the E1080 2-tier (relative to the study's bond sensitivity).
- **Named technologies:** Bonded diamond spreader; Inter-Tier Heat Channels; Microfluidic cooling inside the logic tiers.

## 8. Clocks and performance

- **Claim:** 04A is the fastest-clocking Eventide node, and its cores have headroom for bursts.
- **Specs:** Solar Eclipse (UHP) max turbo 6.5 GHz; Recovered-Energy Clock Mesh saves about 8–11% of core dynamic power at 6.5 GHz (estimate); the photonic clock spine carries the clock on-die.
- **Headroom, not the burst:** 04A gives the headroom for V8 HyperBOOST. The 10 GHz V8 burst is a Solar Eclipse feature.
- **Named technologies:** Turbo Cells 2 with V8 HyperBOOST; Solar Eclipse clock route; Recovered-Energy Clock Mesh; Photonic clock spine.

## 9. Energy, voltage and density

- **Claim:** 04A runs at the lowest energy per operation in the Eventide family at its performance point.
- **Specs:** 0.25 V minimum. At that voltage, off-state leakage matches the baseline off-state current at the lowered threshold (1.0×, iso-leakage; see derivations). Energy per switch at 0.25 V is 0.15× the 0.65 V figure. Energy per operation 0.08 (1.0×), against 0.22 for 14A-E (2.75× more). Logic density 85× vs Intel 22 nm; SRAM density 12.3× vs 22 nm.
- **Named technologies:** Near-threshold operation at 0.25 V; Dirac-Source Injection; Frame-Time Lanes (lane cells add 5% leakage at iso-leakage, up to 15% with ultra-low-Vt cells).

## 10. Compute tile and cores

- **Claim:** three core classes on 04A. The UHP is the fastest-clocking x86 core Intel has built.
- **Specs (V1 values, to be re-derived per core):**
  - UHP (Solar Eclipse): base 2.4 GHz, max turbo 6.5 GHz (V2), 8-wide decode, L0 extra-LL 96 KB, L2 4 MB per core, no SMT.
  - DP (Sunset Cove): base 2.1 GHz, max turbo 5.2 GHz (V1 value carried), 10-wide decode, 720-entry ROB, 2-thread SMT, L2 6 MB.
  - SPE (Venusmont): base 1.8 GHz, max turbo 3.6 GHz, 4-wide decode, nine cores per UHP footprint, up to 288+ cores on X500.
- **Named technologies:** Solar Eclipse clock route; Frame-Time Lanes on the UHP critical paths.
- **Blocked:** per-core V2 specs wait for the per-core work.

## 11. Cache: Kache Kore

- **Claim:** Kache Kore is a 4 GB cache shared by the CPU, GPU and NPU.
- **Specs:** 4 GB bLLC (L4), shared across all APU tiles through the photonic fabric. Against AMD's 9950X3D (128 MB total L3, the current X3D flagship), 4 GB is 32× the cache size. The basis is the 128 MB total.
- **Tile location (ruled):** Kache Kore is a 04A die, with its control logic and hot SRAM tier on 04A. Its capacity tiers are 06E SRAM plus IGZO gain-cell tiers, stacked through Foveros 2.0. The page mentions the 06E tiers in one line.
- **Named technologies:** Oxide Gain-Cell Stack (one SRAM hot tier, IGZO 2T0C gain-cell tiers in BEOL, seconds of retention, hot-line promotion; about 3–4× the capacity of an all-SRAM stack).

## 12. Graphics tiles on 04A

- **Claim:** the Elementalist Xe5 GPU is the widest shader core Intel has shipped, with up to four tiles per device.
- **Specs (V2 headlines, Elementalist):** raster per tile about 12× an RTX 5090 at base, compute-bound (about 13× at turbo). Four tiles: about 30× typical (memory-bound) and up to about 45× compute-bound. AI on four tiles: about 187 PF FP4 dense and about 356 PF FP4 sparse, about 47 PF dense per tile. Models on E750, E560 and E380 carry the same Xe5 architecture at smaller core counts.
- **Named technologies:** Frame-Time Lanes on the render critical path; Stacked SRAM on the 06E base; Kache Kore tiles.

## 13. Other 04A tiles

- **HNPU:** 256 TOPS and 32 MB on-die SRAM, on 04A. These are the V1 values carried into V2, and the record has no V2 HNPU change.
- **Named technologies:** Stacked SRAM on the 06E base.

## 14. Family and derivatives

- **Claim:** the 04A family has a same-rule derivative and an extended yield variant.
- **Specs:** 04A-P (same design rules, IP reuse); 04A-E (+5% over 04A, for ancillary tiles).
- **Named technologies:** 04A-P; 04A-E.

## 15. Credibility and TRL note (page bottom only)

- One TRL note at the bottom, as on the other pages.
- **Precedents for the "Based on" lines:** Intel 18A (PowerVia, RibbonFET, Omni MIM); Intel 14A (High-NA EUV, PowerDirect, RibbonFET 2); Intel 2D GAA (IEDM 2024); imec 2D complementary (2026); Qiu et al., Science 2018; Desai et al., Science 2016; AMD Piledriver (Cyclos clock mesh); AMD 3D V-Cache; TSMC SoIC; Foveros Direct; IGZO 2T0C (imec); OCTRAM (Kioxia).

## Gap list (V1 claims or sections V2 does not yet fully cover)

1. **+62% perf/mm² vs 14A, −48% active power vs 14A, +38% clock headroom:** resolved (derivations below).
2. **Peak 850 W/m·K:** covered as the composite (bonded diamond); the composite wording is on the page.
3. **3× Si thermal:** covered as the grounded route.
4. **"near-zero tunnelling at sub-0.5nm":** reworded (section 3).
5. **0.35 V minimum and ±2 mV:** now 0.25 V; the ±2 mV threshold control is kept.
6. **ASSI 2.0, 0.4 µm pitch:** covered; the 1 µm grounded step stays in the docs only.
7. **Ruthenium and MoSi₂:** covered, with graphene added.
8. **PowerVia 2.0 and hybrid bonding:** covered.
9. **Tiles built on 04A (Compute, Kache Kore, iGPU, HNPU):** the V2 list adds the E1080 logic split and the Kache control logic and hot tier on 04A.
10. **Core specs (UHP, DP, SPE):** V1 values carried; V2 per-core specs pending.
11. **10 GHz V8 burst:** Solar Eclipse feature; the 04A page gives headroom.
12. **Kache "40× AMD V-Cache", "192 MB", "over 4,000 MB":** replaced by 32× against 128 MB total L3.
13. **GPU raster (5× and 20× RTX 5090):** replaced by the Elementalist headlines (about 12× per tile, about 30× typical and about 45× peak on four).
14. **HNPU 256 TOPS, 32 MB:** V1 values carried.
15. **"World's most advanced mobile node" (GPU section):** framing line, kept with the roster support.
16. **SKU references (X500, Core 500, Ultra 500):** the SKU pages carry the tile lists; SKU threads still to start.
17. **04A-E vs 14A-E ancillary tiles:** open whether 04A-E replaces 14A-E for ancillary tiles.
18. **Thread Director across 04A and 06E:** covered on the Thread Director page.
19. **Photonic fabric numbers (448 Tbps, 0.08 pJ/bit, −70% latency):** Foveros 2.0 page; cross-reference only.

## Open numbers

- Logic density: 85× vs 22 nm (X9 model). The roadmap-anchored 62× is retained only as the internal comparison basis.
- SRAM density: 12.3× vs 22 nm.
- Energy per operation: 0.08 for 04A; 0.22 for 14A-E (2.75×); 0.052 for 06E (0.65×).
- Minimum voltage 0.25 V; off-state leakage at that voltage 1.0× baseline (iso-leakage).
- Frame-Time Lanes: +6% core logic area; +5% (iso) to +15% (3×) core leakage.
- Clock saving at 6.5 GHz: 8–11% of core dynamic power (estimate).
- Inter-tier heat channels: 3.9 C (CPU 2-tier) and 1.5 C (E1080 2-tier), relative. Absolute 2 kW numbers wait on the VC-fin dock re-run.
- Kache: 4 GB; 32× against 128 MB total L3; 3–4× over an all-SRAM stack.
- Clocks: UHP 6.5 GHz max turbo (S); DP 5.2 GHz (V1 carried).
- 04A-E: +5% over 04A (target).
- Omni MIM 2 density: not set; the direction is above the 18A figure of 397 fF/µm².

## Derivations (internal, not on the page)

- **Logic density vs 14A-E:** 85× ÷ 14× (14A-E vs 22 nm, X9 model) = about 6.1×.
- **Energy vs 14A-E:** 0.08 ÷ 0.22 = 0.36×, which is 2.75× less energy per operation.
- **Leakage at 0.25 V:** a steep slope of 40 mV/dec needs 5 × 40 = 200 mV for five decades of off-state margin, against 300 mV at 60 mV/dec. That leaves about 0.1 V of threshold headroom at the same off-state leakage (iso-leakage, 1.0×). The 0.25 V floor is 0.35 V less that headroom.
- **Energy per switch at 0.25 V:** (0.25 ÷ 0.65)² = 0.15.
- **Kache vs AMD:** 4,096 MB ÷ 128 MB = 32×. The 96 MB basis would give 42×, not used.
- **GPU per tile:** 12× (compute-bound, base) and about 30× typical for four tiles, from the Elementalist headlines.
- **AI per tile:** 187 PF ÷ 4 = about 47 PF dense per tile.
- **Frame-Time Lanes:** lane cells are 5% of core cells, at 1.2× area: +6% area. Leakage +5% (iso) to +15% (3×).
- **Clock saving:** Piledriver's 24% clock-tree saving × 35–45% clock share at 6.5 GHz = 8–11%.
- **Core-level perf/mm² +62%:** core-level (Frame-Time Lanes and wider structures use area), not raw logic density, so it is conservative against the 6.1× density figure.
- **Clock headroom +38%:** 6.5 GHz (04A UHP max turbo) ÷ 4.7 GHz (14A max turbo, coordinator figure) = 1.38.
- **Active power −48%:** energy per operation at iso-clock is 0.36× of 14A-E. Spending part of that on the 38% clock gain lands at about −48% active power (coordinator check).
