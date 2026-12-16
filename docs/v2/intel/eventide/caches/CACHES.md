# Eventide cache hierarchy (V2 canonical)

Status: working canonical table, Dec 16 2026. Owner: cache-hierarchy thread. Product voice, no page plan.
Structure (Francis, Dec 16): one row per core, listing only the tiers that core has, on its own node. Shared levels (L3, Kache, GPU tile levels) are in a separate table. Not every core has every tier, and not every node has every core.

Sources: V1 pages (quoted verbatim where cited), `FRANCIS-DECISIONS.md`, `cpu/architecture/*/v2-notes.md`, `gpu/` Elementalist notes, `nodes/06E/LOW-VOLTAGE-0.2V.md`, `nodes/06E/DEC16.md`, `nodes/04A/KACHE-FRAMING.md`.

## 1. What V1 says each tier is (verbatim)

- **L0 (instruction side, UHP Solar Eclipse):** "The 96 KB L0 extra-LLC is an additional on-core cache layer unique to the UHP tier that feeds the wide decode front-end without starving it." Also: "The 96 KB L0 extra-LLC is the outermost ring of the core's personal cache, serving as a second-level instruction buffer between L1 and the 4 MB L2." V1 uses both framings; see conflict C2.
- **L0 (Sunset Cove, DP):** "The 128 KB L0 extra-LLC is the largest on-chip L0 in the Eventide lineup — larger than the Solar Eclipse's 96 KB."
- **L0 (Venusmont SPE):** "L0: 24 KB / CORE (SHARED IN CLUSTER) feeds 4-wide decode · small L0 acceptable at 4-wide rate." V2 removes this; see conflict C1.
- **L0 (Lunar Eclipse UHE, 06E):** "48 KB L0 extra-LLC" (V1 per-core). Not covered by the Dec 16 decision, which names UHP and DP only.
- **L0 (Darkmont LPE, 06E):** none in V1. Darkmont has no L0 in V1 and keeps its V1 hierarchy.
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
| DP Sunset Cove | 04A | 128 KB, private (kept, Francis Dec 16) | 256 KB V1; 512 KB decided Dec 16 (conflict C3) | 6 MB, private (kept) | 04A SRAM |
| SPE Venusmont | 04A (V1); L2 on 06E base die (V2 note, conflict C1) | 24 KB per core in V1; none in V2 note (conflict C1) | 128 KB, shared per 9-SPE cluster | 2 MB, shared per 9-SPE cluster | Cluster-level, not private |
| UHE Lunar Eclipse | 06E | 48 KB, private (V1; not covered by a Dec 16 decision, conflict C5) | 128 KB, private | 3 MB, private | 06E SRAM; hot arrays on the 0.2 V assist cell (0.013–0.014 µm²/bit), large arrays on the 0.45 V rail (0.010 µm²/bit) |
| LPE Darkmont | 06E | none (V1 and V2) | 128 KB, shared per 4-core cluster | 1 MB, shared per 4-core cluster | 06E SRAM; same cell rules as UHE |
| Xe5 GPU core (Elementalist) | 04A | 16 KB L0-data, private; L0-instruction shared per 16-core cluster (V1 size not stated separately) | 192 KB, private | none per core; 12 MB L2 is per tile (see §3) | 04A SRAM |

Cell notes:
- 04A cell size is not stated in the node docs read. Open.
- 06E signature cell: 0.010 µm² per bit on the 0.45 V rail for large arrays. Assist cell: about 0.013–0.014 µm² per bit for small hot arrays at 0.2 V. Both pending layout (LOW-VOLTAGE-0.2V.md).

## 3. Shared levels (V2)

Separate from the per-core table. These levels are common to the cores named.

| Level | Scope | Node | Size | Status |
|---|---|---|---|---|
| L3 | Compute Tile: UHP, DP and SPE cores | 04A | V1 12 MB per tile (48 MB across 4 tiles); decided 24 MB per tile (Dec 16) | Conflict C4 |
| L3 | LP Island: UHE and LPE cores | 06E | 8 MB | V1 value |
| Kache hot tier (L4 / bLLC) | All families, central, shared by all tiles | 04A SRAM | 4 GB bLLC in V1 | Decided Dec 16: hot tier on 04A |
| Kache capacity tier | All families, central, shared by all tiles | 06E IGZO 2T0C gain cell (imec; retention above 10³ s, endurance above 10¹¹) | Sized by tier; V1 4 GB total | Decided Dec 16: capacity tiers on 06E |
| GPU L2 | Xe5 tile, shared with the tile's cores | 04A | 12 MB per tile (48 MB across ×4 E1080) | V1 value |
| GPU L3 | Xe5 tile, shared across Xe5-core clusters, RTU5 and XMX5 | 04A | 24 MB per tile | V1 value (Elementalist) |
| GPU bin buffer | Raster cluster (shared with GPU L2) | 04A | 2 MB | V1 value |

Notes:
- Kache is the only level that spans the CPU, GPU and NPU tiles.
- Ns latency per level is not stated in V1 for the private tiers. Open.

## 4. Conflicts for Francis

- **C1. Venusmont SPE L0 and L2 location.** V1 says SPE has an L0 of 24 KB per core, a 128 KB cluster L1 and a 2 MB cluster L2, all on 04A. The V2 note (`cpu/architecture/venusmont/v2-notes.md`) says "SPE has no L0" and "L2 on 06E base die". Decision needed: keep V1 L0, or drop it. Also confirm where SPE L2 sits.
- **C2. Solar Eclipse L0 position.** V1 says the L0 is "the outermost ring of the core's personal cache" and also "between L1 and the private 4 MB L2". The Dec 16 decision says "between L1 and L2". Pick one wording for the page. The current table uses the decision.
- **C3. Sunset Cove L1 size.** Decision (Dec 16): DP L1 512 KB. V1 Sunset Cove: 256 KB. This is a change to V1, not an addition. Confirm it is intended and that V1 framing is updated.
- **C4. L3 size per Compute Tile.** Decision (Dec 16): 24 MB per tile, X9 = 96 MB. V1 Compute Tile text: 12 MB per tile, 48 MB total. The 96 MB figure appears only in V1's decorative L3 hex dump. Note: the Elementalist GPU tile-level L3 in V1 is 24 MB, so the 24 MB CPU figure matches a GPU figure, not a V1 CPU figure. Confirm.
- **C5. Lunar Eclipse L0 (48 KB).** Not covered by any Dec 16 decision. It stays at V1 size until Francis says otherwise.
- **C6. Kache capacity per SKU.** V1 gives 4 GB bLLC for the family. SKU pages show Kache as "?" for size. An earlier memory note claims Core 500 has 0.5–3 GB of Kache. This thread did not verify that and does not use it. Needs a check against the SKU generator before any lineup card.
- **C7. Kache is "4 GB" in V1 but its framing says "bLLC".** Naming only: V1 uses "Kache Kore™ L4 / bLLC" on CPU pages and "L4 cache" on ZAM. Keep one name on the page.
- **C8. Shared L3 reach.** V1 Venusmont and Solar say an L2 miss goes to L3 "before exiting through the FOveros 2.0 photonic fabric". The ZAM page says the bLLC hides "ZAM latency". Consistent, but the ZAM page also says "L3 shared" is not per tile. No change proposed.

## 5. Open items (not decided)

- Latency in ns per tier. V1 gives relative classes only.
- 04A SRAM cell size.
- Whether SPE gets any L0 (C1).
- Lunar Eclipse L0 (C5).
- Kache capacity per family and SKU (C6).

## 6. Source checks

- V1 pages read: Intel/Eventide/CPU/{SolarEclipse,SunsetCove,Venusmont,Darkmont,LunarEclipse}/index.html; Intel/Eventide/GPU/Elementalist/index.html; Intel/Eventide/Tile/ZAM/index.html; Intel/Eventide/Technology/ThreadDirector/index.html; Intel/Eventide/index.html; SKU pages (X9-599HKX, U3-534H, P9-599HF).
- V2 files read: FRANCIS-DECISIONS.md; cpu/architecture/{sunset-cove,solar-eclipse,darkmont}/v2-notes.md; nodes/06E/DEC16.md; nodes/06E/LOW-VOLTAGE-0.2V.md; nodes/04A/KACHE-FRAMING.md.
