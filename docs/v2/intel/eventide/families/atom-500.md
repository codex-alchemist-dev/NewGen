> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Atom 500: V2 content (rounds 1–2, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (Atom500).
- Eyebrow: "Product Family · Phone · Mainstream"
- Headline: "Eventide, / rescaled for your pocket."
- Sub: "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore."
- Stats: "2.6-4.0 GHz clock ladder (A3→A9)", "0.05W Idle floor", "88T LPNPU AI"
- Features: "0-2× Lunar Eclipse (UHE) + 6-8× Darkmont (LPE)"; "A3 is LPE-only — no UHE cores at all"; "LPDDR6X primary memory — no ZAM, no DDR6"; "Single Killer S1 tile — quad-band WiFi 7"
- Use: "Everyday mainstream phones — extreme battery life, from the LPE-only budget floor up to A9."

V1 conflicts:
- ~~"no ZAM" conflict~~ **Withdrawn (round 3k audit, Dec 18): there is no conflict.** The family page says "LPDDR6X primary memory — no ZAM, no DDR6" and the hub card gives 8–24 GB (round 3l: the family pages win over the SKU pages, whose 8–48 GB is dropped). The 8–16 GB figure read earlier as ZAM was the LPDDR6X capacity.
- "6-8× Darkmont": the SKU model has 6, 6, 6 and 5 LPE cores across A3 to A9. "0-2× UHE": A9 has 3 UHE in the model.

## V2 technologies that apply

- LP Island on 06E: Lunar Eclipse (UHE) and Arctic Wolf (LPE, V1: Darkmont). Micro steps and the Vmin ladder (Francis, Dec 16–17).
- Arctic Wolf cache hierarchy at V1 size: L1 128 KB per 4-core cluster, L2 1 MB (Francis, Dec 16).
- Shader-compile job class steered to LPE cores, present on every SKU including Atom (Elementalist V2 decisions, kept).
- Director core: one on Atom (Francis).
- Power: fully dynamic; idles below 1 W (Francis, Dec 16). The V1 0.05 W idle floor is a V1 figure and stays.
- Reliability and temperature: 30-year life, Tj ≤ 105 °C self-heating, −55 to 125 °C external.
- Memory (V1 fact, family page and hub): LPDDR6X, 8–24 GB. No ZAM, no Kache Kore. The family page does not say where it sits or its speed; on the package (package-on-package), LPDDR6X-9800 dual channel is kept as a working figure from the SKU pages (`A`). Its self-refresh counts in idle (IDLE-LEDGER rounds 3k–3l).

## Figures that roll up

- Kache: none.
- L3: LP Island L3 at V1 8 MB (not decided).
- Director cores: 1.

## Open for Francis

- Family core counts (6–8 LPE, 0–2 UHE in V1 text vs model).
- LP Island L3 in V2.

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- Graphics: Arc Druid D310–D390, off whenever there is no 3D work (Francis, Dec 17). The desktop and UI run on one always-on 2D Kanvas core ("2DKR-first", V1). Phone-class panel drive is 0.93 mW at 60 Hz and 0 W static with refresh on demand.
- Director: one director core (Francis). Sized at about 8% load in a burst (Thread Director V2 P1).
- AI: LPNPU 88 TOPS, the sole NPU (V1); always-on Sentinel about 22 µW (V2; V1 "<0.3W Idle" for the tile). GNA 0.5 TOPS at 45 mW.
- Camera and media: IPU 48–128 MP. MFX with 2 cores. BionzXR: V1 conflict between the family page ("BionzXR + QuickSync ISP camera pipeline") and the hub card ("no BionzXR", "QuickSync MFX camera pipeline (2 cores, compact)"). Francis's ruling (Dec 18) puts the family page first, so the working default is a compact BionzXR present; the BionzXR tile thread owns its size (see BionzXR §3.2).
- Audio: two SoRT dies. With no Kache, the S5 treelet cache takes Atom from 0.8× to about 33× V1 rays on the measured trace. This answers the V1 conflict of Atom's BLAS living in Kache.
- Area: 12 × 10 mm package (V1). Earlier research puts the tile set above the usable area. Open for Francis.

## V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- **BionzXR is a three-way V1 conflict:**
  - Family page: "BionzXR + QuickSync ISP camera pipeline".
  - Hub card: "No HNPU, no Kache Kore, no BionzXR" (hub L1566).
  - SKU pages: "Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only".
  - Francis's rule puts the family page first, so the working value is "present", but two pages say no. This stays an open V1 conflict and is not a V2 choice.
- **UHE counts:** the hub says "0-2× Lunar Eclipse (UHE, 2.6-4.0 GHz) + 6-8× Darkmont (LPE)" (hub L1562). The SKU pages go above that: A9 has 3 UHE and P9-598DXXL has 4. The family page wins where it states counts.
- **Druid, V1:** "Min 0.3W standby, max ~3W active" (SKU). Superseded by Francis's ruling: Druid may power off with no 3D work.
- **Cellular:** "5G Sub-6 / mmWave, 4G LTE, VoLTE" (SKU). Integrated 5G modem on the Killer S1 (hub L1370).
- **Package:** 12×10 mm (SKU).
