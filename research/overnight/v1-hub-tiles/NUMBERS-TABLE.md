# V1 Eventide numbers table: one row per value, every page that states it

Overnight research (not V2). This is a pick sheet. Each row is one quantity V1 states, with every value found and the pages that carry it.
- Where all pages agree, the row says **agreed**.
- Where they differ, every value is listed and the **Pick** column is left blank for Francis.
- Nothing here is chosen.
- Rows marked **V2** have a Francis ruling in the V2 work already. They are listed so they are not re-asked.

Sources: the hub, 19 tile/technology pages, 5 CPU pages, 3 GPU pages, 6 family pages, `tile-catalog.js`, `tile-sizes.js` and `Intel/Eventide/SKU/skus.json` (107 SKUs). The full quotes are in [CROSS-CHECKS.md](CROSS-CHECKS.md) and the dossiers.

Page short names: **Hub**; **TD** = Thread Director; **Catalog** = tile-catalog.js; **Sizes** = tile-sizes.js; **SKU** = skus.json; CPU pages by core name; tile pages by tile name.

## Cores and clocks (X9-599HKX)

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| Total CPU cores | **376** → SKU (32+24+288+16+16), Sizes (86×4+32) · **372** → TD ("372 CPU Cores Orchestrated") | differ | |
| Core mix per Compute Tile | 8 UHP + 6 DP + 72 SPE = 86 → SKU, Sizes | agreed | |
| UHP base / turbo | 2.4 / 6.0 GHz → Hub, Solar Eclipse, SKU | agreed (V2: Solar Eclipse 6.5 GHz) | |
| V8 HyperBOOST | 10 GHz → Hub, Solar Eclipse, TD, Catalog, SKU `v8Boost` 10.00 · HK bins 9.9 GHz → SKU | agreed for X9 | |
| DP / SPE / UHE / LPE base–turbo | 2.1–5.2 / 1.8–3.6 / 1.6–4.8 / 0.8–3.0 GHz → Hub, SKU | agreed | |
| TD decision latency | <100 ns / sub-100 ns → Hub, TD, Solar Eclipse, LPNPU, Catalog | agreed | |

## Caches and memory

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| X9 L0 total | 7,680 KB → SKU · 13,824 KB if Venusmont's "24 KB / core" is per core | differ (fits if SPE L0 is per 9-core cluster) | |
| X9 L1 total | 20,992 KB → SKU; rebuilds exactly from the 5 CPU pages | agreed | |
| X9 L2 total | 388 MB → SKU; rebuilds exactly | agreed | |
| CPU L3 per Compute Tile | **12 MB** (48 MB total) → Solar Eclipse, Sunset Cove, Venusmont, Sizes · **24 MB** → Catalog | differ (V2: 24 MB) | |
| LP Island L3 | 8 MB → Lunar Eclipse, Darkmont, SKU | agreed | |
| X9 L3 (SKU field) | 56 MB → SKU (48 + 8) | agreed | |
| E1080 GPU L3 | 24 MB/tile, 96 MB ×4 → Elementalist, Hub hex-dump | agreed | |
| Kache Kore size | **4 GB fixed** → Hub, all 5 CPU pages, Elementalist, ZAM · **0–4 GB by SKU** → SKU `bllcGB`, Sonoral ("up to 4 GB on top-spec") | differ | |
| Kache latency | **~8 ns** → Elementalist, ZAM, TD ("sub-8ns") · **9 ns** → Sonoral (round-trip from SoRT) | differ (9 may be 8 + one hop) | |
| Kache node | 04A → Hub, Elementalist · "04A/06E hybrid interposer" → Catalog | differ (V2: SRAM + IGZO tiers) | |
| Kache "−70%" | "−70% DRAM round-trips" → Hub · "−70% latency vs DRAM" → CPU pages | differ (two meanings) | |
| ZAM max | **1 TB** → Hub, ZAM · **2 TB** → SKU, Sizes, Elementalist | differ (V2: 2 TB) | |
| DDR6 max | **1 TB** → Hub, ZAM, SKU · **2 TB** → Elementalist | differ | |
| Max unified memory | **2 TB** → Hub, ZAM · **3 TB** → SKU (X9) · **4 TB** → Elementalist | differ | |
| ZAM bandwidth | 2–3 TB/s per controller, 5–6 TB/s effective → Hub, ZAM, Elementalist · "6 TB/s" banner → Hub | agreed (banner is the top of the range) | |
| Tile-to-tile latency | <2 ns → Elementalist, ZAM | agreed | |
| Atom memory | 8–24 / 12–28 GB → Hub family cards · up to 48 / 56 GB → SKU | differ | |

## AI

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| HNPU | 256 TOPS → Hub, HNPU, Xeon family, Druid (as reference) · Ultra family "up to 256" · SKU max 237 | differ by family | |
| LPNPU | 88 TOPS, <1.4 W → Hub, LPNPU, TD, Darkmont, Lunar Eclipse, Solar Eclipse, all 3 low families | agreed | |
| NPU combined | **344** → Hub (256 + 88) · **352** → SKU X9 (adds GNA 8) | differ (two sums) | |
| HNPU per precision | 180 TOPS INT4 / 64 TOPS FP16 → HNPU table · FP16 48 T → HNPU chart | differ (same page) | |
| Druid XMX4E | ~553 TOPS (D390, INT4), 4.94 TOPS/unit → Hub, Druid | agreed | |
| E1080 XMX5 | ~16,958 TOPS/tile, ~67,830 ×4 → Hub, Elementalist · 67,584 → SKU generator | agreed to 0.4% | |
| GNA power | "sub-milliwatt" → Hub · 45 mW active / <1 mW idle → GNA · "microwatt-class" → TD · "milliwatt-class" → Catalog | differ | |

## Power and AFFINITY

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| Top envelope | 2,000 W → Hub, TD, Xeon family | agreed (V2: VC-fin dock) | |
| Bottom envelope | 0.5 W → Hub ("0.5–5W"), TD ("park bench") | agreed | |
| Supersaver reading | 0.8 W → TD · V1 always-on parts add to ≈0.84 W before TD's 2–3 W (POWER-BUDGET) | open | |
| Performance band | **55–95 W** → Hub · **55–175 W** → TD | differ | |
| Performance+ | 175–300 W → TD only | single page (Francis keeps it) | |
| Balanced profile name | "Efficiency" → Hub · "Casual" → TD | differ | |
| HNPU power | ~6–8 W sustained, ~12–14 W turbo → HNPU table · ~6–12 W → HNPU card | close | |
| Druid floor | "3W floor / sustained" → Hub, Druid "3W active" · tiers 2–15 W, 1–8 W → Hub · SKU "max ~3W active" | differ by mode | |
| Klangkerne typical | 118 mW → Hub, Sonoral, Catalog | agreed | |
| Tj max | 105 °C (TCASE 81 °C) → X9-599HKX SKU page | single page (V2 uses it) | |
| Package size | not stated on the hub/tile pages | (V2 floorplan: 58.4×71.3 mm) | |

## FOveros 2.0 and I/O

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| Aggregate bandwidth | 448 Tbps → Hub, Elementalist | agreed | |
| Energy per bit | 0.08 pJ/bit → Hub, Elementalist · electrical baseline 2.5 pJ/bit → Hub | agreed | |
| Latency gain | −70% vs copper → Hub, Elementalist · −65% vs EMIB → Elementalist | differ (two baselines) | |
| Thunderbolt | **6** → Hub, I/O · **5** → Catalog, IPU, BionzXR, Hub Sony card | differ (cameras can read as camera-side) | |
| PCIe | **6.0** → Hub, I/O, Display · **7.0** → Catalog | differ | |
| USB | "USB4 Gen 5 (80 Gbps)" → Hub, I/O · "USB4 Gen 4×2" → Catalog | differ | |
| eDP / HDMI | eDP 1.6, HDMI 2.2 → Hub, Display · eDP 1.5, HDMI 2.1 FRL → Catalog | differ | |
| Max display | 16K@1200 → Hub, Display · 16K@60 over TB6 → I/O | differ (which cable) | |
| Display count | Six → Display, Catalog | agreed | |
| Wi-Fi | Wi-Fi 7 → Killer, Hub, Atom families, Catalog · Wi-Fi 6/6E → LPNPU (SONAR) | differ | |
| Bluetooth | 6.2 → Killer, Catalog | agreed | |
| Memory type | DDR6 → Hub, CPU pages, families, Catalog · DDR5/6/7 → ZAM, Elementalist (as comparison) | agreed | |

## Media, audio, area

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| AV1 8K240 | decode → Hub prose · encode → Hub spec, BionzXR | differ | |
| MFX max | 8K60 → MFX header · 8K120 AV1/AV2 → MFX table | differ (same page) | |
| MFX streaming power | 0.8 W (8K60 HEVC) → MFX | single page | |
| Motion-to-ear | 6.5 ms → Klangkerne · 6.4 ms → Sonoral | differ by 0.1 ms | |
| 2DKR area | ~4 mm² → Hub, 2DKanvas · render ≈72 mm² → Sizes | differ (V2 floorplan: 9.6–10.8 mm² proposed) | |
| Klangkerne area | 18 mm² → Klangkerne, Catalog · render ≈43 → Sizes · SoRT 7.2 mm² ×4 → Klangkerne, Sonoral, Catalog | differ (4 × 7.2 > 18) | |
| BionzXR area | 42 mm² → BionzXR · render ≈54 → Sizes | differ (V2 floorplan: 35 proposed) | |
| Node PPW gain | +54% → Lunar Eclipse · +48% → Darkmont · +68% active → Hub | differ | |
| Node IPC gain | +22% → Hub, Darkmont | agreed | |
| Druid PPW vs B390 | +58% → Hub, Druid | agreed (bar drawn as +156%) | |

## Counts and names

| Quantity | Values → pages | Status | Pick |
|---|---|---|---|
| Tile domains | 12 → Hub · 19 tile types → Catalog | differ (counting rule) | |
| Families | "four tiers" → Hub · six families → family pages, SKU | differ | |
| Process nodes | "Four process nodes" headline → Hub · "three … nodes and a photonic interconnect" → Hub text | differ | |
| ZAM name | Zettascale Attached Memory → Hub · Z-Angle Memory → ZAM, Catalog, Elementalist, SKU | differ | |
| OS name | Alloy OS → PSM, Klangkerne · Eventide OS → Hub · "NewGen's custom OS" → AFFINITY | differ | |
| Year | 2028 → Hub · 2026 → GNA timeline | differ | |
