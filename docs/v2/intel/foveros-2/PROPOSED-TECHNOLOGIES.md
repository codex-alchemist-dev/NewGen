# FOveros 2.0: proposed technologies

Status: decided by Francis (Dec 16 02:31 PH). Item 2 (faceplate laser module) was dropped on Dec 16 (DECISIONS.md, N1). Items here are not in the decided roster (TECH-ROSTER.md, 24 items) and are not in DECISIONS.md. Each item lists its mechanism, numbers where precedent gives them, and "Based on" lines for precedent. Where a number is not sourced, the row says so.

Sources are listed at the end. Numbers marked **derived** are not sourced; each one shows its arithmetic and assumptions. They are not measurements.

## 1. Glass core carrier

Mechanism: a glass core carries the package's power and signal layers, with through-glass vias as the vertical path. This is separate from the glass light layer in TECH-ROSTER row 2: the carrier is the structural core, and the light layer runs in it.

Numbers:
- Through-glass vias at 6 µm diameter, aspect ratio above 15:1 (ECTC 2025).
- Interconnect density about 10× organic substrates (Intel's earlier figure).
- Glass CTE tunable to 3–10 ppm/°C against silicon at 2.6 ppm/°C; warpage about half of organic cores.
- Panel 510 mm × 515 mm, more than 75% of area usable for large dies (round 300 mm wafers: about 50%).
- Edge stress cut from 95 MPa to 49 MPa with edge coating.
- Dielectrics cure below 180 °C.
- Open: metallizing vias below 10 µm, and nanometre flatness across half-metre panels.

Based on: Intel glass core substrate (EMIB demonstration, NEPCON Japan thick-core test package, 78 mm × 77 mm, two 800 µm glass layers, 10 redistribution layers per side); Absolics, Covington, Georgia, 12,000 m²/year phase 1, mass production target end 2026. TrendForce places commercialisation around 2030.

Timing: the glass carrier is a 2030-class item in the public roadmap. It is listed here because the FOveros 2.0 fabric needs a glass core to carry light.

## 2. Faceplate laser module (dropped Dec 16)

Dropped. V1's integrated laser stands (DECISIONS.md, N1). No external laser module is in the design, and its numbers and sources are removed.

## 3. Known-good stack gate

Mechanism: every die is tested before bonding (known-good die). Every stack is tested after each bond step (known-good stack). Each stack is then tested again as a unit before it joins a larger stack. The test runs through die wrappers and boundary scan, so no probe pad is needed on the fine-pitch bond face.

Numbers:
- Test insertions for a 12-high stack: 3 to 12, depending on the quality level (HBM precedent).
- Alignment accuracy for stacked-die test: single-digit microns.
- Parallel test sites: 64 to 128 for DRAM; tester capacity up to 128 devices in parallel.
- Probe card cost saving: up to 80% (HBM precedent).
- Die yield (derived): with 10⁶ pads per die and a per-pad bond failure rate of 10⁻⁷, die yield is exp(−0.1) = 90.5%.
- Stack yield (derived): at 99.9% per bond interface, a 7-interface stack yields 99.3% and an 11-interface stack 98.9%.
- Test escape (derived): raw defects at 1,000 DPPM and 99% test coverage leave 10 DPPM per insertion, or 30 DPPM over three insertions.

Based on: IEEE 1838 die wrappers, IEEE 1149.1 boundary scan and IEEE 1687 IJTAG (Cadence KGD strategy note); HBM stacked-die test (SemiEngineering); latent TSV, micro-bump and hybrid-bond defects that appear after stacking or reflow (Cadence).

## 4. Optical loopback test

Mechanism: the photonic fabric tests itself. A pass-through path returns light to the sender, so each bond and each optical lane is checked through the same route that carries data. This covers the 0.4 µm bond face, where a probe cannot reach.

Numbers (derived): a loopback over 10 mm adds about 140 ps round trip (7 ps/mm each way). That is about five times the 25–30 ps conversion budget, so loopback runs as a test mode and stays out of the data path. The loopback runs at each bond step, in the same insertion count as item 3.

Based on: optical loopback in co-packaged optics links (general practice; no sourced figure). Pass-through light (TECH-ROSTER row 4).

## 5. Deep-stack power spine

Mechanism: power enters from the backside through a TSV array, and each tier has its own switched-capacitor regulator. The regulators sit in the backside metal layers, so each tier's load stays near its regulator. The result is a short current path at every tier.

Numbers:
- Worst on-chip dynamic IR drop with BEOL integrated voltage regulators (IVRs): down 61% with front-side power, down 54% with backside power (ISLPED 2025, 3 nm chiplet).
- Backside power adds about 18% more IR-drop improvement than front-side.
- Off-chip buck with backside power: settling 100 ns. BEOL IVR with backside power: settling 10.3 ns.
- Regulator topology: switched-capacitor 2:1, 1.4 V to 0.7 V at 400 MHz.
- TSV current density above 2.5 A/mm² (Lightmatter thermal test chip, M1000 deck).
- Current density (derived): a 100 mm² tier at 300 W and 1 V draws 3 A/mm². That is above the 2.5 A/mm² TSV rating, so the array needs about 1.2× the TSV area, or a higher rail voltage.
- Conversion efficiency (derived): assume 85% per regulator. Each tier then dissipates 15% of its regulated power as heat, which the thermal model must carry.

Based on: BEOL IVR study (Rahman et al., ISLPED 2025); buried power rails and nano-TSVs in backside PDN; Lightmatter thermal test chip TSV rating.

## 6. Ring trim loop (superseded Dec 16)

Superseded by DECISIONS.md N4: rings are athermal with non-volatile trim and no heater power. The heater-only numbers below are kept as the case the decision avoids.

Mechanism: each modulator ring has a heater that holds its resonance on its wavelength. A control loop reads the ring's optical power and trims the heater. Each ring is trimmed on its own.

Numbers: heater power (derived): silicon shifts about 0.09 nm per K near 1310 nm, so ±1 nm of trim needs about 11 K. With an assumed thermal resistance of 3 K/mW, that is about 4 mW per ring. The M1000 stays stable to 105 °C with feedback.

Based on: Lightmatter M1000 thermal feedback (stable to 105 °C).

## 7. Lane spare map

Mechanism: spare wavelengths and fibres sit in each link. A fault table remaps a failed lane to a spare at boot or in service, without retraining the link.

Numbers (derived): one spare wavelength per 16 gives 6.25% overhead.

Based on: lane sparing in SerDes and DRAM repair (general practice, no optical figure sourced).

## 8. Comb clock tree

Mechanism: the comb's line spacing is a stable frequency reference. The package distributes that reference over the same light paths that carry data, so each tile can lock its clock to the comb without a separate clock tree.

Numbers: the demonstrated comb gives 145 lines at 10 Gb/s NRZ, 1.45 Tbps, 40 km, FEC-free (arXiv 2111.00895). Line spacing (derived): a 1 GHz spacing is a design choice that matches tile clocks directly.

Based on: microcomb demonstration (arXiv 2111.00895).

## 9. Link training

Mechanism: at boot, each link calibrates its rings, laser power and receiver threshold in one pass. The result is a stored map that the fabric DVFS ladder (TECH-ROSTER row 21) reads.

Numbers: none sourced.

Based on: link calibration in co-packaged optics and the M1000 feedback loop.

## 10. Edge coupler array

Mechanism: an array of edge couplers takes fibre from the faceplate I/O into the glass carrier (item 1). The external laser module is dropped (item 2). The array is aligned in one pass for all fibres.

Numbers (derived): a bare facet with a 9.2 µm fibre mode against a 3 µm silicon mode loses 4.6 dB, from mode overlap. A spot-size converter that matches the mode to within 10% brings the loss to about 0.04 dB per facet.

Based on: fibre-to-chip edge coupling in silicon photonics (general practice).

---

## 11. Cooled photonic edge (decided Dec 16, post-lock change N6)

Mechanism: place the QD comb on the cool edge of the tile, next to the dock-cooled region, so its wall-plug efficiency stays near its 25 °C figure.

Basis (coordinator, Dec 16): comb WPE falls from about 30% to about 20% when hot. The laser term then rises by 1.5×. For 16-QAM the laser term goes from 0.9 to about 1.35 fJ/bit, and the 32 G total from 5.0 to about 5.4 (derived, LEDGER.md sensitivity 2).

Precedent: QD comb at 30% peak ex-facet, 25 °C, 200 mA (Sci. Rep. 2024, PMC10879486, read: abstract). No data above room temperature in that paper.

Status: decided by Francis (Dec 16, 19:14 PH card). Post-lock change, logged as DECISIONS N6. When undocked, the comb and modulators rely on normal cooling plus dynamic throttling by HWTD, with AFFINITY as its input. Floorplan placement is cross-referenced, not redesigned here.

## 12. BTO-on-silicon Pockels microring (REJECTED Dec 18, not Francis's pick)

Mechanism: a barium titanate film on the silicon ring gives a Pockels (field-driven) index change, with no carrier dynamics, so the ring needs sub-volt drive.

Numbers: r42 = 923 pm/V (Abel et al., Nature Materials 2019, read: abstract), against about 250 pm/V for the read silicon junction. The hot-edge case assumes r halves near 100 °C (assumption, unread).

Based on: Abel et al. 2019 (read: abstract). Curie temperature and r(T): unread.

## 13. Driverless two-segment drive (REJECTED Dec 18, not Francis's pick)

Mechanism: each ring has two electrode segments, binary-weighted, driven straight from logic swing. No driver amplifier and no electrical DAC. Two segments give four levels per arm, which 16-QAM needs.

Numbers: LSB junction about 6.6 fF and MSB about 13.2 fF in the read Z-shape array (Nature Communications 2024, read).

Based on: Z-shape segmented microring array (read: abstract and capacitance); segmented ring PAM-4 optical DAC (Berkeley EECS-2017-23, unread); dual-path driver co-design (doi 10.3390/mi17030370, unread).

## 14. Sub-7 fF junction on the hybrid bond (REJECTED Dec 18, not Francis's pick)

Mechanism: a microdisk or microring junction of 5 to 7 fF, bonded directly over the 04A logic through the 0.4 µm hybrid bond, so wire capacitance is close to zero.

Numbers: 0.9 fJ/bit at 25 Gb/s and 0.5 Vpp (Timurdogan et al., Nature Communications 2014, read: abstract and key figures). Demo modulator line: 0.55 fJ/bit at 7 fF, 0.5 V, cool edge, drive chain included (LEDGER.md). The cool-edge operating point depends on item 11.

Based on: Timurdogan et al. 2014 (read). Hybrid bond pitch: PROPOSED item 8 / TECH-ROSTER row 8.

## Sources

- Tom's Hardware, glass substrate roadmap examined: https://www.tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined
- Cadence, 3D IC test and KGD strategies: https://community.cadence.com/cadence_blogs_8/b/corporate-news/posts/3d-ic-test-and-reliability-kgd-strategies-access-architecture-and-failure-mod
- SemiEngineering, HBM shifts testing left: https://semiengineering.com/hbm-shifts-testing-left-to-preserve-ai-chip-yield/
- Rahman et al., ISLPED 2025, BEOL IVR and backside PDN: https://gtcad.gatech.edu/www/papers/Rahman-ISLPED25.pdf
- arXiv 2111.00895, microcomb data transmission: https://arxiv.org/abs/2111.00895
- YAP+, pad-layout-aware yield modelling for hybrid bonding (arXiv 2511.05506), read partially: https://arxiv.org/html/2511.05506v1

Not used: the Intel newsroom glass page (returned a 404 on this pass). The TechPowerUp copy was blocked by robots.
