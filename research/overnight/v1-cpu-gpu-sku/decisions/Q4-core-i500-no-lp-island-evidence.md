# TOP-10 #4 · How does Core i500 work without an LP Island? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `Family/CoreI500/`, the 20 Core i500 SKU pages (rows from the SKU model), overview AFFINITY and Thread Director sections. Related: Q27, Q36, H9, TD-2, TD-5, MD-1.

## 1. The short version

The family page defines Core i500 as **"The classic tier. No LP complexity."**: Compute Tile only, no LP Island, no NPU, no ZAM. The 20 SKU pages and several shared overview sections still describe features that, in V1's own words, run on the LP Island or the LPNPU. Either i500 gains a small always-on block, or those rows change on 20 SKUs.

## 2. What the family page says (verbatim)

- "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM. Gaming and workstation performance without the efficiency architecture."
- "No Low Power Island — classic always-on design"
- "Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)"
- "No NPU — HNPU and LPNPU both disabled"
- "2DKanvas, MFX QuickSync, IPU camera pipeline" · "No BionzXR" · "Conventional DDR6 — no Z-Angle Memory"

## 3. What the i500 SKU pages and shared sections still carry

| Feature on i500 | Where V1 says it | Depends on (per V1) | Conflict |
|---|---|---|---|
| Arc Druid D310–D390 (7–14 Xe4E cores), "Always-on low-power 3D + desktop composition fallback" | every non-F i500 SKU | Lithography row: "Intel 06E · LP Island cores, Arc Druid, BionzXR, LPNPU" | Druid is listed as an LP-Island-node part (H9) |
| "Intel® Wake on Voice: Yes (LPNPU-powered; always-on)" | i500 SKU pages | LPNPU | family page: LPNPU disabled |
| "Thread Director Scheduling Classes: 5 hardware classes (UHP/DP/SPE/UHE/LPE)" | i500 SKU pages | UHE/LPE cores | i500 has no SPE, UHE or LPE ("Not present · no LP Island on Core i500") |
| MESH/BVH dispatch: "it falls back to UHE · Lunar Eclipse" (DP → UHE) and "on tiers without SPE it falls back to idle LPE · Darkmont" | overview Thread Director section | UHE/LPE | TD-2 |
| LPNPU co-pilot and LP-Island-first battery mode for "every SKU" | overview AFFINITY: "On Battery … LP Island leads, compute and GPU tiles power-cut" | LP Island + LPNPU | TD-5; 12 of the 20 i500 SKUs are laptops (H/HX/HK) |
| "HDR Support: … Dolby Vision 2 (via BionzXR tone-mapping)" | i500 SKU pages | BionzXR | "QuickSync BionzXR Cores: Not present" on the same page |
| IPU camera pipeline with LPNPU co-processing | IPU card (MD-1) | LPNPU | no LPNPU |
| Kache Kore 1–4 GB bLLC | i500 SKU pages | Kache tile | not mentioned on the family page ("classic", no mention either way) |
| Power floor 0.5 W, Efficiency 1.8 W | SKU model `tdp` for all 20 | LP Island on other families | with no LP Island, these watts come from the Compute Tile alone |

## 4. Readings V1 supports

1. **"No LP Island" means "no LP CPU cores"** (Backed with a reading). The family page lists what i500 drops: UHE/LPE cores, NPUs, BionzXR, ZAM. Druid, 2DKR, MFX, IPU and GNA stay. Read this way, the 06E always-on block is still there, minus its CPU cores and LPNPU; only the rows that need LPNPU, UHE/LPE or BionzXR change.
2. **Druid as its own tile** (Extend). Druid is a separate tile in the tile mosaic; on i500 it could sit on its own 06E tile instead of inside an LP Island. Intel's real desktop parts (Arrow Lake-S) keep the GPU on its own tile while dropping the low-power E-cores of the mobile parts.
3. **GNA as the voice engine** (Backed with a reading). i500 keeps GNA 5.0 and Smart Sound; real GNA was built for low-power voice wake. Wake on Voice could run on GNA instead of LPNPU.

## 5. Points that need a call

- **Does i500 keep any always-on block?** If yes, name it (cut-down LP Island without CPU cores, or a Druid tile). If no, Druid, Wake on Voice and battery-mode rows change.
- **Battery story for i500 laptops.** 12 i500 SKUs are H/HX/HK laptops. With no LP Island, battery runs on Compute Tile cores. Does the overview's "LP Island leads" battery context exclude i500, or does i500 get its own battery profile?
- **Thread Director classes** on i500: 2 (UHP/DP) instead of 5.
- **HDR tone-mapping** on i500: MFX or Druid instead of BionzXR.
- **Kache on i500**: kept (1–4 GB) or dropped to fit "classic"?

## 6. Ways to settle it (options, not a ruling)

| Option | What it means | Rows changed |
|---|---|---|
| **A. Keep a CPU-less always-on block** | i500 keeps the 06E block with Druid, 2DKR, GNA; no UHE/LPE, no LPNPU. | TD classes, MESH/BVH fallback, Wake on Voice (→ GNA), HDR (→ MFX/Druid), battery context; "No LP Island" reworded to "no LP cores". |
| **B. Truly classic** | No always-on block at all. Druid moves to its own tile (or the Compute Tile); battery and wake features drop. | All of A plus the Druid "always-on" row and the Lithography row. |
| **C. Small LP Island** | i500 gets a minimal LP Island (e.g. 2 LPE + LPNPU-lite). | Family page "No LP Island / No NPU" lines; adds a tile to 20 SKUs. Keeps every SKU row as written. |

## 7. Related

- families/ (family matrix), skus/name-consistency-check.md, INCONSISTENCIES.md H9, TD-2, TD-5, MD-1; OPEN-QUESTIONS Q27, Q36.
