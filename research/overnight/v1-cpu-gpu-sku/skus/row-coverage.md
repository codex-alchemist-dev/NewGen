# SKU row coverage audit (Dec 16, research only, not V2)

All 192 distinct spec-row names across the 107 SKU pages were matched against every dossier in this folder. 127 row names are never named literally. Most are covered by content under another name (core counts, caches, clocks, memory, I/O, display: cpu/, skus/, gpu/06, gpu/12). The rest were checked in this pass by listing every value each row takes, per tier.

## New findings

- **DID-1 (L): GPU Device IDs follow tier and tile count, not the GPU model.** The 10 Elementalist SKUs carry 0xE10 + tier + tiles: U3 0xE10301 (E580), U5 0xE10501 (E770), U7 0xE10701 (E980), U9 0xE10901 (E1080 ×1), X7-578HK 0xE10701 (E1080 ×1), X7-577HX/579HKX 0xE10702 (×2), X9-598HK 0xE10902 (×2), X9-597HX/599HKX 0xE10904 (×4). So **U7's E980 and X7-578HK's E1080 share one ID**, while the same single-tile E1080 has two IDs (U9 0xE10901, X7-578HK 0xE10701). Real PCI device IDs identify the GPU silicon/config. Ties to brief H1 (which GPUs exist).
- **TT-6 detail (SoRT ladder):** the per-tier audio rows confirm the ladder in skus/tooltip-check.md: Core 500 6,144 ray-paths / 64 sources; Atom, Atom Ultra, i500, Core Ultra 12,288 / 128; Xeon 24,576 / 256. Phones get twice Core 500's spatial-audio budget.

## Rows checked and consistent (no new finding)

| Row | Values | Note |
|---|---|---|
| Die Size | 18 mm² (Klangkerne), 7.2 mm² (SoRT) | sits inside the audio-tile sections; matches the Klangkerne intro text |
| High / Low Priority Cores (SST-TF, X only) | X7 51 + 153 = 204; X9 94 + 282 = 376 | sum = Total Physical Cores |
| Shading Units (Druid) | 1,792 / 2,560 / 3,072 / 3,584 by tier | = Xe4E cores × 256 |
| Shading Units (total, Elementalist) | 76,800 … 450,560 | = Xe5 cores × 512 |
| T Junction Max / Max Operating Temp | 105 °C; i500 100 °C | i500 already TS-2 |
| TCASE / DTS Max (X only) | 81 °C / 105 °C | server-style rows; fits decisions/Q3 socket reading |
| Thunderbolt / USB | TB6 160/240 Gbps; USB4 80 Gbps (Core 500 40) | DI-3, DI-4, IO-4 already logged |
| Max Encode Resolution | one value on P/U/X | MV-1 already logged |
| PCIe configurations | phones/Core 500 1×8, 2×4; i/U 1×16, 2×8; X up to 8×2 | consistent with lane counts (gpu/12) |
| Supported Datatypes (HNPU) | INT2–FP32 | matches HNPU tile page |
| Embedded Options / Datasheet / Marketing Status | No / Contact Intel / Launched | uniform placeholders |
| VRR | "Full VRR · XCD-LED DIAC" | cross-product reference to NewGen XCD-LED |
