# Round 17: "Tiles of 2032", a speculative pass

This is research only, not V2. Every item is **proposed** and is beyond the current horizon on purpose. Francis decides. **G** marks grounded facts (shipped or published). **S** marks speculation, meaning what would have to come true.

**V1 grep first** (137 Eventide pages, scripts stripped). There are **zero hits** for: anneal, QRNG or quantum entropy, gas, VOC or odour, adiabatic or reversible, holograph, photonic or optical compute, compute-in-memory, neuromorphic or spiking. "Quantum" appears once, in "near-zero quantum tunneling" on Solar Eclipse, which is about the transistor. Two overlaps from round 1 are credited where they apply: C13 (photonic compute, a moonshot left unsized) and C10 (neuromorphic event vision).

Every tile below is designed as a **scalable core array**, per the "scalability through cores" principle, so the HWTD schedules it like any other core type.

---

## OX1. Lumen Core: a photonic tensor tile on FOveros 2.0 (extends C13)
- **What.** An array of photonic matrix-multiply cores: Mach-Zehnder or microring meshes with on-tile DACs and ADCs. It sits directly on FOveros 2.0's optical fabric, so activations arrive as light and never pass through SerDes. It runs fixed-weight, large-GEMV inference layers (LLM projection layers, vision backbones), while the HNPU keeps control flow and nonlinearities.
- **Precedent (G).** Lightmatter's photonic processor, published in *Nature* in April 2025, ran ResNet, BERT and Atari reinforcement-learning agents with accuracy near electronic hardware ([Physics World](https://physicsworld.com/a/photonic-computer-chips-perform-as-well-as-purely-electronic-counterparts-say-researchers/)). MIT's fully integrated photonic DNN processor (Dec 2024) did both linear and nonlinear layers on chip in under 0.5 ns ([MIT EECS](https://www.eecs.mit.edu/photonic-processor-could-enable-ultrafast-ai-computations-with-extreme-energy-efficiency/)). Lightmatter is already the NewGen photonic-fabric partner.
- **Why it belongs to Eventide.** Eventide is the only design in this set whose tile-to-tile fabric is already photonic. OX1 turns that fabric's light into arithmetic instead of only transport.
- **What must come true (S).**
  - About 8-bit effective precision held over temperature with closed-loop phase trim.
  - DAC and ADC energy below the optical MAC savings. At ~1 pJ per 8-bit conversion, a 256 × 256 mesh amortises one conversion over 256 MACs, about 4 fJ/MAC of overhead.
  - Thermal phase drift held in a laptop that ranges from 176 W to 2 kW. The dock's stable 37.5 °C vapor temperature helps.
- **Fit.** A 14A-E-class photonic layer on the I/O edge, beside the B6c photonic zone. It is Xeon and Core Ultra first.

## OX2. Stochastic Core: a room-temperature p-bit and thermodynamic annealer tile
- **What.** An array of probabilistic bits (p-bits) whose natural noise is the computation. It samples Ising and Boltzmann problems (scheduling, routing, combinatorial optimisation) and diffusion-style generative models. It is cryo-free. Cores can be tiled into one large coupled fabric over FOveros.
- **Precedent (G).**
  - Fujitsu Digital Annealer and Toshiba SQBM+ ship as quantum-inspired annealers on classical silicon.
  - Purdue's p-bit work (Camsari et al.).
  - Extropic's X0 test chip (Oct 2025) and its thermodynamic sampling unit roadmap ([Extropic](https://extropic.ai/writing/inside-x0-and-xtr-0)). Its 10,000× energy figure on generative benchmarks is a company claim, not independently confirmed.
- **Eventide hook.** The HWTD's own scheduling problem, millions of threads over five CPU architectures, is an annealing problem. A Stochastic Core could solve global placement offline, at millisecond scale, while the HWTD keeps its sub-100 ns decisions. That is a NewGen-native use, not only a datacentre one.
- **What must come true (S).**
  - p-bit coupling networks that scale to about 10⁶ spins at useful connectivity.
  - Noise sources calibrated across process corners.
  - Software that maps real problems to Ising form without losing the speed-up.
- **Fit.** 06E, an efficiency node at low switching energy. It is Xeon and Core Ultra first, with a small core array on Atom for on-device scheduling.

## OX3. Scent Core: an in-package chemical and gas sensing tile
- **What.** A MEMS metal-oxide and graphene-FET gas-sensor array, with heater drivers and readout, as a tiny tile on the package edge. A Ceraluminesium vent with a hydrophobic membrane couples it to the outside. The classification already exists in V1, because GNA 5.0 does "microwatt-class signal classification — telemetry, audio events, sensor streams". OX3 adds only the sensor array and its readout front end.
- **Uses.** Air quality (VOC, CO₂-equivalent), smoke and CO alarm in a laptop bag, and spoiled-food checks. Breath-analysis wellness is a stretch, and medical claims stay out.
- **Precedent (G).** Bosch BME688 is a 4-in-1 gas sensor with an AI gas-scanning mode on a 3 × 3 mm die ([Bosch Sensortec](https://www.bosch-sensortec.com/news/digital-nose-for-air-quality.html)). Sensirion SGP4x ships VOC and NOx indices.
- **What must come true (S).**
  - Heater pulses (BME688 class: tens of mW while heating) duty-cycled inside V1's Connected Standby budget.
  - Selectivity from array diversity plus GNA models.
  - A vent that keeps IP68 (B&O wH105 lineage) and Ceraluminesium's zero-damage drop spec.
- **Fit.** 14A-E (analog). Phones and laptops; it is the most product-visible item here.

## OX4. Quantum Trust Core: QRNG plus chip-scale QKD over the photonic dock link
- **What.** It has two parts:
  1. A **quantum random number generator** (photon shot-noise entropy) feeding Pluton 2.1 and EGP alongside RDRAND/RDSEED. This part is grounded.
  2. A **chip-scale QKD transmitter** on the FOveros 2.0 photonic I/O. Docks and Xeon racks on the NewGen photonic external link (C3) would exchange quantum-distributed keys, which then feed TME-MK and the round-10 storage keys. This part is speculative.
- **Precedent (G).** Samsung's Galaxy Quantum phones have carried an ID Quantique QRNG chip since 2020 ([quantum flagship news](https://qt.eu/news/2020/id-quantiques-quantum-entropy-source-implemented-in-samsungs-latest-5g-smartphone)). Toshiba and others have demonstrated chip-based QKD transmitters.
- **Why it pairs with C2.** Post-quantum crypto (C2) protects against future quantum attackers in software. OX4 adds physics-based entropy and keys. The two complement each other and neither replaces the other.
- **What must come true (S).**
  - Laptop-to-dock QKD distances are trivially short (cm to m), which is the easy case for QKD.
  - A QKD receiver lives in the dock or the server, not the laptop.
  - Certification of QRNG entropy sources (NIST SP 800-90B).
- **Fit.** QRNG is ~1 mm² of 14A-E inside the PSM, on every family. QKD sits on the photonic I/O, Xeon and docked laptops only.

## OX5. Ebb Core: an adiabatic, reversible-logic always-on tile
- **What.** Always-on logic (sensor hub, HWTD root watchdog, GNA control) built in adiabatic, reversible CMOS. A resonant LC "power-clock" recovers switching energy instead of dumping it as heat. It shares its resonator with the resonant clock mesh Francis already approved for 04A and 06E (node tech round, #4).
- **Precedent (G).** Vaire Computing's "Ice River" test chip (2025) recovered about 50 % of the energy in its resonator circuit ([IEEE Spectrum](https://spectrum.ieee.org/reversible-computing)). Adiabatic CMOS goes back decades (MIT, Frank et al.).
- **Why Eventide.** Atom's "Supersaver" floor is 0.05 W (V1). Always-on logic is where every recovered picojoule shows up directly as standby life. It pairs with 06E's Inversa NC transistor, and both serve Francis's "restore Dennard scaling" story.
- **What must come true (S).**
  - Resonator Q high enough on-package to recover more than 50 % at MHz always-on clocks.
  - Design tools for reversible logic; this is the biggest real gap.
  - Area overhead (dual-rail and retractile logic is ~2–3×) that is acceptable for small always-on blocks only.
- **Fit.** 06E, inside the LP Island and GNA always-on domains, on every family.

---

## Ranking (judgment, all speculative)
1. **OX4 QRNG part.** It is grounded today and cheap, so it could ship before 2032. The QKD part is the 2032 piece.
2. **OX3 Scent Core.** Most product-visible, with real sensors existing today. The vent and drop spec are the hard part.
3. **OX5 Ebb Core.** It is in line with approved resonant-clock tech; the design tools are the risk.
4. **OX1 Lumen Core.** Highest ceiling and most NewGen-native through the photonic fabric. Precision and drift are the risk.
5. **OX2 Stochastic Core.** Biggest claimed gains, least proven at scale.

**Honourable mention, not ranked.** A holographic CGH engine for future NewGen holographic displays (precedent: Stanford/NVIDIA neural holography). It is left out because NewGen has no holographic display product yet.
