# V1 Eventide: blocks the V1 text implies but never gives a tile

Overnight research (not V2). This is narrow on purpose. It lists only silicon that **V1's own words** require but that has no tile page, catalog entry or render box. Proposals for *new* tiles live in the sibling thread `research-overnight/missing-tiles/` (26 cards, ranked shortlist), which this does not duplicate. Nothing here is a proposal.

| # | Implied block | V1 words that imply it (verbatim, source) | Has a tile page? | Catalog? | Render box? |
|---|---|---|---|---|---|
| 1 | **Memory Controller tile** | "Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted", "ZAM Memory Controller" (hub 1230); "Intel 14A-E Controller" (ZAM page) | ✗ (folded into ZAM page) | ✗ (only `zam`) | ✗ (only ZAM modules) |
| 2 | **FOveros 2.0 base tile / photonic substrate** | "compute logic with DRAM stacks on the FOveros 2.0 base tile" (hub 1235); ZAM "mounted directly on the FOveros 2.0 photonic substrate" | ✗ | ✗ | ✗ |
| 3 | **Laser source for the photonic fabric** | "PAM-8 silicon photonic ring modulators; 1310nm wavelength" (hub 109, 162). Ring modulators need an external or on-package light source, which V1 never places | ✗ | ✗ | ✗ |
| 4 | **Copper control network** | "Hybrid copper+photonic; copper used for low-latency control paths" (hub 111); "Copper hybrid fallback" (hub 163) | ✗ | ✗ | ✗ |
| 5 | **Thermal Monitor Mesh** | "Thermal Monitor Mesh" feeding the TD (TD 175); hub: "Continuous per-core voltage-frequency profiling. Feeds V8 HyperBOOST with real-time thermal headroom data" | ✗ | ✗ | ✗ |
| 6 | **PMIC / power delivery** | "PMIC pre-programmed from predicted load" (TD 56); dock "feeds the package directly — up to 2,000W" | ✗ | ✗ | ✗ |
| 7 | **Platform PUNIT** | "Platform PUNIT · all-tile sleep/wake sequencing" (hub PSM card 1378) | ✗ (PSM page is security-only) | (PSM bullet "power sequencing") | ✗ |
| 8 | **TDT NPU on PSM** | "a dedicated NPU on the PSM tile" (PSM page) | ✗ | ✗ | ✗ |
| 9 | **LPNPU** | Its own tile page and hub card | ✓ | **✗** | **✗** |
| 10 | **Resonant clock mesh** | "Multi-Vt adaptive body biasing; resonant clock mesh" (hub node table, line 61) | n/a (node feature) | ✗ | ✗ |
| 11 | **5G modem** | Killer "5G Sub-6/mmWave cellular share the same tile" (catalog); "Dual 5G mmWave on-device backup" (Killer page) | inside Killer page | inside `killers1` | inside Killer box |

## Notes (no decisions)
- Items 1–4 are the **package's own infrastructure**: base, light source, control wires, memory controller. V1 describes them in passing and never draws them. A physical V2 floorplan has to place them. The V2 floorplan already has a 14A-E MC tile and a photonic zone at the top edge, per project memory.
- Items 5–8 are **power and telemetry plumbing**. V1 credits each to a different owner (TD, PSM, PUNIT), which matches the ownership overlap in CROSS-CHECKS §4.
- Item 9 (LPNPU) is the clearest omission: a real tile with a page, missing from both data files.
- The sibling `missing-tiles/00-V1-BASELINE.md` also records SKU-page-only technologies (TME-MK, QAT/DSA/IAA/DLB, UPI, UFS 5.0, and others), so they are not repeated here.
