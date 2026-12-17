# Core i500: V2 content (round 1, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (CoreI500).
- Eyebrow: "Product Family · Mid to Enthusiast"
- Headline: "The classic tier. / No LP complexity."
- Sub: "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM. Gaming and workstation performance without the efficiency architecture."
- Stats: "1 Compute Tile", "UHP+DP Core mix, no SPE", "DDR6 Conventional memory"
- Features: "Compute Tile — Solar Eclipse (UHP) + Sunset Cove (DP) only"; "No SPE (Venusmont) cores"; "No NPU — HNPU and LPNPU both disabled"; "Conventional DDR6 — no Z-Angle Memory"
- Use: "Classic Intel performance tier — gaming and workstation without LP Island complexity."

## V2 technologies that apply

- Solar Eclipse (UHP, 04A): L0 96 KB per core, L1 256 KB per core (Francis, Dec 16). L2 unchanged.
- Sunset Cove (DP, 04A): L0 128 KB per core, L1 512 KB per core (Francis, Dec 16). L2 unchanged.
- Compute Tile L3: 24 MB (Francis, Dec 16), one tile per SKU.
- Kache Kore: 4–12 GB, SRAM hot tier on 04A (Francis card, Dec 17).
- Diamond CVD carrier under the 04A backside power network (Francis card, Dec 16).
- 04A micro voltage, current and clock steps (Francis, Dec 16–17).
- Power: fully dynamic; idles below 1 W (Francis, Dec 16).
- Still V1 only: V8 HyperBOOST on UHP, Thread Director tile, Arc Druid iGPU, IPU, MFX, 2DKR. No NPU in V1 and none decided in V2.

## Figures that roll up

- Kache: V1 1–4 GB → V2 4–12 GB.
- L3: 24 MB per SKU.
- Director cores: open.

## Open for Francis

- Director core count for this family.
- Whether the Core i500 NPU stays disabled in V2 (V1 says "No NPU — HNPU and LPNPU both disabled").
