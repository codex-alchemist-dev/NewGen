# Which families carry which V1 technologies

Overnight research (not V2). This shows, per family, which of V1's tile technologies its SKUs actually carry. Use it with [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md). Before proposing something for a family, check whether that family already has it, and whether it has the tiles the idea relies on. Nothing here is decided.

**Source:** the sibling folder's 47-column matrix (`research-overnight/v1-cpu-gpu-sku/skus/sku-matrix.csv`), which is byte-identical to the 107 committed SKU pages, plus the `ram` field of `Intel/Eventide/SKU/skus.json` for memory type. "all (x–y)" means every SKU in the family has it, with the per-SKU range. "n/N" means only some do. "—" means none do.

## Per-family table (107 SKUs)

| Technology | Core 500 (12) | Core i500 (20) | Core Ultra 500 (20) | Core Xeon 500 (6) | Atom 500 (24) | Atom Ultra 500 (25) |
|---|---|---|---|---|---|---|
| UHP Solar Eclipse | — | all (4–8) | all (2–8) | all (16–32) | — | — |
| DP Sunset Cove | — | all (2–8) | all (2–4) | all (12–24) | — | — |
| SPE Venusmont | — | — | all (9–36) | all (144–288) | — | — |
| UHE Lunar Eclipse | all (2–4) | — | all (4) | all (16) | 18/24 (1–3) | all (2–4) |
| LPE Darkmont | all (2–5) | — | all (4) | all (16) | all (5–6) | all (5–8) |
| V8 HyperBOOST | — | all (8.6–9.9) | all (9–9.9) | all (9.9–10) | — | — |
| Kache Kore | all (0.5–3) | all (1–4) | all (2–4) | all (3–4) | — | — |
| Elementalist tiles | — | — | 4/20 (1) | all (1–4) | — | — |
| Druid | all (D310–D390) | 16/20 (D310–D390) | all (D310–D390) | all (D390 LP) | all (D310–D390) | all (D330–D390) |
| HNPU | all (16–36) | — | all (62–237) | all (224–256) | — | — |
| LPNPU | all (88) | — | all (20–32) | all (88) | all (88) | all (88) |
| GNA | all (4–5) | all (4–5) | all (5–7) | all (8) | all (4–5) | all (5–6) |
| ZAM (GB/s) | all (3575–4125) | — | all (3575–5088) | all (4813–5500) | — (LPDDR6X; no ZAM) | — (LPDDR6X; no ZAM) |
| DDR6 | — | all (256) | all (1024) | all (1024) | — | — |
| BionzXR | — | — | all (2–4) | all (8) | — | all (1) |
| IPU | — | all (32–64) | all (64–160) | all (201) | all (48–128) | all (64–160) |
| Killer S1 (dual = X500 class) | all (single) | all (single) | all (single) | all (single) | all (single) | all (dual on 12) |
| SoRT | all (1) | all (2) | all (2) | all (4) | all (2) | all (2) |
| Unleashed (dock) profile | — | 4/20 (300) | 4/20 (300) | 4/6 (750–2000) | — | — |

Values: core counts; V8 effective GHz; Kache GB; Elementalist tile count; Druid model; HNPU / LPNPU / GNA TOPS; ZAM bandwidth GB/s; DDR6 GB; BionzXR cores; IPU max MP; Killer S1 chips; SoRT clusters; Unleashed W.

## On every SKU (tile-level, from the hub and tile-catalog)

LP Island cores on 87 of 107 (Core i500 has none, and the 6 A3 Atom parts have no UHE; the sibling folder flags the i500 case as H9 against V1's "present on every Eventide SKU"), Thread Director + AFFINITY™, FOveros 2.0 fabric, GNA, LPNPU (all except Core i500), Klangkerne + SoRT, Killer S1, PSM, Display, I/O, MFX. Druid is on all except the 4 Core i500 F parts.

## What each family lacks (so proposals don't assume it)

| Family | Has no… | Means for proposals |
|---|---|---|
| Atom 500 (24, phones/tablets) | UHP, DP, SPE, V8, **Kache**, **ZAM** (LPDDR6X), DDR6, Elementalist, **HNPU**, BionzXR, Unleashed | Any idea that depends on Kache tiers, ZAM bandwidth or the HNPU does not reach Atom. Its AI is LPNPU 88 + GNA. |
| Atom Ultra 500 (25) | the same, except it has BionzXR (1 core) and dual Killer S1 on 12 SKUs | as Atom; media ideas can use BionzXR |
| Core 500 (12, U/H/V) | UHP, DP, SPE, V8, Elementalist, DDR6, BionzXR, IPU, Unleashed | Kache 0.5–3 GB and ZAM are present; HNPU 16–36 TOPS |
| Core i500 (20) | SPE, UHE, LPE (no LP Island: sibling H9), **ZAM** (DDR6 only), Elementalist, HNPU, **LPNPU**, BionzXR | Kache 1–4 GB rides on DDR6 (flagged as CA-3 by the sibling folder). Any LPNPU co-pilot idea does not reach i500. |
| Core Ultra 500 (20) | Elementalist on 16 of 20 (only the 4 HX have 1 tile); Unleashed on 4 (HK) | the broadest mainstream family |
| Core Xeon 500 (6) | nothing in this list | the only family with 2–4 E1080s, 8 BionzXR cores, 201 MP IPU, 4 SoRT clusters and the 750–2,000 W Unleashed profile |

## Observations

1. **Core i500 has no LP Island and no LPNPU,** yet V1 presents the LPNPU as the Thread Director's co-pilot platform-wide. The sibling folder already logs this (H9, TD-5, MD-1). It is listed here so the map is complete.
2. **Atom SKU pages (new detail on the sibling's ME-2):** the embedded tile data on Atom pages (e.g. A3-533U) still carries a "zam" panel ("Bandwidth 3713 GB/s", "Latency 8 ns"), while the same page says "no ZAM, no Kache Kore on this line". If that panel ever renders, it contradicts the page.
3. **SoRT reaches every family,** with 1 cluster on Core 500, 2 on most and 4 on Xeon. So V1's acoustic ray tracing (a V1 first) is not just a flagship feature. It is a strength worth keeping.
4. **Dual Killer S1 ("X500 Class"):** the matrix gives 2 chips only on 12 Atom Ultra SKUs. The Xeon 500 pages print "2× X1 chips (8 bands total)" in text, but their die map draws one tile (sibling DM-11 says this is deliberate in the model). In the 196-item table below, the dual-S1 row counts the matrix only. **Correction (Round 22):** an earlier note of mine said no Xeon SKU has dual S1. In text, they all do.
5. **Where V1's firsts land:** of the 6 web-checked firsts, Photonic Ray Mesh and the 2,000 W envelope reach only Xeon 500 (6 SKUs), and the Kache Prune Array reaches only the Core Ultra HX and Xeon parts that have an E1080. The sixth TD dispatch class, the V8 sequencer and latency-ranked placement reach wider. Two firsts with platform-wide reach are SoRT's Binaural Divergence Unit and Acoustic BLAS (firsts in form, on all 107 SKUs).

## All 196 inventory items × family (Round 21)

Each item in [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md) is tied to the tile or feature it needs (the "Needs" column). The cell then counts how many of that family's SKUs carry it, from the same matrix. "all" is every SKU, "n/N" is some, and "—" is none. Items marked "every SKU (tile-level)" are taken from the hub and catalog as platform-wide, because the matrix has no column for them (for example 2DKR, Display, PSM, I/O, MFX).

**Items each family reaches (of 196):** Core 500 140, Core i500 131, Core Ultra 500 192, Core Xeon 500 195, Atom 500 124, Atom Ultra 500 130.

**Items that reach at most two families:** Multi-tile GPU unification over photonics (Core Xeon 500); Photonic Ray Mesh (multi-tile RT) (Core Xeon 500); Venusmont SPE core (Core Ultra 500, Core Xeon 500); 9-SPE cluster topology (Core Ultra 500, Core Xeon 500); 288+ simultaneous hardware threads (Core Ultra 500, Core Xeon 500); Full-width AVX-512 + VNNI2 on an E-core (Core Ultra 500, Core Xeon 500); Fine power gating per SPE (Core Ultra 500, Core Xeon 500); Kache Kore Prune Array (near-memory RT pruning) (Core Ultra 500, Core Xeon 500); 0.5 W – 2,000 W envelope (Core Xeon 500); Xe5 core (Core Ultra 500, Core Xeon 500); Native FP64 (Core Ultra 500, Core Xeon 500); XeAVX-2048 vector ISA (Core Ultra 500, Core Xeon 500); Kachelraster tile-based binning rasterizer (Core Ultra 500, Core Xeon 500); Feingeometrie engine (Core Ultra 500, Core Xeon 500); VRS 3.0 (Core Ultra 500, Core Xeon 500); Sampler Feedback Streaming (Core Ultra 500, Core Xeon 500); Per-title GPU tuning (Core Ultra 500, Core Xeon 500); Raster compounding (Core Ultra 500, Core Xeon 500); XMX5 matrix engines with sparse activation (Core Ultra 500, Core Xeon 500); RTU5 ray-tracing units (Core Ultra 500, Core Xeon 500); Stereo BVH / VR-native caching (Core Ultra 500, Core Xeon 500); Persistent Hierarchy Residency (Core Ultra 500, Core Xeon 500); Free Motion Vectors (Core Ultra 500, Core Xeon 500); SH Probe Resolver (Core Ultra 500, Core Xeon 500); Silhouette Fixed Resolver (Core Ultra 500, Core Xeon 500); GI-Proxy Decimated BLAS (Core Ultra 500, Core Xeon 500); Smart Memory Tiling (Core Ultra 500, Core Xeon 500); VRV1/VRV2 VR codec blocks on every tile (Core Ultra 500, Core Xeon 500); Eight simultaneous bands (dual S1) (Atom Ultra 500).

| Group | Item | Needs | Core 500 | Core i500 | Core Ultra 500 | Core Xeon 500 | Atom 500 | Atom Ultra 500 |
|---|---|---|---|---|---|---|---|---|
| Nodes | Intel 04A half-nanometer node | every SKU (tile-level) | all | all | all | all | all | all |
| Nodes | GaNSi transistor (04A) | every SKU (tile-level) | all | all | all | all | all | all |
| Nodes | Intel 06E efficiency-first node | every SKU (tile-level) | all | all | all | all | all | all |
| Nodes | Intel 14A-E extended mature node | every SKU (tile-level) | all | all | all | all | all | all |
| Nodes | PowerVia backside power on 04A | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | FiberOptic-VEROS photonic interconnect | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | 448 Tbps tile-to-tile photonic bandwidth | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | ~0.08 pJ/bit signal power | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | Electrical fallback path | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | Multi-tile GPU unification over photonics | ≥2 Elementalist tiles | — | — | — | 5/6 | — | — |
| FOveros 2.0 | Photonic Ray Mesh (multi-tile RT) | ≥2 Elementalist tiles | — | — | — | 5/6 | — | — |
| FOveros 2.0 | Sub-2 ns tile-to-tile latency | every SKU (tile-level) | all | all | all | all | all | all |
| FOveros 2.0 | SoRT hybrid-bonded on Klangkerne at 0.4 µm pitch | SoRT | all | all | all | all | all | all |
| Compute | Solar Eclipse UHP core | UHP cores | — | all | all | all | — | — |
| Compute | V8 HyperBOOST (Mustang firing order 1-4-6-3-8-5-7-2) | V8 HyperBOOST | — | all | all | all | — | — |
| Compute | Effective 10 GHz in 8–40 ms bursts | V8 HyperBOOST | — | all | all | all | — | — |
| Compute | Turbo Boost Max 5.0 telemetry | UHP cores | — | all | all | all | — | — |
| Compute | No SMT by design on UHP | UHP cores | — | all | all | all | — | — |
| Compute | 8-wide decode front-end | UHP cores | — | all | all | all | — | — |
| Compute | 96 KB L0 extra-LLC | UHP cores | — | all | all | all | — | — |
| Compute | 4 MB private L2 per UHP core | UHP cores | — | all | all | all | — | — |
| Compute | Sunset Cove DP core | DP cores | — | all | all | all | — | — |
| Compute | P-SMT, dual disjoint-port SMT | DP cores | — | all | all | all | — | — |
| Compute | 720-entry reorder buffer | DP cores | — | all | all | all | — | — |
| Compute | AMX + AVX-512 full width on DP | DP cores | — | all | all | all | — | — |
| Compute | Venusmont SPE core | SPE cores | — | — | all | all | — | — |
| Compute | 9-SPE cluster topology | SPE cores | — | — | all | all | — | — |
| Compute | 288+ simultaneous hardware threads | SPE cores | — | — | all | all | — | — |
| Compute | Full-width AVX-512 + VNNI2 on an E-core | SPE cores | — | — | all | all | — | — |
| Compute | Fine power gating per SPE | SPE cores | — | — | all | all | — | — |
| Compute | 24 MB per-tile shared L3 | any Compute Tile core | — | all | all | all | — | — |
| LP Island | Lunar Eclipse UHE core | UHE cores | all | — | all | all | 18/24 | all |
| LP Island | Resonant clock mesh | UHE cores | all | — | all | all | 18/24 | all |
| LP Island | Multi-Vt adaptive body biasing | UHE cores | all | — | all | all | 18/24 | all |
| LP Island | Per-cluster granular DVFS | UHE or LPE cores | all | — | all | all | all | all |
| LP Island | Sub-nanosecond power gating | UHE or LPE cores | all | — | all | all | all | all |
| LP Island | ≥ PTL P-core ST at E-core power | UHE cores | all | — | all | all | 18/24 | all |
| LP Island | Darkmont LPE core (PTL E-core rebin) | LPE cores | all | — | all | all | all | all |
| LP Island | −80 mV factory undervolt bin | LPE cores | all | — | all | all | all | all |
| LP Island | Sub-µW idle per cluster | LPE cores | all | — | all | all | all | all |
| LP Island | Lowest power x86 core in production | LPE cores | all | — | all | all | all | all |
| LP Island | CET shadow stack on LP cores | UHE or LPE cores | all | — | all | all | all | all |
| LP Island | LP Island present on every SKU | UHE or LPE cores | all | — | all | all | all | all |
| Kache Kore | Kache Kore 4 GB bLLC | Kache Kore | all | all | all | all | — | — |
| Kache Kore | "Cache-latency DRAM" framing | Kache Kore | all | all | all | all | — | — |
| Kache Kore | Central placement, every tile attaches directly | Kache Kore | all | all | all | all | — | — |
| Kache Kore | Latency-ranked ring placement of tiles | Kache Kore | all | all | all | all | — | — |
| Kache Kore | ~8 ns Kache Kore latency | Kache Kore | all | all | all | all | — | — |
| Kache Kore | Shared CPU/GPU/NPU zero-copy cache | Kache Kore | all | all | all | all | — | — |
| Kache Kore | Kache Kore Prune Array (near-memory RT pruning) | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Kache Kore | How Intel Beats x3D | Kache Kore | all | all | all | all | — | — |
| Thread Director | Dedicated Thread Director tile | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | Sub-100 ns hardware dispatch | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | 5-class core arbitration | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | Sixth GPU-coupled dispatch class for RT/BVH | any GPU tile | all | 16/20 | all | all | all | all |
| Thread Director | BVH top-tree rebuild on CPU cores | any GPU tile | all | 16/20 | all | all | all | all |
| Thread Director | Leaf-level bounding-box refit | any GPU tile | all | 16/20 | all | all | all | all |
| Thread Director | LPNPU / GNA co-pilot prediction | LPNPU | all | — | all | all | all | all |
| Thread Director | Thermal Monitor Mesh | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | Thermal Foresight | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | Predictive core preparation | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | GPU / network / power channels ("Seeing The Future") | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | V8 HyperBOOST sequencer | V8 HyperBOOST | — | all | all | all | — | — |
| Thread Director | GPU/NPU escalation ladder | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | Tile sleep / wake orchestration | every SKU (tile-level) | all | all | all | all | all | all |
| Thread Director | System quiescence ("The OS Stops Ticking") | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | System AFFINITY™ hardware-enforced power identity | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | Four profiles Supersaver/Casual/Performance/Unleashed | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | 0.5 W – 2,000 W envelope | 2,000 W Unleashed | — | — | — | 1/6 | — | — |
| AFFINITY | True tile power-cut | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | Refresh On Demand (0 Hz between changes) | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | Smoothness-first arbitration | every SKU (tile-level) | all | all | all | all | all | all |
| AFFINITY | V8 HyperBOOST needs external PSU + cooler | V8 HyperBOOST | — | all | all | all | — | — |
| Elementalist | Xe5 core | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Native FP64 | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | XeAVX-2048 vector ISA | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Kachelraster tile-based binning rasterizer | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Feingeometrie engine | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | VRS 3.0 | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Sampler Feedback Streaming | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Per-title GPU tuning | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Raster compounding | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | XMX5 matrix engines with sparse activation | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | RTU5 ray-tracing units | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Stereo BVH / VR-native caching | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Persistent Hierarchy Residency | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Free Motion Vectors | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | SH Probe Resolver | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Silhouette Fixed Resolver | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | GI-Proxy Decimated BLAS | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | Smart Memory Tiling | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | VRV1/VRV2 VR codec blocks on every tile | ≥1 Elementalist tile | — | — | 4/20 | all | — | — |
| Elementalist | XeSS 5.0 / XeLL | any GPU tile | all | 16/20 | all | all | all | all |
| Druid | Xe4E efficiency core | Druid | all | 16/20 | all | all | all | all |
| Druid | RTU4 full hardware BVH traversal | Druid | all | 16/20 | all | all | all | all |
| Druid | High-Vt / long-gate efficiency variant | Druid | all | 16/20 | all | all | all | all |
| 2DKR | Dedicated 2D silicon, zero shaders | every SKU (tile-level) | all | all | all | all | all | all |
| 2DKR | Modernised Blitter Engine | every SKU (tile-level) | all | all | all | all | all | all |
| 2DKR | 16 hardware overlay layers | every SKU (tile-level) | all | all | all | all | all | all |
| 2DKR | Hardware-level API routing (DWM/DComp to 2DKR) | every SKU (tile-level) | all | all | all | all | all | all |
| 2DKR | Zero-3D-GPU idle desktop | every SKU (tile-level) | all | all | all | all | all | all |
| HNPU | INT2 matrix multiplication | HNPU | all | — | all | all | — | — |
| HNPU | Tile-array NPU architecture | HNPU | all | — | all | all | — | — |
| HNPU | 32 MB on-die scratchpad | HNPU | all | — | all | all | — | — |
| HNPU | HNPU × XeSS 5.0 co-execution | HNPU | all | — | all | all | — | — |
| HNPU | Three-level AI escalation (LPNPU → HNPU → XMX5) | HNPU | all | — | all | all | — | — |
| LPNPU | Always-on inference NPU | LPNPU | all | — | all | all | all | all |
| LPNPU | Hardware Thread Director co-pilot | LPNPU | all | — | all | all | all | all |
| LPNPU | Wake-on-Voice execution stack | LPNPU | all | — | all | all | all | all |
| LPNPU | Predictive app dispatch | LPNPU | all | — | all | all | all | all |
| GNA | GNA 5.0 dual pipeline | GNA | all | all | all | all | all | all |
| GNA | Neural noise cancellation | GNA | all | all | all | all | all | all |
| GNA | Speaker ID & separation | GNA | all | all | all | all | all | all |
| GNA | Acoustic context awareness | GNA | all | all | all | all | all | all |
| Klangkerne | Klangkerne audio tile | SoRT | all | all | all | all | all | all |
| Klangkerne | Klangkerne Direct Path (bypasses WinAPI layers) | SoRT | all | all | all | all | all | all |
| Klangkerne | Sonica™ hardware-direct API | SoRT | all | all | all | all | all | all |
| Klangkerne | Sonica adapter driver for Windows | SoRT | all | all | all | all | all | all |
| Klangkerne | Tiefton modal correction (resonator bank) | SoRT | all | all | all | all | all | all |
| Klangkerne | Hallraum output stage | SoRT | all | all | all | all | all | all |
| Klangkerne | B&O Beosonic 2D sound space | SoRT | all | all | all | all | all | all |
| Klangkerne | Dolby Atmos in hardware | SoRT | all | all | all | all | all | all |
| Klangkerne | Multi-zone audio routing | SoRT | all | all | all | all | all | all |
| Klangkerne | No external codec | SoRT | all | all | all | all | all | all |
| Klangkerne | 48 material presets | SoRT | all | all | all | all | all | all |
| Klangkerne | 720-direction HRTF set | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | SoRT sound ray tracing die | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | Traversal Engine | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | Diffraction Unit (UTD edge diffraction) | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | Binaural Divergence Unit | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | IR Assembler | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | 2.67 ms hard real-time deadline | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | Acoustic BLAS | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | 0.0% GPU frame cost | SoRT | all | all | all | all | all | all |
| SoRT/Sonoral | Sonoral design debts published | SoRT | all | all | all | all | all | all |
| AcoustX | AcoustX open acoustic RT specification | SoRT | all | all | all | all | all | all |
| AcoustX | 94% lower power vs software | SoRT | all | all | all | all | all | all |
| Display | No-MUX unified display fabric | every SKU (tile-level) | all | all | all | all | all | all |
| Display | Six simultaneous displays | every SKU (tile-level) | all | all | all | all | all | all |
| Display | Intel Display Protocol 1.0 (iDP) | every SKU (tile-level) | all | all | all | all | all | all |
| Display | 16K output over iDP | every SKU (tile-level) | all | all | all | all | all | all |
| Display | VRV2 visually-lossless compression | every SKU (tile-level) | all | all | all | all | all | all |
| Display | MCY color depth for micro-LED / XCD-LED | every SKU (tile-level) | all | all | all | all | all | all |
| Display | Intel×Sony eDP 2.0 over PCIe 7.0 | every SKU (tile-level) | all | all | all | all | all | all |
| Display | XCD-LED DIAC support | every SKU (tile-level) | all | all | all | all | all | all |
| ZAM | Z-Angle Memory | ZAM | all | — | all | all | — | — |
| ZAM | Vertical-stack TSV, substrate-mounted | ZAM | all | — | all | all | — | — |
| ZAM | 5–6 TB/s effective bandwidth | ZAM | all | — | all | all | — | — |
| ZAM | Memory controller tile on 14A-E | ZAM | all | — | all | all | — | — |
| ZAM | Per-tile priority scheduling | ZAM | all | — | all | all | — | — |
| ZAM | Per-channel sleep | ZAM | all | — | all | all | — | — |
| ZAM | Write coalescing | ZAM | all | — | all | all | — | — |
| ZAM | DDR6 / LPDDR6X expansion controller | DDR6 | — | all | all | all | — | — |
| ZAM | Inline ECC across ZAM and DDR6 | DDR6 | — | all | all | all | — | — |
| ZAM | Fully unified, coherent memory | every SKU | all | all | all | all | all | all |
| ZAM | DirectStorage 2.0 zero-stutter pipeline | ZAM | all | — | all | all | — | — |
| ZAM | ZAM compute logic with DRAM stacks | ZAM | all | — | all | all | — | — |
| I/O | Thunderbolt 6 (160/240 Gbps) | every SKU (tile-level) | all | all | all | all | all | all |
| I/O | PCIe 6.0/7.0 root complex | every SKU (tile-level) | all | all | all | all | all | all |
| I/O | NVMe 3.0 at ~24 GB/s | every SKU (tile-level) | all | all | all | all | all | all |
| I/O | QoS by design, latency-critical priority stack | every SKU (tile-level) | all | all | all | all | all | all |
| I/O | Per-port isolation + TB6 DMA security | every SKU (tile-level) | all | all | all | all | all | all |
| I/O | Intel Need Technologies collaboration | every SKU (tile-level) | all | all | all | all | all | all |
| Killer S1 | Killer SignalBoost S1 (Intel × OPPO) | Killer S1 | all | all | all | all | all | all |
| Killer S1 | Eight simultaneous bands (dual S1) | dual Killer S1 | — | — | — | — | — | 12/25 |
| Killer S1 | MLO gaming band / throughput band split | Killer S1 | all | all | all | all | all | all |
| Killer S1 | AI LinkBoost | Killer S1 | all | all | all | all | all | all |
| Killer S1 | Low-Latency LE (LLL) Bluetooth gaming | Killer S1 | all | all | all | all | all | all |
| Killer S1 | Coexistence & interference avoidance | Killer S1 | all | all | all | all | all | all |
| Killer S1 | 5G Sub-6/mmWave on the same tile | Killer S1 | all | all | all | all | all | all |
| Killer S1 | SONAR Wi-Fi Doppler presence radar | Killer S1 | all | all | all | all | all | all |
| Killer S1 | Killer Intelligence Center | Killer S1 | all | all | all | all | all | all |
| IPU | IPU 8.2, 201 MP sensor input | IPU | — | all | all | all | all | all |
| IPU | Native USB-C / TB5 camera tunneling | IPU | — | all | all | all | all | all |
| IPU | Sub-100 ms end-to-end tether | IPU | — | all | all | all | all | all |
| IPU | LPNPU scene classification + adaptive ISP | IPU | — | all | all | all | all | all |
| IPU | Blur risk assessment | IPU | — | all | all | all | all | all |
| BionzXR | BionzXR media engine (Intel × Sony) | BionzXR | — | — | all | all | — | all |
| BionzXR | World-first AV2 hardware encode | BionzXR | — | — | all | all | — | all |
| BionzXR | 8K120 ProRes encode, first non-Apple | BionzXR | — | — | all | all | — | all |
| BionzXR | H.266/VVC hardware encode | BionzXR | — | — | all | all | — | all |
| BionzXR | 8 BionzXR cores | BionzXR | — | — | all | all | — | all |
| MFX | MFX QuickSync LP decode tile on 14A-E | every SKU (tile-level) | all | all | all | all | all | all |
| MFX | ~35% lower decode power than prior QuickSync | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Platform Security & Management tile | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Parallel dual-root (EGP + Pluton) | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | EGP path for Alloy OS | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | On-tile key vault | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Per-app attestation | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Measurement cache | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Hardware TPM 2.1 | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Hardware DRM root | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Threat Detection Technology (TDT) AI-assisted | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Intel SGX-NG | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | Hardware-attested AI inference | every SKU (tile-level) | all | all | all | all | all | all |
| PSM | NIST SP800-193 firmware resilience | every SKU (tile-level) | all | all | all | all | all | all |
