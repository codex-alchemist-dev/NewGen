# FOveros 2.0 V2: science ledger, surpass list, open questions

Status: Dec 15 2026, coordinator round "hammer down the nodes on impossibility". Part 1 checks every V1 claim. Part 2 lists technologies that beat V1. Part 3 lists the questions only Francis can answer. Source files: `V1-FRAMING.md` (511 verbatim lines, every FOveros 2.0 and photonic line in the V1 pages). CALC = our arithmetic. Sources are cited inline.

## Part 1: V1 claims ledger

Each row: the V1 wording (verbatim, file), the physical mechanism, the real precedent, and the gap. Units as written.

| # | V1 claim (verbatim) | File | Mechanism | Precedent | Gap |
|---|---|---|---|---|---|
| 1 | "448 Tbps aggregate photonic bandwidth" | `Intel/Eventide/index.html` | ring-modulator lanes, WDM | Lightmatter M1000: 114 Tbps (Hot Chips 2025). TSMC COUPE gen 3: 12.8 Tbps. Intel OCI: 4 Tbps per chiplet | 448 Tbps is about 3.9× M1000, or about 112 OCI chiplets (CALC) |
| 2 | "0.08 pJ/bit (vs ~2.5 pJ/bit electrical)" | `Intel/Eventide/index.html` | modulator + driver + receiver energy; laser excluded | Intel OCI: 5 pJ/bit co-packaged vs about 15 pJ/bit pluggable. CPO review: 4.6 to 7 pJ/bit | 0.08 is about 60× below OCI's shipping 5 pJ/bit, and the laser is not in the number (see 5.5) |
| 3 | "×31 Signal efficiency vs copper at bandwidth" | `Intel/Eventide/index.html` | 2.5 ÷ 0.08 = 31.25 (arithmetic holds). Baseline as stated by V1: Foveros 1.0 copper at 2.5 pJ/bit | UCIe-A: 0.25 pJ/bit (UCIe primer) | Coordinator ruling: the ×31 stays with its baseline stated (copper at 2.5 pJ/bit). Footnote: against UCIe-A at 0.25 pJ/bit the ratio is about 3× (CALC) |
| 4 | "−70% Tile-to-tile latency vs Cu Foveros 1.0" | `Intel/Eventide/index.html` | conversion steps removed | none sourced for Foveros 1.0 | no absolute ns; baseline not sourced |
| 5 | "−70% latency vs DRAM" | `CPU/Venusmont/index.html` | memory-path latency | none sourced | different baseline from row 4; coexists only if named |
| 6 | "roughly 70% lower latency than DDR6 DRAM" | `CPU/SolarEclipse/index.html` | memory-path latency | none sourced | DDR6 is not a shipping part; baseline unsourced |
| 7 | "PAM-8 · 1310nm" | `Intel/Eventide/index.html` | 3 bits per symbol, O-band | M1000: PAM4 112G; TFLN 512 Gb/s per λ (PAM4, Part 2) | no PAM-8 optical precedent found; coordinator ruling: PAM-8 is the format on lanes driven without SerDes |
| 8 | "0.4µm pitch" SoRT hybrid bond (copper; plain Foveros after the Dec 16 naming call) | `Tile/Klangkerne/index.html`, `assets/tile-catalog.js` | copper-to-copper bond pads | TSMC SoIC 6 µm (2025); Foveros Direct 9 µm (Clearwater), 3 µm next; imec 200 nm wafer-to-wafer, overlay below 40 nm; CEA-Leti 1 µm die-to-die | 0.4 µm = 6.25 M pads/mm² (CALC), about 225× TSMC's 6 µm pad density (27,800/mm²). Speculative stretch |
| 9 | "+38µm package height" | `Tile/KillerS1`, `Klangkerne` | die thickness + bond | none needed | consistent with V1's 7.2 mm² die; V2 uses four SoRT dies in two 2-high stacks (Dec 16) |
| 10 | "0.02 ms" handoff | `Tile/Klangkerne`, tile-catalog | software IR → convolution handoff | none | a software-level number, not a link latency; label it |
| 11 | "<2ns signalling" | `scripts/generate-eventide-skus.js` ("Memory Coherency") | PHY + adapter | SNIA UCIe deck: under 2 ns TX+RX incl. adapter and PHY | consistent with the bound |
| 12 | "zero-copy · <8 ns" | `GPU/Elementalist/index.html` | fabric + coherency | ZAM page: Kache Kore access ~8 ns | consistent only if labelled as zero-copy access, not signalling |
| 13 | "on-package silicon photonic waveguides to deliver sub-2-nanosecond tile-to-tile latency" | `GPU/Elementalist/index.html` | waveguide flight + conversion | SNIA < 2 ns; flight 7 to 14 ps/mm (ARCHITECTURE) | consistent with the headline 25 to 30 ps overhead |
| 14 | "over 3.2 TB/s aggregate bisection bandwidth" | `GPU/Elementalist/index.html` | four-tile bisection | floorplan model: 16 TB/s GPU bisection | Ruling: V1 updated to the floorplan's 16 TB/s. 16 TB/s satisfies "over 3.2 TB/s" |
| 15 | "448 Tbps, −70% latency vs copper, 0.08 pJ/bit." | `GPU/Elementalist/index.html` | repeats row 1 to 3 | as rows 1 to 3 | as rows 1 to 3 |
| 16 | "Foveros 2.0 riding actual photons between tiles instead of electrons through copper" | `data/quotes.json` | physics framing | signal propagation, as V1 states it | kept as V1 wording |
| 17 | "Replaces copper die-to-die links with on-package optical signaling" | every SKU page (107) | tagline | UCIe-A is itself a copper die-to-die standard | the copper comparator should be UCIe-A (0.25 pJ/bit), not 2.5 |
| 18 | "Cross-die bond FOveros 2.0 (no bridge chip)" | `GPU/Druid/index.html` | electrical bond | EMIB-T-style bridges | this is a copper bond, so under the Dec 16 naming call it is plain Foveros, not FOveros 2.0 |
| 19 | "ZAM is FOveros-mounted on-package memory at 5–6 TB/s" | `GPU/Elementalist/index.html` | stacked DRAM, wide I/O | HBM4 is 10 µm pad pitch (Tom's Hardware 2026) | not a fabric claim; ZAM power (1.2 pJ/bit, floorplan) is a separate budget |

Physics readout (CALC): the V1 headline (448 Tbps at 0.08 pJ/bit) is about 36 W, and the ×31 ratio collapses to about 3× against UCIe-A. The V1 stats are internally consistent but compare against the wrong baselines. The stretch V2 numbers are: 1 Pbps at 10 fJ/bit (10 W), against UCIe-A at 250 W (rows 2 and 3 of Part 2 use the same comparison).

### Part 1 addendum: surrounding V1 pages (read Dec 15, standing rule: V1 outranks research)

Read in context, not just by line scan:

- **Druid** (`Intel/Eventide/GPU/Druid/index.html`): "Both nodes share the same metallization pitch in their upper interconnect layers, enabling the LP Island (06E) to bond directly to the Compute Tile (04A) through FOveros 2.0 without impedance-matching bridge logic. Data flows between the 04A and 06E dies at full fabric speed, with no protocol translation or bandwidth penalty." Table row: "Cross-die bond | FOveros 2.0 (no bridge chip)". This is an electrical hybrid bond under the FOveros 2.0 name, the 04A to 06E vertical path. V2 puts it under pillar 5A.1 and 5A.4, not the photonic fabric.
- **KillerS1** (`Intel/Eventide/Tile/KillerS1/index.html`): "Package: FOveros 2.0 Photonic Substrate. Interconnect: Lightmatter photonic fabric · unified memory." The Killer tile sits on Intel 14A-E and is attached to the photonic fabric. V2 treats it as a fabric client, not a bond.
- **Klangkerne** (`Intel/Eventide/Tile/Klangkerne/index.html`): "Stack height · Foveros 2.0", "FOveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch", "Total height added to the package: thirty-eight microns". Consistent with rows 8 to 10. "Motion-to-ear" and "412 mW" are not fabric claims.

Standing rule for this doc: V1 wording is the floor, and V2 may beat it but may not contradict it without saying so. Where research and V1 differ, both are shown.

## Part 2: surpass list

Ten technologies past V1. Each has precedent, the number it buys, and G (grounded in shipping or published silicon) or S (speculative at this scale). Numbers are from the sources cited.

1. **Thin-film lithium niobate (TFLN) modulator.** Precedent: dual-polarization TFLN MZM with EO equalizer, 512 Gbit/s per wavelength (256 per polarization), 3-dB bandwidth above 110 GHz, Vπ 4 V, insertion loss 2.5 to 2.8 dB at 1550 nm (PMC12714062). Buys: 1 Pbps at 512 Gb/s per λ needs about 1,950 wavelengths and about 122 fibres at 16 λ (CALC), against about 312 fibres at 200G. Energy per bit not reported. G (device), S (system energy). Must come true: energy per bit below 10 fJ/bit at the 512G rate, and the 4 V swing usable at core voltage.
2. **Microcomb laser.** Precedent: dissipative Kerr soliton in a 7 mm MgF2 resonator, 145 error-free lines at 10 Gb/s NRZ, 1.45 Tbps, 40 km, FEC-free at BER 1e-9 (arXiv 2111.00895). Buys: one shared source for many lanes, which is the 5.5 laser-sharing idea. Cost: about 350 mW pump (CALC: about 240 fJ/bit at the pump for 1.45 Tbps). G (generation), S (energy at pump). Must come true: the pump falls about 100× or the source runs at 100 Gb/s per line.
3. **On-package integrated laser (Intel OCI).** V1 canon: the integrated laser stands (Dec 16 call). Precedent: fully integrated silicon photonics chiplet with on-chip lasers and amplifiers, 4 Tbps bidirectional (64 × 32 Gb/s per direction), 8 DWDM λ at 200 GHz spacing, 8 fibre pairs, 5 pJ/bit co-packaged vs about 15 pJ/bit pluggable, reach 100 m (HPCwire, Intel). Buys: no external laser fibre. G. Must come true: lower pJ/bit than 5 (the 0.08 V1 figure needs about 60×).
4. **TSMC COUPE: electronic IC and photonic IC stacked on SoIC-X.** Precedent: 65 nm EIC + PIC on SoIC-X; generations 1.6, 6.4 and 12.8 Tbps; gen 3 "still in the exploratory phase" (Tom's Hardware, 2024). Buys: a photonic die bonded to an electronic die with the bond the stacking pillar already uses. G (gen 1 and 2 concept), S (gen 3). Must come true: photonic die placement under the 105 C limit.
5. **Sub-µm hybrid bonding.** Precedent: imec and EV Group 200 nm wafer-to-wafer pitch with overlay below 40 nm (ECTC 2026); CEA-Leti 1 µm die-to-die (Tom's Hardware 2026). Buys: contact density for the vertical bond and the receiverless detector bond. G (research), S (0.4 µm volume). Must come true: yield and thermal resistance at sub-µm pitch.
6. **Glass core substrate with through-glass vias.** Precedent: Absolics mass production targeted end 2026; 6 µm TGVs at aspect ratio above 15:1 (ECTC 2025); CTE 3 to 10 ppm/°C; Georgia Tech stacked glass at 220 GHz, 0.3 dB; Intel CPO prototypes on glass (Tom's Hardware, 2026). Buys: a low-warpage light layer with TGV optical I/O. G (substrate), S (waveguide loss at package scale, unsourced). Must come true: waveguide loss on glass below a few dB/cm at package routes.
7. **Electro-optic polymer modulator (silicon-polymer hybrid).** Precedent: silicon-polymer hybrid modulator up to 200 Gbit/s, described as high-temperature-resistant (PMC7445259, title only; temperature not fetched); sub-volt silicon-organic modulator (arXiv 1009.2336). Buys: low Vπ and a temperature rating relevant to the 105 C limit. G (lab), S (at 1 Pbps). Must come true: the polymer's temperature rating at the photonic layer temperature.
8. **Inter-tier microfluidic cooling.** Precedent: on-demand microfluidic cooling for stacked 3D ICs (Georgia Tech, Bakir lab, papers in the search results); near-junction limit study (2026, journal.hep.com.cn). Buys: heat out of interior tiers, which is the limit on stackception (5A.5). G (lab), S (at GPU heat flux). Numbers not retrieved in this pass. Must come true: coolant flow and pressure drop at stack depth.
9. **Optical through-glass vias (photonic TGV).** No precedent sourced in this pass. Buys: light through the glass layer vertically, which would remove the lateral-only fabric. S. Must come true: vertical coupling loss below the lateral route loss.
10. **Optical circuit switching hub through Kache Kore.** Named in 5.2. Precedent not fetched in this pass. Buys: predicted traffic with no router on the path. S for GPU bisection. Must come true: set-up time against kernel launch (unsourced).

## Part 3: open questions for Francis (the coordinator takes these to him)

**Rulings recorded (coordinator, Dec 15, per the picks below):**
- Q1: silicon microring for shipping-energy lanes, TFLN for the 1 Pbps fabric.
- Q2: integrated laser now. The microcomb is a parked path to 10 fJ/bit. The pump needs a cut of about 100× (labelled S).
- Q3: glass light layer, pending a measured waveguide loss.
- Q4: microfluidic cooling inside stacks of three or more tiers.

**Q1. Which modulator for the 1 Pbps fabric?**
- A. Silicon microring (grounded: Intel OCI, M1000, about 1 mW). Pick for shipping-energy lanes.
- B. Thin-film lithium niobate MZM (512 Gb/s per λ, 110 GHz, 4 V). Fewer wavelengths and fibres, but energy per bit is unreported.
- C. Electro-optic polymer (low Vπ, temperature-rated). Lab precedent only.
- **My pick:** A for shipping-energy lanes, B for the 1 Pbps fabric. Reason: A has shipping energy; B cuts fibre count by about 2.5×.

**Q2. Where does the laser come from?**
- A. Integrated per chiplet (Intel OCI style). Grounded, but about 5 pJ/bit today.
- B. One shared microcomb source. About 240 fJ/bit at the pump today, so it needs the pump cut about 100×.
- **My pick:** A (the V1 integrated laser, per the Dec 16 call), and B as a parked path to 10 fJ/bit.

**Q3. Glass light layer or silicon interposer?**
- A. Glass (low warpage, TGVs, waveguide loss unsourced).
- B. Silicon photonic interposer (loss known, thermal and CTE harder at package scale).
- **My pick:** A, pending a measured waveguide loss on glass.

**Q4. Inter-tier cooling on every tall stack?**
- A. Top and bottom cooling only (simpler; limits stack depth through heat).
- B. Microfluidic cooling inside stacks of three tiers or more (lab-grounded; adds a flow loop).
- **My pick:** B for stacks of three or more tiers, because the W/mm² limit in 5C depends on it.

## Downstream impacts

- Floorplan: bisection 16 TB/s satisfies V1's 3.2 TB/s; 0.4 µm pitch stays speculative; the photonic layer goes on the I/O edge (5C).
- Lightmatter: M1000 uses 1,024 SerDes and PAM4. The PAM-8 lane ruling must be checked with the partner.
- Eventide index: ×31 against UCIe-A is about 3×. Propose a V2 note, not an edit.
