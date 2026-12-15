# Dossier 13 — Kache Kore™ (4 GB bLLC / L4)

Source: `main` @ e240fba. No tile page of its own. Hub section "Cache Architecture · Intel 04A" (`HUB.txt:361-362, 446-494`), FOveros section (`HUB.txt:136-137`), catalog `kachekore` + glossary, `tile-sizes.js` (`KACHE_KORE_NM`), and mentions on ZAM, CPU (Solar Eclipse, Sunset Cove, Venusmont, Lunar Eclipse, Darkmont), Elementalist, Klangkerne and Thread Director pages.

## 1. What it is
A dedicated 4 GB "beyond-Last-Level Cache" tile on Intel 04A, shared by CPU, GPU and NPU over FOveros 2.0. Intel's answer to AMD 3D V-Cache, "cache-latency DRAM" for the whole APU, latency mask for ZAM. The catalog makes it more: "the physical and logical center of the package — a shared L4/bLLC cache **interposer** that every other tile connects through".

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Hub feature card (`HUB.txt:361-362`) | "Kache Kore™ — 4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets." |
| Hub section eyebrow/title | "Cache Architecture · Intel 04A" / "Kache Kore™" / "How Intel Beats x3D" |
| Hub body | "AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU. The 4 GB bLLC holds entire game working sets, eliminating DRAM round-trips entirely for hot data. Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously." |
| Hub comparison | AMD 3D V-CACHE: "· 64 MB or 96 MB stacked SRAM · CPU-only benefit · Does not help GPU workloads · High cost: stacked silicon process · Fixed allocation, no dynamic sharing"; INTEL KACHE KORE™ bLLC: "· 4 GB bLLC — 40× AMD V-Cache size · CPU, GPU, NPU all benefit · Shared across all APU tiles via photonics · Intel 04A — cost-efficient at 0.4nm · HW Thread Director dynamically routes hot data" |
| Hub stats | "4 GB bLLC on Intel 04A" · "×40 vs AMD 3D V-Cache size" · "100% APU-unified (CPU + GPU + NPU)" · "−70% DRAM round-trips for hot worksets" |
| Hub "GAMING IMPACT" | "1% low frametime stability — Near-eliminated stutter" · "Open world streaming — Full zone held in bLLC" · "GPU framebuffer caching — bLLC reduces VRAM pressure" · "AI model inference — Model weights cached in bLLC" |
| Hub FOveros para | "This is what makes the 4× E1080 GPU multi-tile configuration possible — and what makes Kache Kore™ an effective bLLC for the entire SoC at once." |
| Hub package diagram | "KACHE KORE™ / L4 4GB bLLC" |
| Hub decoration | "L3 CACHE CONTENTS · 96MB · 1,572,864 CACHE LINES · 64B/LINE" (animated hex dump) |
| Catalog | codename "L4 / bLLC Shared Cache Interposer"; category "Cache · Fabric Hub"; node "**Intel 04A / 06E hybrid interposer**"; tagline "Every tile's shortest path to everywhere else." |
| Note (coordinator memory) | Francis ruled V1's "40×" correct: AMD Ryzen 9 9950X3D2 (Mar 2026) has 192 MB L3. Don't re-litigate. |

## 3. Specs gathered across pages
| Spec | Value | Where |
|---|---|---|
| Capacity | 4 GB | everywhere |
| Node | Intel 04A | hub; catalog "04A / 06E hybrid interposer" |
| Latency | "~8 ns" | ZAM page (×3), TD page "sub-8ns" |
| vs DRAM | "−70% latency vs DRAM"; "roughly 70% lower latency than DDR6 DRAM" | Solar Eclipse, Lunar Eclipse |
| Role | L4 after per-tile L3 (Compute 12 MB/tile ×4 = 48 MB; LP Island 8 MB) | CPU pages |
| Placement | physical centre; innermost ring = Compute, LP Island, HNPU, ZAM; outer = wireless, camera, security, display | catalog |
| Render box | 11.5×11.0 mm before density (04A ×1.0) = 126.5 mm² | tile-sizes |
| GPU uses | Feingeometrie cluster hierarchy resident; Persistent Hierarchy Residency (static BVH); Kache Kore Prune Array (KPA, "near-memory" ray culling, "discards missing rays in-cache"); Sampler Feedback Streaming target; "Kache Kore bandwidth absorption" | Elementalist |
| Audio | .ablx acoustic scenes "live in shared bLLC" | Klangkerne |
| TD | Stage-2 BVH nodes "stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns" | TD page |
| Families | Core Ultra & Xeon: yes; Atom/Atom Ultra: "no Kache Kore"; Core 500 & Core i500 cards don't say | hub |

## 4. Connections
Every tile (hub + catalog), ZAM/DDR6 (DirectStorage tier 4; masks ZAM latency), Elementalist (PHR/KPA/Feingeometrie/SFS), Thread Director ("dynamically routes hot data"), HNPU (weights), Klangkerne (.ablx), CPU L3s.

## 5. Lineage
Framed against AMD 3D V-Cache and Intel's own bLLC (Intel's real "big LLC" Nova Lake rumours are the real-world precedent; V1 doesn't cite them).

## 6. Inconsistencies & errors
1. **"Cost-efficient at 0.4nm"** — 04A is described as the most advanced, priciest node; 14A-E is the "cost role" node. 4 GB of SRAM on the leading node is the opposite of cost-efficient.
2. **4 GB of SRAM won't fit the box**: SRAM at an optimistic 0.010 µm²/bit (beyond N2's ~0.021) → 34.4 Gbit × 0.010 = **344 mm²** of bitcells alone; at 0.021 → 722 mm². Catalog box is 126.5 mm². Needs a 3D-stacked or eDRAM/1T-SRAM story (V1 says nothing about stacking; the catalog's "hybrid interposer" hint is the only opening).
3. **Node**: hub 04A vs catalog "04A / 06E hybrid interposer".
4. **Topology**: hub "directly connected to every tile… via FOveros 2.0 photonic short-path" (point-to-point) vs catalog "every other tile connects **through**" it (a hub/interposer). Same picture or not?
5. **L3 numbers** *(corrected in CROSS-CHECKS.md §1: the hub's "96MB" decoration matches the **E1080 GPU** L3, 24 MB × 4, so it is not a CPU claim; the only real CPU-L3 conflict is the catalog's 24 MB slice vs the CPU pages' 12 MB)*: hub decoration "L3… 96MB" and catalog "per-tile 24MB L3 slice" (×4 = 96 MB) vs CPU pages "12 MB / tile · 48 MB total" vs tile-sizes "12MB L3 on the X-line". V2 floorplan memory says 24 MB L3 (Francis).
6. **"−70% DRAM round-trips"** (hub stat) vs "eliminating DRAM round-trips entirely for hot data" (same section) vs CPU pages' "−70% **latency** vs DRAM". The −70 % figure is attached to three different quantities.
7. **~8 ns** for a 4 GB cache reached over a photonic link is faster than an on-die L3 today (~10 ns). Plausible only as hit latency at the Kache side, not load-to-use.
8. **Who has Kache?** Core 500 / Core i500 not stated; TD MESH/BVH text says behaviour is "identical" on Core 500 (no Compute Tile), which streams nodes into Kache — implying Core 500 has one.

## 7. Derived
- 4 GB / 192 MB = 21.3× (vs 9950X3D2's total 192 MB L3); 4,096/96 = 42.7× vs the 96 MB V-Cache figure V1 also quotes. "40×" ≈ vs 96–100 MB.
- If Kache must cover 83 % of E1080 traffic (see ZAM dossier), its bandwidth must be ~30+ TB/s to the GPUs.

## 8. Open questions
1. Physical form: monolithic 04A SRAM tile, stacked SRAM, or interposer with embedded SRAM?
2. Point-to-point hub or interposer?
3. Core 500 / i500: Kache or not?
4. Kache bandwidth figure (V1 has none).
5. L3: 12 or 24 MB per Compute Tile (V2 floorplan uses 24)?

## 9. Addendum — what `SKU/skus.json` says (107 SKUs)
| Family | Kache (bllcGB) | L3 MB |
|---|---|---|
| Core 500 | 0.5 / 1 / 2 / 3 GB (hasKacheKore true) | 8 |
| Core i500 | 1 / 2 / 3 / 4 GB | 12 |
| Core Ultra 500 | 2 / 3 / 4 GB | 20 |
| Core Xeon 500 | 3 GB (X7) / 4 GB (X9) | 32 / 56 |
| Atom / Atom Ultra | none | 8 |
**Finding**: Kache is a *scaled* resource (0.5–4 GB) in the SKU data, but the hub, catalog, ZAM, CPU and GPU pages all say "4 GB" flatly. Core 500 and Core i500 *do* have Kache (answers open question 3). X9 L3 56 MB = 4×12 + 8 (LP Island) — matches the CPU pages' 12 MB/tile, not the catalog's 24 MB or the hub's 96 MB banner.
