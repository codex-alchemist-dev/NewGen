# Core Xeon 500: V2 content (round 1, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (CoreXeon500).
- Eyebrow: "Product Family · X500 · Ultimate"
- Headline: "No compromise. / Mobile supercomputer."
- Sub: "Up to 4× Compute Tiles, 4× Arc E1080, 288+ SPE cores. The top of the Eventide stack — vPro, Pluton, full AFFINITY™."
- Stats: "4× Compute Tiles (max)", "4× Arc E1080 (max)", "2000W Unleashed, docked"
- Features: "Up to 4× Compute Tiles"; "288+ SPE (Venusmont) cores"; "8× BionzXR media cores"; "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked"
- Use: "No-compromise. Mobile supercomputer, OEM/SI workstation channel."

V1 hub text: "Up to 2 TB" unified memory (ZAM + DDR6); "Intel vPro® Yes — Xeon 500 class; HW-rooted vPro"; "Eventide Guardian Protocol (EGP)".

## V2 technologies that apply

- Compute Tiles: 2 (X7) or 4 (X9), each with 8 UHP, 6 DP and 72 SPE cores (V1 tier table).
- L3: 24 MB per Compute Tile, so X7 = 48 MB and X9 = 96 MB (Francis, Dec 16).
- Kache Kore: 12–16 GB, X9 = 16 GB (Francis card, Dec 17).
- Director cores: X9 about eight, one root, spares (Francis). X7 open.
- Diamond CVD carrier under the 04A backside power network (Francis card, Dec 16).
- Micro steps on 04A and 06E islands (Francis, Dec 16–17).
- 06E-M long-retention ZAM (Francis, Dec 16).
- Operating range −55 to 125 °C external, Tj ≤ 105 °C self-heating (Francis, Dec 16). This matters most for the 2,000 W docked case.
- Xeon-only V1 items to carry into V2 (from V1 SKU pages; re-check by grep before use): QAT, DSA, IAA, DLB, RDT, TDX, SGX, TSX, Run Sure, Speed Select, AMX, UPI links. The Xeon pages show "QAT)" and "UPI Speed" / "UPI Links" in X9-599HKX.

## Figures that roll up

- Kache: V1 3–4 GB → V2 12 GB (X7) and 16 GB (X9).
- L3: 48 MB (X7), 96 MB (X9).
- SPE: 72 per tile, 288 on X9 (V1 "288+").
- Director cores: X9 about 8 (Francis); X7 open.

## Open for Francis

- X7 director core count.
- Whether the four-tile X9 (2,000 W dock) carries a different director layout.
- Kache link label in the V1 family chips points to the Thread Director page; check the link target.
