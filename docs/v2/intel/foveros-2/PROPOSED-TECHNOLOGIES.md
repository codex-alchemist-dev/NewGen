# FOveros 2.0: proposed technologies

Status: proposed, not decided. Items here are not in the decided roster (TECH-ROSTER.md, 24 items) and are not in DECISIONS.md. Each item lists its mechanism, numbers where precedent gives them, and "Based on" lines for precedent. Where a number is not sourced, the row says so.

Sources are listed at the end.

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

## 2. Faceplate laser module

Mechanism: the laser sits outside the package in a hot-swappable module at the faceplate, away from the heat of the compute tiles. Light reaches the package through fibre and an edge coupler. This moves the laser's heat and reliability budget out of the stack.

Numbers:
- Laser module design output: 400 mW (UHP lasers), built on a 600 mW Raman pump platform.
- Wavelength: 1311 nm, O-band.
- Reliability: 9 FIT at 60% confidence, 23 FIT at 90% confidence. Production rating 20 FIT at 400 mW. OIF target 50 FIT for laser sources.
- Raman heritage: about 30,000 hours life test at 35 °C and 600 mW.
- Not sourced: wall-plug efficiency, fibre count per module, operating temperature range.

Based on: OIF-ELSFP-01.0 external laser small form factor pluggable (ELSFP) implementation agreement; ELSFP as a faceplate pluggable for co-packaged optics; Lumentum UHP laser reliability white paper (June 2026).

Conflict to resolve: the V2-SCIENCE ruling R3 puts an integrated laser per chiplet in generation 1, with the shared comb as the route to 10 fJ/bit. This item proposes the external module as the second route, to feed the comb source. It does not replace R3.

## 3. Known-good stack gate

Mechanism: every die is tested before bonding (known-good die). Every stack is tested after each bond step (known-good stack). Each stack is then tested again as a unit before it joins a larger stack. The test runs through die wrappers and boundary scan, so no probe pad is needed on the fine-pitch bond face.

Numbers:
- Test insertions for a 12-high stack: 3 to 12, depending on the quality level (HBM precedent).
- Alignment accuracy for stacked-die test: single-digit microns.
- Parallel test sites: 64 to 128 for DRAM; tester capacity up to 128 devices in parallel.
- Probe card cost saving: up to 80% (HBM precedent).
- Not sourced: bond yield per pad, stack yield, test escape rate.

Based on: IEEE 1838 die wrappers, IEEE 1149.1 boundary scan and IEEE 1687 IJTAG (Cadence KGD strategy note); HBM stacked-die test (SemiEngineering); latent TSV, micro-bump and hybrid-bond defects that appear after stacking or reflow (Cadence).

## 4. Optical loopback test

Mechanism: the photonic fabric tests itself. A pass-through path returns light to the sender, so each bond and each optical lane is checked through the same route that carries data. This covers the 0.4 µm bond face, where a probe cannot reach.

Numbers: none sourced. The design test is a loopback at each bond step, in the same insertion count as row 3.

Based on: optical loopback in co-packaged optics links (general practice; no sourced figure). Pass-through light (TECH-ROSTER row 4).

## 5. Deep-stack power spine

Mechanism: power enters from the backside through a TSV array, and each tier has its own switched-capacitor regulator. The regulators sit in the backside metal layers, so each tier's load stays near its regulator. The result is a short current path at every tier.

Numbers:
- Worst on-chip dynamic IR drop with BEOL integrated voltage regulators (IVRs): down 61% with front-side power, down 54% with backside power (ISLPED 2025, 3 nm chiplet).
- Backside power adds about 18% more IR-drop improvement than front-side.
- Off-chip buck with backside power: settling 100 ns. BEOL IVR with backside power: settling 10.3 ns.
- Regulator topology: switched-capacitor 2:1, 1.4 V to 0.7 V at 400 MHz.
- TSV current density above 2.5 A/mm² (Lightmatter thermal test chip, M1000 deck).
- Not sourced: conversion efficiency, current density for stacked tiers.

Based on: BEOL IVR study (Rahman et al., ISLPED 2025); buried power rails and nano-TSVs in backside PDN; Lightmatter thermal test chip TSV rating.

## 6. Ring trim loop

Mechanism: each modulator ring has a heater that holds its resonance on its wavelength. A control loop reads the ring's optical power and trims the heater. Each ring is trimmed on its own.

Numbers: none sourced for heater power. The M1000 stays stable to 105 °C with feedback.

Based on: Lightmatter M1000 thermal feedback (stable to 105 °C).

## 7. Lane spare map

Mechanism: spare wavelengths and fibres sit in each link. A fault table remaps a failed lane to a spare at boot or in service, without retraining the link.

Numbers: none sourced.

Based on: lane sparing in SerDes and DRAM repair (general practice, no optical figure sourced).

## 8. Comb clock tree

Mechanism: the comb's line spacing is a stable frequency reference. The package distributes that reference over the same light paths that carry data, so each tile can lock its clock to the comb without a separate clock tree.

Numbers: the demonstrated comb gives 145 lines at 10 Gb/s NRZ, 1.45 Tbps, 40 km, FEC-free (arXiv 2111.00895). Line spacing for clocking is not sourced.

Based on: microcomb demonstration (arXiv 2111.00895).

## 9. Link training

Mechanism: at boot, each link calibrates its rings, laser power and receiver threshold in one pass. The result is a stored map that the fabric DVFS ladder (TECH-ROSTER row 21) reads.

Numbers: none sourced.

Based on: link calibration in co-packaged optics and the M1000 feedback loop.

## 10. Edge coupler array

Mechanism: an array of edge couplers takes fibre from the faceplate module (item 2) into the glass carrier (item 1). The array is aligned in one pass for all fibres.

Numbers: none sourced for coupling loss.

Based on: fibre-to-chip edge coupling in silicon photonics (general practice).

---

## Sources

- Tom's Hardware, glass substrate roadmap examined: https://www.tomshardware.com/tech-industry/manufacturing/glass-substrate-roadmap-examined
- TE Connectivity, ELSFP: https://www.te.com/en/products/connectors/pluggable-connectors-cages/intersection/elsfp.html
- Lumentum, ELSFP reliability white paper (June 2026): https://www.lumentum.com/sites/default/files/2026-06/elsfpreliability-wp-cl-ae.pdf
- Cadence, 3D IC test and KGD strategies: https://community.cadence.com/cadence_blogs_8/b/corporate-news/posts/3d-ic-test-and-reliability-kgd-strategies-access-architecture-and-failure-mod
- SemiEngineering, HBM shifts testing left: https://semiengineering.com/hbm-shifts-testing-left-to-preserve-ai-chip-yield/
- Rahman et al., ISLPED 2025, BEOL IVR and backside PDN: https://gtcad.gatech.edu/www/papers/Rahman-ISLPED25.pdf
- arXiv 2111.00895, microcomb data transmission: https://arxiv.org/abs/2111.00895
- YAP+, pad-layout-aware yield modelling for hybrid bonding (arXiv 2511.05506), read partially: https://arxiv.org/html/2511.05506v1

Not used: the Intel newsroom glass page (returned a 404 on this pass). The TechPowerUp copy was blocked by robots.
