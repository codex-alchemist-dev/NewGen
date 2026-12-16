# Eventide cache hierarchy (V2 canonical)

Status: working canonical table, Dec 16 2026. Owner: cache-hierarchy thread. Product voice, no page plan.
Structure: tier × core × node. Private L0/L1/L2 are per-core designs and differ by core. L3 and Kache are shared and common. Each tier has a 04A variant (Compute Tile) and a 06E variant (LP Island: UHE and LPE cores), with different SRAM cells and latency classes.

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

## 2. Canonical table (V2)

Latency classes are the V1 relative order (L0 fastest). Ns figures are not stated in V1 for private tiers and are left open.

| Tier | Core / unit | Node | Scope | Size | SRAM cell | V2 status | Latency class |
|---|---|---|---|---|---|---|---|
| L0 instr buffer | UHP Solar Eclipse | 04A | private | 96 KB | 04A SRAM (cell not in node docs read; open) | Kept at V1 size (Francis, Dec 16) | Fastest private tier |
| L0 instr buffer | DP Sunset Cove | 04A | private | 128 KB | 04A SRAM | Kept at V1 size (Francis, Dec 16) | Fastest private tier |
| L0 | UHE Lunar Eclipse | 06E | private | 48 KB | 06E SRAM; hot arrays on 0.2 V assist cell (0.013–0.014 µm²/bit) | V1 value, no decision | Fastest private tier |
| L0 | SPE Venusmont | 04A | per 9-SPE cluster | 24 KB V1 | 04A SRAM | Conflict C1 (V2 says none) | Open |
| L0 | LPE Darkmont | 06E | none | none | n/a | No L0 (V1 and V2) | n/a |
| L1 | UHP Solar Eclipse | 04A | private | 256 KB | 04A SRAM | Kept at V1 (Francis) | Second |
| L1 | DP Sunset Cove | 04A | private | V1 256 KB; decided 512 KB | 04A SRAM | Conflict C3 | Second |
| L1 | UHE Lunar Eclipse | 06E | private | 128 KB | 06E SRAM (large arrays on 0.45 V rail) | V1 value | Second |
| L1 | LPE Darkmont | 06E | per 4-core cluster | 128 KB | 06E SRAM | V1 value | Second |
| L1 | SPE Venusmont | 04A | per 9-SPE cluster | 128 KB | 04A SRAM | V1 value | Second |
| L2 | UHP Solar Eclipse | 04A | private | 4 MB | 04A SRAM | Kept at V1 (Francis) | Third |
| L2 | DP Sunset Cove | 04A | private | 6 MB | 04A SRAM | Kept at V1 (Francis) | Third |
| L2 | UHE Lunar Eclipse | 06E | private | 3 MB | 06E SRAM | V1 value | Third |
| L2 | LPE Darkmont | 06E | per 4-core cluster | 1 MB | 06E SRAM | V1 value | Third |
| L2 | SPE Venusmont | 04A (V1) / 06E base die (V2 note) | per 9-SPE cluster | 2 MB | Conflict C1 | Open | Third |
| L3 | All Compute Tile cores (UHP, DP, SPE) | 04A | shared per tile | V1 12 MB; decided 24 MB (Dec 16) | 04A SRAM | Conflict C4 | Fourth |
| L3 | All LP Island cores (UHE, LPE) | 06E | shared per LP tile | 8 MB | 06E SRAM | V1 value | Fourth |
| Kache hot tier | All families | 04A | shared, central, all tiles | 4 GB bLLC (V1) | 04A SRAM hot tier | Decided: SRAM hot tier on 04A (Dec 16) | Fifth (~8 ns class) |
| Kache capacity tier | All families | 06E | shared, central, all tiles | 4 GB bLLC (V1) | IGZO 2T0C gain cell (imec, retention above 10³ s, endurance above 10¹¹) | Decided: IGZO capacity tiers on 06E (Dec 16) | Fifth, behind the hot tier |
| GPU L0 data | Xe5 core | 04A | private | 16 KB | 04A SRAM | V1 value | Fastest GPU tier |
| GPU L0 instr | Xe5 cluster | 04A | per 16-core cluster | V1 size not stated separately | 04A SRAM | V1 value | Fastest GPU tier |
| GPU L1 | Xe5 core | 04A | private | 192 KB | 04A SRAM | V1 value | Second |
| GPU L2 | Xe5 tile | 04A | per tile | 12 MB | 04A SRAM | V1 value (48 MB across ×4) | Third |
| GPU L3 | Xe5 tile | 04A | per tile, shared with RTU5 and XMX5 | 24 MB | 04A SRAM | V1 value (Elementalist) | Fourth |
| GPU bin buffer | Raster cluster | 04A | per raster cluster | 2 MB | 04A SRAM | V1 value, shared with L2 | n/a |

Cell notes:
- 04A cell size is not stated in the node docs read. Open.
- 06E signature cell: 0.010 µm² per bit on the 0.45 V rail for large arrays. Assist cell: about 0.013–0.014 µm² per bit for small hot arrays at 0.2 V. Both pending layout (LOW-VOLTAGE-0.2V.md).
- Kache IGZO 2T0C: gain-cell, so reads are destructive-refresh style and retention drives refresh; the Heat-Aware Refresh Ladder from 06E applies to the capacity tier.

## 3. Conflicts for Francis

- **C1. Venusmont SPE L0 and L2 location.** V1 says SPE has an L0 of 24 KB per core, a 128 KB cluster L1 and a 2 MB cluster L2, all on 04A. The V2 note (`cpu/architecture/venusmont/v2-notes.md`) says "SPE has no L0" and "L2 on 06E base die". Decision needed: keep V1 L0, or drop it. Also confirm where SPE L2 sits.
- **C2. Solar Eclipse L0 position.** V1 says the L0 is "the outermost ring of the core's personal cache" and also "between L1 and the private 4 MB L2". The Dec 16 decision says "between L1 and L2". Pick one wording for the page. The current table uses the decision.
- **C3. Sunset Cove L1 size.** Decision (Dec 16): DP L1 512 KB. V1 Sunset Cove: 256 KB. This is a change to V1, not an addition. Confirm it is intended and that V1 framing is updated.
- **C4. L3 size per Compute Tile.** Decision (Dec 16): 24 MB per tile, X9 = 96 MB. V1 Compute Tile text: 12 MB per tile, 48 MB total. The 96 MB figure appears only in V1's decorative L3 hex dump. Note: the Elementalist GPU tile-level L3 in V1 is 24 MB, so the 24 MB CPU figure matches a GPU figure, not a V1 CPU figure. Confirm.
- **C5. Lunar Eclipse L0 (48 KB).** Not covered by any Dec 16 decision. It stays at V1 size until Francis says otherwise.
- **C6. Kache capacity per SKU.** V1 gives 4 GB bLLC for the family. SKU pages show Kache as "?" for size. An earlier memory note claims Core 500 has 0.5–3 GB of Kache. This thread did not verify that and does not use it. Needs a check against the SKU generator before any lineup card.
- **C7. Kache is "4 GB" in V1 but its framing says "bLLC".** Naming only: V1 uses "Kache Kore™ L4 / bLLC" on CPU pages and "L4 cache" on ZAM. Keep one name on the page.
- **C8. Shared L3 reach.** V1 Venusmont and Solar say an L2 miss goes to L3 "before exiting through the FOveros 2.0 photonic fabric". The ZAM page says the bLLC hides "ZAM latency". Consistent, but the ZAM page also says "L3 shared" is not per tile. No change proposed.

## 4. Open items (not decided)

- Latency in ns per tier. V1 gives relative classes only.
- 04A SRAM cell size.
- Whether SPE gets any L0 (C1).
- Lunar Eclipse L0 (C5).
- Kache capacity per family and SKU (C6).

## 5. Source checks

- V1 pages read: Intel/Eventide/CPU/{SolarEclipse,SunsetCove,Venusmont,Darkmont,LunarEclipse}/index.html; Intel/Eventide/GPU/Elementalist/index.html; Intel/Eventide/Tile/ZAM/index.html; Intel/Eventide/Technology/ThreadDirector/index.html; Intel/Eventide/index.html; SKU pages (X9-599HKX, U3-534H, P9-599HF).
- V2 files read: FRANCIS-DECISIONS.md; cpu/architecture/{sunset-cove,solar-eclipse,darkmont}/v2-notes.md; nodes/06E/DEC16.md; nodes/06E/LOW-VOLTAGE-0.2V.md; nodes/04A/KACHE-FRAMING.md.
