> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Core 500: V2 content (rounds 1–2, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (Core500).
- Eyebrow: "Product Family · Essential / Mainstream"
- Headline: "Fanless by design. / Nothing to spare."
- Sub: "The entry point into Eventide — LP Island only, Arc Druid iGPU, and a die small enough to go fanless."
- Stats: "0 Compute Tiles", "2 Cores present (UHE + LPE)", "88T LPNPU AI"
- Features: "No Compute Tile — LP Island only"; "Low Power Island: Lunar Eclipse (UHE) + Darkmont (LPE)"; "Z-Angle Memory (ZAM), on-package, fanless"
- Use: "Fanless ultra-thin designs, extreme battery life, everyday computing."

V1 conflict: the stat "2 Cores present" disagrees with the tier table (C3 has 4 cores; C9 has 9).

## V2 technologies that apply

- LP Island (06E): Lunar Eclipse (UHE) and Arctic Wolf (LPE, V1: Darkmont). Micro voltage, current and clock steps (Francis, Dec 16–17). Arctic Wolf cache hierarchy at V1 size (Francis, Dec 16).
- ZAM on 06E with long-retention 06E-M cells, at least 10× JEDEC (Francis, Dec 16).
- Kache Kore: 2–12 GB, IGZO capacity tiers on 06E (Francis card, Dec 17).
- Power: fully dynamic; idles below 1 W (Francis, Dec 16).
- Reliability and temperature: 30-year life, Tj ≤ 105 °C self-heating, −55 to 125 °C external.
- Arc Druid (Xe4E, 06E) and 2D Kanvas (2DKR, 14A-E): V1 values, no V2 change decided.

## Figures that roll up

- Kache: V1 0.5–3 GB → V2 2–12 GB by SKU tier.
- L3: LP Island L3 at V1 8 MB (not decided).
- Director cores: open.

## Open for Francis

- Core 500 core count in the family stat (V1 "2 Cores present").
- Director core count for this family.
- LP Island L3 in V2.

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- Graphics: Arc Druid D310–D390 only, and off whenever there is no 3D work (Francis, Dec 17). The desktop runs on 2D Kanvas, 1-core class: under 1 W in every measured case (8 h desktop day at 4K: 0.10 Wh, 4.5× below a Druid that HWTD cuts every frame; 2DKR round 12), 6.0 ms typing input-to-photon at 120 Hz.
- Fanless point, with numbers: the round 3 idle ledger gives C9 about 112 mW at 40 °C with ZAM and Kache included, and about 24 mW on the ≤0.1 W stretch ([IDLE-LEDGER.md](IDLE-LEDGER.md)).
- AI: LPNPU 88 TOPS at about 63 TOPS/W; always-on Sentinel about 22 µW (V2; V1 "<0.3W Idle" for the tile). HNPU "low-power configuration" (V1 family page; no TOPS figure in V1 text, so none is set here). GNA 0.5 TOPS at 45 mW.
- Media: MFX AV1 8K120 decode at 1.0 W (0.25 nJ/px). No BionzXR and no IPU (V1).
- Audio: one SoRT die. 522,000 ray paths per block (about 85× V1) at V1's 412 mW combined peak.
- Memory: ZAM, on package (V1 family page). Capacity 32–72 GB is a SKU-page figure the family page does not give; kept as a working figure (`A`), on two stacks. Bandwidth 5–6 TB/s, the hub figure, power-capped (ZAM report ed. 2, PR 790; the suffix ratios are withdrawn). Kache latency ~8 ns (Kache tile page; the SKU pages' 12 ns is dropped).

## V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- Cellular: "5G Sub-6 / mmWave, 4G LTE, VoLTE" (SKU). Integrated 5G modem on the Killer S1 (hub L1370).
- Kache latency: the SKU pages give 9 ns and 12 ns; the tooltip says "~8ns".
- Package: 35×30 mm (SKU).
- Camera: the SKU pages say "IPU Not present · no camera pipeline on Core 500". The family page and hub do not settle this. Open V1 conflict.
