# Eventide V2: tile mosaic (overview)

Status: DRAFT v2, thread "Design the Eventide tile mosaic and audio V2". Planning doc. Labels (G = grounded in shipping silicon or published precedent, S = speculative) stay in this doc. Pages get at most one footnote.

## V1 framing (quoted verbatim from the V1 pages on main)

- HNPU: "256 TOPS. On the World's Most Advanced Node." / "Sole Intel IP"
- LPNPU: "88 TOPS. Under One and a Half Watts."
- BionzXR: "Camera-Grade. Codec-Complete." / "The first camera-grade transcoder in a consumer mobile APU"
- MFX: "Streaming Without the Tax." / "Decode-First Design Philosophy"
- IPU: "201 Megapixels. Zero Compromise."
- Klangkerne: "Ray traced. In silicon." / "The world's first fully vertically integrated audio stack on a consumer APU"
- GNA: "The Engine That Never Sleeps"
- Display: "One Controller. Six Displays. No Limits."
- ZAM: "Eventide breaks from convention — the base configuration uses no DDR memory at all."
- Killer S1: "Eight Bands. One Intelligence."
- I/O: "Every Wire. Every Protocol. One Tile."
- PSM: "Security Beneath the Software"
- Sonoral: "Five blocks. One deadline." (in the Sonoral page), AcoustX: "The open, royalty-free API for hardware acoustic ray tracing."

All V1 tile pages carry the footer "Not a real product · All specifications are fictional". Keep that footer out of pages; it is an internal label.

## Kept decisions (coordinator, do not re-ask)

- ZAM: one die size across NewGen, 13.84 x 12.0 mm. X9 has 8 stacks and 2 TB, about 42 TB/s peak, about 1.2 pJ/bit. ZAM is DVFS-scaled, never gated, one unified pool.
- Memory controller on 14A-E: 2 ECC ZAM controllers plus one DDR5 / LPDDR5X / CAMM2 / DDR6 / LPDDR6X controller.
- BionzXR: 8 Sony-class cores, 35 mm2 on 06E, never smaller than MFX.
- IPU: 06E, beside BionzXR.
- Display: its own tile, holding late-warp engine, beam-raced slice warp, HW XeLL and flip metering.
- 4 SoRT dies and 2 Killer S1.
- All tile-to-tile data is photonic (Foveros 2.0).

## Tile table (V2 working values)

| Tile | V1 node | V2 node | V1 area / power | V2 working value | Lineage |
|---|---|---|---|---|---|
| HNPU | 04A | 04A | 256 TOPS INT2, 6-8 W | keep | Intel (sole IP) |
| LPNPU | 06E | 06E | 88 TOPS, <1.4 W | keep | Intel |
| BionzXR | 06E | 06E | 42 mm2, 18 W peak | 35 mm2, 8 Sony-class cores | Sony (BIONZ to BionzXR) |
| MFX | 14A-E | 14A-E | <=1.2 W decode | keep decode-first design | Intel QuickSync |
| IPU | 14A-E | 06E (coordinator) | 8.5 W active | 06E beside BionzXR | Sony |
| Klangkerne | 14A-E + 04A | 14A-E base + SoRT 04A | 18 mm2 + 7.2 mm2 | 4 SoRT dies (see OPEN-QUESTIONS Q3) | B&O |
| GNA | 14A-E | 14A-E | 45 mW active | keep | Intel |
| Display | 14A-E | 14A-E | n/a | keep, plus new engines | Sony XCD-LED (iDP target) |
| ZAM | controller 14A-E | 13.84 x 12.0 mm, 8 stacks | 5-6 TB/s (base) | 42 TB/s X9 peak (kept) | Intel (no member) |
| Killer S1 | 14A-E | 14A-E | <50 mW idle | 2 per X9 (kept) | OPPO |
| I/O | 14A-E | 14A-E | TB6 4 ports | external ports stay electrical | Intel |
| PSM | 14A-E | 14A-E | dual root of trust | keep | Intel vPro |

## Global rules applied to every tile doc

1. Tile-to-tile data is photonic. Off-package ports (Thunderbolt, PCIe to cards, USB, Ethernet, display connectors) stay electrical at the package edge. See OPEN-QUESTIONS Q1.
2. Every V1 number is re-checked. Errors found are listed in each tile's ledger with status FLAG and a proposed fix.
3. Surpass items carry precedent and a G or S label. Lineage comes from the NewGen members listed on the NewGen site (Sony, B&O, OPPO, Lightmatter, Ford, ASUS/ROG, and others).
4. Nothing here changes a page on main. Pages are built after the coordinator closes the open questions.

## Cross-tile links

- ZAM feeds HNPU, Druid, Elementalist, BionzXR, IPU and LPNPU through the unified pool.
- Display receives frames from Elementalist and Druid. Its late-warp engine reads head pose from the LPNPU presence path.
- Klangkerne's SoRT die shares BVH data with the GPU through Kache Kore (see audio/sonoral.md).
- Killer S1 and I/O share the "Need Technologies" QoS stack (name to confirm, Q12); PSM monitors DMA and throttles both.
