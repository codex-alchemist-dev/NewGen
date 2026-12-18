> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Core Xeon 500: V2 content (rounds 1–2, PROPOSED)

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

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- Graphics: E1080 ×1 / ×2 / ×4. FP4 dense / sparse ×1 76 / 148 PF, ×2 153 / 297 PF, ×4 306 / 593 PF. X9 four tiles: about 30× RTX 5090 raster typical, about 45× compute-bound, about 40× ray tracing (Elementalist hero line approved Dec 17: "One GPU, from the thinnest laptop to the most powerful workstation Intel has ever built."). The four-tile GPU at base is 1,200–1,500 W, inside the V1 2,000 W dock.
- Druid D390 is present and off whenever there is no 3D work (Francis, Dec 17).
- Desktop: 2D Kanvas with 16 cores on X9 (about 66 mm², 4 vector engines), 16K60 / 8K240 / 4K 1,000 Hz composition. Display: 16K@1200 Hz on X9-597HX and X9-599HKX (V1 SKU pages).
- AI: HNPU 256 TOPS, LPNPU 88 TOPS (V1 344 combined) on top of the GPU's FP4 figures.
- Media: 8 BionzXR cores. Encode costs 2.3 nJ/px. IPU 201 MP.
- Audio: four SoRT dies, 2.09 M ray paths per block (about 85× V1), 1,450 mW combined peak.
- Memory: ZAM 1 TB (X7) and 2 TB (X9, 8 stacks × 256 GB) at stack peaks of 31.5 TB/s (X7, 6 stacks) and 42 TB/s (X9, 8 stacks), one figure per part (ZAM report ed. 2, PR 790; the suffix ratios are withdrawn). At 1.2 pJ/bit X9 is about 403 W at full bandwidth. Inline encryption at that rate needs about 1,312 AES-XTS lanes (ZAM P2, open).
- Director cores: 8 or 9 on X9. Both hold the V8 burst under 50% load (Thread Director V2 §3b). Francis picks.

## V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- Cellular: "5G Sub-6 / mmWave, 4G LTE, VoLTE" (SKU). Integrated 5G modem on the Killer S1 (hub L1370).
- Kache latency: the SKU pages give 9 ns and 12 ns; the tooltip says "~8ns".
- Package: 58.5×51 mm (SKU).
- Elementalist on the SKU pages: X7 E1080 ×2/×1/×2, X9 E1080 ×4/×2/×4.
