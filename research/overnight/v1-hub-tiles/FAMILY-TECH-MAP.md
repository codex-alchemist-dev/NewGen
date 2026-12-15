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
4. **Killer S1 dual (X500 class) appears only on 12 Atom Ultra SKUs.** No Core Xeon 500 SKU has it in the matrix, although the Killer page names the "X500 Class". Worth a look in the V2 talks.
