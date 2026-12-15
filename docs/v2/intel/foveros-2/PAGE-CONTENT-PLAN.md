# Foveros 2.0 V2: page content plan

Status: draft for coordinator review. Section by section. Parts A and B are page copy in product voice. Part C is internal (gap list, open numbers, questions) and is not page copy.

Sources: V1 Foveros 2.0 showcase (Intel/Eventide/index.html); V1 SKU rows (Package Interconnect); V1 pages for Elementalist, Druid, Klangkerne, KillerS1, ZAM, Thread Director, and the six CPU deep dives (read in full); TECH-ROSTER.md (24 items); FOVEROS-2-V2.md; V2-SCIENCE.md.

Credit line on the page: direction by Francis Robledo. Partner line: co-developed with Lightmatter USA.

---

## Part A. Page sections

### A1. Hero

Headline: **FOveros 2.0. FiberOptic-VEROS.**
Sub-line: The photonic tile interconnect in a consumer package. Every tile-to-tile data path runs on light.
Badges: Silicon Photonic IP · PAM-8 · 1310 nm · World-First Consumer.
Stats row (four numbers): 1 Pbps tile fabric · 10 fJ/bit · 25–30 ps fixed hop overhead · 38 µm added height.
Named technologies: 1 FOveros 2.0 Photonic Substrate.

### A2. The light path (the fabric)

Headline claim: Light replaces wire between every tile. Copper carries control and power.
Specs:
- Aggregate tile fabric: 1 Pbps (tier 2, TFLN); gen 1 silicon ring tier from 448 Tbps (open, see C3)
- Modulation: PAM-8 on each optical lane, driven straight from logic
- Wavelength: 1310 nm class, one shared comb source for the package
- Lanes: 16 wavelengths × 200 Gb/s per fibre (gen 1 silicon rings); 512 Gb/s per wavelength on TFLN
- Fibres: about 312 at 16 × 200 Gb/s for 1 Pbps; about 122 at 16 × 512 Gb/s on TFLN
Named technologies:
- 1 FOveros 2.0 Photonic Substrate
- 6 Direct-Drive Modulation
- 7 Shared Comb Laser
- 10 TFLN Dual-Pol Lane
- 15 Wide-Slow Lanes

### A3. Hop latency

Headline claim: The conversion step is the cost. Foveros 2.0 cuts it to 25–30 ps and keeps it there at every reach.
Specs:
- Fixed E-O and O-E overhead: 25–30 ps at every reach
- Flight in the waveguide: 7 ps per mm of silicon nitride
- Router: 0.5 ns per packet; 0 ns circuit set-up on pre-scheduled paths
- Electrical comparator for the page: an electrical PHY under 2 ns (TX and RX, adapter included)
- Zero-copy coherent access: under 8 ns (V1 Elementalist figure)
Named technologies:
- 16 Light-Hop Router
- 17 Fixed-Overhead Link
- 5 Receiverless Landing
- 4 Pass-Through Light
- 3 Kache Circuit Hub

### A4. Energy and power

Headline claim: Fabric power follows demand. Battery operation draws about 1 W. Docked platforms run at 1 Pbps, and Unleashed platforms at 8 Pbps.
Specs:
- Energy per bit: 10 fJ/bit target on the attojoule link stack
- Power at 1 Pbps: 10 W at 10 fJ/bit
- Fabric ladder: battery 0.1 Pbps · docked 1 Pbps · Unleashed 8 Pbps
- Low-power mode: optical lanes dark, woken over the copper rail
- Pump: 350 mW comb pump for 1.45 Tbps over 40 km, FEC-free (demonstrated)
Named technologies:
- 13 Attojoule Link Stack
- 14 Microcomb Pump
- 21 Fabric DVFS Ladder
- 22 Dark Links

### A5. Stacking and the vertical bond

Headline claim: Same-size dies stack on a 0.4 µm hybrid bond, and stacks keep stacking. The limit is heat and power delivery, not the count of layers.
Specs:
- Vertical hybrid bond pitch: 0.4 µm, about 6.25 million pads per mm²
- Stack height added: 38 µm total
- Stack depth limit: set by power density in W/mm²
- Stacking: Foveros 2.0 stacks stacked dies, with no architectural tier cap
Named technologies:
- 8 0.4 µm Vertical Hybrid Bond
- 12 Stackception
- 18 Thirty-Eight Micron Stack Profile

### A6. Glass and the photonic layer

Headline claim: The light layer runs in glass, on the coolest edge of the stack.
Specs:
- Light layer: glass core with through-glass vias
- Waveguide loss: under 0.1 dB/cm (ion-exchange glass waveguides; see C4)
- Glass thermal expansion: 3–10 ppm/°C
- Photonic layer rated to 105 °C; ring feedback holds wavelength
Named technologies:
- 2 Glass Light Layer
- 9 105 °C Photonic Layer

### A7. Electrical fallback

Headline claim: Copper stays where copper is faster to set up: control, power and reach beyond the optical budget.
Specs:
- Copper control and power on every tile
- Electrical rail for lanes beyond the optical loss budget
Named technologies:
- 11 Copper Fallback Rail

### A8. Shared memory and multi-tile GPU

Headline claim: Every tile reads every other tile's memory, and four E1080 tiles present as one render device.
Specs:
- Coherent access: under 8 ns, zero copy
- Four E1080 tiles: one render device, one command queue, one framebuffer (V1 claim, carried over)
- Fabric bandwidth to each GPU: 10.5 TB/s (from ZAM and the fabric)
- Bisection across the GPU tiles: 16 TB/s (see C5)
- Graphics traffic: Photonic Ray Mesh
Named technologies:
- 19 Zero-Copy Coherent Fabric
- 20 Photonic Ray Mesh
- 23 In-Fabric Multicast and Reduce
- 24 Per-Frame SFR Balance

### A9. Topology diagram

Headline: One mesh, six blocks. Compute, Kache Kore, Arc E1080 tiles, the Low Power Island, HNPU and LPNPU, and media and I/O all sit on the same photonic mesh.
Named technologies: 3 Kache Circuit Hub (the centre node).

### A10. SKU line

Tagline on every SKU's Package Interconnect row: Replaces copper die-to-die links with on-package optical signaling.

### A11. Footer

One TRL note at the bottom of the page. Credits: direction Francis Robledo; co-developed with Lightmatter USA.

---

## Part B. Named technology index (all 24, one line each)

| # | Name | Page section |
|---|---|---|
| 1 | FOveros 2.0 Photonic Substrate | A1, A2 |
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

---

## Part C. Internal (not page copy)

### C1. V1 sections and claims V2 does not yet cover

1. Multi-tile GPU unification ("4× E1080 … single render device … unified command queues, unified framebuffer … impossible with copper"). Covered in A8 but no named technology owns it. Needs a roster row or a rename of row 20.
2. "Hardware cache coherency across all tiles … <2 ns signalling" (SKU template). Not in the roster. A8 carries under 8 ns zero-copy only. The coherency protocol needs its own line.
3. "Thread Director as the FOveros 2.0 photonic scheduling bus" (V1 index). Not covered. Cross-page to the Thread Director thread.
4. Cross-die bond "FOveros 2.0 (no bridge chip)" on Druid (04A to 06E). Not covered. Needs a bond row or a note that it is a bond, not the fabric.
5. Klangkerne software handoff "0.02 ms". Not covered. Needed as the bottom rung of the three-tier latency ladder.
6. "−70%" baselines: V1 uses three (DRAM for Venusmont and Solar Eclipse; Cu Foveros 1.0 for the index; Elementalist "vs copper"). A3 uses none. A decision is needed on which baseline the page keeps (C3).
7. "×31 signal efficiency vs copper" (2.5 ÷ 0.08 = 31.25). Not in A2. Needs a comparator choice (C3).
8. Lunar Eclipse "photonic latency roughly 70% lower than DDR6 round-trip". Not covered. A3 has no DRAM comparator.
9. ZAM "mounted on the FOveros 2.0 photonic substrate, 5–6 TB/s". Not covered by A8 and conflicts with the 42 TB/s floorplan figure (C5).
10. SKU tagline is in A10 only. The per-SKU Package Interconnect copy is a template and needs a V2 version.
11. "Lightmatter photonic fabric · unified memory" (KillerS1). Covered only by row 1.
12. Sonoral and AcoustX chip-level optical links: not part of Foveros 2.0 and not covered. Left out on purpose.

### C2. Open numbers

| Number | Where used | Status |
|---|---|---|
| 25–30 ps fixed overhead | A3 | Headline target (Francis, Dec 15). Not measured. |
| 7 ps/mm flight in SiN | A3 | Physics figure. Confirm the waveguide material for the page. |
| Electrical PHY under 2 ns | A3 | SNIA bound, not a PHY-only figure. Confirm the wording. |
| Router 0.5 ns per packet | A3 | Coordinator ruling 5C. |
| 10 fJ/bit | A4 | Francis kept it. Speculative. |
| Comb pump 350 mW → 1.45 Tbps | A4 | Demonstration figure from arXiv 2111.00895. The energy-per-bit step to 10 fJ/bit needs about 100× cut. |
| 1 Pbps tier on TFLN | A2 | Ruled. Lane count 122 fibres at TFLN rate. |
| Silicon ring gen 1 aggregate | A2 | Not set. 448 Tbps is V1. |
| Waveguide loss under 0.1 dB/cm | A6 | Ruled by coordinator. Source is ion-exchange glass waveguides. Not measured on Eventide parts. |
| Glass CTE 3–10 ppm/°C | A6 | Precedent range. |
| Receiverless landing responsivity, dark current, bond capacitance | A3 | Not set. |
| Pass-through loss budget | A3 | Not set. |
| Circuit hub set-up time | A3 | Not set. |
| Bisection 3.2 vs 16 TB/s | A8 | Conflict. V1 Elementalist says 3.2 TB/s; floorplan says 16 TB/s. |
| Fabric to each GPU 10.5 TB/s | A8 | Floorplan figure. Not on any V1 page. |
| Zero-copy under 8 ns | A8 | V1 Elementalist. Scope not stated. |
| 0.4 µm pitch | A5 | V1 figure. Speculative stretch; TSMC SoIC is 6 µm (2025). |
| 38 µm total | A5 | V1 Klangkerne. |
| Photonic layer 105 °C | A6 | Precedent (Lightmatter M1000). |
| 4-tile fabric DVFS ceilings (0.1 / 1 / 8 Pbps) | A4 | Demand-scaled. Not measured. |

### C3. Questions for the coordinator

1. Silicon gen 1 aggregate: what number do we print for gen 1 (448 Tbps from V1, or a new figure), so A2 leads with it or with 1 Pbps?
2. "−70%" and "×31": pick one comparator for each. Option 1: copper Foveros 1.0 (as V1). Option 2: UCIe-A at 0.25 pJ/bit (the ×31 becomes about ×3). Which goes on the page?
3. Keep "PAM-8" as a visible term on the page, given direct drive with no SerDes?
4. Multi-tile GPU claim (A8, C1 item 1): does it stay on this page, or move to the Elementalist page only?
5. Does the page show the electrical comparator of under 2 ns, or only the 25–30 ps headline?
6. Glass light layer loss: confirm under 0.1 dB/cm is the page number, and that the ion-exchange source is the basis line.
7. Bisection: 3.2 TB/s (V1 Elementalist) or 16 TB/s (floorplan)? One scope per number.

### C4. Gap summary

- 12 V1 items not covered (C1). Items 1, 2, 3, 4 and 6 need a roster row or a page decision.
- 22 open numbers (C2). Five are blocking for the page: 1 Pbps gen 1 figure, comparator choice, glass loss source, bisection, receiverless landing numbers.
