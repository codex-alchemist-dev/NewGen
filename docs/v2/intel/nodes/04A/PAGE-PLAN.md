# 04A V2 page content plan

Scope: the Intel 04A node page for Eventide V2. Built from a full read of the V1 Eventide page's 04A passages (node card, Solar Eclipse, Sunset Cove, Venusmont, Kache Kore, Xe5 Elementalist, HNPU, SKU and LP-island references) and the 04A tech roster (TECH-ROSTER.md, items 1–35), plus the cross-node comparison (NODE-COMPARISON.md). Page voice is product voice. One TRL note goes at the bottom of the page, and no per-spec labels.

Each section gives the headline claim, the specs with numbers, and the named technologies. Numbers marked **OPEN** are not yet fixed (see the gap list at the end).

## 1. Hero

- **Headline claim:** the most advanced transistor node Intel has ever mass-produced. (V1 framing, verbatim. Open question Q-F1 below.)
- **Name:** "Intel 04A", with "Half-Nanometer Performance Node" as the full name (coordinator ruling: keep both names).
- **Specs:** process generation 0.4 nm-class; transistor architecture: four-stack gate-all-around nanosheet with GaNSi gate material; 0.25 V minimum operating voltage (V2, was 0.35 V in V1).
- **Named technologies:** RibbonFET 3 (2D CFET); GaNSi gate and substrate; PowerVia 2.0.

## 2. Node lineage and step

- **Claim:** 04A is the performance node of the Eventide family: the step from 14A, and the successor to RibbonFET 2 and PowerDirect.
- **Specs (V1, restated):** +62% performance per mm² vs 14A; −48% active power vs 14A; +38% max clock headroom. **OPEN:** whether the V2 page keeps these V1 numbers or uses the roadmap-anchored numbers (≈62× logic, ≈7× SRAM, ≈0.15 energy; README §5).
- **Named technologies:** 14A parity map (14A-E tech roster items 1–11 on 04A, see parity map in ROUND2 doc §6).

## 3. Transistor

- **Claim:** the transistor is built for sub-threshold control: each sheet has its own threshold, and the device switches steeper than a conventional transistor.
- **Specs:** 4-stack nanosheets; threshold control ±2 mV (V1); 0.25 V minimum; energy per operation 0.08 (X9 model); sub-threshold swing of 40 mV/dec for the steep-slope switch (Dirac-Source Injection, roster 32, based on Qiu et al., Science 2018, which reports 40 mV/dec over four decades).
- **Named technologies:** RibbonFET 3 (2D CFET) (roster 3); Dirac-Source Injection (roster 32); Frame-Time Lanes (roster 33); Per-sheet work-function tuning (roster 30); Near-threshold operation at 0.25 V (roster 6); 2D channels on the Low Power Island (roster 5); Valley-logic channel (roster 8).
- **Gap:** V1 wording "near-zero tunnelling at sub-0.5nm" is reworded to "gate-dielectric tunnelling" (ledger row 7). Page must use the reworded line.

## 4. Power delivery

- **Claim:** power comes from below the transistors, so the front layers carry signal.
- **Specs:** PowerVia 2.0 backside power network (V1 name, kept); PowerDirect 2 for source and drain; worst-case IR droop about 10× lower than front-side delivery on the 18A precedent (Intel brief).
- **Named technologies:** PowerVia 2.0 backside power delivery (roster 9); PowerDirect 2 (roster 10); Backside signal routing (roster 11); Per-tier power gating (roster 31).

## 5. Interconnect and patterning

- **Claim:** narrow wires keep their resistance low, and the patterning is single-exposure at tight pitch.
- **Specs:** Ru local interconnect at M0 (imec demo: 16 nm pitch, 656 Ω/µm); MoSi₂ contact (V1 name, kept); High-NA EUV for the two-tier cell; Omni MIM 2 for decoupling (density figure **OPEN**).
- **Named technologies:** Ruthenium local interconnect (13); MoSi₂ contact (14); Intercalated graphene interconnect (15); High-NA EUV patterning (17); Hyper-NA EUV patterning (18); Omni MIM 2 (19).

## 6. Stacking and packaging

- **Claim:** 04A stacks native logic tiers and bonds dies at 0.4 µm.
- **Specs:** two monolithic logic tiers (coordinator ruling Q4, reading B); ASSI 2.0 hybrid bond at 0.4 µm pitch (V1 name, kept; 1 µm grounded step in docs only); stacked SRAM on the 06E base; 2-tier E1080 logic split (round 8).
- **Named technologies:** Native monolithic two-tier logic (4); Shared-gate vertical wire (7); ASSI 2.0 hybrid bonding at 0.4 µm (20); Stacked SRAM on the 06E base (21); Cross-node Foveros base (06E entry).

## 7. Thermal

- **Claim:** heat leaves the stack through a diamond spreader and through channels in the tier stack.
- **Specs:** diamond spreader at 1,500–2,000 W/m·K, bonded to the device layer; 3× Si (450 W/m·K) as the grounded route; 850 W/m·K as the stretch (V1 figure, kept as the V2 composite; **OPEN**: V1 says "peak 850", which needs the bonded-diamond route). Inter-tier heat channels recover about 3.9 C for the CPU 2-tier and 1.5 C for the E1080 2-tier (study-relative; see NEW-ITEMS-ESTIMATES.md).
- **Named technologies:** Bonded diamond spreader (23); Inter-Tier Heat Channels (34); Microfluidic cooling inside the logic tiers (24).

## 8. Clocks and performance

- **Claim:** 04A is the fastest-clocking Eventide node; its cores have headroom for bursts.
- **Specs:** Solar Eclipse (UHP) max turbo 6.5 GHz (coordinator ruling, S); Recovered-Energy Clock Mesh saves about 8–11% of core dynamic power at 6.5 GHz (estimate, see NEW-ITEMS); Photonic clock spine (roster 12).
- **Headroom, not the burst:** 04A provides the headroom for V8 HyperBOOST. The 10 GHz V8 burst is a Solar Eclipse feature, not a 04A feature (coordinator note). V1 "sustaining effective 10 GHz workloads" is kept only on the Solar Eclipse section.
- **Named technologies:** Turbo Cells 2 with V8 HyperBOOST (25); Solar Eclipse clock route (26); Recovered-Energy Clock Mesh (35); Photonic clock spine (12).

## 9. Energy, voltage and density

- **Claim:** the node runs at the lowest energy per operation of the Eventide family at its performance point.
- **Specs:** 0.25 V minimum; energy per operation 0.08 (X9 model, relative 1.0×); energy per switch at the floor is 0.15× the 0.65 V figure; logic density 85× vs Intel 22 nm (X9 model); SRAM density 12.3× vs 22 nm.
- **Named technologies:** Near-threshold operation at 0.25 V (6); Dirac-Source Injection (32).
- **OPEN:** 85× vs 62× (anchored) for logic density; leakage figure at 0.25 V (see Frame-Time Lanes, 5–15% of core leakage).

## 10. Compute tile and cores

- **Claim:** three core classes on 04A, with the UHP as the fastest-clocking x86 core Intel has built (V1 wording, kept, with 6.5 GHz).
- **Specs (V1, to be re-derived per core):**
  - UHP (Solar Eclipse): base 2.4 GHz, max turbo 6.5 GHz (V2), 8-wide decode, L0 extra-LL 96 KB, L2 4 MB per core, no SMT.
  - DP (Sunset Cove): base 2.1 GHz, max turbo 5.2 GHz (V1, **OPEN** whether V2 raises it), 10-wide decode, 720-entry ROB, 2T SMT, L2 6 MB.
  - SPE (Venusmont): base 1.8 GHz, max turbo 3.6 GHz, 4-wide decode, nine cores per UHP footprint, up to 288+ cores on X500.
- **Named technologies:** Solar Eclipse clock route (26); Frame-Time Lanes (33) on the UHP critical paths.
- **OPEN:** per-core V2 specs land in the per-core work (coordinator). Until then the core numbers above are V1.

## 11. Cache: Kache Kore

- **Claim:** Kache Kore is a 4 GB cache tile shared by CPU, GPU and NPU.
- **Specs:** 4 GB bLLC (L4); 4,000+ MB (V1 "over 4,000 MB"); shared across all APU tiles via the photonic fabric. Comparison to AMD: **OPEN**. V1 "40× AMD V-Cache size" assumes 96 MB; for 9950X3D (128 MB total, coordinator reference) the factor is 32×, and for 96 MB it is 42×.
- **Named technologies:** Oxide Gain-Cell Stack (22): one SRAM hot tier, IGZO 2T0C gain-cell tiers in BEOL, seconds of retention, hot-line promotion; about 3–4× the capacity of an all-SRAM stack.
- **OPEN (tile location):** V1 puts Kache on 04A. The X9 floorplan ruling puts Kache as 06E SRAM tiers under the E1080s. The V2 page must name one: the Oxide Gain-Cell Stack is on 04A, with the SRAM hot tier on 06E (coordinator to rule).

## 12. Graphics tiles on 04A

- **Claim:** the Elementalist Xe5 GPU is the widest shader core Intel has shipped, with up to four tiles per device.
- **Specs (V1, to be re-derived):** E1080 (flagship) on 04A, up to ×4 tiles; E750, E560, E380 on 04A; per-tile raster about 5× RTX 5090 (V1); four tiles about 20× RTX 5090 raster (V1). V2 headline numbers (headlines.md) replace the V1 raster comparison: **OPEN**.
- **Named technologies:** Frame-Time Lanes (33) on the render critical path; Stacked SRAM on the 06E base (21).

## 13. Other 04A tiles

- **HNPU:** 256 TOPS, 32 MB on-die SRAM, on 04A (V1). **OPEN:** V2 NPU numbers.
- **Named technologies:** Stacked SRAM on the 06E base (21).

## 14. Family and derivatives

- **Claim:** the 04A family has a same-rule derivative and an extended yield variant.
- **Specs:** 04A-P (same design rules, IP reuse); 04A-E (+5% over 04A, for ancillary tiles, **OPEN** whether it replaces 14A-E ancillary tiles).
- **Named technologies:** 04A-P (27); 04A-E (28).

## 15. Credibility and TRL note (page bottom only)

- One TRL note at the bottom, as on the other pages. No per-spec labels.
- **Precedents to cite in the "Based on" lines:** Intel 18A (PowerVia, RibbonFET, Omni MIM); Intel 14A (High-NA EUV, PowerDirect, RibbonFET 2); Intel 2D GAA (IEDM 2024); imec 2D complementary (2026); Qiu et al., Science 2018; Desai et al., Science 2016; AMD Piledriver (Cyclos clock mesh); AMD 3D V-Cache; TSMC SoIC; Foveros Direct; IGZO 2T0C (imec); OCTRAM (Kioxia).

## Gap list (V1 claims or sections V2 does not yet cover)

1. **V1 "+62% perf/mm² vs 14A", "−48% active power vs 14A", "+38% max clock headroom"** (node card): no V2 numbers yet. Open: keep or replace with roadmap-anchored values.
2. **V1 "peak 850 W/m·K" (GaNSi lateral spreading):** V2 composite route needs bonded diamond. The 850 figure is S in the ledger; page needs the composite wording.
3. **V1 "3× Si thermal" (GaNSi):** covered by the bonded-diamond spreader (3× Si, grounded route).
4. **V1 "near-zero tunnelling at sub-0.5nm":** reword to gate-dielectric tunnelling (ledger row 7). Covered in section 3 but the V2 line is not yet written.
5. **V1 "0.35V min operating; sub-threshold Vt control ±2mV":** the voltage is now 0.25 V (V2). Needs the page's leakage figure (not yet fixed).
6. **V1 "ASSI 2.0 — 0.4µm pitch hybrid bond":** covered; the 1 µm grounded step is in the docs only.
7. **V1 "Ruthenium local interconnect, MoSi² contact":** covered, with graphene added (V2).
8. **V1 "PowerVia 2.0 backside PDN + Hybrid Bonding":** covered.
9. **V1 "Tiles built on 04A: Compute, Kache Kore, iGPU, HNPU":** the V2 stack builds more tiles on 04A (E1080 logic split, Kache SRAM hot tier). Tile list needs an update (OPEN, see Kache location).
10. **V1 core specs (UHP/DP/SPE):** V2 per-core specs pending (coordinator's per-core work).
11. **V1 "10 GHz V8 burst":** Solar Eclipse feature only; the 04A page gives headroom.
12. **V1 Kache "40× AMD V-Cache", "192 MB", "over 4,000 MB":** recompute against the 128 MB (9950X3D) reference. Open.
13. **V1 GPU per-tile raster (5× RTX 5090) and four tiles (20× RTX 5090):** replace with V2 headlines. Open.
14. **V1 HNPU 256 TOPS, 32 MB:** V2 NPU numbers pending.
15. **V1 "world's most advanced mobile node" (GPU section):** framing line. Open (Q-F2).
16. **V1 "The most advanced transistor node Intel has ever mass-produced"** (node card): framing line. Open (Q-F1).
17. **V1 SKU references (X500, Core 500, Ultra 500):** the SKU pages carry the tile lists; V2 SKU threads still to start.
18. **04A-E vs 14A-E ancillary tiles:** open whether 04A-E replaces 14A-E for ancillary tiles.
19. **Thread Director across 04A and 06E (five classes):** cross-node, covered on the Thread Director page; 04A page refers to it.
20. **Photonic fabric numbers (448 Tbps, 0.08 pJ/bit, −70% latency):** Foveros 2.0 page, not the 04A page. Cross-reference only.

## Open numbers (to fix before writing)

- Logic density: 85× (X9) or 62× (roadmap-anchored).
- SRAM density: 12.3× (X9).
- Energy per operation: 0.08 (X9), relative 1.0×; 14A-E 2.75× (0.22); 06E 0.65× (0.052).
- Minimum voltage: 0.25 V (V2); leakage figure at that voltage: not yet fixed.
- Frame-Time Lanes leakage: 5% (iso-leakage) to 15% (3×) of core leakage; area +6%.
- Clock saving: 8–11% of core dynamic power (estimate, 6.5 GHz).
- Inter-tier heat channels: 3.9 C (CPU 2-tier), 1.5 C (E1080 2-tier), relative; absolute 2 kW numbers wait on the VC-fin dock re-run.
- Kache: 4 GB; 32× or 42× vs AMD V-Cache depending on the reference; 3–4× over all-SRAM stack.
- Core clocks: UHP 6.5 GHz max turbo (S); DP 5.2 GHz (V1, not re-derived).
- 04A-E: +5% over 04A (target).
- Omni MIM 2 density: not set (above 397 fF/µm² is the direction).

## Questions for the coordinator (naming and framing only)

- **Q-F1:** keep "the most advanced transistor node Intel has ever mass-produced" on the hero? It is a V1 framing claim that needs substantiation on the page.
- **Q-F2:** keep "world's most advanced mobile node" in the GPU section? Same issue.
- **Q-F3:** Kache location: 04A (V1 and the Oxide Gain-Cell Stack) or 06E SRAM tiers (X9 floorplan)? The page must name one.
- **Q-F4:** V1 "+62% perf/mm²" and similar 14A comparisons: keep as V2 numbers, or use the roadmap-anchored set?
