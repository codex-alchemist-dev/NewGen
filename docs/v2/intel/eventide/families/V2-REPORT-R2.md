# Eventide hub and families V2 · Report R2 (after the V1 SKU-page audit, Dec 18 2026)

Status: **every item here is Proposed**, except where marked Francis. This replaces [v2-summary.md](v2-summary.md), which Francis rejected because several pitches assumed Atom parts use ZAM. Every family assumption was re-checked against all 96 V1 SKU pages (`Intel/Eventide/SKU/*`) before any figure below was written. It is not a page plan. **Slide deck (R2):** https://claude.ai/artifact/En9tiSuRgCA8YVWTxBiS94. The first deck (https://claude.ai/artifact/CgdL9K7ek6BoUqjPvktBZf) is marked rejected.

## 1. V1 facts the families are built on (from the SKU pages)

| Family | Memory | Kache Kore | NPUs | LP Island | Graphics |
|---|---|---|---|---|---|
| Atom 500 (A3–A9) | LPDDR6X **on package**, soldered, 8–48 GB. **No ZAM, no Kache** | none | LPNPU 88 | yes | Druid D310–D390 |
| Atom Ultra 500 (P3–P9) | LPDDR6X on package, 12–56 GB. **No ZAM, no Kache** | none | LPNPU 88 | yes | Druid D330–D390 |
| Core 500 (C3–C9) | ZAM 32–72 GB | 0.5–3 GB (V1) | HNPU 16–36, LPNPU 88 | yes | Druid D310–D390 |
| Core i500 (I3–I9) | DDR6 / LPDDR6X **off package**, up to 256 GB. **No ZAM** | 1–4 GB (V1) | **none**; GNA only | **no** (Compute Tile only) | Druid D310–D390 by tier; F parts none |
| Core Ultra 500 (U3–U9) | ZAM 64–512 GB | 2–4 GB (V1) | HNPU 65–192, LPNPU 20 / 24 / 28 / 32 | yes | Druid; Elementalist E580–E1080 on HX |
| Core Xeon 500 (X7, X9) | ZAM 1–2 TB | 3–4 GB (V1) | HNPU 224 / 256, LPNPU 88 | yes | Elementalist E1080 + Druid D390 LP |

ZAM bandwidth (ZAM edition 2, PR 728) follows V1's by-suffix ratios: V 0.65, U 0.675, H 0.75, HX 0.875, HK 0.925, HKX 1.0. X9 HX / HK / HKX about 36.8 / 38.9 / 42 TB/s; Core Ultra U3 HK about 9.7 TB/s; Core 500 about 3.6–4.1 TB/s. Idle does not move.

Francis decisions on top of V1 (kept): Kache Core 500 2–12, Core i500 4–12, Core Ultra 8–12, X7 12, X9 16 GB, Atom none; ZAM M1 IGZO access cell (Dec 18); Druid is cut whenever there is no 3D.

## 2. What the audit changed

1. **Atom and Atom Ultra memory.** The earlier ledgers left their LPDDR6X out of idle as "on the board". V1 puts it on the package. It is now booked.
2. **Like for like.** Core i500's DRAM is now booked too (a laptop with 32 GB LPDDR6X), so every family carries its own memory line.
3. **ZAM only where V1 has it.** ZAM sets the memory line on Core 500, Core Ultra and Xeon only.
4. **Atom ZAM "conflict" withdrawn.** The 8–16 GB read earlier as ZAM was the LPDDR6X capacity. No ZAM on any Atom.
5. **Defaults now follow the SKU pages:** Core Ultra LPNPU 20 / 24 / 28 / 32 TOPS (was 88); Atom Ultra P7 10 cores (was 7); Core i500 HX keeps its tier's Druid (was "top Druid").
6. **Core i500 has no LP Island**, so its always-on work needs a home: working default, the GNA tile hosts the sensor hub and SONAR check behind the Killer DSP pre-filter (DEFAULTS row 17).

## 3. Idle, every family, DRAM booked (IDLE-LEDGER round 3k)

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
| Core i500 (I9 laptop, 32 GB) | 4.6 | 16.1 | **20.7 mW** | **92.5 mW** | LPDDR6X, board |

LPDDR6X line: Micron LPDDR5 self-refresh anchor (0.31 mW/GB floor; refresh 0.46 mW/GB at 25 °C to 9.7 at 85 °C), with commodity partial-array self-refresh on an 8 GB idle footprint (`A`). Whole-array refresh at 40 °C: 26.0 / 30.3 / 34.7 mW.

**Read:** every family idles at 6.2–20.7 mW at 40 °C, radios, security and memory included. Hot idle splits by memory: ZAM families hold 6.6–13.8 mW at 85 °C; commodity LPDDR6X families reach about 90 mW. All are far inside Francis's 1 W rule. No V2 memory change is proposed for Atom or i500.

## 4. Battery life (U7 laptop, ACTIVE-LEDGER rounds 4i–4j)

The U7 is a ZAM part in V1, so the audit does not change it. Panel = Display V2 round 10 rows with refresh on demand.

| | Browse | 4K video | Video call |
|---|---|---|---|
| 14" / 99 Wh | 191 h | 174 h | 143 h |
| 16" / 70 Wh | 111 h | 106 h | 87 h |

Whole laptop 0.52–0.80 W; panel 54–75% of it. Browse on 16"/70 Wh: 178 / 111 / 71 h at 100 / 200 / 350 nits. No Atom, Atom Ultra or i500 battery case is modelled yet; their LPDDR6X line would add about 14–16 mW at room temperature.

## 5. For Francis (morning list)

- The 15 open working defaults in [DEFAULTS.md](DEFAULTS.md), with rows 3, 4 and 10 now following the SKU pages, row 1 now V1 fact, and new row 17 (i500 always-on home).
- V1 text vs SKU-page conflicts kept flagged: LPNPU 88 (family text) vs 20–32 (Core Ultra SKU pages); P7 7 cores (hub text) vs 10 (SKU pages).
- MFX M2 (V1 8K120 peak 1.0 → 0.48 W): not taken.

## 6. Files

- [IDLE-LEDGER.md](IDLE-LEDGER.md) round 3k + `idle_ledger.py` (prints every idle number).
- [ACTIVE-LEDGER.md](ACTIVE-LEDGER.md) rounds 4i–4j + `active_ledger.py`.
- [DEFAULTS.md](DEFAULTS.md), family files, and the hub [eventide.md](../eventide.md).
- Slide deck R2: https://claude.ai/artifact/En9tiSuRgCA8YVWTxBiS94
