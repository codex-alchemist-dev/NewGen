# Eventide hub and families: defaults taken (PROPOSED, Dec 18 2026)

Status: PROPOSED. The coordinator asked for the best default on every open question that is not a node decision, so that work does not stop. Each default below is used in the V2 report and the ledgers. Each one is marked proposed, and each stays on Francis's morning list. Where V1 text and the V1 SKU model disagree, the default follows the page text that carries the family's identity, and the conflict stays flagged. None of these is a node decision.

| # | Question | Default taken | Why | Francis can flip it to |
|---|---|---|---|---|
| 1 | Atom and Atom Ultra: ZAM present? | **No ZAM.** LPDDR off-package, as the hub and family text say | The family text carries the identity ("Eventide, rescaled for your pocket"); the SKU pages' "loses its usual advantage" reads as the reason ZAM is not used | ZAM on A and P lines (SKU model) |
| 2 | Core 500 "2 Cores present (UHE + LPE)" | **Read as two core types.** 4–9 cores per SKU, per the tier table | Both V1 statements then hold | a different core count |
| 3 | Atom Ultra P7 core count | **7 cores (2 UHE + 5 LPE)**, as the hub and family text say | Page text over the generator | 10 cores (SKU model) |
| 4 | LPNPU TOPS on Core Ultra | **88 TOPS**, as V1 text and the LPNPU tile V2 say | One LPNPU design across families | 20–32 (SKU model) |
| 5 | Director cores per family | **Atom 1 (Francis), Atom Ultra 1, Core 500 1, Core i500 2, Core Ultra 2, Xeon X7 4, X9 8 (Francis)** | Two per Compute Tile, one where there is only an LP Island; matches both Francis figures | any count |
| 6 | LP Island L3 on 06E families | **8 MB, as V1** | No V2 round asked for a change | a larger LP L3 |
| 7 | Core 500 ZAM bandwidth | **Two stacks at the decided per-stack rate, about 10.5 TB/s** | 42 TB/s ÷ 8 stacks (decided) × 2 | V1's 5–6 TB/s |
| 8 | 2D Kanvas cores on non-16K parts; Q5 | **One Kanvas core; Q5 yes** (an always-on micro-core on the 06E rail) | The 0.26 mW retained figure in every idle line needs Q5 | two cores; no Q5 (retained part goes back up) |
| 9 | Atom package area | **Smaller tile set** (LP Island-class tiles only), not a stacked build | Keeps every V1 tile identity; no new packaging | stacked build |
| 10 | Core i500 HX "higher end GPU" with no Elementalist | **HX = the top Druid (D390) and the top media configuration** | Keeps V1's meaning without adding a tile; Druid is still cut whenever there is no 3D | an Elementalist on i500 HX |
| 11 | Core i500 SONAR with the LPNPU disabled | **SONAR's check runs on the Killer DSP pre-filter plus the GNA** | Killer round 4 already gates the neural step behind a DSP pre-filter | enable the LPNPU on i500 |
| 12 | IPU V1 "0.3 W (standby)" | **Kept as V1's camera-armed standby. With the camera closed, HWTD cuts the IPU (about 1 mW)** | Both figures hold, for different states | — |
| 13 | Family names | **V1 names kept** | Coordinator ruling, Dec 17 | Core U500 / Core X500 |
| 14 | ZAM floor in the hub | **Stretch floor 0.81 mW per stack**; the rated 2.5 mW is shown as the conservative line | Matches ZAM's proposed figure | rated floor |
| 15 | MFX M2 (lower 8K120 peak) | **Not taken. V1's 1.0 W peak is kept**; ledgers use M1 | M2 changes a V1 page figure | M2 (video chip 143 → about 95 mW) |
| 16 | ZAM M1 (IGZO access cell) | **DECIDED by Francis (Dec 18): adopted.** No longer a default | — | — |

Node items are not defaulted. Item 15 changes a V1 figure, so the default leaves it as it is. Item 16 (ZAM M1) was decided by Francis on Dec 18 and has left the morning list; every hub and family idle figure now uses it (IDLE-LEDGER round 3j).
