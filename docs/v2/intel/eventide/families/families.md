> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide families: overview (rounds 1–2, PROPOSED)

Status: PROPOSED. Content only. Product voice. Page planning belongs to Francis.

## V1 framing (verbatim)

From `Intel/Eventide/index.html` (Product Family section) and `scripts/generate-eventide-family-pages.js`.

- Core 500: "Essential / Mainstream" · "Fanless designs; ultra-thin; extreme battery life."
- Core i 500: "Mid to Enthusiast" · "Classic Intel performance tier; gaming + workstation without LP complexity."
- Core Ultra 500: "High to Enthusiast / U500" · "The everyday Eventide experience. Flagship laptop tier."
- Core Xeon 500: "X500 · Ultimate" · "No-compromise. Mobile supercomputer."
- Atom 500: "Mainstream Phone" · "Everyday mainstream phones; extreme battery life."
- Atom Ultra 500: "Flagship Phone" · "Signature dual-ISP WiFi bonding; the top phone tier."

Family headlines in V1 (keep the point):
- Core 500: "Fanless by design. Nothing to spare."
- Core i500: "The classic tier. No LP complexity."
- Core Ultra 500: "The everyday Eventide flagship."
- Core Xeon 500: "No compromise. Mobile supercomputer."
- Atom 500: "Eventide, rescaled for your pocket."
- Atom Ultra 500: "Two radios. One phone."

## Family-level V2 content that applies everywhere

- Director cores: Atom one, X9 about eight (Francis). Others open.
- Power: fully dynamic; every chip idles below 1 W (Francis, Dec 16).
- Temperature and life: Tj ≤ 105 °C self-heating; −55 to 125 °C external; 30-year life (Francis, Dec 16).
- Micro steps on 04A and 06E islands: 1–2 mV, 10 mA per island, 1 MHz (Francis, Dec 16–17).
- Kache sizes: see hub (Francis card, Dec 17).
- Atom and Atom Ultra: no Kache Kore.

## Tier figures in the SKU model (read-only V1 context)

| Tier | Compute Tiles | UHP | DP | SPE | UHE | LPE | Druid | HNPU (model) | Kache V1 |
|---|---|---|---|---|---|---|---|---|---|
| C3 / C5 / C7 / C9 | 0 | – | – | – | 2 / 3 / 4 / 4 | 2 / 3 / 4 / 5 | D310–D390 | 24–48 | 0.5–3 GB |
| I3 / I5 / I7 / I9 | 1 | 4–8 | 2–8 | – | – | – | D310–D390 | none | 1–4 GB |
| U3 / U5 / U7 / U9 | 1 | 2–8 | 2–4 | 9–36 | 4 | 4 | D310–D390 | 96–256 | 2–4 GB |
| X7 / X9 | 2 / 4 | 8 | 6 | 72 per tile | 16 | 16 | D390 | 256 | 3–4 GB |
| A3 / A5 / A7 / A9 | 0 | – | – | – | 0 / 1 / 2 / 3 | 6 / 6 / 6 / 5 | D310–D390 | none | none |
| P3 / P5 / P7 / P9 | 0 | – | – | – | 2 / 2 / 2 / 4 | 5 / 6 / 8 / 6 | D330–D390 | none | none |

Source: `scripts/eventide-sku-model.js` TIER_TABLE, read as-is. **Francis (Dec 18): the SKU pages were generated and partly wrong; where they differ, the family pages win.** Several cells disagree with V1 text (see hub conflicts). Nothing here is a new spec.

## Rolled-up V2 figures by family

| Family | Kache V2 | L3 V2 (24 MB per Compute Tile) | Director cores |
|---|---|---|---|
| Core 500 | 2–12 GB | LP Island L3 (V1 8 MB), open | open |
| Core i500 | 4–12 GB | 24 MB (1 tile) | open |
| Core Ultra 500 | 8–12 GB | 24 MB (1 tile) | open |
| Core Xeon 500 | 12–16 GB | 48 MB (X7, 2 tiles) / 96 MB (X9, 4 tiles) | X9 about 8 (Francis); X7 open |
| Atom 500 | none | LP Island L3 (V1 8 MB), open | 1 (Francis) |
| Atom Ultra 500 | none | LP Island L3 (V1 8 MB), open | open |

## Open items for Francis (family level)

1. ~~Atom and Atom Ultra: ZAM present or absent.~~ Closed: no ZAM (V1 family pages; Francis, Dec 18: the family pages win over the SKU pages).
2. Director core counts for Core 500, Core i500, Core Ultra 500, Core Xeon X7 and the Atom Ultra line.
3. LP Island L3 for the 06E families (V1 8 MB, not decided).
4. Corrections to family stats: Atom Ultra P7 is 7 cores (family pages win, round 3l). Core 500 core count stays DEFAULTS row 2. (Core Ultra E1080 scope is superseded: Francis directed an Elementalist on every Core Ultra part, Dec 17.)

## Round 2

Per-family power, area and performance from the merged tile rounds: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md). Idle ledger per always-on block, with wake latencies, and the ≤0.1 W stretch: [IDLE-LEDGER.md](IDLE-LEDGER.md) (round 3). Browse, video and call power, checked against the phone battery life headline: [ACTIVE-LEDGER.md](ACTIVE-LEDGER.md) (round 4). Druid can shut off when there is no 3D work (Francis, Dec 17). No figure assumes an awake Druid. Core Ultra now carries an Elementalist on every part, with Druid on HK and HX only (Dec 17).

---
Round 1, Dec 17 2026. Docs only, branch `claude/project-thread-9p2vgj`, draft PR into `v2-docs`.

## Round 3h–4h and defaults (Dec 18, PROPOSED)

- Deep idle under 20 mW on every family at 40 °C, radios and security included: [IDLE-LEDGER.md](IDLE-LEDGER.md) round 3h.
- The whole laptop, itemised, 0.52–0.80 W: [ACTIVE-LEDGER.md](ACTIVE-LEDGER.md) section 2c.
- Defaults taken on the open non-node questions (director cores, Atom ZAM, LPNPU TOPS and more): [DEFAULTS.md](DEFAULTS.md). They supersede the "Open items" list above for working purposes; Francis can flip any of them.
- Summary for review: [v2-summary.md](v2-summary.md).
