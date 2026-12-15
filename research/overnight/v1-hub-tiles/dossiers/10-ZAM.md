# Dossier 10 — ZAM memory + Memory Controller tile + DDR6 tier

Source: `main` @ e240fba. `Tile_ZAM.txt`, `HUB.txt:1229-1270`, catalog `zam`, glossary `ZAM`/`DirectStorage`, `tile-sizes.js` (ZAM modules).

## 1. What it is
Eventide's primary memory: vertical-stack TSV DRAM ("ZAM") mounted on the FOveros 2.0 photonic substrate, run by a **14A-E memory-controller tile** (2× dual-channel ZAM controllers base; higher SKUs add a 3rd dual-channel DDR6/LPDDR6X controller). Fully coherent unified memory for every tile, with Kache Kore as the L4 and a 4-tier DirectStorage 2.0 pipeline (NVMe → DDR6 → ZAM → Kache).

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Memory Architecture · Intel Z-Angle Memory · Deep Dive" |
| Headline | "Z-ANGLE / MEMORY" |
| Lede | "Eventide breaks from convention — the base configuration uses no DDR memory at all. Intel Z-Angle Memory chips, mounted directly on the FOveros 2.0 photonic substrate, deliver bandwidth that dwarfs anything in the discrete GPU world. Kache Kore's 4 GB bLLC masks the latency trade-off…" |
| Badges | "FOveros 2.0 Substrate-Mounted" · "5–6 TB/s Total Bandwidth" · "Vertical-Stack AI-Optimized" · "Up to 2 TB Unified" · "Inline ECC · Xeon 500 Class" · "Intel 14A-E Controller" |
| Stats | "5–6 TB/s Total Bandwidth — 2× dual-channel ZAM" · "2 TB Max Unified Capacity — 1 TB ZAM + 1 TB DDR6" · "~8 ns Kache Kore Latency" · "−75% Power vs GDDR7" |
| Chapters | "01 CHIP TECHNOLOGY · BANDWIDTH-OPTIMIZED MEMORY" · "02 CONTROLLER SILICON · INTEL 14A-E PROCESS" · "03 CONVENTIONAL MEMORY · HIGHER-SKU EXPANSION" · "04 COHERENCY · APU-WIDE MEMORY SHARING" · "05 DATA PIPELINE · STORAGE TO CACHE" |
| Name origin | "The "Z-angle" name refers to the vertical interconnect topology: memory dies are stacked using through-silicon vias (TSVs) at optimised angles…" |
| Key lines | "bandwidth is the bottleneck, not latency" · "photonic-proximity mounting" · "world-level streaming with zero stutter" · elimination of the "shader stall" |
| Hub (`HUB.txt:1230-1241`) | "Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted" / "ZAM Memory Controller" / "**Zettascale Attached Memory** Controllers · FOveros 2.0 Photonic Interconnect · Intel × Lightmatter" / "…a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile, delivering bandwidth fundamentally beyond conventional LPDDR or HBM solutions." |
| Hub chips | "INTEL × LIGHTMATTER" · "PHOTONIC FABRIC" · "APU UNIFIED MEMORY"; stats "6 TB/s Bandwidth" · "2 TB Max Unified" · "4 GB bLLC Cache" · "ECC Inline Error Correction" |
| Catalog | codename "Z-Angle Memory"; tagline "Memory, mounted vertically, on package."; "the primary memory for every Eventide SKU, with optional DDR6 expansion" |

## 3. Specs
| Spec | Value |
|---|---|
| BW per controller | 2–3 TB/s |
| Total | 5–6 TB/s effective (2 controllers) |
| ZAM max | up to 1 TB |
| DDR6 | 3rd dual-channel; DDR6-9600+ / LPDDR6X-10400; up to 1 TB; "Higher SKUs only" — "Core Ultra 500 and Xeon 500" |
| Total max | 2 TB |
| vs GDDR7 | BW +~3×, power −75 %, BW density +~2.5×, raw latency +40 % |
| Controller vs DDR5 MC | aggregate BW +~8×, controller power −60 % |
| Controller features | HW priority per source tile (GPU = bandwidth priority, CPU = latency priority), TD workload feed, per-channel sleep, write coalescing, HW coherency via FOveros |
| Coherency | <2 ns signalling; zero-copy; "Smart Memory Tiling" pins mips/shader constants in Kache |
| Unified vs dGPU | copy overhead eliminated; memory util +~40 %; AI model load −90 % |
| DirectStorage 2.0 vs 1.x | asset load latency −85 %; shader stall freq −95 %; CPU staging eliminated |
| ECC | inline (Xeon 500 class); DDR6 ECC yes |
| Phones | Atom 500 LPDDR6X 8–24 GB; Atom Ultra 12–28 GB (no ZAM) |
| tile-sizes | ZAM module 9.21×6.5 mm, **256 GB per module**, "flagship X9-599HKX's full 2 TB config (8× 256 GB modules)" |

## 4. Connections
Kache Kore (L4, masks latency), every tile (unified coherent memory), Thread Director (feeds memory scheduler and DirectStorage prefetch), I/O tile (NVMe tier 1), Elementalist (E1080 "Memory: Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)"), Lightmatter (hub partner credit).

## 5. Lineage
Positioned against HBM ("Unlike HBM used in data-centre GPUs") and GDDR7 (discrete GPUs); DDR5-6400 as prior gen. Real-world context to verify: in 2025–26 Intel and SoftBank's Saimemory were reported to be developing a stacked DRAM called "ZAM" (Z-Angle Memory) — check before V2 relies on it.

## 6. Inconsistencies & errors
1. **Name**: hub "Zettascale Attached Memory"; tile page + catalog "Z-Angle Memory".
2. **Capacity**: ZAM ceiling "Up to 1 TB" vs tile-sizes' X9-599HKX "full 2 TB config (8× 256 GB modules)" of ZAM. (V2 floorplan work since moved to 8×128 GB = 1 TB.)
3. **Controller count wording**: hub "ZAM Controllers 2× dual-channel (base) · 3× (higher SKU)" — the third is a DDR6 controller, not ZAM.
4. **Bandwidth sum**: 2 × (2–3) = 4–6 TB/s, stated "5–6 effective".
5. **"14A-E efficiency process node"** — 14A-E is the "Extended Mature Node"; 06E is the "Efficiency-First Node". Also hub's 14A-E tile list (`HUB.txt:88`) omits the memory controller.
6. **Near-memory compute**: hub says ZAM combines "compute logic with DRAM stacks"; tile page never mentions any compute in ZAM.
7. **Partner**: hub credits Lightmatter on the memory tile; tile page credits no partner for ZAM itself.
8. **"~8 ns … comparable to dedicated GDDR7"** — GDDR7 load latency is hundreds of ns; 8 ns is L2-class. The comparison undersells Kache.
9. **"exceeds discrete GDDR7 by roughly 3×"** placed in the per-controller sentence; per controller 2–3 TB/s vs RTX 5090's 1.79 TB/s is 1.1–1.7×. The 3× only holds for the 5–6 TB/s total.
10. **DirectStorage 4-tier pipeline assumes DDR6**, but "the base configuration uses no DDR memory at all". Base SKUs have a 3-tier pipeline.
11. **Base controllers on Core 500 / i500?** Family cards never state memory for non-phone families.

## 7. Derived numbers (important for V2)
- **Bandwidth per E1080 tile**: 4 tiles sharing 6 TB/s = **1.5 TB/s per tile**, i.e. *less* than one RTX 5090 (1.79 TB/s), while each tile claims ~5× 5090 raster. V1's GPU claims outrun its memory by ~6× per tile unless Kache absorbs most traffic.
- Kache 4 GB at ~8 ns: if hit rate is h, effective BW demand on ZAM = (1–h)×GPU demand. To support 20× 5090 raster at 5090-like bytes/pixel (~36 TB/s), h ≥ 83 %.
- 1 TB / 8 modules = 128 GB per stack (V2); 2 TB/8 = 256 GB (tile-sizes). 256 GB stacks at 32 Gb dies = 64 dies/stack.

## 8. Open questions
1. Z-Angle or Zettascale?
2. ZAM ceiling 1 TB or 2 TB?
3. Is the memory controller its own tile (14A-E) or inside ZAM/base die?
4. Does ZAM have near-memory compute?
5. What memory do Core 500 / Core i500 ship with?
6. Does the GPU really share only 5–6 TB/s? (V2 floorplan already uses ~42 TB/s.)

## 9. Addendum — what `SKU/skus.json` says
| Family | Memory string |
|---|---|
| Core 500 | "Up to 32/40/56/72 GB on-package ZAM (no DDR6)" |
| Core i500 | "Up to 256 GB DDR6 (conventional — no ZAM)" |
| Core Ultra 500 | "64/128/256/512 GB on-package ZAM + up to 1 TB DDR6" |
| Core Xeon 500 | X7: "1 TB on-package ZAM + up to 1 TB DDR6"; X9: "**2 TB** on-package ZAM + up to 1 TB DDR6" |
| Atom 500 | "Up to 8–48 GB on-package LPDDR6X (no ZAM, no DDR6)" |
| Atom Ultra 500 | "Up to 12–56 GB on-package LPDDR6X" |
**Findings**: (a) X9 = 2 TB ZAM + 1 TB DDR6 = **3 TB**, vs hub/ZAM page "Up to 1 TB ZAM", "Max Unified 2 TB". (b) **Core i500 has no ZAM at all** — contradicts ZAM page ("the base configuration uses no DDR memory at all") and catalog ("the primary memory for every Eventide SKU"). (c) Atom LPDDR6X tops at 48/56 GB in the data vs hub family cards "8-24 GB" / "12-28 GB". (d) Core 500 ZAM 32–72 GB — so ZAM stacks come in small capacities too; the tile-sizes 256 GB module is X-line only.

## Web-check addendum (Dec 15 night)
ZAM is a real program: **Z-Angle Memory**, Intel + SAIMEMORY (SoftBank subsidiary), announced Feb 3, 2026. Prototypes are due by FY ending March 2028, with commercialization targeted for FY2029 ([eWeek](https://www.eweek.com/news/intel-softbank-saimemory/)). It is a vertically stacked DRAM aimed at HBM, and Tom's Hardware's headline claims "2 to 3x more capacity, greater bandwidth and half the power consumption" ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/intel-is-co-developing-new-z-angle-memory-to-compete-with-hbm-used-in-ai-data-centers-vertically-stacked-memory-touts-2-to-3x-more-capacity-greater-bandwidth-and-half-the-power-consumption)). So the tile page and catalog name is the real one, and the hub's "Zettascale Attached Memory" (§6.1) is the outlier. V1's grounding here is stronger than this dossier first assumed.
