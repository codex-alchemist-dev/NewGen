# Intel Z-Angle Memory (ZAM): V1 audit

Dec 18 2026. Written after Francis rejected every V2 proposal ("imma reject ALL of your proposals for now. this does not inspire confidence that ANY of your threads ever even analyzed their V1s"). This file quotes V1 word for word, with the page for each quote, and then lists every place the ZAM V2 work missed or contradicted V1.

Source: `origin/main` V1 HTML, converted to text. Pages are named by their repo path (for example `Tile/ZAM` means `Intel/Eventide/Tile/ZAM/index.html`). **Family pages win over SKU pages** (Francis, Dec 18). SKU pages were generated and are partly wrong, so they are quoted only as a record.

Pages read for this audit:
- **Tile/ZAM:** the whole page.
- **Hub (`Intel/Eventide/index.html`):** the memory subsystem, FOveros 2.0/Lightmatter, the platform fabric, Kache Kore and the family cards.
- **All six family pages.**
- **CPU pages:** LunarEclipse, SolarEclipse and Venusmont.
- **GPU/Elementalist.**
- **Technology/Sonoral.**
- **Tiles:** Klangkerne, KillerS1, BionzXR, IO and PSM.
- **`Sony/ILCE-0`.**
- **SKU pages:** C3-533U, C9-595V, I9-594HX, U3-533U, U9-595HX, X7-577HX, X9-599HKX, A3-533U, A9-593U, P3-533H and P9-599HF.

Display, GNA, IPU, LPNPU and MFX matched the search only on generic words, so they carry no ZAM fact.

---

## 1. Verbatim V1 facts

### 1.1 Tile/ZAM, the tile page

**Hero**
- "Eventide breaks from convention — the base configuration uses no DDR memory at all. Intel Z-Angle Memory chips, mounted directly on the FOveros 2.0 photonic substrate, deliver bandwidth that dwarfs anything in the discrete GPU world. Kache Kore's 4 GB bLLC masks the latency trade-off. Higher SKUs add a third dual-channel DDR6/LPDDR6X controller for up to an additional 1 TB of fast conventional memory. All memory is fully unified across every APU tile — CPU, GPU, NPU, no exceptions."
- Badges: "FOveros 2.0 Substrate-Mounted", "5–6 TB/s Total Bandwidth", "Vertical-Stack AI-Optimized", "Up to 2 TB Unified", "Inline ECC · Xeon 500 Class", "Intel 14A-E Controller".
- Stat cards: "5–6 TB/s Total Bandwidth 2× dual-channel ZAM", "2 TB Max Unified Capacity 1 TB ZAM + 1 TB DDR6", "~8 ns Kache Kore Latency bLLC hot cache access", "−75% Power vs GDDR7 Memory subsystem draw".

**01 Chip technology ("CHIP TECHNOLOGY · BANDWIDTH-OPTIMIZED MEMORY")**
- "Intel Z-Angle Memory is a proprietary vertical-stack memory architecture purpose-built for bandwidth and density — Intel's in-house answer to the AI memory revolution."
- "Unlike HBM used in data-centre GPUs, ZAM is designed from the ground up for client APU workloads: mixed AI inference, GPU rendering, and latency-tolerant CPU access patterns operating simultaneously across a unified address space."
- "The "Z-angle" name refers to the vertical interconnect topology : memory dies are stacked using through-silicon vias (TSVs) at optimised angles that minimise signal path length while maximising the number of parallel data channels per unit area — achieving bandwidth density that conventional planar DRAM cannot approach."
- "Each ZAM stack contains multiple DRAM dies connected via wide I/O interfaces , delivering 2–3 TB/s per controller — bandwidth that dwarfs DDR6 by an order of magnitude and exceeds discrete GDDR7 by roughly 3×."
- "The chips mount directly on the FOveros 2.0 photonic substrate rather than through a traditional DIMM socket. This photonic-proximity mounting eliminates the electrical signalling losses of socketed memory, reduces parasitic capacitance, and enables the memory controller to drive the I/O links at maximum frequency without signal-integrity margin penalties."
- "ZAM is bandwidth-optimised, not latency-optimised — raw access latency is approximately 40% higher than GDDR7. This is an intentional design trade-off: for AI inference, GPU texture streaming, and large working-set workloads, bandwidth is the bottleneck, not latency ."
- "The Kache Kore™ 4 GB bLLC at ~8 ns access time masks the latency for hot data, making the disadvantage invisible for the vast majority of access patterns."
- "Power efficiency is exceptional: ZAM draws approximately 75% less power than an equivalent-bandwidth GDDR7 configuration because the short photonic-proximity signal paths require far less drive current."
- "Inline ECC correction at Xeon 500 class ensures data integrity without bandwidth overhead."
- Comparison table "ZAM vs GDDR7 (DISCRETE GPU MEMORY)":
  - Peak bandwidth +~3×
  - Power efficiency −75%
  - BW density/mm² +~2.5×
  - Raw latency +40%
- Table "ZAM CHIP SPECIFICATIONS":
  - Full name: Intel Z-Angle Memory
  - Architecture: Vertical-stack TSV
  - Die stacking: Multi-die wide I/O
  - Mounting: FOveros 2.0 substrate
  - BW per controller: 2–3 TB/s
  - Total BW (2× ctrl): 5–6 TB/s effective
  - Max capacity: Up to 1 TB
  - Raw latency vs GDDR7: +~40%
  - Power vs GDDR7: −75%
  - ECC: Inline (Xeon 500)
  - Optimisation: Bandwidth + density

**02 Memory controller tile ("CONTROLLER SILICON · INTEL 14A-E PROCESS")**
- "The memory controller tile is the silicon brain of the Eventide memory subsystem, fabricated on Intel's 14A-E efficiency process node ."
- "The base configuration includes two dual-channel ZAM controllers, each managing one ZAM memory stack and delivering 2–3 TB/s of bandwidth. The controllers operate independently but present a unified address space to all compute tiles — every CPU core, every Xe5 shader, every NPU engine sees the same flat memory map."
- "The controller tile connects to the ZAM stacks through the FOveros 2.0 photonic substrate, using silicon photonic waveguides rather than electrical traces. Memory requests travel at the speed of light through on-package optical interconnects with sub-nanosecond signalling overhead."
- "Each controller implements hardware-level memory scheduling that prioritises requests based on source tile and workload class: GPU texture fetches get bandwidth priority; CPU cache-line fills get latency priority. The Hardware Thread Director's workload classification feeds directly into the memory scheduler, ensuring that the right data moves to the right consumer at the right time."
- "The controller manages power states per channel , allowing unused channels to enter deep sleep independently while active channels run at full bandwidth."
- "Write-coalescing buffers aggregate small writes into full-width ZAM bursts, maximising bandwidth utilisation for scatter-write patterns common in GPU rendering and AI weight updates."
- "The 14A-E process choice — rather than the 04A used for compute tiles — is deliberate: memory controllers are not frequency-bound workloads. 14A-E offers substantially lower leakage current and lower power per transistor , the right optimisation for silicon that runs continuously managing memory traffic."
- "vs CONVENTIONAL DDR5 MEMORY CONTROLLER": Aggregate BW +~8×, Controller power −60%, HW scheduling Per-tile.
- Table "CONTROLLER TILE SPECIFICATIONS":
  - Process: Intel 14A-E
  - Base controllers: 2× dual-channel ZAM
  - Higher SKU: +1× dual-ch DDR6
  - Substrate link: FOveros 2.0 photonic
  - Scheduling: HW priority per tile
  - Power management: Per-channel sleep
  - Write coalescing: Hardware
  - Address space: Unified CPU+GPU+NPU
  - Coherency: HW via FOveros

**03 DDR6 / LPDDR6X ("CONVENTIONAL MEMORY · HIGHER-SKU EXPANSION")**
- "Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a third dual-channel memory controller supporting standard DDR6-9600+ or LPDDR6X-10400 memory, providing up to an additional 1 TB of conventional DRAM for a total unified capacity of 2 TB . This is not a replacement for ZAM — it is a complementary tier."
- "DDR6 serves as the high-capacity expansion layer for datasets that exceed ZAM's 1 TB ceiling, and as the staging buffer in the [DirectStorage 2.0 pipeline] … into ZAM at runtime."
- "DDR6-9600+ represents the fastest conventional memory standard, offering lower latency than ZAM but substantially lower bandwidth per channel. For latency-sensitive CPU workloads with small working sets that miss the bLLC, DDR6 provides better worst-case access times."
- "LPDDR6X-10400 is the mobile variant, chosen for thinner form [factors] … with lower power draw than full DDR6."
- "The third controller is fully unified into the same coherent address space as the ZAM controllers. The operating system and applications see a single, contiguous memory pool."
- "The Hardware Thread Director and memory scheduler automatically place data on the optimal tier: hot working sets on Kache Kore™ bLLC, active runtime data on ZAM, large datasets and staging buffers on DDR6."
- "Full ECC support ensures data integrity across the DDR6 tier as well."
- Comparison table "DDR6-9600 vs DDR5-6400 (PRIOR GEN)": Transfer rate +50%, BW per channel +50%, Max capacity 1 TB.
- Table "DDR6 / LPDDR6X SPECIFICATIONS":
  - Standard: DDR6-9600+ / LPDDR6X-10400
  - Controller: 3rd dual-channel
  - Max capacity: Up to 1 TB
  - Availability: Higher SKUs only
  - Role: Staging + capacity
  - ECC: Yes
  - Address space: Unified with ZAM
  - Total system max: 2 TB (ZAM+DDR6)
  - Tier placement: Auto via HW scheduler

**04 Unified memory ("COHERENCY · APU-WIDE MEMORY SHARING")**
- "The Eventide APU implements true unified memory : every byte of ZAM and DDR6 is accessible by every tile — CPU compute tile, GPU Xe5 tiles, GPU Xe4E tile, NPU (HNPU), 2DKR, and all ancillary tiles — through a single coherent address space."
- "Eventide's FOveros 2.0 photonic fabric implements hardware cache coherency across all tiles ."
- "If the texture is hot, it lives in Kache Kore. If it is warm, it lives in ZAM. If it is cold, it lives in DDR6. The memory scheduler handles tier placement transparently."
- "For AI workloads, unified memory means the HNPU can access the same model weights the CPU prepared without any data movement ."
- "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore, ensuring bandwidth-critical data stays on-package."
- "The coherency protocol operates over FOveros 2.0's photonic interconnect at sub-2 ns signalling latency".
- Comparison table "vs DISCRETE GPU (SEPARATE VRAM)": Copy overhead Elim., Memory util. +~40%, AI model load −90%.
- Table:
  - Coherency latency: <2 ns signalling
  - Copy overhead: Zero (HW coherent)
  - Smart Memory Tiling: Automatic
  - Tier placement: HW scheduler
  - Page migration: Transparent

**05 DirectStorage 2.0 ("DATA PIPELINE · STORAGE TO CACHE")**
- "The pipeline has four tiers : NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory. The memory scheduler pre-fetches anticipated assets from DDR6 into ZAM runtime memory based on the application's access patterns. The hottest working set … is pinned in the Kache Kore™ 4 GB bLLC at approximately 8 ns latency, comparable to dedicated GDDR7 on discrete GPUs."
- "Intel controls every layer: the NVMe controller, the PCIe 6.0 PHY, the DDR6 memory controller, the ZAM controllers, the Kache Kore bLLC, and the GPU L2/L1 caches."
- "the entire game world can reside in DDR6 (up to 1 TB), with the active play area in ZAM, and the immediate frame requirements in Kache Kore."
- "The Hardware Thread Director coordinates the pre-fetch engine, using workload classification to predict which data will be needed next".
- "vs CONVENTIONAL DIRECTSTORAGE 1.x": Asset load latency −85%, Shader stall freq −95%, CPU staging Elim.
- Flow diagram:
  - "NVME STORAGE PCIe 6.0 · SSD Assets ~32 GB/s"
  - "DDR6 STAGING Up to 1 TB · Full world pre-loaded ~150 GB/s"
  - "ZAM RUNTIME Up to 1 TB · Active session data 2-3 TB/s per controller 5-6 TB/s"
  - "KACHE KORE bLLC 4 GB · Hot working set … ~8 ns"
  - "L2 / L1 CACHES 32 MB L2 · 128 KB L1/core"

### 1.2 The hub (`Intel/Eventide/index.html`)

**Memory subsystem**
- "Memory Controller Tile · Lightmatter × Intel · FOveros-Mounted"
- "ZAM Memory Controller"
- "Zettascale Attached Memory Controllers · FOveros 2.0 Photonic Interconnect · Intel × Lightmatter"
- "Eventide's memory subsystem is built around Lightmatter's photonic fabric and Intel's ZAM (Zettascale Attached Memory) architecture — a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile, delivering bandwidth fundamentally beyond conventional LPDDR or HBM solutions."
- "Base configurations ship with 2× dual-channel ZAM controllers for 5–6 TB/s effective bandwidth. Higher SKUs add a third DDR6/LPDDR6X dual-channel controller for capacity-prioritised workloads, bringing maximum unified memory to 2 TB."
- "All tiles — CPU, GPU, NPU, audio, display — share this unified memory space via the photonic fabric, with the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency."
- Spec table:
  - ZAM Controllers: 2× dual-channel (base) · 3× (higher SKU)
  - ZAM Bandwidth: 5–6 TB/s effective
  - ZAM Max Capacity: Up to 1 TB ZAM
  - DDR6 Controller: Dual-channel · DDR6-9600+ / LPDDR6X-10400
  - DDR6 Max Capacity: Up to 1 TB DDR6
  - Max Unified Memory: Up to 2 TB (ZAM + DDR6)
  - bLLC (Kache Kore): 4 GB L4 — masks ZAM latency
  - ECC: Yes — Xeon 500 class inline ECC
  - Interconnect: Lightmatter photonic FOveros 2.0 fabric
- Graphic: "INTEL × LIGHTMATTER PHOTONIC FABRIC · APU UNIFIED MEMORY · 6 TB/s Bandwidth · 2 TB Max Unified · 4 GB bLLC Cache · ECC Inline Error Correction"

**FOveros 2.0**
- "FiberOptic-VEROS Photonic Interconnect … Co-developed with Lightmatter USA (photonic interconnect IP)"
- "Signal power ~0.08 pJ/bit vs ~2.5 pJ/bit electrical at equivalent bandwidth"
- "Electrical fallback Hybrid copper+photonic; copper used for low-latency control paths"

**Platform fabric**
- "Every tile in the Eventide Tile Mosaic is interconnected by the Lightmatter photonic FOveros 2.0 fabric — providing coherent, low-latency access to the ZAM unified memory pool from CPU, GPU, NPU, audio, display, and I/O domains simultaneously."

**Kache Kore**
- "4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets."

**GPU block**
- "Memory Kache Kore™ L4 (4 GB bLLC) + ZAM (FOveros-mounted)".

**Family cards**
- Atom 500: "No HNPU, no Kache Kore, no BionzXR | LPDDR6X primary memory (8-24 GB)".
- Atom Ultra 500: "No HNPU, no Kache Kore | LPDDR6X primary memory (12-28 GB)".
- "No Compute Tile, no Elementalist GPU, no Kache Kore".

### 1.3 Family pages (these win)

| Family page | Verbatim memory line |
|---|---|
| Core 500 | "Z-Angle Memory (ZAM), on-package, fanless"; Built From "… 2DKanvas → ZAM →"; "HNPU present in a low-power configuration". No Kache Kore listed. |
| Core i500 | "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM."; "DDR6 Conventional memory"; "Conventional DDR6 — no Z-Angle Memory". |
| Core Ultra 500 | "Z-Angle Memory + optional DDR6 expansion". |
| Core Xeon 500 | Built From "… Kache Kore → …". The page carries **no ZAM or memory line at all**. |
| Atom 500 | "no Compute Tile, no Elementalist, and no Kache Kore"; "LPDDR6X primary memory — no ZAM, no DDR6". |
| Atom Ultra 500 | "No Compute Tile, no Elementalist GPU, no Kache Kore"; "LPDDR6X primary memory, higher capacity than Atom 500". |

### 1.4 Other V1 pages that state ZAM facts

**GPU/Elementalist**
- "Six tiers — L0 through the Kache Kore L4 and out to terabyte-class ZAM — form one coherent hierarchy with no PCIe wall."
- "Kache Kore: a 4 GB bLLC (bandwidthLLC) fabricated on Intel 04A".
- "the request hits Kache Kore at ~8 ns latency — comparable to dedicated GDDR7 on discrete GPUs — before falling through to Intel Z-Angle Memory (ZAM) mounted directly on the FOveros 2.0 photonic substrate."
- "delivering 2–3 TB/s per controller and an effective 5–6 TB/s across both dual-channel ZAM controllers".
- "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore".
- Table:
  - Peak bandwidth vs GDDR7: +~3×
  - Cache-miss latency (raw ZAM): +~40%
  - Memory power draw: −75%
  - ZAM controllers: 2× dual-channel
  - ZAM bandwidth: 2–3 TB/s/ctrl · 5–6 TB/s total
  - Coherency: HW via FOveros
- VS block:
  - "memory reaches up to 4 TB (2 TB on-package ZAM plus up to 2 TB DDR6)"
  - "Its actual VRAM is the top X9 platform's unified memory: up to 2 TB on-package ZAM plus up to 2 TB DDR6 = up to 4 TB"
  - "ZAM is FOveros-mounted on-package memory at 5–6 TB/s — a faster class than Zeus's LPDDR5X"
- Near-memory:
  - "The Kache Kore Prune Array embeds low-precision ray–AABB pruning ALUs directly in Kache [Kore]"
  - "KPA (near-memory)"

**CPU pages**
- LunarEclipse: "L2 misses are first served by the 8 MB LP Island shared L3 before reaching the FOveros 2.0 photonic fabric"; diagram "↓ miss → ZAM / DDR6".
- SolarEclipse:
  - "Accessed via FOveros 2.0 photonic fabric at roughly 70% lower latency than DDR6 DRAM, the bLLC eliminates most DRAM round-trips for hot working sets."
  - "↓ miss → ZAM / DDR6".
- Venusmont: "↓ miss → ZAM / DDR6".

**Technology/Sonoral**
- "HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth."
- "a 9 ns bLLC round-trip would cost ~22 potential ray-steps per fetch".
- "≈ 1.1 MB/profile · ZAM load <0.2 ms".

**Tile/Klangkerne**
- "ship signed transducer profiles … loaded from ZAM in under 0.2 ms".
- "the bLLC/ZAM memory story, cluster scaling from Core 500 to Xeon 500".

**Tile/KillerS1**
- "Interconnect Lightmatter photonic fabric · unified memory".

**Tile/PSM**
- "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."

**Tile/IO**
- "PCIe 6.0 ×4 configurations deliver up to ~24 GB/s sequential throughput … memory-attached devices."

### 1.5 Partner lineage

- **Lightmatter (hub):**
  - "Memory Controller Tile · Lightmatter × Intel"
  - "built around Lightmatter's photonic fabric"
  - "Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program."
- **Sony (`Sony/ILCE-0`, α0 camera)**
  - "Built by Sony Semiconductor on their next-generation stacked architecture, the sensor integrates 32GB of on-die Intel ZAM beneath the logic layer — enabling zero-compression frame buffering at 30fps full resolution."
  - "On-die buffer 32GB stacked Intel ZAM, 512 GB/s"
  - "ZAM INTERFACE · 128 GB/s · ZERO-LATENCY ADDRESSABLE MEMORY"
  - "INTEL 0.6nm 06E EFFICIENT NODE · SONY × INTEL CO-DESIGN"
  - "Unlimited (ZAM to CFexpress direct)"
  - In other words, V1 already ships ZAM outside Eventide: it is stacked under a Sony sensor, with the logic on 06E.

### 1.6 SKU pages (generated; recorded, never used over family pages)

| SKU | Kache | ZAM | ZAM BW | DDR6/LPDDR6X | Max total |
|---|---|---|---|---|---|
| C3-533U | 0.5 GB, "12 ns typical" | "32 GB + inline ECC" | 3,713 GB/s | "Not present on this line — ZAM only (on-package)" | "32 GB unified (ZAM only)" |
| C9-595V | 3 GB, 12 ns | 72 GB | 3,575 GB/s | not present | 72 GB |
| U3-533U | 2 GB, 9 ns | 64 GB | 3,713 GB/s | "3rd dual-channel controller — Core Ultra 500 / Xeon 500 only", 1 TB, DDR6-7800 / LPDDR6X-8600 | "Up to 1.1 TB" |
| U9-595HX | 4 GB, 9 ns | 512 GB | 4,813 GB/s | 1 TB, DDR6-9000 / LPDDR6X-9800 | 1.5 TB |
| X7-577HX | 3 GB, 9 ns | 1 TB | 4,813 GB/s | 1 TB, DDR6-8600 / LPDDR6X-9400 | 2 TB |
| X9-599HKX | 4 GB, 9 ns | 2 TB | 5,500 GB/s | 1 TB, DDR6-9400 / LPDDR6X-10200 | "Up to 3 TB" |
| I9-594HX | "4 GB shared LLC in front of DDR6", 9 ns | "no ZAM on this line" | — | DDR6 256 GB, DDR6-9000 / LPDDR6X-9800, "In-band ECC (DDR6)" | — |
| A3 / A9 (Atom) | "Not present" | "no ZAM, no Kache Kore on this line" | — | LPDDR6X 8 / 24 GB, -8600 / -9800 | — |
| P3 / P9 (Atom Ultra) | not present | none | — | LPDDR6X 12 / 28 GB | — |

Lines that every ZAM SKU repeats:
- "2× dual-channel ZAM controllers, 2–3 TB/s each"
- "Vertical-stack, TSV-interconnected chips mounted directly on the FOveros 2.0 substrate"
- "~+40% vs GDDR7 · masked for hot data by Kache Kore™ (~8ns)"
- TME-MK: "Full-memory AES-XTS encryption across ZAM and DDR6 paths, keyed per boot"

Atom pages say: "with no Kache Kore bLLC to mask ZAM's higher raw latency, on-package Z-Angle Memory loses its usual advantage at phone scale". On the i500 pages, "DirectStorage 2.0" is defined as "a staged data path from DDR6 through ZAM to the Kache Kore bLLC".

---

## 2. Conflicts inside V1 (for Francis; none resolved here)

1. **ZAM capacity.**
   - Tile/ZAM and the hub say "Up to 1 TB" and "ZAM's 1 TB ceiling".
   - Elementalist says "2 TB on-package ZAM plus up to 2 TB DDR6 = up to 4 TB".
   - The X9 SKU page says 2 TB ZAM, 1 TB DDR6 and 3 TB in total.
2. **DDR6 capacity.** Tile/ZAM, the hub and the SKU pages say 1 TB. Elementalist says "up to 2 TB DDR6".
3. **Kache latency.**
   - Tile/ZAM, Elementalist and the SKU latency row say "~8 ns".
   - Sonoral says "a 9 ns bLLC round-trip".
   - The SKU Kache rows say 9 ns (U, X, I) and 12 ns (C).
4. **Kache size.** The hub, tile and Elementalist give a blanket "4 GB". The SKU pages give 0.5–4 GB. The Core 500 family page lists no Kache at all.
5. **Name.** Tile/ZAM uses "Intel Z-Angle Memory". The hub uses "Zettascale Attached Memory".
6. **Third controller.**
   - The tile page says "Higher SKUs only", meaning "Core Ultra 500 and Xeon 500".
   - The hub says "3× (higher SKU)".
   - The C-line SKU pages say "Not present".
   - The Core Ultra family page says "optional DDR6 expansion".
7. **ECC.**
   - The tile page and hub say "Inline ECC · Xeon 500 Class" as a platform badge.
   - The SKU pages say "inline ECC" on every ZAM SKU, including C3.
   - The tile page also says DDR6 has "Full ECC". The I9 and Atom SKU pages say "In-band ECC".
8. **DDR6 speed.** The tile page and hub say "DDR6-9600+ / LPDDR6X-10400". The SKU pages give DDR6-7800 to 9400 and LPDDR6X-8600 to 10200.
9. **Xeon 500 family page.** It has no ZAM line, while the hub and the SKU pages put ZAM on X7/X9.
10. **Atom capacity.** The hub cards say Atom 8–24 GB and Atom Ultra 12–28 GB. skus.json gives up to 48 and 56 GB (Francis: family wins).

---

## 3. V1 technologies: does the V2 work carry them?

Francis (Dec 18): every V2 doc must include all V1 technologies unless V2 explicitly supersedes them, and must name what replaces them.

Status key:
- **Carried:** in `ZAM-V2-REPORT-2.md`.
- **Superseded:** replaced by a Francis decision.
- **Missing:** not in the report.
- **Contradicted:** the report says something against V1 without flagging it.

| V1 technology (page) | Status in V2 ZAM work |
|---|---|
| Vertical-stack TSV memory, TSVs "at optimised angles" (Tile/ZAM) | **Missing.** The angled-TSV "Z-angle" topology is never quoted or carried. Z-Path Banks / Whisper TSVs (rejected) reworked the vertical path without citing it. |
| "multiple DRAM dies connected via wide I/O interfaces" (Tile/ZAM) | **Superseded in part:** the IGZO Access Cell (Francis, Dec 18) changes the cell, but the dies stay DRAM (1T1C). |
| On-package mounting directly on the FOveros 2.0 photonic substrate, "photonic-proximity mounting" (Tile/ZAM) | Carried only implicitly; never quoted as a V2 item. |
| Controller-to-stack "silicon photonic waveguides", "sub-nanosecond signalling overhead" (Tile/ZAM) | **Missing.** The V2 latency model used "fabric 2 ns" each way and a "64 TB/s link" without tying either to the waveguide link. |
| Memory controller tile on **Intel 14A-E** (Tile/ZAM, badge) | **Contradicted.** "Two-Rung Base Die" (rejected) ran "the controller and encryption on 06E's 0.30 V rung", which moves controller work off the 14A-E tile. 14A-E is the most locked node. |
| Two dual-channel ZAM controllers, "each managing one ZAM memory stack" (Tile/ZAM) | **Superseded by Francis:** 8 stacks on X9; controller = two units, second optional. The per-stack mapping (1 controller : 1 stack) was dropped, and 21 TB/s per controller was flagged. |
| HW scheduling by source tile and workload class; GPU texture = bandwidth priority, CPU fills = latency priority (Tile/ZAM) | **Missing as V1.** "Four-class QoS" (rejected) re-proposed it as new instead of carrying V1's scheme. |
| HWTD workload classification feeds the memory scheduler (Tile/ZAM) | **Missing as V1.** V2 added a "ZAM telemetry tap" into HWTD (rejected) but never quoted the V1 feed. |
| Per-channel power states, unused channels in deep sleep (Tile/ZAM) | **Missing.** V2 says "stacks never gated" (Francis) but never said whether V1 per-channel deep sleep survives. It is V1's own idle technology, and the V2 idle work ignored it. |
| Write-coalescing buffers (Tile/ZAM) | **Missing.** |
| Inline ECC, Xeon 500 class, "without bandwidth overhead" (Tile/ZAM, hub) | **Contradicted.** It was replaced by "Three-tier ECC with Layer-Kill" (rejected) without saying it superseded V1. |
| −75% power vs GDDR7; +~3× BW; +~2.5× BW density/mm²; +~40% raw latency (Tile/ZAM, Elementalist) | Partly carried (−75%, +40%). **BW density +2.5× is missing.** |
| Controller vs DDR5: +~8× BW, −60% controller power (Tile/ZAM) | **Missing.** |
| Third dual-channel DDR6/LPDDR6X controller, DDR6-9600+ / LPDDR6X-10400, up to 1 TB, "Staging + capacity", "Full ECC" (Tile/ZAM, hub) | **Superseded in part by Francis:** one fixed third controller on every SKU, with RAM OEM-fitted and optional. **The speed grades, role and DDR6 ECC are missing.** |
| DDR6 "lower latency than ZAM" for small CPU working sets (Tile/ZAM) | **Missing.** |
| True unified memory, HW coherency over FOveros 2.0, "<2 ns signalling", zero copy, "Page migration Transparent", memory util +~40%, AI model load −90% (Tile/ZAM) | **Missing** from the report (only a line in NOTES.md). |
| Hot / warm / cold tier placement by the HW scheduler (Tile/ZAM) | **Missing.** |
| Smart Memory Tiling (Tile/ZAM, Elementalist) | **Missing** from the report (only in NOTES.md). |
| DirectStorage 2.0 four-tier pipeline, HWTD predictive pre-fetch, −85% asset load, −95% shader stall (Tile/ZAM) | **Missing.** |
| "near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile" (hub) | **Missed as V1.** In-Stack Decode (rejected) was pitched as a V2 invention. V1 already puts compute logic in the stack base tile. |
| Lightmatter × Intel memory controller tile (hub) | **Missing.** There is no lineage line in any V2 ZAM doc. |
| Sony α0: 32 GB stacked Intel ZAM under the sensor, 512 GB/s, 128 GB/s ZAM interface, 06E, "Sony × Intel co-design" (Sony/ILCE-0) | **Missing.** The V2 work never knew ZAM ships in a Sony sensor. |
| TME-MK "across ZAM and DDR6 paths" (SKU pages) | Carried. |
| Kache Kore 4 GB bLLC masks ZAM latency, ~8 ns (Tile/ZAM, hub) | Carried. |
| ZAM consumers: Sonoral/Klangkerne transducer profiles "loaded from ZAM in under 0.2 ms", IR history on ZAM bandwidth | **Missing.** |
| Family memory map: Atom/Atom Ultra LPDDR6X, no ZAM, no Kache; i500 DDR6, no ZAM; Core 500 ZAM, fanless; Core Ultra ZAM + optional DDR6 | Carried in REPORT-2 §0. |

---

## 4. Where the V2 ZAM work missed or contradicted V1 (the list)

1. **Controller node.** The Two-Rung Base Die put controller work on 06E, against V1's "Intel 14A-E Controller" tile. It was never flagged.
2. **Controller-to-stack link.** V1's silicon photonic waveguides ("sub-nanosecond signalling overhead") are absent. The V2 latency and energy models never used them.
3. **Angled TSVs.** The "Z-angle" topology ("TSVs at optimised angles") is the reason for ZAM's name, and it was never carried.
4. **Scheduler.** V1's per-source-tile and workload-class scheduling, with the HWTD classification feed, was re-pitched as V2 "Four-class QoS" and "telemetry tap" instead of being carried.
5. **Per-channel deep sleep.** This V1 idle feature was ignored by every V2 idle round. Its fate under "stacks never gated" was never stated.
6. **Write-coalescing buffers.** Absent.
7. **ECC.** V1 inline ECC (Xeon 500 class, no bandwidth overhead) was replaced by Layer-Kill without a supersession note. The DDR6 tier's "Full ECC" was also dropped.
8. **Near-memory compute.** The hub already says ZAM combines "compute logic with DRAM stacks on the FOveros 2.0 base tile". In-Stack Decode was pitched as new.
9. **Lightmatter lineage.** It is in the hub's memory controller header and missing from every V2 ZAM doc.
10. **Sony lineage.** The α0 sensor's 32 GB stacked Intel ZAM (512 GB/s, 06E) was never found.
11. **Unified memory and coherency.** <2 ns, zero copy, transparent page migration, +40% utilisation and −90% model load are all absent.
12. **Smart Memory Tiling.** Absent from the report.
13. **DirectStorage 2.0.** The four tiers, the ~32 / ~150 GB/s stage rates, HWTD pre-fetch, −85% and −95% are all absent.
14. **DDR6 tier detail.** DDR6-9600+ / LPDDR6X-10400, "Staging + capacity", and "lower latency than ZAM" are absent.
15. **Comparison figures.** BW density +~2.5× vs GDDR7, and controller +~8× BW / −60% power vs DDR5, are absent.
16. **Capacity sources.** V2 cited only the tile and hub (1 TB). It missed that Elementalist already gives X9 "2 TB on-package ZAM plus up to 2 TB DDR6 = up to 4 TB", which matches Francis's 2 TB ZAM and conflicts on DDR6 (2 TB vs 1 TB).
17. **Kache latency sources.** V2 listed only the SKU 9 / 12 ns. It missed Sonoral's "9 ns bLLC round-trip" and Solar Eclipse's "~70% lower latency than DDR6".
18. **Xeon 500 family page.** It has no ZAM line, and V2 never noticed.
19. **Third-controller availability.** V1 says "Higher SKUs only" (Core Ultra, Xeon) and the C-line SKUs say "Not present". Francis's "every SKU" decision stands, but REPORT-2 did not quote the V1 C-line wording.
20. **ECC scope.** The SKU pages put inline ECC on every ZAM SKU, against the tile's "Xeon 500 class". This was not listed.
21. **ZAM consumers.** The Sonoral/Klangkerne profile loads (<0.2 ms) and IR history on ZAM were never used as workloads.
22. **Edition history.**
    - Edition 1 defaulted to one controller per stack, against V1.
    - Edition 2 first used the generated SKU per-suffix bandwidth and Kache 9 / 12 ns, then withdrew them.
    - Core 500 bandwidth flip-flopped: 5–6, then 3.6–4.1, then 5–6 TB/s.
23. **Energy.** V2 proposed 0.158 pJ/bit all-in against V1's FOveros "~0.08 pJ/bit". Francis's 10 fJ/bit link decision stands. The V1 −75%-vs-GDDR7 claim was never reconciled with a V2 figure that Francis approved.
24. **Name.** V2 proposed "correcting" the hub's "Zettascale". That is Francis's call, not a fix.

**Restored (coordinator-approved, Dec 18):** all 24 points are restored in `ZAM-V2-REPORT-2.md` §1A (V1 technologies, with each replacement by a Francis decision named). The V1 self-conflicts (§2) are on Francis's list in §8A, with no recommendation. Every V2 proposal stays REJECTED until Francis rules.
