# V1 Eventide: tile-to-tile connection map

Overnight research (not V2). This file lists every tile-to-tile link that V1 actually states, with its type and source. It's for floorplan and adjacency work. No layout is proposed.

## 1. V1's placement rule (the only explicit one)
`tile-catalog.js`, Kache Kore entry:
> "Kache Kore sits at the physical center of the Eventide package. Every tile — Compute, LP Island, GPU, HNPU, ZAM, and every ancillary die — attaches to it directly over the FOveros 2.0 fabric, rather than routing through a neighbor tile."
> "Placement on the package is not arbitrary: tiles that are most latency-sensitive to Kache Kore (**Compute, LP Island, HNPU, ZAM**) sit in the **innermost ring** around it. Tiles with looser latency budgets (**wireless, camera, security, display**) sit in the **outer ring**, furthest from the cache fabric."

Hub, Kache section: "directly connected to every tile on the SoC via FOveros 2.0 photonic short-path."

**Ring summary (V1):**
- Center: Kache Kore.
- Inner ring: Compute ×4, LP Island, HNPU, ZAM.
- Outer ring: Killer S1 (wireless), IPU (camera), PSM (security), Display.
- Not placed by V1: E1080 ×4, Druid, BionzXR, MFX, 2DKR, LPNPU, GNA, Klangkerne+SoRT, I/O, Thread Director.

Context only (V2 floorplan memory, not V1): the locked V2 X9 layout B6c keeps Kache central with CPUs on its N/S faces and E1080s on its corners. It puts the ZAM bank on the bottom edge, which differs from V1's inner-ring ZAM. That's allowed under the all-photonic rule, where distance barely changes latency (V2 finding: hops 2.6–2.9 ns). It's recorded here as a difference, not a problem.

## 2. Stated links

Type key:
- **P** = FOveros 2.0 photonic data path (hub: "every tile-to-tile data path")
- **HB** = hybrid bond / direct bond (copper, labelled FOveros by V1)
- **L** = logical/control relationship (signals, co-pilot, scheduling), physical path unstated
- **?** = "direct" with no medium given

| From → To | Type | What flows | Source (verbatim fragment) |
|---|---|---|---|
| every tile ↔ Kache Kore | P | cache traffic | catalog "attaches to it directly over the FOveros 2.0 fabric"; hub "directly connected to every tile" |
| E1080 ×4 ↔ E1080 | P | coherency, work distribution | hub "Up to four tiles fused via FOveros 2.0 photonic fabric into one GPU"; Elementalist "<2 ns tile-to-tile", "3.2 TB/s bisection" |
| E1080 → Kache | P | BVH nodes, mips, constants | TD/Elementalist "Completed nodes stream into Kache Kore … zero-copy, sub-8ns" |
| ZAM ↔ compute fabric | P (substrate-mounted) | memory | ZAM "mounted directly on the FOveros 2.0 photonic substrate"; catalog "ZAM controllers feed the compute fabric directly" |
| ZAM coherency | P | coherency | ZAM "coherency protocol operates over FOveros 2.0's photonic interconnect at sub-2 ns signalling" |
| SoRT → Klangkerne | **HB** (0.4 µm, ASSI 2.0, "Foveros 2.0 hybrid bond") | parametric impulse response | Klangkerne "hands a parametric impulse response across the hybrid bond", "0.02 ms" handoff, "+38 µm" stack |
| GNA → Klangkerne | ? ("direct hardware path") | wake-word / speech results | hub "Coupling: Direct hardware path to Klangkerne"; GNA "Integration: Klangkerne tile (direct coupling on uncore)" |
| LPNPU → Thread Director | L | pre-routing predictions | hub "feeds pre-routing signals to the Thread Director"; LPNPU "Hardware Thread Director Co-Pilot" |
| GNA → LPNPU / TD | L | pre-filtered telemetry | TD "the GNA continuously pre-filters low-rate telemetry streams for it at microwatt…" |
| Thread Director ↔ all cores/GPUs/NPUs | L, "lives inside the FOveros 2.0 interconnect fabric" | dispatch, power contract | TD "The Thread Director lives inside the FOveros 2.0 interconnect fabric"; "FOveros 2.0 Photonic Bus" |
| TD → ZAM memory scheduler | L | workload class | ZAM "Thread Director's workload classification feeds directly into the memory scheduler" |
| Thermal monitor mesh → TD → V8 | L | thermal headroom | hub "Feeds V8 HyperBOOST with real-time thermal headroom data" |
| Killer S1 Wi-Fi AFE ↔ LPNPU | ? ("tight coupling") | CSI for SONAR | LPNPU "tight coupling between WiFi analog front-end and LPNPU compute" |
| IPU → BionzXR | ? ("directly") | camera frames for encode | catalog "Feeds directly into BionzXR for hardware encode … without round-tripping through system memory"; BionzXR "Direct copper connections to the IPU 8.2 L3 cache" (dossier 09 §6.8) |
| BionzXR ↔ MFX | L | decode hand-off | catalog "works alongside the lower-power MFX tile" |
| BionzXR → Arc GPU | ? ("Arc GPU direct link") | VR encode | BionzXR "Arc GPU direct link" |
| HNPU ↔ Elementalist XMX5 | L | XeSS 5.0 split | HNPU "decoupling AI-driven temporal frame reconstruction…"; catalog "single Thread Director-coordinated AI scheduling domain" |
| HNPU ↔ LPNPU ↔ XMX5 | L | escalation ladder | HNPU Level 1/2/3 |
| Display Engine ← any GPU | L/P | frames | Display "Any GPU can output to any display simultaneously" |
| 2DKR ↔ Display / Druid | L | composition | catalog "2DKanvas takes over desktop composition…" |
| Druid (06E) ↔ 04A tiles | **HB** ("direct 06E↔04A bond … no bridge chip") | — | Druid page (dossier 16 §6.6) |
| I/O tile → NVMe / peripherals | electrical (PCIe 6.0) | storage | I/O "PCIe 6.0 ×4 directly routes to hot-swap NVMe slots" |
| Dock → package | power + cooling | up to 2,000 W | TD "A specialized cooling + power-delivery dock feeds the package directly" |
| LP cluster (LP Island, Druid, BionzXR, LPNPU) | power domain | power up/down together | catalog "power up and down together but are physically separate dies" |

## 3. Observations (no decisions)
1. **Two copper bonds carry the FOveros 2.0 name** (SoRT-on-Klangkerne; Druid 06E↔04A). V1's own "every tile-to-tile data path is photonic" rule has these two exceptions (dossier 17 §6.6).
2. **Four links say "direct" without a medium** (GNA→Klangkerne, IPU→BionzXR, BionzXR→Arc, Wi-Fi AFE→LPNPU). Under the photonic rule they would be photonic. Physically, the GNA→Klangkerne case reads like an on-die or uncore wire, since GNA is described as "on uncore" of the Klangkerne tile.
3. **The LP "cluster" is a power domain, not a physical neighbourhood** ("physically separate dies"). There's no V1 constraint that its members sit together.
4. **The Thread Director is described both as a tile and as part of the fabric.** A floorplan needs one answer (dossier 14 §6.8).
5. **The inner-ring list leaves out the E1080s**, though the GPU is Kache's heaviest client (PHR, KPA, mip pinning). V2's locked layout already puts the E1080s on Kache's corners.
