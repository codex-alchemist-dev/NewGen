# FOveros 2.0 named technology roster

Twenty-seven named technologies for FOveros 2.0, with the physical idea behind each.

| # | Name | What it does | Physical idea | Numbers | Based on |
|---|---|---|---|---|---|
| 1 | FOveros 2.0 Photonic Substrate | Carries all tile-to-tile data as light; copper carries control and power | Silicon photonic waveguides in the package | 1 Pbps fabric (V2 spec); V1 value 448 Tbps | V1 KillerS1 and Eventide index; Lightmatter photonic fabric |
| 2 | Glass Light Layer | Glass substrate carries the waveguides between tiles | Glass core with through-glass vias; low thermal expansion (3–10 ppm/°C) | Under 0.1 dB/cm loss | Ion-exchange glass waveguides; Absolics glass core; Georgia Tech stacked glass |
| 3 | Kache Circuit Hub | Kache Kore's ports switch shared-slice traffic between tiles | Central optical switching node beside the bLLC slices | Hop cost set by row 16 | V1 Kache Kore; multi-tile fabric |
| 4 | Pass-Through Light | Light crosses a tile without a conversion step | Waveguide routed beneath or through a tile to a stacked neighbour | Fixed overhead no greater than the electrical PHY | FOveros 2.0 stacking |
| 5 | Receiverless Landing | The photodiode drives the next tile's logic directly | No transimpedance amplifier stage at the landing | Single stage at the receiving tile | FOveros 2.0 receiver design |
| 6 | Direct-Drive Modulation | Logic drives the ring modulator without a SerDes | PAM-8 lanes on the modulator driver | About 1 mW per modulator | Lightmatter M1000 modulators; V1 PAM-8 at 1310 nm |
| 7 | Shared Comb Laser | One comb source serves the whole package | Multi-wavelength comb feeds every tile's modulators | 200 Gb/s per wavelength; 3.2 Tbps per fibre at 16 wavelengths | Microcomb demonstration (arXiv 2111.00895); Intel OCI integrated lasers |
| 8 | 0.4 µm Vertical Hybrid Bond | Stacks same-size dies with dense copper-to-copper bonds (plain Foveros, copper) | 0.4 µm pitch | About 6.25 million pads per mm² | V1 Klangkerne and SoRT (V1 wording "Foveros 2.0 hybrid bond"); CEA-Leti 1 µm bond; imec 200 nm wafer-to-wafer |
| 9 | 105 °C Photonic Layer | Photonics sit on the coolest edge of the stack and hold their wavelength | Athermal rings with non-volatile trim, no heater power (DECISIONS N4) | Stable to 105 °C; heater-only case avoided | Lightmatter M1000 (feedback baseline); TiO2-clad athermal rings (Columbia, 2013); Sb₂Se₃ non-volatile trim on foundry silicon (Nature Communications 2024, s41467-024-47206-7; C-band only, 1310 nm not confirmed) |
| 10 | TFLN Dual-Pol Lane | Thin-film lithium niobate modulator carries the top tier | Dual-polarisation Mach-Zehnder modulator | 512 Gb/s per wavelength (256 per polarisation); 3 dB bandwidth above 110 GHz; Vπ 4 V | PMC12714062 |
| 11 | Copper Fallback Rail | Electrical lanes carry the traffic beyond the optical loss budget | Reserved electrical rail on the same bump map | Used past the loss budget | FOveros 2.0 dual-rail design |
| 12 | Stackception | FOveros 2.0 stacks stacked dies with no architectural tier limit | Die on die on die; stack depth set by heat and power delivery | Depth set by the W/mm² limit | 04A monolithic stacking; FOveros 2.0 cross-node stacking |
| 13 | Attojoule Link Stack | Optical links at about 10 fJ/bit (V2 target) | Comb laser, ring modulators, receiverless landing, wide-slow lanes | 10 W per 1 Pbps (10 fJ = 10,000 aJ). Reference only, not decided: overnight research puts the ledger at about 8.3 fJ if the QD comb holds about 30% wall-plug at 90–100 °C, otherwise about 11 fJ | Comb laser; ring modulators; receiverless landing |
| 14 | Microcomb Pump | One pump drives the whole comb | Single-pump microcomb | 350 mW pump; 1.45 Tbps over 40 km, FEC-free | Microcomb demonstration (arXiv 2111.00895) |
| 15 | Wide-Slow Lanes | Many slow lanes in place of fast SerDes | Silicon ring and TFLN modulators carry the fabric lanes | 1 Pbps over 122 fibres at 512 Gb/s per wavelength (TFLN); about 312 fibres at 200 Gb/s on silicon rings | Silicon ring modulators; TFLN demonstration |
| 16 | Light-Hop Router | Optical routing with a fixed hop cost | Packet routing with no circuit setup | 0.5 ns per packet; 0 ns circuit | FOveros 2.0 hop model |
| 17 | Fixed-Overhead Link | Conversion overhead stays the same at every reach | Conversion stages sized so fixed cost is independent of distance | 25–30 ps fixed; 7 ps per mm of waveguide | FOveros 2.0 hop model |
| 18 | Thirty-Eight Micron Stack Profile | Sets the total height the photonic and hybrid-bond layers add to the package | Layer thickness budget | 38 µm total | V1 Klangkerne |
| 19 | Zero-Copy Coherent Fabric | Every tile reads every other tile's memory with no copy | Hardware coherency across the photonic fabric | Under 8 ns coherent access | V1 Elementalist |
| 20 | Photonic Ray Mesh | Ray and BVH traffic moves over the light mesh | Mesh topology shared by all graphics tiles | Mesh rate follows the fabric ladder (row 21) | V1 Elementalist |
| 21 | Fabric DVFS Ladder | Fabric power follows demand in steps | Battery and docked rate steps | Battery 0.1 Pbps; docked 1 Pbps (top tier) | Multi-tile fabric |
| 22 | Dark Links | Optical lanes power off in low-power mode and wake on the copper rail | Lanes dark until a copper wake signal arrives | Battery tier 0.1 Pbps at about 1 W; silicon ring and TFLN lanes both go dark | V1 copper control and power; multi-tile fabric |
| 23 | In-Fabric Multicast and Reduce | One send reaches many tiles; partial sums reduce in the fabric | Broadcast waveguide splitters with reduce nodes | One send, many receives | Multi-tile fabric |
| 24 | Per-Frame Tile Balance | Hardware work distribution rebalances tile load every frame across the fabric | Frame-level work moves between tiles on the photonic mesh | Rebalanced each frame | Multi-tile fabric |
| 25 | Photonic Coherence Fabric | Keeps every tile's cache coherent across the mesh | Coherency messages ride the photonic mesh | Under 2 ns signalling | V1 SKU coherency line |
| 26 | Photonic Scheduling Bus | Thread Director decisions travel on the light mesh | Scheduling messages share the fabric with data | Sub-100 ns arbitration (Thread Director) | V1 Thread Director |
| 27 | Cross-Die Bond | Bonds the 04A and 06E dies with no bridge chip (plain Foveros, copper) | Direct die-to-die bond at shared metallization pitch | Bond pitch set by the 0.4 µm class | V1 Druid (V1 wording "Cross-die bond FOveros 2.0"; renamed Dec 16) |

Rows 25–27 are V1 canon: the photonic scheduling bus (V1 core section), the coherency line (V1 SKU generator), and the cross-die bond with no bridge chip (V1 Druid page).
