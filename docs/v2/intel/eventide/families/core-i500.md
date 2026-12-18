> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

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
- AI: no HNPU or LPNPU ("HNPU and LPNPU both disabled", V1 family page). No GNA either (V1 family pages; confirmed by the GNA thread, round 3m). Always-on home is the V1 path: the 14A-E tiles carry "SmartSound, Wake-on-Voice" (hub L116), and the family page says "No Low Power Island — classic always-on design" (DEFAULTS row 17, restored from the V1 audit; the round 3m IO-tile microcontroller is withdrawn). SONAR keeps the DSP-only check on the Killer S1 (DEFAULTS row 11). Open: which NPU runs the PSM tile's TDT on i500.
- Media and camera: MFX decode on every part. IPU 32–64 MP. No BionzXR.
- Audio: two SoRT dies, 1.04 M ray paths per block, 758 mW combined peak.
- Memory: "Conventional DDR6 — no Z-Angle Memory" (V1 family page; not LPDDR6X). Idle books a 32 GB DDR6 laptop line, about 0.2 W at 40 °C (IDLE-LEDGER round 3l). Kache latency ~8 ns (Kache tile page; the SKU pages' 9 ns is dropped).
- Open: the HX suffix means "higher end GPU" in V1, but i500 has no Elementalist.

## V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- Always-on: SmartSound and Wake-on-Voice on the 14A-E tiles (hub L116); "No Low Power Island — classic always-on design" (family page). The SKU pages say Wake on Voice is "LPNPU-powered", but the family page disables the LPNPU, so the family page wins and Wake-on-Voice runs on SmartSound.
- Suffixes on the V1 SKU pages that this doc had missed:
  - **F**: "Requires Discrete Graphics", no Wi-Fi, 2DKanvas only, Tj 100 °C. The family page agrees: "F-suffix removes it entirely" (Druid).
  - **T**: "Power-Optimized".
  - SONAR (Wake on Wi-Fi) is "Not present" on all eight F and T parts: I3-536F, I3-537T, I5-556F, I5-557T, I7-576F, I7-577T, I9-596F and I9-597T.
- No cellular: the SKU pages say "Not present". This is the only family without the 5G modem.
- Package: 35×30 mm (SKU pages).
