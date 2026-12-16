# FOveros 2.0 V2: the fourth node (packaging and interconnect)

**LOCKED — Dec 16 2026 20:48 PH (Francis). Any change needs Francis's explicit go-ahead.**

Status: working draft for Francis (Dom-tron), Dec 15 2026. Owner thread: "Design FOveros 2.0 V2". Companion docs in this folder: `ARCHITECTURE.md` (latency budget, from "Make FOveros 2.0 always beat electrical links") and `initial-latency-research.md`.

Grades used below:
- **GROUNDED**: shipping or published silicon or a vendor spec supports it.
- **PRECEDENT-PARTS**: each piece exists in public work, but not combined this way.
- **SPECULATIVE**: no published evidence at this scale. Each one lists what must come true.

All figures marked TARGET are design targets, not measurements. Numbers that I calculated are labelled CALC and can be re-checked by the coordinator.

## 1. Summary

- FOveros 2.0 V1 is a photonic tile fabric: PAM-8 ring modulators at 1310 nm, 448 Tbps aggregate, 0.08 pJ/bit, "−70% latency vs Foveros 1.0", copper fallback for control. V1 gives no absolute latency number.
- The "always faster than electrical" claim is not a question about light speed. Flight in a waveguide is 7 to 14 ps/mm, and copper is 30 to 70+ ps/mm. The real question is **fixed conversion overhead against the electrical PHY latency**. If optical fixed overhead is at or below the electrical PHY, optical wins every lateral hop. Once optical overhead is above the electrical PHY, each extra 1 ns moves the crossover out by about 23 mm (CALC).
- Precedent says the fixed overhead is still nanoseconds today: Ayar Labs quotes under 25 ns end-to-end (Hot Chips 2025), and CPO parts sit under 10 ns per hop. The V2 sub-100 ps target is therefore a large jump, and the doc labels it speculative.
- Energy is the stronger case. Shipping CPO is 4.6 to 7 pJ/bit. At 1 Pbps that is 4.6 to 7 kW. Electrical UCIe-A at 0.25 pJ/bit is 250 W at 1 Pbps (CALC). V1's figure is 0.08 pJ/bit (448 Tbps ≈ 36 W, CALC). The V2 fabric target of 10 fJ/bit is, at 1 Pbps, 10 W (CALC), 25x below UCIe-A, and it needs the speculative items in section 5 to hold.
- The proposed V2 design is a glass photonic light layer, scheduled optical circuits through Kache Kore, and receiverless landing. Two things must be decided by Francis (section 8): what "always faster" means, and whether we accept a dual-rail fallback.

## 2. V1 baseline (what the NewGen pages say today)

| Claim | Where in V1 | Note for V2 |
|---|---|---|
| Photonic tile-to-tile fabric, co-developed with Lightmatter (USA) | `Intel/Eventide/index.html` (FOveros 2.0 showcase); `assets/tile-catalog.js` | Lightmatter is the photonic IP, per V1 |
| 448 Tbps aggregate, 0.08 pJ/bit vs ~2.5 pJ/bit electrical, ×31 efficiency | Eventide index showcase stats | Floorplan uses 1 Pbps and 10 fJ/bit: different numbers |
| Tile-to-tile latency −70% vs Foveros 1.0 | same | No absolute ns in V1 |
| PAM-8, 1310 nm, ring modulators, copper fallback for control | same | PAM-8 is serialised. Conflicts with the V2 "no SerDes" item |
| "Photons travel faster than electrons" | same | Kept as V1 wording |
| Kache Kore sits at the centre, every tile attaches over FOveros 2.0 | `assets/tile-catalog.js` | Matches the floorplan hub |
| ZAM stacks mounted on the FOveros 2.0 photonic substrate, ~5 to 6 TB/s | `Tile/ZAM/index.html` | Floorplan ZAM is 42 TB/s peak. Needs reconciling |
| SoRT hybrid-bonded on Klangkerne at 0.4 µm pitch, called "FOveros 2.0" | `assets/tile-catalog.js` | Mixes two things: a vertical bond and the photonic fabric. Flag for the coordinator |
| FOveros 2.0 "photonic" and "hybrid bond" used interchangeably | ZAM, KillerS1, catalog | V2 should split these into two named layers (section 5) |

## 2A. V1 framing (verbatim) and consistency

Every V1 FOveros 2.0 line is in `V1-FRAMING.md` (182 unique lines, 130 files scanned, with file paths). V2 copy must stay consistent with these words. Key V1 wordings:

- Name and identity: "FOveros 2.0 — FiberOptic-VEROS — is the result of a deep engineering collaboration between Intel and Lightmatter USA" (`Intel/Eventide/index.html`). Badge: "Silicon Photonic IP", "World-First Consumer", "PAM-8 · 1310nm".
- Tagline on every SKU: "Replaces copper die-to-die links with on-package optical signaling" (107 SKU pages, the `Package Interconnect` row).
- Headline claims: "448 Tbps aggregate photonic bandwidth", "0.08 pJ/bit (vs ~2.5 pJ/bit electrical)", "×31 Signal efficiency vs copper at bandwidth" (`Intel/Eventide/index.html`).
- Hop and handoff: "FOveros 2.0 zero-copy · <8 ns" (`Intel/Eventide/GPU/Elementalist/index.html`), "Hardware cache coherency across all tiles via FOveros 2.0 · <2ns signalling · zero-copy CPU↔GPU↔NPU" (`scripts/generate-eventide-skus.js`).
- Cross-die: "Cross-die bond FOveros 2.0 (no bridge chip)" (`Intel/Eventide/GPU/Druid/index.html`); "This is not SLI" (Elementalist).
- SoRT bond: "FOveros 2.0 hybrid bond · ASSI 2.0 signalling, 0.4 µm pitch", "+38µm package height", "hybrid-bond handoff ... 0.02 ms" (`Intel/Eventide/Tile/KillerS1`, `Klangkerne`, `assets/tile-catalog.js`).
- Physics framing: "Foveros 2.0 riding actual photons between tiles instead of electrons through copper" (`data/quotes.json`).

### Conflicts V2 must resolve (coordinator guidance, Dec 15)

`V1-FRAMING.md` now covers both passes: 511 unique lines, including the photonic, latency and bandwidth lines.

1. **"−70%" has three baselines, and they can coexist if each names its own.** Venusmont: "−70% latency vs DRAM". Solar Eclipse: "roughly 70% lower latency than DDR6 DRAM". Eventide index: "−70% Tile-to-tile latency vs Cu Foveros 1.0" and "~70% lower tile-to-tile signaling latency vs Foveros 1.0 copper". Elementalist: "448 Tbps, −70% latency vs copper, 0.08 pJ/bit". V2 states the baseline with every use.
2. **Hop latency is stated four ways, and each measures something different.** "<2ns signalling" (SKU template, `scripts/generate-eventide-skus.js`), "sub-2-nanosecond tile-to-tile latency" (Elementalist), "<8 ns zero-copy" (Elementalist), and "0.02 ms" software handoff (Klangkerne). V2 labels each one: signalling < zero-copy < software handoff.
3. **Vertical bond pitch.** V1 gives 0.4 µm for the SoRT bond. TSMC SoIC is 6 µm (2025), and Foveros Direct is 9 µm (Clearwater Forest), with 3 µm next. V2 keeps 0.4 µm as a SPECULATIVE stretch target, not a shipping figure (5A.1).
4. **Bisection bandwidth.** Elementalist says "over 3.2 TB/s aggregate bisection bandwidth" and "Bisection BW 3.2 TB/s". The floorplan uses 16 TB/s GPU bisection. V2 must reconcile these, with one number per scope (per-tile fabric or four-tile aggregate), and the floorplan thread must be told.
5. **Modulation format.** V1 says "PAM-8 · 1310nm" (`Intel/Eventide/index.html`). Coordinator ruling: PAM-8 stays as the modulation format on the optical lanes, driven directly from the logic with no SerDes. That is consistent with section 5.5 and with direct drive (section 6, item 1).
6. **Photonic and vertical bond share the "FOveros 2.0" name.** V1 uses it for the SoRT vertical bond and for the cross-tile fabric. V2 splits them: the photonic fabric is FOveros 2.0, and the copper vertical bond is plain Foveros (Dec 16 naming call; 5.1, 5A.1).

## 3. Physics frame

Hop latency = flight + conversion (E-O, O-E) + framing/FEC/CDR + serialisation + router.

Flight (group index from the research memo and ARCHITECTURE):
- Si waveguide, group index about 4.2: about 14 ps/mm.
- SiN waveguide, n about 2: about 7 ps/mm.
- Optimally repeated copper on package: about 50 ps/mm (30 to 70+ range, ARCHITECTURE).

Lateral crossover (CALC). Optical total = F + 7 ps/mm × L. Electrical total = P + 50 ps/mm × L, with F the optical fixed overhead and P the electrical PHY latency. Optical wins when F − P < 43 ps/mm × L. So:
- If F ≤ P, optical wins at every distance.
- Each 1 ns of F above P moves the crossover out by about 23 mm.
- The electrical comparator P is now sourced as a bound: the UCIe SNIA SDC23 deck (slide 35) gives under 2 ns TX+RX, including the D2D adapter and PHY (FDI to bump and back), for both package types. That is a bound, not a PHY-only figure, so the true PHY number is at or below it. The earlier 1 to 2 ns number was a coordinator target and is replaced by this bound.

Energy (CALC):
| Item | Value | Note |
|---|---|---|
| Ring modulator power | 1 mW (Lightmatter M1000 deck, slide 16) | 17.9 fJ/bit at 56 Gb/s, 8.9 at 112, 5.0 at 200 |
| Laser per fibre | 100 mW, read as optical output (M1000 deck, slide 32) | 112 fJ/bit at 16 λ × 56 Gb/s, before wall-plug losses |
| Wall-plug efficiency | not in the deck; 10 to 20% assumed | puts the laser at 0.56 to 1.1 pJ/bit, 5 to 10x the optical figure |
| Electrical UCIe-A | 0.25 pJ/bit, 5.2 Tb/s/mm (UCIe primer) | 1 Pbps = 250 W and 192 mm of shoreline |
| Floorplan fabric | 10 fJ/bit at 1 Pbps | 10 W, if the laser is shared and wall-plug losses are small |

The key point: **the modulator is not the energy problem. The laser is.** The 10 fJ/bit target only holds if laser power is shared across many lanes at very low wall-plug loss, or if lane rate rises to about 200 Gb/s per wavelength. Both are in section 5 as speculative.

Bits: 1 Pbps = 312 fibres at 16 λ × 200 Gb/s (CALC). M1000 uses 256 fibres for 114 Tbps. So 1 Pbps needs roughly 2.7x the fibres of M1000 at a 3.6x higher per-wavelength rate.

Photon energy at 1310 nm is 1.52e-19 J (CALC). A 1 fF receiver swing at 0.8 V is about 5,000 electrons per bit (CALC).

## 4. Precedent

| Item | Number | Source | Grade |
|---|---|---|---|
| Lightmatter M1000 | 114 Tbps, 1,024 SerDes, 256 fibres, 56 Gb/s NRZ, 112 Gb/s PAM4 (TDECQ 0.83 dB), 16 λ/fibre, 200 GHz grid | Hot Chips 2025 deck (lightmatter.co PDF) | GROUNDED, vendor spec |
| M1000 energy and latency | none in the deck | same | gap |
| M1000 modulator / EAM / MZM power | MRM ~1 mW, EAM ~10 mW, MZM ~50 mW | same, slide 16 | GROUNDED |
| M1000 laser | 100 mW per fibre | same, slide 32 | GROUNDED (unclear whether optical or electrical) |
| M1000 thermal range | MRM stable 0 to 105 °C with feedback | same, slide 16 | GROUNDED, key constraint |
| Ayar Labs TeraPHY | 8.192 Tbps bidirectional per chiplet; end-to-end latency under 25 ns; 2:1 gearbox; 16 λ DWDM | Hot Chips 2025 deck (Stojanovic) | GROUNDED, vendor spec |
| CPO shipping energy | 4.6 to 7 pJ/bit; ~10 ns per hop | research memo, simpletechtrend review of Nature Electronics 2026 | GROUNDED, secondary |
| UCIe | single-digit ns target; 0.25 pJ/bit advanced package up to 2 mm; 5.2 Tb/s/mm | UCIe primer (ecrionix) | GROUNDED, spec target |
| UCIe D2D latency | under 2 ns TX+RX incl. adapter and PHY; reach up to 2 mm advanced, 25 mm standard | UCIe SNIA SDC23 deck, slide 35 | GROUNDED, bound |
| TSMC SoIC | 9 µm (2023), 6 µm (2025), 4.5 µm (2029); face-to-face 14,000 signals/mm² | Tom's Hardware, TSMC 2026 symposium | GROUNDED |
| Intel Foveros Direct | sub-10 µm pitch, up to 10x microbump density; Clearwater Forest at 9 µm, next gen 3 µm; high-volume 1H 2026 on 18A | Intel tech brief (2025-11); Tom's Hardware | GROUNDED |
| Hybrid bonding and thermal | Samsung claims >20% lower thermal resistance vs thermocompression; bond at 200 to 300 °C | Tom's Hardware, GTC claim | GROUNDED, vendor claim |
| HBM hybrid bonding | HBM4 pad pitch 10 µm, hybrid uneconomic now; HBM debut about 2027 to end of decade | Tom's Hardware 2026 | GROUNDED |
| Glass core substrates | Absolics mass production targeted end 2026 (slipped from 2024); Intel glass core Windows boot 2025; CTE 3 to 10 ppm/°C; TGV 6 µm at aspect ratio over 15:1; Georgia Tech 220 GHz at 0.3 dB; Intel CPO prototypes on glass (Rio Rancho) | Tom's Hardware glass roadmap; ECTC 2025 | GROUNDED for substrate; optical waveguide loss on glass not given |
| Backside power | Intel PowerVia (search results only, not fetched) | Intel newsroom and Tom's Hardware search hits | Ships per search titles; no numbers pulled in this pass |
| 3D stack thermal | Tasa paper: up to 5.6 to 9.4 °C peak reduction from bandwidth sharing, no absolute limits | arXiv 2508.07252 | partial. Need the full paper for absolute limits |

**Hop model for the floorplan (replaces the 2.6 to 2.9 ns hop, pending the floorplan update):**
- Optical lateral hop = F + 7 ps/mm × L (SiN) + router time, with F the fixed overhead (headline target 25 to 30 ps, unmeasured).
- Electrical lateral hop = P + 50 ps/mm × L + router time, with P under 2 ns (SNIA bound).
- Per-hop link time is tens of ps for optics at floorplan scales (2 to 10 mm). Router time then dominates. The floorplan must model router time separately.

Gaps in precedent, explicitly: no shipping data on the receiverless detector, no measured laser wall-plug figure, no measured electrical PHY latency sourced here, no optical waveguide loss on glass, no sub-100 ps optical link anywhere in the sources.

## 5. V2 innovations, graded

Each item names what must be true.

**5.1 Glass Light Layer (new fabric layer)** — PRECEDENT-PARTS
Move the photonic fabric off the ring-modulator-on-silicon model into a glass-core layer with through-glass vias (6 µm TGV precedent). Tiles hybrid-bond to it. Glass has the low CTE (3 to 10 ppm/°C) and warpage that a large package needs. Intel is already building CPO prototypes on glass.
- Must be true: glass waveguide loss low enough for the package-scale routes (no published number yet); TGV pitch and hybrid bond alignment for the optical I/O; the glass layer tolerates the photonic operating range: external −55 to 125 °C, with self-heating held at Tj ≤105 °C by HWTD (see OPERATING-RANGE.md and 5.6).

**5.2 Circuit Hub through Kache Kore** — GROUNDED principle, SPECULATIVE for GPU traffic
Optical circuit switching (public precedent in hyperscaler pods) lets the scheduler set up light paths before the data moves. Kache Kore is the physical centre in V1, so it is the natural optical hub. Predictable traffic (GPU bisection, ZAM reads) gets a pre-set circuit, so the per-hop cost is flight plus endpoint conversion. No router on the path.
- Must be true: the Thread Director (or a scheduler) predicts traffic early enough to set circuits (set-up time is not sourced); circuit reconfiguration time is short against kernel launches; the hub does not become the bottleneck at 16 TB/s GPU bisection.

**5.3 Pass-through light (no O-E-O in transit)** — GROUNDED principle
Tiles forward light in pass-through and convert only at the endpoints. This removes the repeated conversion cost that the 2.6 to 2.9 ns floorplan hop implies. It is the same idea as 5.2 applied to chained tiles.
- Must be true: pass-through loss budget across the package; each tile has a bypass that does not add its own conversion.

**5.4 Receiverless landing (Ge on gate)** — SPECULATIVE
A Ge detector bonded to the receiving gate (about 1 fF) swings the logic node directly. No TIA, no CDR. ARCHITECTURE item 1.
- Must be true: responsivity at 1310 nm for a sub-µm Ge detector; dark current at the gate; the logic node reliably switches on about 5,000 electrons (CALC) at the target rate; bond capacitance held near 1 fF at hybrid-bond pitch.

**5.5 Shared comb laser bus and 200 Gb/s wavelengths** — SPECULATIVE
What must come true also includes native-parallel optical I/O without SerDes. Shipping parts (M1000, 1,024 SerDes at 112G PAM4) serialise today, so this is an open requirement, not a precedent.
Share one laser across many tiles, cutting laser energy per bit. Push lanes to about 200 Gb/s per wavelength so 1 Pbps needs about 312 fibres at 16 λ (CALC), not 2,000+.
- Must be true: wall-plug efficiency of the shared source (10 to 20% assumed); a modulator at 200 GHz class at about 1 mW (5 fJ/bit at 200 Gb/s, CALC); the fibre count and edge density fit the package.

**5.6 Thermally isolated photonic layer** — MUST COME TRUE, from precedent
M1000 modulators are stable only to 105 °C with feedback. The floorplan has ZAM at 115.6 °C (normal dock) and GPU at 140 °C at 2 kW (round 8, B3). What must come true: the photonic layer is thermally isolated from the hot logic, or it stays inside its operating range (external −55 to 125 °C, self-heating Tj ≤105 °C; see OPERATING-RANGE.md). This shapes where the glass layer and modulators can go in the B3 layout. It is a downstream impact (section 9).

**5.7 Dual-rail fallback (electrical sub-mm bridge + optical beyond)** — GROUNDED, breaks "always"
Electrical sub-mm links (EMIB-T-style bridges) win below the crossover distance if P is small. Optical takes over above it. This is the honest route if F stays above P. It is the strongest electrical competitor named in ARCHITECTURE item 3.
- Must be true: a clear crossover distance, measured P, and a design rule that the floorplan obeys.

**5.8 Sharper vertical bond** — GROUNDED (TSMC 6 µm, Foveros Direct 9 µm to 3 µm)
Hybrid bonds are used for vertical data and as thermal paths (Samsung >20% claim). Keep vertical contacts electrical. Do not claim the vertical bond as a photonic link. This separates the SoRT and ZAM "FOveros 2.0" wording in V1.
- Must be true: 3 µm pitch in volume (Foveros Direct gen 2 target).

Not proposed, and why:
- Monolithic optical links below 100 fJ/bit: the research memo gives this as a post-2030 projection, not a measurement.
- Photonic backside power: no source in this pass.

## 5A. Pillar: general stacking (Francis, relayed Dec 15)

Stacking is not limited to cache. Francis: anything can stack on 04A, and across nodes through FOveros 2.0 (less strongly than on 04A). Logic-on-logic is included, and compute and GPU tiles were meant to be stacked. This is part of how the design packs so much performance into one die. Four sub-pillars:

**5A.1 Vertical bond pitch** — GROUNDED for the bond, SPECULATIVE for the tier count
- TSMC SoIC: 6 µm now, 4.5 µm by 2029, about 14,000 face-to-face signals/mm² (2026 symposium).
- Intel Foveros Direct: sub-10 µm, Clearwater Forest at 9 µm, next generation 3 µm.
- Must be true: pitch reaches 3 to 4.5 µm in volume; logic-on-logic signal count per tier fits the tier's shoreline area.

**5A.2 Power delivery through stacks** — GROUNDED for the current density, SPECULATIVE for the stack depth
- Lightmatter thermal test chip: TSVs support more than 2.5 A/mm² (M1000 deck, slide 26).
- Backside power is the in-production direction (Intel PowerVia, per search results; numbers not pulled).
- Must be true: power reaches the lower tiers without IR drop that kills the upper tiers; backside delivery is adopted for stacked tiers.

**5A.3 Inter-tier cooling** — PARTIAL, the thermal limits are the open part
- Samsung claims hybrid bonding lowers thermal resistance by more than 20% versus thermocompression (vendor claim).
- Tasa abstract: 5.6 to 9.4 °C peak reduction from bandwidth sharing; absolute tier limits need the full paper.
- The floorplan already shows the limit in action: ZAM at 115.6 °C and GPU at 140 °C at 2 kW. Taller stacks push the lower tiers hotter.
- Must be true: a tier-by-tier thermal model with absolute limits, and a cooling path through or beside each stack.

**5A.4 Vertical links versus the photonic fabric** — GROUNDED principle
- Vertical links inside a stack stay electrical through the bond. Photonic links run between tiles at the edges of the stack, or on the glass light layer (5.1).
- The photonic operating range (5.6; self-heating Tj ≤105 °C, OPERATING-RANGE.md) matters more in tall stacks. Modulators must sit on the cool outer tier or on a separate thermally isolated layer.
- Must be true: a stack-level rule that places photonic I/O on a tier that stays at or under Tj 105 °C in self-heating.

**5A.5 No architectural tier cap ("stackception")** — FRANCIS CANON, physical limits SPECULATIVE
- Canon (Francis, Dec 15): FOveros 2.0 stacks without a tier limit. Stacked tiles can themselves be stacked. 04A has native stacking in its lithography process (V1 claim, not sourced here), so a monolithically stacked die can sit under another stacked die.
- The architecture imposes no cap. The limits are physical and are listed here with what must come true for each:
  1. **Heat removal.** Each interior tier loses heat through the tiers above and below. What must come true: a tier-by-tier thermal model with absolute limits (the Tasa paper gives only deltas), and a cooling path to the top or bottom of the stack.
  2. **Power delivery.** Current must reach the lowest tier through every tier above it. What must come true: backside power and TSV current density (5A.2) scaled to the full stack depth, with IR drop bounded per tier.
  3. **Bond yield and alignment.** Each added tier adds a bond step. What must come true: bond yield per step high enough that the stack yield is acceptable, and alignment held at the bond pitch (5A.1).
  4. **Photonic I/O placement.** The modulators must sit on a tier that stays at or under Tj 105 °C in self-heating (5.6, OPERATING-RANGE.md). In a tall stack that is the outer tier, so the photonic layer cannot be buried inside the stack.
- Reading: no architectural cap, but a practical cap set by heat, power and yield. The stack depth that is physically achievable is a target for the thermal model, not a number in this document.

Downstream: 04E and 04A stacking rules, the floorplan B3 layout (tiers, not just a flat plane), and the GPU compute tiles all need to use this pillar. The coordinator should route the stacking rules to those threads.

## 5B. Energy target (Francis, Dec 15 2026)

**Decision: keep 10 fJ/bit (0.01 pJ/bit) as the 1 Pbps fabric target, labelled SPECULATIVE.** At 1 Pbps that is about 10 W (CALC: 10^15 bit/s × 10^-14 J/bit). The alternatives on the card were 0.25 pJ/bit (about 250 W, UCIe-A class) and 0.08 pJ/bit (about 80 W, V1 claim).

What must come true: a shared laser with low wall-plug loss, and about 200 Gb/s per wavelength (section 5.5). The modulator alone is about 5 fJ/bit at 200 Gb/s (CALC), so the laser sets the result.

## 5C. Coordinator rulings (Dec 15 2026)

- **(a) Headline holds at every reach.** The 25 to 30 ps is the fixed E-O/O-E overhead at every reach. Flight time (about 7 ps/mm in SiN) adds on top. So the headline holds from 2 mm to 10 mm and beyond, with flight added.
- **(b) No architectural stack limit.** Per Francis there is no tier cap. The practical depth comes from the thermal model, stated as a power-density limit in W/mm² (R5), not as a tier count. Section 5A.5 stands with that reading.
- **All eight proposals in section 5 and 5A are accepted as written.** Dual-rail (5.7) stays in reserve.
- **5.6 placement.** The floorplan is asked to put the photonic layer on the coolest region of B3, the I/O edge, away from the CPU and GPU blocks, in its next round.
- **Lane count.** About 312 fibres at 16 λ × 200 Gb/s for 1 Pbps (CALC) is accepted.

## 6. The route to "always faster than electrical"

**Decision (Francis, Dec 15 2026): option B, per-reach targets, with a deliberately impossible goal.** His words: "beat electrical's ass in latency by reducing E-O/O-E conversion to basically nothing. It's the only reason FO gets beat by silicon in these small ranges." And: "Yes, set an impossible goal. This is Eventide." So the target is aggressive on purpose. Headline target (coordinator, from ARCHITECTURE.md): about 25 to 30 ps total E-O/O-E overhead, so optics beat electrical from the first millimetre. Precedent is nanoseconds today (Ayar under 25 ns end-to-end; CPO under 10 ns per hop). The gap is recorded, not used to lower the goal.

**Inventive route to the headline (each item needs what must come true):**
1. **Direct drive from the last logic stage.** The modulator is driven straight from the final logic gate, with no SerDes and no driver chain. Must come true: modulator drive voltage and bandwidth compatible with core-voltage CMOS at 100 GHz class; no serialiser in the hop.
2. **Receiverless landing.** A Ge detector bonded to the receiving gate (about 1 fF) swings the logic node directly. No TIA, no CDR. Must come true: responsivity and dark current at the gate; about 5,000 electrons per bit (CALC) reliably switching the node.
3. **Pass-through light.** Tiles forward light without conversion and convert only at the endpoints. Must come true: pass-through loss budget across the package; a bypass per tile that adds no conversion.
4. **Circuit hub through Kache Kore.** Predicted traffic gets a light path set up in advance, so there is no router on the path. Must come true: set-up time short against kernel launch; hub bandwidth at 16 TB/s GPU bisection.

Fixed overhead budget: 25 to 30 ps is the sum of items 1 to 3 (ARCHITECTURE item 2 caveat: each needs a measured number). If the sum misses, the crossover rule in section 3 gives the distance where electrical wins again.





Target bands, not one number (proposed):

| Reach | Electrical comparator | Optical route | Grade |
|---|---|---|---|
| Under 2 mm (UCIe-A class) | PHY ns-class, 0.25 pJ/bit | Circuit hub + pass-through (5.2, 5.3) | Speculative at sub-ns |
| 2 to 20 mm | PHY + 50 ps/mm | Glass light layer (5.1) | Speculative; F must be under P |
| Over 20 mm | PHY + repeated Cu | Glass light layer + shared laser (5.5) | Speculative |
| Below ~1 mm, vertical | hybrid bond, electrical | not optical; stays electrical (5.8) | Grounded |

The phrase "always" holds only if F ≤ P. Current precedent has F in the nanoseconds (CPO under 10 ns, Ayar under 25 ns end-to-end), so the claim cannot be met today on precedent. Under V2, it becomes a set of checkable targets: F below the measured PHY latency, and 1 Pbps at 10 fJ/bit (or a stated alternative).

## 7. Thermal notes

- Hybrid-bonded SRAM under logic is the floorplan approach and matches the Samsung thermal claim. Keep it.
- The optical layer has the tightest temperature limit. The M1000 modulators are stable to 105 °C with feedback, and this design's self-heating limit is also Tj ≤105 °C (OPERATING-RANGE.md). Keep it cool, see 5.6.
- Absolute 3D stack temperature limits are not in the Tasa abstract. The full paper is needed before any limit is stated.

## 8. Decisions for Francis (decision cards)

1. **What does "always faster than electrical" mean?** Options: (A) one fixed target, sub-100 ps optical overhead (speculative); (B) per-reach targets with the fixed overhead below the measured electrical PHY (recommended, keeps the claim checkable); (C) dual-rail: electrical under the crossover distance, optical beyond (grounded, breaks "always").
2. **Energy target for the 1 Pbps fabric:** keep 10 fJ/bit (speculative, needs shared laser and 200 Gb/s wavelengths), or set a grounded target near 0.1 to 0.25 pJ/bit (UCIe-A class) until the speculative items are measured.

## 9. Downstream impacts (for the coordinator)

- **Floorplan X9 (`docs/v2/intel/eventide/packaging/floorplan-x9.md`)**: the 2.6 to 2.9 ns hop figures include router and fabric time. Re-model with F in the tens of ps and a separate router term. Results will shift.
- **Floorplan B3 layout**: 5.6 needs the glass light layer and modulators thermally isolated from the 115 to 140 °C logic. Check the bottom ZAM edge placement.
- **ZAM (`Intel/Eventide/Tile/ZAM`)**: V1 says ~5 to 6 TB/s. Floorplan is 42 TB/s peak at 1.2 pJ/bit. The floorplan already counts ZAM array power (1.2 pJ/bit) and memory-controller power (0.6 pJ/bit) separately from the 10 W fabric, so there is no conflict. Keep that split visible in any power budget.
- **Eventide index and tile catalog**: "0.08 pJ/bit", "448 Tbps", "−70%", "PAM-8" are V1 claims. V2 changes them to targets, so the V1 pages need a V2 note, not an edit.
- **Kache Kore (`tile-catalog.js`)**: the centre hub idea (5.2) makes Kache the optical circuit hub. Its own V2 page must reflect this.
- **Killer S1 and Klangkerne (SoRT)**: "FOveros 2.0 hybrid bond at 0.4 µm" is a vertical bond claim. Separate it from the photonic fabric wording (5.8).
- **Elementalist V2 (GPU link to the fabric)**: 16 TB/s GPU bisection and the 4 GPU tile model need the circuit hub timing (5.2).
- **Lunar Eclipse / CPU tiles**: no direct impact on this page. The floorplan's CPU-block grouping cost depends on hop latency, so it moves with the floorplan re-model.
- **Lightmatter**: V1 names Lightmatter as the photonic IP. M1000 uses SerDes and PAM4. V2 claims of "no SerDes" differ from the partner's shipping product. Confirm the partner position before a public claim.

## 10. Sources

- Lightmatter Hot Chips 2025 deck, `lightmatter.co/wp-content/uploads/2025/08/57-lightmatter_hotchips_2025_final.pdf`
- Ayar Labs Hot Chips 2025 deck, `hc2025.hotchips.org/assets/program/conference/day2/83_Ayar_Labs_Stojanovic_final.pdf`
- Intel Foveros Direct tech brief, `intel.com/content/dam/www/central-libraries/us/en/documents/2025-11/foveros-direct-3d-tech-brief.pdf`
- Tom's Hardware, "The current state of Hybrid Bonding in 2026", `tomshardware.com/tech-industry/semiconductors/hybrid-bonding-roadmap-examined`
- Tom's Hardware, glass substrate roadmap, `tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined`
- UCIe primer (ecrionix) as cited in `initial-latency-research.md`. UCIe 3.0 overview: search result only, not fetched.
- Tasa, arXiv 2508.07252 (partial; abstract only)
- UCIe SNIA SDC23 deck (DasSharma), slide 35 KPI table, `snia.org/sites/default/files/2025-05/SNIA-SDC23-DasSharma-SoC-Construction-Using-UCIe.pdf`
- NewGen V1 pages: `Intel/Eventide/index.html`, `Intel/Eventide/Tile/ZAM/index.html`, `Intel/Eventide/Tile/KillerS1/index.html`, `Intel/Eventide/assets/tile-catalog.js`

Not verified in this pass: the optical circuit switching precedent in 5.2 (named generically, no source pulled); PowerVia numbers (Intel newsroom page failed to load); UCIe 3.0 spec text.
