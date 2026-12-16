# Eventide cache hierarchy (V2 canonical)

Status: working canonical table, Dec 16 2026. Owner: cache-hierarchy thread. Product voice, no page plan.
Structure (Francis, Dec 16): one row per core, listing only the tiers that core has, on its own node. Shared levels (L3, Kache, GPU tile levels) are in a separate table. Not every core has every tier, and not every node has every core.

Sources: V1 pages (quoted verbatim where cited), `FRANCIS-DECISIONS.md`, `cpu/architecture/*/v2-notes.md`, `gpu/` Elementalist notes, `nodes/06E/LOW-VOLTAGE-0.2V.md`, `nodes/06E/DEC16.md`, `nodes/04A/KACHE-FRAMING.md`.

## 1. What V1 says each tier is (verbatim)

- **L0 (instruction side, UHP Solar Eclipse):** "The 96 KB L0 extra-LLC is an additional on-core cache layer unique to the UHP tier that feeds the wide decode front-end without starving it." Also: "The 96 KB L0 extra-LLC is the outermost ring of the core's personal cache, serving as a second-level instruction buffer between L1 and the 4 MB L2." V1 uses both framings; decided as D5.
- **L0 (Sunset Cove, DP):** "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB."
- **L0 (Venusmont SPE):** "L0: 24 KB / CORE (SHARED IN CLUSTER) feeds 4-wide decode · small L0 acceptable at 4-wide rate." V2 removes this (decided, see D1).
- **L0 (Lunar Eclipse UHE, 06E):** "48 KB L0 extra-LLC" (V1 per-core). Not covered by the Dec 16 decision, which names UHP and DP only.
- **L0 (Arctic Wolf LPE, 06E, V1 Darkmont):** none in V1. The LPE core has no L0 and keeps its V1 hierarchy.
- **L1:** V1 calls it "L1 I-Cache + D-Cache" (private, UHP 256 KB, DP 256 KB, UHE 128 KB) and, for LPE and Venusmont, a cluster-shared L1 (LPE 128 KB per 4-core cluster; SPE 128 KB per 9-SPE cluster).
- **L2:** private on UHP (4 MB), DP (6 MB), UHE (3 MB). Shared per cluster on LPE (1 MB per 4-core) and SPE (2 MB per 9-SPE cluster). V1 Venusmont: "L2 misses first reach the 12 MB Compute Tile shared L3 (48 MB total across 4 tiles)".
- **L3:** V1 "Compute Tile Shared L3 12 MB / tile · 48 MB total" (04A, UHP+DP+SPE). "LP Island Shared L3 8 MB" (06E, UHE+LPE).
- **L4 / Kache Kore:** V1 "Kache Kore™ bLLC 4 GB · APU-shared". V1 framing: "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path." Access "~8 ns" (ZAM page); "~70% lower latency than DDR6".
- **GPU (Elementalist Xe5):** "a new 16 KB private L0-data cache" and "the per-16-core-cluster L0 instruction cache", "a 192 KB L1 (up from 128 KB)", "2 MB on-die bin buffer per raster cluster (shared with L2)", "its own L2 cache (12 MB/tile, 48 MB total across ×4 E1080) plus a new 24 MB tile-level L3 shared across the Xe5-core clusters, RTU5 and XMX5", then Kache Kore.

## 2. Per-core tiers (V2)

One row per core. Each row lists only the tiers that core has, on the node that core lives on. Not every core has every tier, and each core lives on one node.

| Core | Node | L0 (instruction side) | L1 | L2 | Notes |
|---|---|---|---|---|---|
| UHP Solar Eclipse | 04A | 96 KB, private (kept, Francis Dec 16) | 256 KB, private (kept) | 4 MB, private (kept) | 04A SRAM for all three |
| DP Sunset Cove | 04A | 128 KB, private (kept, Francis Dec 16) | 512 KB, private (decided Dec 16; supersedes V1 256 KB) | 6 MB, private (kept) | 04A SRAM |
| SPE Venusmont | 04A (V1 core); L2 on 06E base die (decided, Francis Dec 16) | none (decided Francis Dec 16; supersedes V1 24 KB per core) | 128 KB, shared per 9-SPE cluster | 2 MB, shared per 9-SPE cluster | Cluster-level, not private |
| UHE Lunar Eclipse | 06E | 48 KB, private (kept at V1 size, rule: L0 stays at V1 sizes) | 128 KB, private | 3 MB, private | 06E SRAM; hot arrays on the 0.2 V assist cell (0.013–0.014 µm²/bit), large arrays on the 0.45 V rail (0.010 µm²/bit) |
| LPE Arctic Wolf (V1 Darkmont) | 06E | none (V1 and V2) | 128 KB, shared per 4-core cluster | 1 MB, shared per 4-core cluster | 06E SRAM; same cell rules as UHE |
| Xe5 GPU core (Elementalist) | 04A | 16 KB L0-data, private; L0-instruction shared per 16-core cluster (V1 size not stated separately) | 192 KB, private | none per core; 12 MB L2 is per tile (see §3) | 04A SRAM |

Cell notes:
- 04A SRAM cell size: not stated in the node docs read. Unstated.
- 06E signature cell: 0.010 µm² per bit on the 0.45 V rail for large arrays. Assist cell: about 0.013–0.014 µm² per bit for small hot arrays at 0.2 V. Both pending layout (LOW-VOLTAGE-0.2V.md).

## 3. Shared levels (V2)

Separate from the per-core table. These levels are common to the cores named.

| Level | Scope | Node | Size | Status |
|---|---|---|---|---|
| L3 | Compute Tile: UHP, DP and SPE cores | 04A | 24 MB per tile (decided Dec 16; supersedes V1 12 MB per tile, 48 MB across 4 tiles; X9 = 96 MB) | Decided. The V1 96 MB figure counts Compute Tile L3 only |
| L3 | LP Island: UHE and LPE cores | 06E | 8 MB | V1 value |
| Kache (L4), hot tier (bLLC is the V1 synonym) | All families, central, shared by all tiles | 04A SRAM | 4 GB bLLC in V1 | Decided Dec 16: hot tier on 04A |
| Kache (L4), capacity tier (bLLC is the V1 synonym) | All families, central, shared by all tiles | 06E IGZO 2T0C gain cell (imec; retention above 10³ s, endurance above 10¹¹) | Sized by tier; V1 4 GB total | Decided Dec 16: capacity tiers on 06E |
| GPU L2 | Xe5 tile, shared with the tile's cores | 04A | 12 MB per tile (48 MB across ×4 E1080) | V1 value |
| GPU L3 | Xe5 tile, shared across Xe5-core clusters, RTU5 and XMX5 | 04A | 24 MB per tile | V1 value (Elementalist) |
| GPU bin buffer | Raster cluster (shared with GPU L2) | 04A | 2 MB | V1 value |

Notes:
- Kache is the only level that spans the CPU, GPU and NPU tiles.
- Ns latency per level is not stated in V1 for the private tiers. Open.

## 4. Decided (Francis) and V1 superseded

- **D1. SPE has no L0** (Francis, Dec 16). Supersedes V1's 24 KB per-core L0 on Venusmont SPE.
- **D2. DP L1 512 KB** (Francis, Dec 16). Supersedes V1's 256 KB on Sunset Cove.
- **D3. L3 24 MB per Compute Tile** (Francis, Dec 16). Supersedes V1's 12 MB per tile. X9 = 96 MB counts Compute Tile L3 only. V1's 48 MB was 4 × 12 MB.
- **D4. SPE L2 sits on the 06E base die** (Francis, Dec 16). The SPE core stays on 04A (V1).
- **D5. Solar Eclipse L0 is "between L1 and L2"** (instruction side). V1's "outermost ring" is figure wording, not a separate location.
- **D6. Lunar Eclipse L0 stays at V1 48 KB.** Francis's rule: L0 stays at V1 sizes unless a decision says otherwise.

## 5. Remaining conflicts for Francis

- **C6. Kache capacity per SKU (partly resolved, Dec 16).** The V1 SKU data (`Intel/Eventide/SKU/skus.json`, the SKU truth) gives Kache sizes per family: Core 500 0.5–3 GB, Core i500 1–4 GB, Core Ultra 500 2–4 GB, Xeon 500 3–4 GB, Atom and Atom Ultra none. The "?" on SKU pages is only a tooltip mark. Open: the V2 slices per family and SKU, which Francis will set. Details in `caches/kache-kore/README.md` §4.
- **V1 inconsistency (recorded, not fixed):** P9-599HF page text mentions Kache, but skus.json has none for it.

## 6. Open items (not decided)

- Kache slices per family (C6). Later.
- 04A SRAM cell size: unstated.

- Latency in ns per tier. V1 gives only ~8 ns access and 9 ns X9 round trip. Coordinator estimate: IGZO tiers about 10–14 ns, hot tier at V1 speed.
- 04A SRAM cell size.
- Kache capacity per family and SKU (C6).

## 7. Source checks

- V1 pages read: Intel/Eventide/CPU/{SolarEclipse,SunsetCove,Venusmont,Darkmont,LunarEclipse}/index.html; Intel/Eventide/GPU/Elementalist/index.html; Intel/Eventide/Tile/ZAM/index.html; Intel/Eventide/Technology/ThreadDirector/index.html; Intel/Eventide/index.html; SKU pages (X9-599HKX, U3-534H, P9-599HF).
- V2 files read: FRANCIS-DECISIONS.md; cpu/architecture/{sunset-cove,solar-eclipse,darkmont}/v2-notes.md; nodes/06E/DEC16.md; nodes/06E/LOW-VOLTAGE-0.2V.md; nodes/04A/KACHE-FRAMING.md.
