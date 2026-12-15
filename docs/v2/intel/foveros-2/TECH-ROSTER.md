# Foveros 2.0 named technology roster (page content, draft)

Status: draft for coordinator review. Built the same way as the 04A roster (docs/v2/intel/nodes/04A/TECH-ROSTER.md). Francis's rule for speculative items: they are welcome, and the page states them in product voice. The Basis column is internal; the page carries at most one footnote, per the page-tone rule.

Sources merged: V1 Foveros 2.0 names (Intel/Eventide/index.html; Tile/Klangkerne; Tile/KillerS1; GPU/Druid; GPU/Elementalist; CPU deep dives; Tile/ZAM), the stacking and latency rulings in FOVEROS-2-V2.md section 5 and 5C, V2-SCIENCE.md surpass list, and the multi-tile fabric notes in the Eventide repo.

Basis key: **V1** = named technology already on a V1 page. **G** = precedent exists (cited in FOVEROS-2-V2.md section 4). **S** = speculative, with the condition that must hold noted. Numbers marked CALC are arithmetic from the figures shown.

| # | Name | What it does | Physical idea | Numbers | Basis | Source |
|---|---|---|---|---|---|---|
| 1 | FOveros 2.0 Photonic Substrate | Carries all tile-to-tile data as light; copper carries control and power only | Silicon photonic waveguides in the package replace the electrical die-to-die lanes | ~1 Pbps aggregate fabric (V1 448 Tbps superseded by V2 target) | V1 + G | KillerS1, Eventide index |
| 2 | Glass Light Layer | Glass substrate carries the waveguides | Glass core with TGV-routed light paths; low CTE (3–10 ppm/°C) | Waveguide loss to be measured (open) | G (glass) / S (light layer) | Absolics 2026 glass core; Georgia Tech stacked glass (220 GHz at 0.3 dB) |
| 3 | Kache Circuit Hub | Kache Kore's ports switch shared-slice traffic between tiles | Central optical switching node next to the bLLC slices | Hop count set by the router rule below | S | FOVEROS-2-V2.md 5.2 |
| 4 | Pass-Through Light | Light crosses a tile without a conversion step | Waveguide routed beneath or through a tile to a stacked neighbour | Fixed overhead F ≤ electrical PHY (per the crossover rule) | S | FOVEROS-2-V2.md 5.3 |
| 5 | Receiverless Landing | Receiving photodiode drives the next tile's logic directly | No transimpedance amplifier stage at the landing | Responsivity and bond capacitance to be measured | S | FOVEROS-2-V2.md 5.4 |
| 6 | Direct-Drive Modulation | Logic drives the ring modulator without a SerDes | PAM-8 lanes on the modulator driver, no serialiser | MRM about 1 mW (Lightmatter precedent) | G (MRM) / S (no SerDes) | Lightmatter M1000 MRM; V1 PAM-8 · 1310 nm |
| 7 | Shared Comb Laser | One comb source serves the package | Multi-wavelength comb feeds every tile's modulators | 200 Gb/s per wavelength (CALC: 16 λ × 200 = 3.2 Tbps per fibre) | G (lab comb) / S (package) | arXiv 2111.00895 (145 lines); Intel OCI integrated lasers |
| 8 | 0.4 µm Vertical Hybrid Bond | Stacks same-size dies with dense copper-to-copper bonds | Hybrid bond at 0.4 µm pitch, about 6.25 M pads/mm² (CALC) | 225× TSMC's 6 µm pad density (CALC) | G (1 µm bond) / S (0.4 µm) | V1 Klangkerne/SoRT; CEA-Leti 1 µm; imec 200 nm W2W (research) |
| 9 | 105 °C Photonic Layer | Photonics sit on the coolest edge of the stack and hold their wavelength | Thermal isolation plus ring feedback control | Stable to 105 °C with feedback (Lightmatter precedent) | G | Lightmatter M1000 |
| 10 | TFLN Dual-Pol Lane | Thin-film lithium niobate modulator at high rate per wavelength | Dual-polarisation TFLN MZM | 512 Gb/s per λ (256 per polarisation); 3 dB above 110 GHz; Vπ 4 V | G (demo) | PMC12714062 |
| 11 | Copper Fallback Rail | Electrical lanes take over when the optical loss budget is exceeded | Reserved copper rail on the same bump map | Used only past the loss budget | S | FOVEROS-2-V2.md 5.7 (reserve) |
| 12 | Stackception | Foveros 2.0 stacks stacked dies with no architectural tier limit | Die-on-die on die-on-die; the practical cap is heat and power delivery | Stack depth set by the W/mm² limit | S | Francis canon; FOVEROS-2-V2.md 5A.5 |
| 13 | Attojoule Link Stack | Optical link energy at about 10 fJ/bit | Comb laser, EO rings, receiverless landing, wide-slow lanes | 10 W per 1 Pbps (CALC: 10 fJ × 1e15 b/s) | S | FOVEROS-2-V2.md 5B; Francis decision (kept 10 fJ/bit) |
| 14 | Microcomb Pump Route | Route from today's pump to the 10 fJ/bit target | Comb pump cut by about 100× from 350 mW class | Pump 350 mW ≈ 240 fJ/bit at 1.45 Tbps (CALC) | S | arXiv 2111.00895; V2-SCIENCE Q2 |
| 15 | Wide-Slow Lanes | Many slow lanes in place of a few fast SerDes lanes | 1 Pbps over about 312 fibres at 16 λ × 200 Gb/s (CALC) | 312 fibres for 1 Pbps | S | V2-SCIENCE Q1 |
| 16 | Light-Hop Router | Optical router with fixed hop cost | Packet routing adds 0.5 ns per packet; circuit setup 0 ns | GPU→MC 0.41 ns / 0.91 ns hop (model) | S (router 0.5 ns) | Coordinator ruling 5C |
| 17 | Fixed-Overhead Link (25–30 ps) | E-O/O-E overhead held at one fixed value at every reach | Conversion stages sized so fixed cost is independent of distance | 25–30 ps fixed; 7 ps per mm of SiN waveguide | S (target) | Coordinator ruling 5C; V1 "−70% latency" superseded |
| 18 | Thirty-Eight Micron Stack Profile | Total height added to the package for the photonic layer | Layer thickness budget for the stacked photonic and hybrid-bond layers | 38 µm total | V1 | Klangkerne V1 page |
| 19 | Zero-Copy Coherent Fabric | Every tile reads every other tile's memory with no copy | Hardware coherency across the photonic fabric | Under 8 ns coherent access (V1 Elementalist) | V1 | Elementalist V1; Eventide index |
| 20 | Photonic Ray Mesh | Ray and BVH traffic moves over the light mesh | Mesh topology shared by all graphics tiles | Mesh rate set by the fabric DVFS ladder | V1 | Elementalist V1 |
| 21 | Fabric DVFS Ladder | Fabric power follows demand in steps | Battery, docked and Unleashed rate steps | Battery ~0.1 Pbps; docked ~1 Pbps; Unleashed ~8 Pbps (demand ceiling) | S | multi-tile fabric notes |
| 22 | Dark Links | Optical lanes power off in low-power mode and wake on the copper rail | Lanes dark until a copper wake signal arrives | Battery fabric ~1 W at 0.1 Pbps (CALC) | S / V1 (copper control) | Eventide V1 copper control and power |
| 23 | In-Fabric Multicast and Reduce | One light source delivers the same data to many tiles; partial sums reduce in the fabric | Broadcast waveguide splitters with reduce nodes | One send, many receives | S | multi-tile fabric notes |
| 24 | Per-Frame SFR Balance | Split-frame rendering load is rebalanced each frame over the fabric | Frame-level work moves between tiles on the photonic mesh | Rebalance each frame | S | multi-tile fabric notes |

## Notes for the coordinator

- Numbers marked (CALC) come from arithmetic in V2-SCIENCE.md, not from a measured source.
- Row 17 is the headline "always faster than electrical" rule. It is a target. The electrical PHY bound from SNIA is under 2 ns TX+RX including adapter and PHY.
- Rows 15 and 22 depend on Q1 (silicon ring generation 1 with TFLN for 1 Pbps) and are open.
- Row 2 needs a waveguide loss measurement before it can be used as a claim.
- Count: 24 items, within the 20–30 range.
