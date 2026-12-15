# Round 17: "Tiles of 2032", a speculative pass

This is research only, not V2. Every item is **proposed** and is beyond the current horizon on purpose. Francis decides. **G** marks grounded facts (shipped or published). **S** marks speculation, meaning what would have to come true.

**V1 grep first** (137 Eventide pages, scripts stripped). There are **zero hits** for: anneal, QRNG or quantum entropy, gas, VOC or odour, adiabatic or reversible, holograph, photonic or optical compute, compute-in-memory, neuromorphic or spiking. "Quantum" appears once, in "near-zero quantum tunneling" on Solar Eclipse, which is about the transistor. Two overlaps from round 1 are credited where they apply: C13 (photonic compute, a moonshot left unsized) and C10 (neuromorphic event vision).

**Re-scope after the coordinator checked approved V2 decisions (v2-docs, read-only).** OX2, OX4 and OX5 are now **extensions of decisions Francis already kept**, not new cores. The sources are the Elementalist V2 `quantum-inspired.md` (p-bit blocks, an Ising annealing solver, and randomness split by purpose) and the 04A **Recovered-Energy Clock Mesh** (roster 35). V1 itself has Intel Secure Key (RDRAND/RDSEED) on every SKU and a **resonant clock mesh on Lunar Eclipse**; my first grep missed it because it searched for "adiabatic" and "reversible".

Every tile below is designed as a **scalable core array**, per the "scalability through cores" principle, so the HWTD schedules it like any other core type.

---

## OX1. Lumen Core: a photonic tensor tile on FOveros 2.0 (extends C13)
- **What.** An array of photonic matrix-multiply cores: Mach-Zehnder or microring meshes with on-tile DACs and ADCs. It sits directly on FOveros 2.0's optical fabric, so activations arrive as light and never pass through SerDes. It runs fixed-weight, large-GEMV inference layers (LLM projection layers, vision backbones), while the HNPU keeps control flow and nonlinearities.
- **Precedent (G).** Lightmatter's photonic processor, published in *Nature* in April 2025, ran ResNet, BERT and Atari reinforcement-learning agents with accuracy near electronic hardware ([Physics World](https://physicsworld.com/a/photonic-computer-chips-perform-as-well-as-purely-electronic-counterparts-say-researchers/)). MIT's fully integrated photonic DNN processor (Dec 2024) did both linear and nonlinear layers on chip in under 0.5 ns ([MIT EECS](https://www.eecs.mit.edu/photonic-processor-could-enable-ultrafast-ai-computations-with-extreme-energy-efficiency/)). Lightmatter is already the NewGen photonic-fabric partner. The Elementalist V2 doc `ai-pf-target.md` lists "Photonic matrix multiply (Lightmatter)" as a "speculative moonshot, not proposed". OX1 is that moonshot placed as a package tile, not inside Xe5.
- **Why it belongs to Eventide.** Eventide is the only design in this set whose tile-to-tile fabric is already photonic. OX1 turns that fabric's light into arithmetic instead of only transport.
- **What must come true (S).**
  - About 8-bit effective precision held over temperature with closed-loop phase trim.
  - DAC and ADC energy below the optical MAC savings. At ~1 pJ per 8-bit conversion, a 256 × 256 mesh amortises one conversion over 256 MACs, about 4 fJ/MAC of overhead.
  - Thermal phase drift held in a laptop that ranges from 176 W to 2 kW. The dock's stable 37.5 °C vapor temperature helps.
- **Fit.** A 14A-E-class photonic layer on the I/O edge, beside the B6c photonic zone. It is Xeon and Core Ultra first.

## OX2. Stochastic fabric: scaling the kept Elementalist p-bit and annealing blocks to package level (extension, not a new core)
- **Already kept (Francis, Elementalist V2).**
  - Distributed p-bit sampling blocks in every Xe5 core, in the SoRT die and in the HNPU.
  - A simulated-bifurcation Ising solver for BVH treelet order, cross-tile placement and MoE expert balancing.
- **The extension, for 2032 (S).** Couple those distributed p-bit blocks over FOveros 2.0 into **one package-wide sampling fabric**. Small problems stay local. Large Ising and Boltzmann problems span every block, using the photonic links as the coupling network. The HWTD's global thread placement becomes one more client of the solver Francis already kept, so no separate annealer tile is needed.
- **Precedent (G).** Fujitsu Digital Annealer, Toshiba SQBM+, Purdue p-computers, Extropic X0 (Oct 2025). The "~10,000×" figure is simulated, as `quantum-inspired.md` already says.
- **What must come true (S).**
  - Coupling latency over FOveros short enough, relative to the p-bit flip time, that the distributed blocks behave as one fabric. Asynchronous p-bit networks tolerate some delay, but how much at package scale is untested.
  - Problem mapping to Ising form without losing the speed-up.

## OX3. Scent Core: an in-package chemical and gas sensing tile (the one genuinely new tile)
- **What.** A MEMS metal-oxide and graphene-FET gas-sensor array, with heater drivers and readout, as a tiny tile on the package edge. A Ceraluminesium vent with a hydrophobic membrane couples it to the outside. The classification already exists in V1, because GNA 5.0 does "microwatt-class signal classification — telemetry, audio events, sensor streams". OX3 adds only the sensor array and its readout front end.
- **Uses.** Air quality (VOC, CO₂-equivalent), smoke and CO alarm in a laptop bag, and spoiled-food checks. Breath-analysis wellness is a stretch, and medical claims stay out.
- **Precedent (G).** Bosch BME688 is a 4-in-1 gas sensor with an AI gas-scanning mode on a 3 × 3 mm die ([Bosch Sensortec](https://www.bosch-sensortec.com/news/digital-nose-for-air-quality.html)). Sensirion SGP4x ships VOC and NOx indices.
- **Numbers (`ox_model.py`, BME688 datasheet at 1.8 V).** In ULP mode (90 µA) the array draws 0.16 mW. That is 1.6 % of the ~10 mW phone standby budget (PH1), or 0.02 % of an 18.5 Wh pack per day, so it can stay always-on. An alarm mode at LP (0.9 mA) draws 1.6 mW, about 16 % of PH1. Standard scan (7.1 mW) and continuous mode (21.6 mW) run only on demand or on the charger.
- **What must come true (S).**
  - Heater pulses duty-cycled as above.
  - Selectivity from array diversity plus GNA models.
  - A vent that keeps IP68 (B&O wH105 lineage) and Ceraluminesium's zero-damage drop spec.
- **Fit.** 14A-E (analog). Phones and laptops; it is the most product-visible item here.

## OX4. Quantum entropy upgrade to the kept TRNG split, plus chip-scale QKD (extension)
- **Already kept (Francis, Elementalist V2).** "Certified crypto TRNG + DRBG per CPU cluster and in the security tile, never shared across security domains (CrossTalk CVE-2020-0543 lesson)". V1 adds Intel Secure Key (RDRAND/RDSEED) on every SKU.
- **The upgrade (G for the QRNG, S for integration).** Each security domain's TRNG gains a **quantum (photon shot-noise) entropy source as its certified seed**. The per-domain split stays exactly as kept, with one QRNG instance per domain, so nothing is shared across domains. The DRBGs still serve the throughput.
- **QKD, the 2032 part (S).** A chip-scale QKD transmitter on the FOveros 2.0 photonic I/O. Docks and Xeon racks on the photonic external link (C3) exchange quantum-distributed keys that feed TME-MK and the round-10 storage keys. The receiver lives in the dock or server. Laptop-to-dock distances are cm to m, which is the easy case for QKD.
- **Precedent (G).**
  - Samsung Galaxy Quantum phones have carried an ID Quantique QRNG since 2020 ([quantum flagship news](https://qt.eu/news/2020/id-quantiques-quantum-entropy-source-implemented-in-samsungs-latest-5g-smartphone)).
  - IDQ's discrete chips: IDQ250C2 at 250 kbps entropy, 15 mW and 2.5 × 2.5 mm; IDQ20MC1 at 19.64 Mbps and 75.9 mW ([IDQ chip specs](https://cdn-adepci1.actonsoftware.com/acton/cdna/11868/f-05dc849b-f755-43f7-aa3a-bf9e8015fd3f/1/2/Quantis%20QRNG%20Chips_Specs.pdf)).
- **Numbers (`ox_model.py`).**
  - Seed demand is assumed at a 512-bit raw seed per reseed: X9 with 32 domains at 1,000 reseeds/s needs 16.4 Mbps; Core Ultra (12 domains) needs 6.1 Mbps; an Atom phone (4 domains at 100/s) needs 0.2 Mbps.
  - Today's discrete parts already cover that: one 20 Mbps-class source for X9, and a 250 kbps-class source for phones.
  - On a phone, the QRNG fills a 4 KB pool in 131 ms per wake (2 mJ) and sits at 100 µW powered down, which keeps it out of the standby budget.
  - Integrated on-die, both power and area should fall well below these discrete parts (S).
- **Pairs with C2.** PQC protects against future quantum attackers mathematically, and OX4 adds physics-based seeds and keys.

## OX5. Ebb logic: putting always-on logic on the clock-energy recovery already approved (extension)
- **Already there.** V1 has a resonant clock mesh on Lunar Eclipse. V2 approved the 04A **Recovered-Energy Clock Mesh** (roster 35, based on AMD Piledriver's Cyclos mesh, −24 % clock power; estimated 8–11 % of core dynamic power at 6.5 GHz). 06E keeps the name "Resonant clock mesh".
- **The extension (S).** Today the LC tank recovers only the **clock's** energy. Ebb logic uses the same tank as a **power-clock** for small always-on blocks (sensor front-end, HWTD root watchdog, GNA control) built in adiabatic, reversible CMOS, so the **logic's** switching energy is recovered too.
- **Precedent (G).** Vaire Computing's "Ice River" test chip (2025) recovered about 50 % of the energy in its resonator circuit ([IEEE Spectrum](https://spectrum.ieee.org/reversible-computing)). Adiabatic CMOS research goes back decades.
- **Why Eventide.** Atom's Supersaver floor is 0.05 W (V1), and always-on logic is where recovered energy shows up as standby life. It sits alongside 06E Inversa in the "restore Dennard scaling" story.
- **What must come true (S).**
  - Tank Q high enough at MHz always-on clocks; the approved mesh targets GHz.
  - Reversible-logic design tools, which are the biggest gap.
  - ~2–3× area for dual-rail logic, which is acceptable only for small blocks.

---

## Ranking (judgment, all speculative)
1. **OX4.** It upgrades a kept decision, the discrete parts already meet seed demand today, and QKD is the 2032 piece.
2. **OX3 Scent Core.** The only genuinely new tile. ULP fits standby at 0.16 mW; the vent and drop spec are the hard part.
3. **OX5 Ebb logic.** It extends approved clock-energy recovery to logic; the design tools are the risk.
4. **OX1 Lumen Core.** Highest ceiling and the most NewGen-native, through the photonic fabric. Precision and drift are the risk.
5. **OX2 stochastic fabric.** It scales kept blocks; coupling over FOveros is untested.

**Honourable mention, not ranked.** A holographic CGH engine for future NewGen holographic displays (precedent: Stanford/NVIDIA neural holography). It is left out because NewGen has no holographic display product yet.
