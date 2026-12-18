# Intel 04A: technology roster

The 04A node is built from thirty named technologies. Each entry gives what it does, the physical idea behind it, and, where one exists, the work it is based on.

## Transistors and devices

**1. GaNSi gate and substrate.** A gallium-nitride device layer bonded to a diamond spreader (item 23) forms the GaNSi composite. The composite carries heat laterally about three times as well as silicon. Based on GaN-on-diamond bonding and GaN device work.

**2. Four-stack gate-all-around nanosheets.** Four stacked nanosheets, fully gated, give more channel width per footprint at the same gate control. Based on RibbonFET 2 on 14A and RibbonFET on 18A.

**3. RibbonFET 3 (2D CFET).** n-type and p-type transistors stacked in one footprint, with MoS₂ n-channels over WSe₂ p-channels. Stacking doubles cell density, and atom-thin channels keep gate control at lengths where silicon fails. Based on Intel's 2D gate-all-around work (IEDM 2024, 30 nm gate), imec's complementary 2D transistors on 300 mm (2026, 28 nm channels), and silicon CFET demonstrations from Intel, Samsung and TSMC. Gate lengths below 10 nm follow the physics of a 1 nm carbon-nanotube-gated MoS₂ transistor (Desai et al., Science 2016).

**4. Native monolithic two-tier logic.** A second logic device layer is built on the first, and the upper layer is processed under 525 °C so the lower layer is unaffected. Based on imec and Soitec sequential top-device work: Ion 220 µA/µm, subthreshold swing 72 mV/dec, and 10-year NBTI/PBTI at 125 °C. Doubles devices per footprint.

**5. 2D channels on the Low Power Island.** Atom-thin semiconductor channels on the 06E low-power island cut off-state leakage, because the band gap suppresses it. Based on complementary MoS₂/WSe₂ results (imec, ASML and TSMC, 2026).

**6. Near-threshold operation at 0.25 V.** Sub-threshold threshold-voltage control of ±2 mV lets logic run at 0.25 V. Energy per switch falls with V², so at 0.25 V it is 0.15× the energy of 0.65 V. Based on near-threshold logic research and SRAM assist in production.

**7. Shared-gate vertical wire.** In a two-tier stack, one gate runs through to the other tier as a local vertical wire. This removes a routing layer per tier and shortens the path between tiers, freeing routing for density. Stacked tiers share the gate and this vertical wire, so the two-tier cell needs no separate contact layer.

**8. Valley-logic channel.** A logic bit is stored in the valley index of a MoS₂ channel, so one device carries state that a conventional device spends two transistors on. Based on valley-physics device research.

## Power and signal

**9. PowerVia 2.0 backside power delivery.** Power enters from the back of the wafer, which removes the IR drop of the front-side network and frees the front layers for signal. Based on PowerVia on Intel 18A, which cut worst-case droop by about 10×, and TSMC A16 Super Power Rail.

**10. PowerDirect 2.** The direct source-drain variant of PowerVia 2.0. Power reaches source and drain from below, so the front layers carry signal only. Based on PowerDirect on 14A.

**11. Backside signal routing.** A second routing layer under the transistors gives signal wires a path that does not compete with the front stack. Cell height falls by 1.1 to 1.25 times as a result.

**12. Photonic clock spine.** The clock travels as light through silicon nitride waveguides on the die, with no skew from wire RC. Built on the photonic layer of FOveros 2.0. Based on silicon nitride waveguides in photonic research.

## Interconnect and patterning

**13. Ruthenium local interconnect.** Ruthenium at M0 and in the local wiring keeps resistance low in narrow lines, because it scatters electrons less than copper at these widths. Based on imec ruthenium lines at 16 nm pitch, 656 Ω/µm.

**14. MoSi₂ contact.** A silicide contact with a low barrier between metal and channel. Named in the 04A specification.

**15. Intercalated graphene interconnect.** Graphene conducts along its plane with little scattering, and intercalation keeps its layers apart in narrow lines.

**16. Self-sealing gallium plug.** Gallium-alloy plugs flow into the voids that electromigration creates under current, and seal them. Based on liquid-metal interconnect research.

**17. High-NA EUV patterning.** A high-NA exposure prints tight pitch in one pass, which is the basis for the two-tier cell. Based on the EXE:5200B scanner installed for 14A in December 2025.

**18. Hyper-NA EUV patterning.** The next scanner generation, for pitch finer than high-NA allows.

**19. Omni MIM 2.** Metal-insulator-metal decoupling with higher capacitance per area than Omni MIM on 18A (397 fF/µm²). Based on Omni MIM on 18A.

## Stacking, packaging and memory

**20. ASSI 2.0 hybrid bonding at 0.4 µm.** Die-to-die bonding at a 0.4 µm pad pitch, about six times the connections per area of 1 µm. Based on Foveros Direct and CEA-Leti 1 µm die-to-wafer bonding.

**21. Stacked SRAM on the 06E base.** SRAM sits on a mature-node base die and is hybrid-bonded under the 04A logic. Based on AMD 3D V-Cache, TSMC SoIC and Foveros Direct. The 04A logic die carries no SRAM.

**22. Oxide Gain-Cell Stack (Kache Kore tiers).** One SRAM hot tier, with IGZO 2T0C gain-cell tiers above it in the back-end. Retention lasts seconds, so refresh is rare, and hot lines promote into the SRAM tier. Delivers about 3–4 times the capacity of an all-SRAM stack. Based on imec's IGZO 2T0C and Kioxia's OCTRAM.

**23. Bonded diamond spreader.** A polycrystalline diamond wafer is bonded to the device layer, and it spreads heat sideways at 1,500 to 2,000 W/m·K. Based on GaN-on-diamond bonding. The bond resistance sets the composite's effective conductivity.

**24. Microfluidic cooling inside the logic tiers.** Coolant channels in the logic tier pull heat directly from the transistors, so stacked tiers are not limited by heat flow through the stack. Based on in-chip microfluidic cooling demonstrated in logic dies.

## Performance

**25. Turbo Cells 2 with V8 HyperBOOST.** Peak frequency inside the thermal budget. Cores fire in offset octet bursts, so each burst runs at peak clock and the average stays within budget. Based on the Turbo Cells approach on 14A.

**26. Solar Eclipse clock route.** Backside power, two-tier short wires and top-bin parts take the Ultra High Performance core to 6.5 GHz max turbo. Lower IR droop from the backside keeps the high-frequency path stable.

## Family and design rules

**27. 04A-P.** A derivative on the same design rules, so IP is reused without redesign. Based on 18A-P, which is design-rule compatible with 18A.

**28. 04A-E.** An extended yield variant of 04A, with wider design rules for yield and denser SRAM, for the ancillary tiles. Based on 14A-E, which adds about 5% over 14A.

**29. Analog and PHY on mature nodes.** Analog circuits and PHY stay on 14A-E and 06E. 04A carries digital logic only, so its area goes to logic. Based on analog scaling practice.

**30. Per-sheet work-function tuning.** Each of the four nanosheets receives its own gate metal stack, so the lower sheets run as a low-threshold device and the upper sheets as a high-threshold device within one footprint. Based on multi-threshold metal-gate work on FinFET and nanosheet nodes.

**31. Per-tier power gating.** Each tier of the monolithic stack has its own power gate, so an upper tier can sleep while the lower tier keeps running. Based on power-island gating in the 06E design.

**32. Dirac-Source Injection.** The source is a graphene contact whose Dirac electrons enter the channel above a sharp energy cutoff, so the current turns on more steeply than thermal carriers allow. The switch needs about 40 mV of gate voltage per decade of current, against 60 mV for a conventional transistor. The threshold voltage can then sit about 0.1 V lower at the same off-state leakage, which brings voltage scaling back to the low-voltage floor of 0.25 V. Based on Dirac-source field-effect transistors (Qiu et al., *Science*, 2018), which reached an average of 40 mV/dec over four decades with a graphene source on a carbon-nanotube channel. This source is built for the 2D channels of RibbonFET 3.

**33. Frame-Time Lanes.** Dirac-source cells placed only on the P-core critical paths, so game main-thread and draw-call work reaches 6.5 GHz without raising the leakage of the whole core. The lane cells add about 6% to core logic area, and their leakage is about 5–15% of core leakage. Based on steep-slope Dirac-source switching (Qiu et al., *Science*, 2018).

**34. Inter-Tier Heat Channels.** Thermal channels run through the monolithic tier stack, carrying heat from the upper tier to the lower tier and the cold plate. Diamond thermal vias at 10–20% fill keep the tier bond near the thermal conductivity of its base layer. Based on CVD diamond thermal vias and carbon-nanotube pillar heat pipes.

**35. Recovered-Energy Clock Mesh.** A resonant global clock network recovers the energy of each clock transition in an LC tank, so the clock tree at 6.5 GHz draws less power. The mesh cuts clock-tree power by about a quarter, which is about 8–11% of core dynamic power. Based on the Cyclos resonant clock mesh in AMD Piledriver, which cut clock-distribution power by 24%.

**36. CVD diamond carrier under the backside power network.** A chemical-vapour-deposited diamond layer sits beneath the backside power network and spreads heat sideways before it reaches the cold plate. Heat from a Solar Eclipse core, which is about 0.84 mm² at 10–25 W/mm², spreads in silicon with a rise of about 51 K, and in the diamond carrier with a rise of about 4 K. The carrier joins the inter-tier heat channels (item 34). Based on diamond heat spreaders on GaN RF chips.

**37. Antimony semimetal contacts with a contact gate.** Sb(01-12) contacts on monolayer MoS₂ sit on the 2D channels. A buried gate under each contact, fed from the backside power network, sets the carrier density in the contact region. At about 1 V it supplies the density the lowest published contact resistance needs, about 42 Ω·µm. Based on Li et al., Nature 2023, which reports 42 Ω·µm for Sb(01-12) on MoS₂ with back-gate doping.

**38. Three-sheet 2D stack.** Three monolayer 2D sheets stack in each device, sharing one contact, for about 2.5 times the drive per footprint of a single sheet. The sheets stack in z, so the cell track height does not change. Based on single-sheet gate-all-around MoS₂ nanosheet nFETs (TSMC, IEDM 2022) and four-ribbon Si nanosheet practice.

**39. 04A Vmin Ladder.** Each logic island steps its supply floor through 0.25, 0.30 and 0.35 V. The 0.25 V floor is a supporting detail under the hero line (Dec 16 ruling, see DECISION.md). Shared Island Sense Mesh sensors, which also feed Hardware Thread Director telemetry, choose the step for each island. The same ladder runs on 06E, where hot assist-cell arrays step through 0.20, 0.25 and 0.30 V (see the 06E roster).

**40. Dual-threshold flavours with a dynamic back gate.** Each device runs in one of two threshold flavours. A low-threshold flavour drives hot and critical paths. A high-threshold flavour holds leakage near 1 pA/µm on leakage-critical logic. A gate under each 2D channel, built in the backside layers, moves the threshold in real time: it drives the low-threshold flavour when active and raises the threshold when idle. Hardware Thread Director steers the bias per island through the shared Island Sense Mesh. Based on back-gated 2D transistor practice; the back-gate swing needs a measured quantum-capacitance source before it is final.

**41. On-package regulator per island.** A regulator sits directly under each logic island and converts a higher-voltage, low-current input rail to the island's supply. Power distribution then runs only from regulator to island, which keeps the droop path short. Thick backside rails stay as margin. Based on the Intel foundry power-delivery white paper (Aug 2026) for regulator figures; regulator placement and build are owned by the 14A-E thread.


## V1 technologies carried (Dec 18 audit, V1-AUDIT.md)

These V1 lines were missing from the roster. Each is quoted from the V1 page named.

**42. Near-zero tunnelling.** "near-zero tunnelling at sub-0.5nm" (Eventide hub, 04A card). Solar Eclipse gives it as "near-zero quantum tunneling at sub-0.5nm gate lengths".

**43. GaNSi lateral thermal spreading, peak 850 W/m·K.** "GaNSi substrate lateral thermal spreading; peak 850 W/m·K" (Eventide hub). Also "04A substrate achieves 850 W/m·K lateral thermal spreading" (XCD-LED). It is reached through the bonded diamond spreader (#23).

**44. Node figures against 14A.** "+62% Perf/mm² vs 14A", "−48% Active power vs 14A", "+38% Max clock headroom" (Eventide hub, 04A card). Solar Eclipse repeats "Perf / mm² on 04A +62%" and "Active power reduction −48%".

**45. Quiet power delivery.** PowerVia 2.0 removes "the IR drop and inductive noise that historically constrain high-frequency designs" (Solar Eclipse).

**46. Sub-nanosecond clock and power gating.** "The Intel 04A node's clockgate and powergate capability, operating at under 1 ns transition time, enables per-core power states" (Venusmont).

**47. Thermal foundation for V8 HyperBOOST.** The thermal properties of "Intel 04A's GaNSi gate material" make Solar Eclipse's frequency targets achievable (Solar Eclipse). "the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island" (Lunar Eclipse).

**48. Upper metal pitch shared with 06E.** "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic." (Druid).

**49. Density record.** "Highest transistor density ever achieved in volume silicon manufacturing." (ILCE-0).

**50. Where 04A is used (V1).** Eventide: "Compute, Kache Kore™, iGPU (Arc E1080), HNPU" (hub), the 7.2 mm² SoRT die stacked on Klangkerne by ASSI 2.0 at 0.4 µm (Klangkerne, Sonoral), and Thread Director (Technology/ThreadDirector). Atom carries none: "Atom carries no 04A silicon — efficiency-first 06E only" (SKU generator). Beyond Eventide: the KUROCOAT shutter texture, "Lithographically defined at Intel 04A … Feature pitch tuned below 380nm" (XCD-LED), and the B&O wH105 "Perf DSP node Intel 04A". V2 moves Thread Director to 06E and Kache Kore to stacked SRAM and gain-cell tiers (#21, #22). See V1-AUDIT.md section G for the open conflicts.
