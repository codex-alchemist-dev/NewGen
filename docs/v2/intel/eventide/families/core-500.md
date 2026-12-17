# Core 500: V2 content (round 1, PROPOSED)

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

- LP Island (06E): Lunar Eclipse (UHE) and Arctic Wolf (V1: Darkmont) (LPE, the V2 name for Darkmont). Micro voltage, current and clock steps (Francis, Dec 16–17). Arctic Wolf cache hierarchy at V1 size (Francis, Dec 16).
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
