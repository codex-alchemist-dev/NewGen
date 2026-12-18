> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide hub and families: defaults taken (PROPOSED, Dec 18 2026)

> **Round 3m (Dec 18): Core i500 carries no GNA (V1 family pages, confirmed by the GNA thread).** Rows 11 and 17 move off GNA: the sensor hub goes to an IO-tile microcontroller and SONAR runs DSP-only on the Killer S1.
>
> **Round 3l (Dec 18): Francis ruled that the V1 SKU pages were generated and partly wrong, so the V1 family pages and hub text win.** Rows 1, 3, 4, 10 and 17 now follow the family pages; rows 18 and 19 record the NPU and memory facts that changed. The V1 text-vs-SKU conflicts are closed and off the morning list.
>
> **Round 3k (Dec 18), after Francis rejected the earlier pitches:** every row was re-checked against the 96 V1 SKU pages. Row 1 is V1 fact, not a default. Rows 3, 4 and 10 now follow the SKU pages.

Status: PROPOSED. The coordinator asked for the best default on every open question that is not a node decision, so that work does not stop. Each default below is used in the V2 report and the ledgers. Each one is marked proposed, and each stays on Francis's morning list. Where V1 text and the V1 SKU model disagree, the default follows the page text that carries the family's identity, and the conflict stays flagged. None of these is a node decision.

| # | Question | Default taken | Why | Francis can flip it to |
|---|---|---|---|---|
| 1 | Atom and Atom Ultra: ZAM present? | **V1 fact, not a default: no ZAM and no Kache Kore.** Family pages: "LPDDR6X primary memory — no ZAM, no DDR6" and "no Kache Kore"; hub: Atom 500 8–24 GB, Atom Ultra 12–28 GB (round 3l; the SKU pages' 8–48 / 12–56 GB are dropped) | V1 family pages (round 3l) | — |
| 2 | Core 500 "2 Cores present (UHE + LPE)" | **Read as two core types.** 4–9 cores per SKU, per the tier table | Both V1 statements then hold | a different core count |
| 3 | Atom Ultra P7 core count | **V1 fact, not a default: 7 cores (2 UHE + 5 LPE), as the family page and hub say** (round 3l; the SKU pages' 10 cores are dropped). The HF suffix (Atom Ultra 9 only) is a 9-core 3 + 6 foldable | Family pages win (Francis, Dec 18) | — |
| 4 | LPNPU TOPS on Core Ultra | **V1 fact, not a default: 88 TOPS on every family with an LPNPU** (round 3l; the SKU pages' 20 / 24 / 28 / 32 are dropped) | Family pages and hub LPNPU section win (Francis, Dec 18) | — |
| 5 | Director cores per family | **Atom 1 (Francis), Atom Ultra 1, Core 500 1, Core i500 2, Core Ultra 2, Xeon X7 4, X9 8 (Francis)** | Two per Compute Tile, one where there is only an LP Island; matches both Francis figures | any count |
| 6 | LP Island L3 on 06E families | **8 MB, as V1** | No V2 round asked for a change | a larger LP L3 |
| 7 | Core 500 ZAM bandwidth | **5–6 TB/s, the hub figure, power-capped** (ZAM report ed. 2, PR 790; the per-suffix ratios of PR 728 were SKU-only and are withdrawn). Other families: one stack-peak figure each, U3/U5 10.5, U7 21, U9 31.5, X7 31.5, X9 42 TB/s | ZAM owns the figure; family pages and the hub give one figure per family | — |
| 8 | 2D Kanvas cores on non-16K parts; Q5 | **One Kanvas core; Q5 yes** (an always-on micro-core on the 06E rail) | The 0.26 mW retained figure in every idle line needs Q5 | two cores; no Q5 (retained part goes back up) |
| 9 | Atom package area | **Smaller tile set** (LP Island-class tiles only), not a stacked build | Keeps every V1 tile identity; no new packaging | stacked build |
| 10 | Core i500 HX "higher end GPU" with no Elementalist | **HX keeps its tier's Druid** | The family page says "Arc Druid iGPU only" and gives no class per part, so the per-tier Druid stays a working default (no longer sourced from the SKU pages); Druid is still cut whenever there is no 3D | top Druid on every HX |
| 11 | Core i500 SONAR with no NPU and no GNA | **SONAR's check runs DSP-only on the Killer S1 pre-filter; a confirmed Doppler event wakes a Compute Tile core through the HWTD root director** (round 3m: i500 has no GNA) | Killer round 4 already gates the neural step behind a DSP pre-filter; i500 has no NPU of any kind to run it | enable the LPNPU on i500, or drop SONAR on i500 |
| 12 | IPU V1 "0.3 W (standby)" | **Kept as V1's camera-armed standby. With the camera closed, HWTD cuts the IPU (about 1 mW)** | Both figures hold, for different states | — |
| 13 | Family names | **V1 names kept** | Coordinator ruling, Dec 17 | Core U500 / Core X500 |
| 14 | ZAM floor in the hub | **Stretch floor 0.81 mW per stack**; the rated 2.5 mW is shown as the conservative line | Matches ZAM's proposed figure | rated floor |
| 15 | MFX M2 (lower 8K120 peak) | **Not taken. V1's 1.0 W peak is kept**; ledgers use M1 | M2 changes a V1 page figure | M2 (video chip 143 → about 95 mW) |
| 16 | ZAM M1 (IGZO access cell) | **DECIDED by Francis (Dec 18): adopted.** No longer a default | — | — |
| 17 | Core i500 always-on home (no LP Island, no NPU, no GNA in V1) | **An always-on microcontroller on the IO tile hosts the sensor hub** (round 3m; was the GNA tile, dropped because i500 carries no GNA). About 0.05 mW in retention with a slow sensor poll (`A`) | Sensors already land on the IO tile over I3C / SPI (IO notes, option B), and the IO tile is powered on every family; the HWTD root director stays a scheduler and only routes the wake | HWTD director cores, the PSM tile, or a small always-on island |
| 18 | HNPU TOPS per family | **V1 fact, not a default: Core Ultra "up to 256 TOPS", Xeon 256, Core 500 "low-power configuration" (no figure), Atom, Atom Ultra and i500 none** (round 3l; SKU-page U3 65 / U7 192 / U9 173, X7 224 and Core 500 16–36 are dropped) | Family pages win | — |
| 19 | Core i500 memory | **V1 fact, not a default: "Conventional DDR6 — no Z-Angle Memory"** (round 3l; the SKU pages' "DDR6 / LPDDR6X" is dropped). Idle books a 32 GB DDR6 laptop line (IDLE-LEDGER round 3l) | Family page wins | — |

Node items are not defaulted. Item 15 changes a V1 figure, so the default leaves it as it is. Item 16 (ZAM M1) was decided by Francis on Dec 18 and has left the morning list; every hub and family idle figure now uses it (IDLE-LEDGER round 3j).
