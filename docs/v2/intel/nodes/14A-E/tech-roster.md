# Technology roster: Intel 14A-E

Product-voice technology roster. Real Intel technologies only. Each entry has one "Based on" line that names the precedent. No caveat words.

1. **PowerDirect backside power.** Power reaches each transistor from below the silicon, so the wiring above it carries signal and nothing else.
   Based on: PowerVia on Intel 18A, which cut worst-case dynamic droop about 10x.

2. **RibbonFET 2.** Four stacked nanosheets, each fully wrapped by its gate, for tighter control of every transistor.
   Based on: the RibbonFET gate-all-around family, first shipped on Intel 20A and Intel 18A.

3. **High-NA EUV lithography.** Intel's 14A family is the first to adopt High-NA EUV, the finer patterning step for the 14A generation.
   Based on: Intel's 14A process roadmap.

4. **Omni MIM capacitors.** Metal-insulator-metal capacitors at 397 fF/µm² for dense on-die decoupling.
   Based on: Intel 18A, same lineage.

5. **Design-rule compatibility.** Intel 18A-P is fully design-rule compatible with Intel 18A, so proven IP carries across without redesign.
   Based on: Intel VLSI 2026 announcement for 18A-P.

6. **Mature-node analog and PHY.** Analog and PHY blocks sit on a mature node, where their area barely changes between generations.
   Based on: analog scaling behaviour reported by Siemens EDA.

7. **Foveros Direct hybrid bonding.** Copper-to-copper die stacking at a pitch below 5 µm, with about 9x the die-to-die bandwidth density of the previous generation.
   Based on: Intel 18A-PT base die on Intel 3-T, first used in Clearwater Forest.

8. **14A performance per watt.** More than 15% performance per watt over Intel 18A.
   Based on: Intel's 14A disclosure at SPIE 2024.

9. **14A-E performance.** About 5% more performance than Intel 14A, on the same design rules.
   Based on: the same Intel 14A-E disclosure at SPIE 2024.

10. **Intel 18A density and power.** 1.3x the chip density of Intel 3, and 38% lower power at the same performance.
    Based on: Intel 18A published results.

11. **Intel 18A-P derivative.** 9% more performance at the same power, or 18% less power at the same performance.
    Based on: Intel 18A-P, in risk production since June 2026.

## Proposed additions (research round, Dec 15; awaiting Francis review)

Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now; his own decisions stand). Was: proposed. Not on any page. Each entry says what Intel published and where, so the line between Intel-stated and inherited is visible.

P1. **14A process status.** Intel 14A PDK 0.9 is silicon-validated and generally available. PDK 1.0 is due Q1 2027. Risk production for Intel products is H2 2027; high-volume manufacturing 2028. Based on: [Intel PDK 0.9 explainer, Nov 2026](https://www.intel.com/content/www/us/en/newsroom/news/intel-foundry/what-is-the-intel-14a-pdk-0-9-and-why-it-matters.html) and [Tom's Hardware, PDK 0.9](https://www.tomshardware.com/tech-industry/semiconductors/intel-14a-moves-closer-to-production-as-pdk-0-9-becomes-available-process-design-kit-gives-developers-important-production-milestone-ahead-of-1-0-in-2027).
    Conflict to record: [TweakTown](https://www.tweaktown.com/news/111778/intels-14a-node-will-enter-risk-production-in-2028-while-10a-and-7a-nodes-are-on-the-roadmap/index.html) headlines 14A risk production as 2028, and [TrendForce](https://www.trendforce.com/news/2025/04/30/news-intel-ramps-up-foundry-race-14a-risk-production-in-2027-18a-variants-drop-in-2026-and-2028/) says 2027. Intel's own Nov 2026 text says H2 2027.

P2. **Turbo Cells.** Standard cells for timing-critical paths, giving designers more room to trade performance against efficiency. Intel-stated. Based on: the Intel PDK 0.9 explainer above. Confirmed against the article body; the §2 entry stands.

P3. **Direct Connect 2025 14A figures.** 15–20% higher performance per watt than 18A; 1.3× chip density of 18A; 25–35% lower power than 18A. Intel-stated at Direct Connect 2025. Based on: [TweakTown, 14A](https://www.tweaktown.com/news/104895/intel-details-14a-node-2nd-gen-ribbonfet-15-20-perf-per-watt-increase-uses-high-na-euv/index.html). The roster's item 8 ("more than 15%") is consistent with this range.

P4. **14A-E figure.** About 5% more performance than 14A. Intel's own release was not located. Source: [Wccftech, 14A-E +5%](https://wccftech.com/intel-14a-process-node-15-percent-higher-performance-per-watt-14a-e-5-percent-boost/amp/), citing the Kelleher SPIE 2024 talk. Keep it attributed.

P5. **14A-P.** Intel says enhancements for 14A-E and 14A-P are planned after the initial node, and exact schedules are not known. Intel publishes no 14A-P figures. One line only, as a sibling variant.

P6. **18A analog and passive kit (inherited by the 14A family).** Omni MIM capacitors for power integrity. High-density MIM capacitors and varactors in a rich passive library. High-Q inductors enabled by thick backside metals. Electrostatic isolation for sensitive analog blocks, without deep N-well structures. Multi-Vt devices. Based on: [Intel Foundry ADG platform brief, Feb 2026](https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-02/intel-foundry-adg-platform-brief.pdf). Intel says 14A builds on the 18A architecture. The 14A-specific passive and device list is not published.

P7. **Direct RF converter figures (18A).** Sampling up to 60 GSps. Analog bandwidth 30 GHz. 70 dBc SFDR. Per-channel power from 5 W to 1 W, which Intel calls an expectation. Based on: the same ADG platform brief. Mark as 18A, not 14A.

P8. **PHY and SerDes on the 18A family.** 224G long-reach SerDes (for UALink and Ultra Ethernet). 112G extended long-reach SerDes. 64G multi-protocol PHY (PCIe 6.0, CXL 3.0, 56G Ethernet). 10G multi-protocol PHY (PCIe 3.0, DisplayPort, Ethernet). DDR5 at 12.8G with MRDIMM Gen2. LPDDR5X at 8533 Mbps. UCIe 1.1 at 48G (UCIe 1.0 at 16G). eUSB2 v2.0. MIPI SoundWire I3S. Based on: [Cadence, 18A and 18A-P IP, Apr 2025](https://www.businesswire.com/news/home/20250429446890/en/Cadence-Expands-Design-IP-Portfolio-Optimized-for-Intel-18A-and-Intel-18A-P-Technologies-Advancing-AI-HPC-and-Mobility-Applications). These are IP for 18A and 18A-P, not 14A.

**Not published by Intel, for 14A or 14A-E (proposal space only):** thick-oxide high-voltage I/O, ESD protection, SerDes-optimised devices, precision analog, OTP and eFuse, 14A RF passives and high-Q values, PLL, ADC and bandgap IP. For the Killer, display, Klangkerne, I/O and PSM tiles, these need either a design proposal from NewGen or a reference to the 18A family, labelled as such. Nothing in this list should go on a page as Intel's.

## Inherited baseline: 18A analog kit carried into 14A-E (proposed)

Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now). Was: proposed, awaiting Francis. Each line says where the item comes from. The ADG brief names the analog and passive items; Cadence's list names the IP. The IP items are not from the ADG brief.

Analog and passive kit, based on 18A ADG (Intel Foundry ADG platform brief, Feb 2026):
- Omni MIM capacitors for power integrity on high-frequency decoupling. Hosted on: all 14A-E tiles, mainly I/O, Display, PSM.
- High-density MIM capacitors and varactors from the rich passive library. Hosted on: Killer S1, Klangkerne, GNA.
- High-Q inductors on thick backside metals, with low-resistivity routes for RF integrity. Hosted on: Killer S1 (Wi-Fi and Bluetooth front end), Klangkerne.
- Electrostatic isolation for sensitive analog blocks, without deep N-well structures. Hosted on: Klangkerne, GNA, the memory controller PHY.
- Multi-Vt devices for energy-efficient designs. Hosted on: all 14A-E tiles.
- Direct RF converter, based on 18A ADG: sampling up to 60 GSps, analog bandwidth 30 GHz, 70 dBc SFDR. Per-channel power from 5 W to 1 W is Intel's stated expectation. Hosted on: Killer S1 (RF path) if a converter is used there; otherwise not hosted on 14A-E.

PHY and SerDes, based on Cadence's 18A and 18A-P IP list (Apr 2025), not on the ADG brief:
- 224G long-reach SerDes, for UALink and Ultra Ethernet. Hosted on: I/O (TB6 and PCIe 6.0 lineage). Note the 224G part is on 18A-P-era IP; the I/O tile's use needs a design decision.
- 112G extended long-reach SerDes. Hosted on: I/O.
- 64G multi-protocol PHY for PCIe 6.0, CXL 3.0 and 56G Ethernet. Hosted on: I/O.
- 10G multi-protocol PHY for PCIe 3.0, DisplayPort and Ethernet. Hosted on: Display, I/O (2.5GbE).
- DDR5 at 12.8G with MRDIMM Gen2. Hosted on: memory controller (DDR5 path).
- LPDDR5X at 8533 Mbps. Hosted on: memory controller (LPDDR path).
- UCIe 1.1 at 48G (UCIe 1.0 at 16G). Hosted on: Klangkerne and PSM interconnect to the photonic base.
- eUSB2 v2.0 and MIPI SoundWire I3S. Hosted on: Klangkerne (audio) and GNA.

## Proposed items beyond the inherited kit (NewGen, hosted tiles)

**Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now; his own decisions stand).** Kept for the record.

These are not published by Intel for 14A or 14A-E. Each is a proposal in product voice for the hosted tile, to be reviewed before use.

- **Thick-oxide high-voltage I/O.** I/O tile: external port drivers that tolerate the higher voltages of Thunderbolt 6, USB4 and the 2.5GbE PHY. Proposed for the I/O tile only.
- **ESD protection.** Every external pad on I/O, Display, Killer S1 and PSM, sized to the pad class. Proposed.
- **OTP and eFuse.** PSM tile: one-time-programmable keys and trim bits for the Eventide Guardian Protocol root of trust, and fuses for per-part calibration. Proposed.
- **PLL.** Klangkerne (audio clocking), Display (pixel clocks), memory controller (ZAM reference clock). Proposed.
- **ADC.** GNA (microphone and sensor sampling), Klangkerne (audio capture). Proposed.
- **Bandgap reference.** Every analog tile, with a shared low-noise reference for the memory controller PHY. Proposed.

## Risk-production date (Intel-stated)

Intel's Nov 2026 text puts 14A risk production for Intel products in H2 2027, and TrendForce's 2027 matches it. The TweakTown 2028 headline is a press variant and is not used on any page.

## V1 claims carried verbatim (Eventide hub and tile pages)

Quoted as written on V1. The tile mapping is ours where V1 gives none.

- "Extended Mature Node": hub 14A-E card title, "Intel 14A-E Extended Mature Node".
- "Battle-proven 14A for cost-optimal, reliable ancillary tiles": hub 14A-E card.
- "Process generation: 14A architecture, extended yield variant (14A-E)": hub 14A-E card.
- "Extension differences: Wider design rules for higher yield; SRAMs optimized for density": hub 14A-E card.
- "Cost role: Most cost-efficient node on package; reduces BOM on non-critical tiles": hub 14A-E card.
- Stat cells on the hub 14A-E card: "Mature", "High-yield baseline", ">98% Tile yield rate", "Min BOM contribution".
- "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic": hub 14A-E card. IPU moves to 06E (Francis, card, Dec 15). Thread Director also moves to 06E.
- "vPro/Pluton" maps to the PSM tile. Pluton 2.1 and EGP both stay (V1 kept).
- "SmartSound" maps to the Klangkerne audio engine (our mapping; V1 lists both on the same tile list).
- "Wake-on-Voice" maps to GNA 5.0 ("always-on speech recognition ... wake-word detection", GNA card).

Added by the V1 audit (Dec 18; see `V1-AUDIT.md`). Verbatim, with the page:

- "RibbonFET generation" / "3rd-gen RibbonFET with Backside Power Delivery": hub 14A-E card. Superseded: "RibbonFET 2" (README §17, Francis, Dec 16 02:31 PH). 04A carries "RibbonFET 3".
- "14A-E process node for minimum leakage power and always-on viability"; "Intel 14A-E (enhanced for minimum leakage)": Tile/GNA.
- "fabricated on Intel’s 14A-E efficiency process node"; "14A-E offers substantially lower leakage current and lower power per transistor, the right optimisation for silicon that runs continuously managing memory traffic.": Tile/ZAM (memory controller tile).
- "It handles all routine decode (streaming, video calls, background capture review) with the most power-efficient silicon in the package.": Tile/MFX.
- "Process" / "Intel 14A-E · ~4 mm²": hub 2DKR card; "Die area" / "~4 mm² (Intel 14A-E)": GPU/2DKanvas. V1 figure stands; the floorplan's 9.6 and 10.8 mm² are not Francis decisions.
- "An 18 mm² Klangkerne base die on Intel 14A-E, and a 7.2 mm² SoRT ray-tracing die on Intel 04A, joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch. Total height added to the package: thirty-eight microns."; "Foveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch."; "18 mm² · Intel 14A-E 2.1B transistors": Tile/Klangkerne. V1's 0.4 µm is the Eventide bond pitch; roster item 7 is Intel's real Foveros Direct figure.
- "Sits in a cluster of independent 06E/14A-E tiles (Arc Druid, BionzXR, LPNPU) that power up and down together but are physically separate dies.": tile-catalog.js, LP Island entry.
- 14A as the baseline that 04A and 06E are measured against: "+62%" / "Perf/mm² vs 14A" and "−48%" / "Active power vs 14A" (hub 04A card); "+54%" / "PPW vs Intel 14A", "−61%" / "Idle leakage vs 14A", "+22% IPC uplift vs 14A at same frequency" (hub 06E card); "This improvement comes entirely from 06E’s superior transistor characteristics: lower interconnect resistance, tighter gate control, and reduced parasitic capacitance." (CPU/Darkmont).

## 2028 standards baseline (decided: Francis, decision card, Dec 16)

Status: decided. These are the standards the 14A-E analog, RF and PHY tiles meet by 2028. Each line says what was checked and where.

S1. **Wi-Fi 8 (IEEE 802.11bn).** Reliability-first successor to Wi-Fi 7. Same 2.4, 5 and 6 GHz bands. Theoretical maximum about 23 Gbps, the same as Wi-Fi 7; 320 MHz channels, 4096-QAM, up to 8 spatial streams. Targets over Wi-Fi 7: 25% more throughput at a given SINR, 25% lower 95th-percentile latency, 25% lower MPDU loss. Hosted on: Killer S1 (RF front end and PHY). Status: final IEEE approval expected May 2028 (Qualcomm); Wi-Fi Alliance certification program launches at CES 2028 (January 2028). Based on: [Wi-Fi NOW, Wi-Fi 8 certification scheduled for January 2028](https://wifinowglobal.com/news-blog/wi-fi-8-standard-on-track-for-completion-in-1h2028-with-certification-scheduled-for-january-2028/) and [Wi-Fi 8 (IEEE 802.11bn), Wikipedia](https://en.wikipedia.org/wiki/Wi-Fi_8) for the feature list.

S2. **TPM 2.0 library specification v1.85 (post-quantum).** Published Mar 22, 2026. Adds ML-KEM (NIST-standardised) for the Endorsement Key and ML-DSA for Attestation Keys. Also adds Curve25519 and Curve448 for ISO 15118 compatibility. Hosted on: PSM (root of trust and attestation). Based on: [TCG, PQC measures in TPM 2.0](https://www.trustedcomputinggroup.org/news/new-computing-specification-implements-pqc-measures-to-protect-users-from-quantum-attacks). The source gives no key sizes or performance figures; those are design figures.

S3. **CNSA 2.0 (NSA Commercial National Security Algorithm Suite).** Quantum-resistant algorithm requirements with dated migration milestones. Hosted on: PSM. Status: the primary NSA text has not been read yet. No dates or algorithm list go on a page until it is.

S4. **10GbE on the I/O tile** (V1 has 2.5GbE). Realtek RTL8127: 1.95 W, per [Guru3D](https://www.guru3d.com/story/realtek-10gbe-pcie-network-card-consumes-just-195w-power/), with no test conditions stated. PCIe 4.0 host interface. Realtek has not published pricing.

S5. **6G-ready RF front end.** Product-voice wording on the Killer S1 RF path. No 6G specification is claimed.

S6. **HDMI 2.2.** Already on the Display tile (V1). No change.

## Killer S1 transmit path (decided: Francis, decision card, Dec 16)

T1. **Doherty + DPD power amplifier.** The Killer S1 transmit chain uses a Doherty amplifier with digital predistortion (DPD). The Doherty stage keeps efficiency high at back-off power, and DPD corrects the linearity it gives up. This is how the V1 "+25% TX Power Boost: Legitimate power amplification" is delivered efficiently. It is not a replacement for that boost. Lineage: Intel × OPPO Semiconductor (Killer S1). Based on: phone-class Doherty and DPD practice, [Doherty amplifier overview (5G Technology World)](https://www.5gtechnologyworld.com/how-doherty-amplifiers-improve-pa-efficiency/).

T2. **Array-gain uplink power mode.** Cross-chip uplink beamforming across the two S1 chips, using all 8 chains, so the same uplink rate needs less transmit power. Overnight simulation (coordinator): 5 Gbps upload at 17 dBm on 8 chains draws about 3.4 W with a plain PA, about 0.8 W with array gain, and about 0.55 W with array gain plus Doherty and DPD. V1's 0.8–1.2 W envelope holds. The simulation figures are internal estimates, not measured.

Tile: Killer S1 (14A-E). Intel-stated: no. Both entries are NewGen design choices on the Intel 14A-E RF and PHY kit.


## On-package regulation (proposed, Dec 16 sweep; internal)

**Status: REJECTED (Francis, Dec 18: all V2 proposals rejected for now; his own decisions stand).** Kept for the record. The regulators themselves stay: Francis decided them on cards (Dec 16, 19:33 and 19:46 PH; see REPLACEABLE-EDGE-TILES.md).

P-R1. **Integrated voltage regulation.** Based on: [Intel foundry power delivery white paper, Aug 2026](https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-08/foundry-power-delivery-white-paper.pdf), C2VR figures: over 90% efficiency, 10 A/mm², input up to 2.4 V, thinned under 100 µm. Node not stated in the paper. Footnote disagreement: the footnote cites 12.7 W/mm² and 92% peak efficiency from a 2024 IEEE paper, which does not match the body text. Use the body figures only, and do not claim a 14A-E application without a source.
