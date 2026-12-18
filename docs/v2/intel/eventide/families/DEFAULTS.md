# Eventide hub and families: defaults taken (PROPOSED, Dec 18 2026)

> **Round 3k (Dec 18), after Francis rejected the earlier pitches:** every row was re-checked against the 96 V1 SKU pages. Row 1 is V1 fact, not a default. Rows 3, 4 and 10 now follow the SKU pages.

Status: PROPOSED. The coordinator asked for the best default on every open question that is not a node decision, so that work does not stop. Each default below is used in the V2 report and the ledgers. Each one is marked proposed, and each stays on Francis's morning list. Where V1 text and the V1 SKU model disagree, the default follows the page text that carries the family's identity, and the conflict stays flagged. None of these is a node decision.

| # | Question | Default taken | Why | Francis can flip it to |
|---|---|---|---|---|
| 1 | Atom and Atom Ultra: ZAM present? | **V1 fact, not a default: no ZAM and no Kache Kore.** Every V1 Atom and Atom Ultra SKU page: "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line" | Round 3k audit of all 96 V1 SKU pages | — |
| 2 | Core 500 "2 Cores present (UHE + LPE)" | **Read as two core types.** 4–9 cores per SKU, per the tier table | Both V1 statements then hold | a different core count |
| 3 | Atom Ultra P7 core count | **10 cores (2 UHE + 8 LPE), as every V1 P7 SKU page lists** (changed in round 3k) | The V1 SKU pages are the per-part spec; the hub text's "7-core foldable" stays flagged as a V1 text conflict | 7 cores (hub text) |
| 4 | LPNPU TOPS on Core Ultra | **As the V1 SKU pages: U3 20, U5 24, U7 28, U9 32 TOPS** (changed in round 3k). Every other family with an LPNPU lists 88 | The SKU pages are the per-part spec | 88 on every part (V1 family text) |
| 5 | Director cores per family | **Atom 1 (Francis), Atom Ultra 1, Core 500 1, Core i500 2, Core Ultra 2, Xeon X7 4, X9 8 (Francis)** | Two per Compute Tile, one where there is only an LP Island; matches both Francis figures | any count |
| 6 | LP Island L3 on 06E families | **8 MB, as V1** | No V2 round asked for a change | a larger LP L3 |
| 7 | Core 500 ZAM bandwidth | **Superseded by ZAM edition 2 (PR 728): about 3.6–4.1 TB/s, by V1's suffix ratios** (was about 10.5 TB/s) | ZAM owns the figure; V1's by-suffix ratios | — |
| 8 | 2D Kanvas cores on non-16K parts; Q5 | **One Kanvas core; Q5 yes** (an always-on micro-core on the 06E rail) | The 0.26 mW retained figure in every idle line needs Q5 | two cores; no Q5 (retained part goes back up) |
| 9 | Atom package area | **Smaller tile set** (LP Island-class tiles only), not a stacked build | Keeps every V1 tile identity; no new packaging | stacked build |
| 10 | Core i500 HX "higher end GPU" with no Elementalist | **HX keeps its tier's Druid, as the V1 SKU pages list (I3 D310, I5 D330, I7 D360, I9 D390)** (changed in round 3k) | Follows the SKU pages; Druid is still cut whenever there is no 3D | top Druid on every HX |
| 11 | Core i500 SONAR with the LPNPU disabled | **SONAR's check runs on the Killer DSP pre-filter plus the GNA** | Killer round 4 already gates the neural step behind a DSP pre-filter | enable the LPNPU on i500 |
| 12 | IPU V1 "0.3 W (standby)" | **Kept as V1's camera-armed standby. With the camera closed, HWTD cuts the IPU (about 1 mW)** | Both figures hold, for different states | — |
| 13 | Family names | **V1 names kept** | Coordinator ruling, Dec 17 | Core U500 / Core X500 |
| 14 | ZAM floor in the hub | **Stretch floor 0.81 mW per stack**; the rated 2.5 mW is shown as the conservative line | Matches ZAM's proposed figure | rated floor |
| 15 | MFX M2 (lower 8K120 peak) | **Not taken. V1's 1.0 W peak is kept**; ledgers use M1 | M2 changes a V1 page figure | M2 (video chip 143 → about 95 mW) |
| 16 | ZAM M1 (IGZO access cell) | **DECIDED by Francis (Dec 18): adopted.** No longer a default | — | — |
| 17 | Core i500 always-on home (no LP Island in V1) | **The GNA tile (14A-E, always on) hosts the sensor hub and the SONAR check, behind the Killer DSP pre-filter** (round 3k) | GNA is the only NPU V1 gives i500 and it never powers down; no new tile | the PSM tile, or a small always-on island |

Node items are not defaulted. Item 15 changes a V1 figure, so the default leaves it as it is. Item 16 (ZAM M1) was decided by Francis on Dec 18 and has left the morning list; every hub and family idle figure now uses it (IDLE-LEDGER round 3j).
