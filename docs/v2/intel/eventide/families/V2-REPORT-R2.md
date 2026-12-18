> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide hub and families V2 · Report R2 (V1 family pages first, Dec 18 2026)

Status: **every item here is Proposed**, except where marked Francis. This replaces [v2-summary.md](v2-summary.md), which Francis rejected because several pitches assumed Atom parts use ZAM. Every family assumption was re-checked against the six V1 family pages and the hub's family cards, which win over the generated SKU pages wherever the two differ (Francis, Dec 18). It is not a page plan. **Slide deck (R2):** https://claude.ai/artifact/En9tiSuRgCA8YVWTxBiS94. The first deck (https://claude.ai/artifact/CgdL9K7ek6BoUqjPvktBZf) is marked rejected.

## 1. Basis

Every family figure below uses the memory, NPUs and LP Island that the V1 family pages list; the per-family V1 table is in [IDLE-LEDGER.md](IDLE-LEDGER.md) round 3l. SKU-page ZAM capacities, which the family pages do not give, stay as working figures. ZAM bandwidth is one figure per family (ZAM report ed. 2, PR 790): Core 500 5–6 TB/s (hub, power-capped); stack peaks U3/U5 10.5, U7 21, U9 31.5, X7 31.5, X9 42 TB/s. Kache latency is the tile page's ~8 ns. Francis decisions used: Kache sizes, ZAM M1, Druid cut when there is no 3D.

## 2. What the audit changed

1. **Atom and Atom Ultra memory.** The earlier ledgers left their LPDDR6X out of idle as "on the board". It is the phone SoC's own memory (on the package as a working figure; the family pages do not say where it sits). It is now booked.
2. **Like for like.** Core i500's DRAM is now booked too. Its family page says conventional DDR6 (not LPDDR6X), so a 32 GB DDR6 laptop line is booked: about 0.2 W at 40 °C.
3. **ZAM only where V1 has it.** ZAM sets the memory line on Core 500, Core Ultra and Xeon only.
4. **Atom ZAM "conflict" withdrawn.** The 8–16 GB read earlier as ZAM was the LPDDR6X capacity. No ZAM on any Atom.
5. **Family pages settle the old conflicts:** LPNPU 88 TOPS on every family that has one; HNPU up to 256 on Core Ultra, 256 on Xeon, a low-power configuration on Core 500; Atom Ultra P7 7 cores (2 UHE + 5 LPE); Atom LPDDR6X 8–24 GB and Atom Ultra 12–28 GB. These are V1 facts now, not defaults.
6. **Core i500 has no LP Island**, so its always-on work needs a home: i500 has no NPU and no GNA either (V1 family pages). Working default (proposed, DEFAULTS rows 11 and 17): an always-on microcontroller on the IO tile hosts the sensor hub, and SONAR runs DSP-only on the Killer S1 pre-filter; a confirmed event wakes a Compute Tile core through the HWTD root director.

## 3. Idle, every family, DRAM booked (IDLE-LEDGER rounds 3k–3m)

Display at 0 Hz, every V1 always-on feature kept, Druid off.

| Family (top part) | Chip without memory | Memory, 40 °C | **Total, 40 °C** | **Total, 85 °C** | Memory |
|---|---|---|---|---|---|
| Core 500 (C9) | 4.6 | 1.6 | **6.2 mW** | **6.6 mW** | ZAM |
| Core Ultra 500 (U7) | 5.2 | 3.3 | **8.5 mW** | **8.9 mW** | ZAM |
| Core Ultra 500 (U9) | 5.2 | 4.9 | **10.1 mW** | **10.6 mW** | ZAM |
| Core Xeon 500 (X7) | 5.6 | 4.9 | **10.5 mW** | **11.0 mW** | ZAM |
| Core Xeon 500 (X9) | 6.4 | 6.6 | **13.0 mW** | **13.8 mW** | ZAM |
| Atom 500 (A9, 24 GB) | 4.6 | 13.6 | **18.3 mW** | **89.7 mW** | LPDDR6X, package |
| Atom Ultra 500 (P9 DX, 28 GB) | 4.8 | 14.9 | **19.7 mW** | **91.2 mW** | LPDDR6X, package |
| Core i500 (I9 laptop, 32 GB) | 4.6 | 192 (96–288) | **~197 mW** | **~3.3 W (datasheet bound)** | DDR6, board |

LPDDR6X line: Micron LPDDR5 self-refresh anchor (0.31 mW/GB floor; refresh 0.46 mW/GB at 25 °C to 9.7 at 85 °C), with commodity partial-array self-refresh on an 8 GB idle footprint (`A`). Whole-array refresh at 40 °C: 26.0 / 30.3 mW. DDR6 line: DDR5 anchors, as DDR6 has no public datasheet. 40 °C uses measured DDR5 SO-DIMM suspend deltas, 3–9 mW/GB (central 6, `A`). 85 °C uses the Micron 16 Gb DDR5 self-refresh maxima, about 103 mW/GB.

**Read:** the ZAM families and Atom idle at 6.2–19.7 mW at 40 °C, radios, security and memory included. Hot idle splits by memory: ZAM families hold 6.6–13.8 mW at 85 °C; Atom's LPDDR6X reaches about 90 mW. Core i500 on conventional DDR6 is the outlier: about 0.2 W at room temperature, still inside the 1 W rule, and a datasheet worst case of about 3.3 W at 85 °C, which is outside it. That is the family page's own framing ("without the efficiency architecture"). No V2 memory change is proposed for Atom or i500.

## 4. Battery life (U7 laptop, ACTIVE-LEDGER rounds 4i–4j)

The U7 is a ZAM part in V1, so the audit does not change it. Panel = Display V2 round 10 rows with refresh on demand.

| | Browse | 4K video | Video call |
|---|---|---|---|
| 14" / 99 Wh | 191 h | 174 h | 143 h |
| 16" / 70 Wh | 111 h | 106 h | 87 h |

Whole laptop 0.52–0.80 W; panel 54–75% of it. Browse on 16"/70 Wh: 178 / 111 / 71 h at 100 / 200 / 350 nits. No Atom, Atom Ultra or i500 battery case is modelled yet; Atom's LPDDR6X line would add about 14–15 mW at room temperature, and i500's DDR6 about 0.2 W.

## 5. For Francis (morning list)

- The open working defaults in [DEFAULTS.md](DEFAULTS.md): rows 2, 5, 6, 8–15 and 17 (i500 always-on home, now an IO-tile microcontroller). Rows 1, 3, 4, 18 and 19 are now V1 facts from the family pages.
- Atom 500 BionzXR: the family page lists it, the hub card says none. Following the family page, the working default is a compact BionzXR present; the BionzXR tile thread sizes it.
- MFX M2 (V1 8K120 peak 1.0 → 0.48 W): not taken.

## 6. Files

- [IDLE-LEDGER.md](IDLE-LEDGER.md) rounds 3k–3l + `idle_ledger.py` (prints every idle number).
- [ACTIVE-LEDGER.md](ACTIVE-LEDGER.md) rounds 4i–4j + `active_ledger.py`.
- [DEFAULTS.md](DEFAULTS.md), family files, and the hub [eventide.md](../eventide.md).
- Slide deck R2: https://claude.ai/artifact/En9tiSuRgCA8YVWTxBiS94
