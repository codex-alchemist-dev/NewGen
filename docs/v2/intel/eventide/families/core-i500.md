# Core i500: V2 content (rounds 1–2, PROPOSED)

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

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- Graphics: Arc Druid D310–D390 only (no Elementalist, V1), off whenever there is no 3D work (Francis, Dec 17). The desktop runs on 2D Kanvas.
- AI: no HNPU or LPNPU ("HNPU and LPNPU both disabled", V1 family page). No GNA either (V1 family pages; confirmed by the GNA thread, round 3m). Always-on home, proposed: an IO-tile microcontroller hosts the sensor hub, and SONAR runs DSP-only on the Killer S1 pre-filter (DEFAULTS rows 11 and 17). Open: which NPU runs the PSM tile's TDT on i500.
- Media and camera: MFX decode on every part. IPU 32–64 MP. No BionzXR.
- Audio: two SoRT dies, 1.04 M ray paths per block, 758 mW combined peak.
- Memory: "Conventional DDR6 — no Z-Angle Memory" (V1 family page; not LPDDR6X). Idle books a 32 GB DDR6 laptop line, about 0.2 W at 40 °C (IDLE-LEDGER round 3l). Kache latency ~8 ns (Kache tile page; the SKU pages' 9 ns is dropped).
- Open: the HX suffix means "higher end GPU" in V1, but i500 has no Elementalist.
