# V1 Eventide: `tile-catalog.js` line-by-line audit

Overnight research (not V2). `tile-catalog.js` feeds the hub's clickable tile map (short blurb plus detail bullets per tile). Every detail bullet was checked against the hub, the tile pages and `skus.json`. The left column quotes the catalog verbatim. Items already covered elsewhere point to their file. New items are marked **NEW**.

## 1. Universal claims that the SKU data contradicts (NEW)
| Catalog says | Data / pages say | Verdict |
|---|---|---|
| HNPU: "the primary AI inference engine on **every** Eventide part" | Atom 500 / Atom Ultra 500: "No HNPU" (hub, family pages). Core i500: "No NPU (AI disabled)" | **Conflict.** True for Core 500 (low config), Ultra and Xeon only. |
| ZAM: "the primary memory for **every** Eventide SKU" | Core i500: "Up to 256 GB DDR6 (conventional — no ZAM)". Atoms: "on-package LPDDR6X (no ZAM, no DDR6)" (skus.json) | **Conflict.** True for Core 500, Ultra and Xeon (69 of 107 SKUs have no ZAM: 20 i500 + 24 Atom + 25 Atom Ultra). |
| LP Island: "present on **every** Eventide SKU — even fanless, GPU-less parts" | Core i500 "No Low Power Island" (hub, family page, skus.json: UHE/LPE = 0 on all 20) | Conflict (dossier 16) |
| Druid: "**always present** regardless of whether an Elementalist GPU tile is also on package" | Core i500 F-suffix "No iGPU (F-suffix — discrete GPU required)" (skus.json) | **Conflict** for F SKUs |

The pattern: the catalog was written for the Core Ultra / Xeon shape and never caught up with Core i500 and the Atoms.

## 2. Spec conflicts (already logged)
- Compute: "per-tile 24MB L3 slice" vs 12 MB on the CPU pages (CROSS-CHECKS §1). Venusmont "Scalar Parallel Engine" vs hub "SPammable E-Core" (GLOSSARY §2).
- Kache: "cache interposer that every other tile connects **through**", "04A / 06E hybrid interposer" (dossier 13).
- I/O: "PCIe 7.0/6.0 root complex, Thunderbolt 5 controller, and USB4 Gen 4×2" (dossier 06).
- Display: "eDP 1.5, Intel×Sony eDP 2.0 (over PCIe 7.0), DisplayPort 2.1 UHBR20 and HDMI 2.1 FRL" (dossier 07).
- PSM: "TPM 2.1" (not a real version), "Owns platform-wide power sequencing" (dossier 08).
- Killer: "up to two **X1** chips" (dossier 11).
- GNA: "milliwatt-class power" (CROSS-CHECKS §4: four magnitudes).
- Thread Director node 04A (CROSS-CHECKS §9).
- LP cluster "06E/14A-E tiles (Arc Druid, BionzXR, LPNPU)", all three of which are 06E (dossier 16).

## 3. Brand and structure (NEW)
1. **SoRT is "marketed under the AcoustX™ platform brand alongside Klangkerne."** The Sonoral page frames AcoustX as the **open, royalty-free specification** and Sonoral as Intel's implementation ("DXR is the spec; RTX is the machine"). By that logic SoRT would be marketed as Sonoral, not AcoustX. The catalog is also the only place that puts ™ on AcoustX.
2. **No LPNPU entry.** It's the only tile on every hub diagram with no catalog object. It also has no `tile-sizes.js` box (AREA-AUDIT §2.5).
3. **SoRT has its own catalog entry** while Klangkerne's text says they "function as independent tiles". That's consistent, but it means the catalog counts 19 entries including SoRT and excluding LPNPU. With LPNPU it would be 20. The hub says "12 Discrete Tile Domains".
4. **Elementalist: "VR-native output hardware (VRV1/VRV2 codec blocks) ships on every Elementalist tile"**, while BionzXR lists VRV1/VRV2 as its own codecs (ownership overlap, dossier 09 Q4).

## 4. Consistent with the pages (spot-checked, OK)
- V8 firing order "1-4-6-3-8-5-7-2", "effective 10 GHz across 8–40ms" match the hub and Solar Eclipse page. (The firing order matches no real Ford V8: dossier 18.)
- SoRT "2.67ms" deadline, "118mW typical vs 1.8W+" CPU (Sonoral table: 1,840 mW CPU vs 118 mW SoRT), "38 microns", "0.4µm", "0.02ms" all match the Klangkerne and Sonoral pages.
- Klangkerne "18mm²", SoRT "7.2mm²" match.
- MFX "roughly 35% lower power than prior-generation QuickSync" matches the MFX hero "−35% Power vs PTL".
- 2DKanvas "no shader cores … on this die" matches the hub ("Zero 3D ALUs. Zero shaders. Zero Z-buffers.").
- GNA "Intel® Smart Sound Technology" is a real Intel brand (Intel SST), used correctly.
- Kache "Shared across CPU, GPU and NPU tiles simultaneously" matches the hub.

## 5. Takeaway (no decisions)
The catalog has two kinds of drift: stale specs (TB5/PCIe 7/eDP 1.5/HDMI 2.1/24 MB L3/X1/TPM 2.1) and **"every SKU" universals** that the 107-SKU data disproves for Core i500 and the Atoms. Any V2 data file would need per-family applicability fields rather than "every".
