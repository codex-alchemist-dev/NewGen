# Foveros 2.0 V2: page content plan

Status: section by section, ready for merge. Parts A and B are page copy in product voice. Part C is internal (derivations, gap resolution, open numbers) and is not page copy.

Sources: V1 Foveros 2.0 showcase (Intel/Eventide/index.html); V1 SKU Package Interconnect rows; V1 Elementalist, Druid, Klangkerne, KillerS1, ZAM, Thread Director and the six CPU deep dives; TECH-ROSTER.md (27 items); FOVEROS-2-V2.md; V2-SCIENCE.md; floorplan photonic inputs (10 fJ/bit, about 1 Pbps fabric, 25–30 ps fixed, 10.5 TB/s per GPU, 16 TB/s GPU bisection).

Credit line on the page: direction by Francis Robledo. Partner line: co-developed with Lightmatter USA.

---

## Part A. Page sections

### A1. Hero

Headline: **FOveros 2.0. FiberOptic-VEROS.**
Sub-line: The photonic tile interconnect in a consumer package. Every tile-to-tile data path runs on light.
Badges: Silicon Photonic IP · PAM-8 · 1310 nm · World-First Consumer.
Stats row: 448 Tbps first generation · 1 Pbps second tier · 0.08 pJ/bit first generation · 25–30 ps fixed hop overhead.
Named technologies: 1 FOveros 2.0 Photonic Substrate.

### A2. The light path

Headline: Light replaces wire between every tile. Copper carries control and power.
Specs:
- First generation: 448 Tbps aggregate, PAM-8 on silicon ring modulators, 0.08 pJ/bit
- Second tier: 1 Pbps aggregate on thin-film lithium niobate, 512 Gb/s per wavelength
- Comparator: 31× the signal efficiency of copper Foveros 1.0 at equal bandwidth (2.5 pJ/bit ÷ 0.08 pJ/bit)
- Wavelength: 1310 nm class; one shared comb source for the package
- First-generation lanes: 16 wavelengths × 200 Gb/s per fibre, 140 fibres
- Second-tier lanes: 16 wavelengths × 512 Gb/s per fibre, 122 fibres
Named technologies: 1 FOveros 2.0 Photonic Substrate · 6 Direct-Drive Modulation (PAM-8, no SerDes) · 7 Shared Comb Laser · 10 TFLN Dual-Pol Lane · 15 Wide-Slow Lanes.

### A3. Hop latency

Headline: The conversion step is the cost. Foveros 2.0 holds it at 25–30 ps at every reach.
Specs:
- Latency against copper Foveros 1.0: 70% lower tile-to-tile signalling latency
- Electrical comparator: an electrical PHY under 2 ns, transmit and receive, adapter included
- Fixed E-O and O-E overhead: 25–30 ps at every reach
- Flight in the waveguide: 7 ps per mm
- Router: 0.5 ns per packet; circuit set-up 0 ns on pre-scheduled paths
Named technologies: 16 Light-Hop Router · 17 Fixed-Overhead Link · 5 Receiverless Landing · 4 Pass-Through Light · 3 Kache Circuit Hub · 25 Photonic Coherence Fabric.

### A4. Energy and power

Headline: Fabric power follows demand. Battery operation draws about 1 W; docked platforms run the second tier at 1 Pbps, and Unleashed platforms run at 8 Pbps.
Specs:
- Energy: 10 fJ/bit on the attojoule link stack
- Power at 1 Pbps: 10 W
- Fabric ladder: battery 0.1 Pbps · docked 1 Pbps · Unleashed 8 Pbps
- Low-power mode: optical lanes dark, woken over the copper rail
- Comb pump: 350 mW for 1.45 Tbps over 40 km, FEC-free (demonstrated)
Named technologies: 13 Attojoule Link Stack · 14 Microcomb Pump · 21 Fabric DVFS Ladder · 22 Dark Links.

### A5. Stacking and the vertical bond

Headline: Same-size dies stack on a 0.4 µm hybrid bond, and stacked dies stack again. Heat and power delivery set the depth.
Specs:
- Vertical hybrid bond pitch: 0.4 µm, about 6.25 million pads per mm²
- Stack height added: 38 µm total
- Stack depth: set by power density in W/mm²
- Tier count: no architectural limit
Named technologies: 8 0.4 µm Vertical Hybrid Bond · 12 Stackception · 18 Thirty-Eight Micron Stack Profile · 26 Cross-Die Bond.

### A6. Glass and the photonic layer

Headline: The light layer runs in glass, on the coolest edge of the stack.
Specs:
- Light layer: glass core with through-glass vias
- Waveguide loss: about 0.1 dB/cm, based on low-loss glass waveguides
- Glass expansion: 3–10 ppm/°C
- Photonic layer rated to 105 °C; ring feedback holds wavelength
Named technologies: 2 Glass Light Layer · 9 105 °C Photonic Layer.

### A7. Electrical fallback

Headline: Copper stays for control, power, and reach beyond the optical budget.
Specs:
- Copper on every tile for control and power
- Electrical rail for lanes beyond the optical loss budget
Named technologies: 11 Copper Fallback Rail.

### A8. Multi-tile GPU

Headline: Foveros 2.0 is what makes multi-tile GPU unification possible. The full claim is on the Elementalist page.
Specs:
- Bisection across the GPU tiles on X9: 16 TB/s
- Fabric to each GPU: 10.5 TB/s
- Coherent access: under 8 ns, zero copy
- Coherency signalling: under 2 ns on the photonic mesh
- Comparator for zero copy: a software handoff at 0.02 ms (V1 Klangkerne)
- DDR6 comparator for the Low Power Island: about 70% lower round-trip latency through the bLLC
Named technologies: 1 FOveros 2.0 Photonic Substrate · 19 Zero-Copy Coherent Fabric · 20 Photonic Ray Mesh · 23 In-Fabric Multicast and Reduce · 24 Per-Frame SFR Balance · 25 Photonic Coherence Fabric · 26 Photonic Scheduling Bus.

### A9. Topology diagram

Headline: One mesh, six blocks. Compute, Kache Kore, Arc E1080 tiles, the Low Power Island, HNPU and LPNPU, and media and I/O sit on the same photonic mesh.
Named technologies: 3 Kache Circuit Hub (the centre node).

### A10. SKU line

Package Interconnect row, every SKU: Intel's photonic tile-to-tile interconnect, co-developed with Lightmatter (USA). Replaces copper die-to-die links with on-package optical signaling.

### A11. Footer

One TRL note at the bottom of the page. Credits: direction Francis Robledo; co-developed with Lightmatter USA.

---

## Part B. Named technology index (all 27)

| # | Name | Page section |
|---|---|---|
| 1 | FOveros 2.0 Photonic Substrate | A1, A2, A8 |
| 2 | Glass Light Layer | A6 |
| 3 | Kache Circuit Hub | A3, A9 |
| 4 | Pass-Through Light | A3 |
| 5 | Receiverless Landing | A3 |
| 6 | Direct-Drive Modulation | A2 |
| 7 | Shared Comb Laser | A2 |
| 8 | 0.4 µm Vertical Hybrid Bond | A5 |
| 9 | 105 °C Photonic Layer | A6 |
| 10 | TFLN Dual-Pol Lane | A2 |
| 11 | Copper Fallback Rail | A7 |
| 12 | Stackception | A5 |
| 13 | Attojoule Link Stack | A4 |
| 14 | Microcomb Pump | A4 |
| 15 | Wide-Slow Lanes | A2 |
| 16 | Light-Hop Router | A3 |
| 17 | Fixed-Overhead Link | A3 |
| 18 | Thirty-Eight Micron Stack Profile | A5 |
| 19 | Zero-Copy Coherent Fabric | A8 |
| 20 | Photonic Ray Mesh | A8 |
| 21 | Fabric DVFS Ladder | A4 |
| 22 | Dark Links | A4 |
| 23 | In-Fabric Multicast and Reduce | A8 |
| 24 | Per-Frame SFR Balance | A8 |
| 25 | Photonic Coherence Fabric | A3, A8 |
| 26 | Photonic Scheduling Bus | A8 |
| 27 | Cross-Die Bond | A5 |

---

## Part C. Internal (not page copy)

### C1. Derivations

- First-generation aggregate: 140 fibres × 16 wavelengths × 200 Gb/s = 448 Tbps. This matches the V1 448 Tbps figure, so V1 stands for gen 1. Energy at 0.08 pJ/bit = 36 W.
- Second tier: 122 fibres × 16 wavelengths × 512 Gb/s = 1.0 Pbps (about 998 Tbps). Floorplan input is about 1 Pbps.
- Fibres for 1 Pbps at gen 1 rates: 312 (16 × 200 Gb/s). Reported in the roster as the alternative.
- Comparator: 2.5 pJ/bit ÷ 0.08 pJ/bit = 31.25, so ×31 against copper Foveros 1.0. UCIe-A (0.25 pJ/bit) is the one-line side note.
- Latency ladder: signalling under 2 ns < zero-copy under 8 ns < software handoff 0.02 ms (V1 Klangkerne).
- Receiverless landing: about 1 fF bonded load (FOVEROS-2-V2 5.4), Ge responsivity 0.8 A/W at 1310 nm (typical), dark current design target under 1 nA.
- Pass-through loss budget: 3 dB per package path (0.1 dB/cm over about 10 cm, plus couplers).
- Circuit set-up time: under 1 µs, against a kernel launch of about 5 µs.

### C2. The twelve uncovered V1 items, resolved

1. Multi-tile GPU unification: A8 headline states the enabling role. The full claim stays on Elementalist. → row 1.
2. Coherency under 2 ns: new row 25 Photonic Coherence Fabric.
3. Thread Director as the photonic scheduling bus: new row 26 Photonic Scheduling Bus.
4. Druid cross-die bond (04A to 06E, no bridge chip): new row 27 Cross-Die Bond.
5. 0.02 ms software handoff: rung three of the latency ladder in row 19 (A8).
6. "−70%" baseline: copper Foveros 1.0, stated in A3.
7. "×31": copper Foveros 1.0, stated in A2.
8. Lunar Eclipse "70% lower than DDR6": DDR6 comparator stated in A8.
9. ZAM at 5–6 TB/s on the substrate: a ZAM-page item, not owned by Foveros. Routed to the ZAM thread. Not on this page.
10. SKU Package Interconnect copy: A10 keeps the V1 tagline.
11. KillerS1 "Lightmatter photonic fabric · unified memory": row 1.
12. Sonoral and AcoustX optical links: not Foveros 2.0. Out of scope.

### C3. Open numbers and rulings

| Number | Resolution |
|---|---|
| Gen 1 aggregate | 448 Tbps, derived in C1 |
| Second tier | 1 Pbps, 122 fibres at 512 Gb/s |
| −70% and ×31 comparator | Copper Foveros 1.0 (coordinator ruling 2) |
| PAM-8 | Kept visible (ruling 3) |
| Multi-tile GPU claim | Enabled here, full claim on Elementalist (ruling 4) |
| Electrical comparator | Under 2 ns shown (ruling 5) |
| Glass loss | About 0.1 dB/cm, low-loss glass waveguides (ruling 6) |
| Bisection | 16 TB/s GPU bisection on X9; 3.2 TB/s retired (ruling 7) |
| Fixed overhead | 25–30 ps (floorplan input) |
| Energy | 10 fJ/bit, 10 W at 1 Pbps (floorplan input) |
| Fabric to each GPU | 10.5 TB/s (floorplan input) |
| Receiverless landing numbers | C1 |
| Pass-through loss budget | 3 dB per path, C1 |
| Circuit set-up | Under 1 µs, C1 |
| Comb pump energy step | Demonstrated 350 mW; the path to 10 fJ/bit is a roster item (14), not a page claim |

### C4. Gap summary

All twelve V1 gaps are resolved (C2). All open numbers are filled (C3). Three rows were added (25, 26, 27), for 27 in total.
