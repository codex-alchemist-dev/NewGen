# Round 16: the route that makes V1's "0.8W · Reading on the train" true

**Route:** four proposals take the reading case to ~0.41 W, under V1's 0.8 W with ~0.4 W to spare. They are R15-1 (event-driven root director), R4-4 (06E-M ≥10× retention for ZAM self-refresh), LPNPU retention with GNA and the spiking lane keeping watch, and R2-IPU-1 (IGZO eSRAM). All of it rests on Druid being power-cut, as the TD page says.

Status: check only, using earlier proposals. All PROPOSED. V1 (TD page): "Battery · Supersaver **0.8W** · Reading on the train · LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and **Druid all power-cut**." Panel power excluded as V1 implies. V1 figures come from v1-hub-tiles/POWER-BUDGET.md. Script: sims/round16_reading_ledger.py.

| Block | V1 / baseline W | With proposals W | Proposal (check) |
|---|---|---|---|
| 1 LPE Darkmont core | 0.18 (V1 min/core) | 0.09 | Whisper NTV E1 (C17) |
| LPNPU | 0.30 (V1 "<0.3W Idle") | 0.03 (A) | LPNPU retention; GNA analog FE + spiking lane watch (N5/N7, C61) |
| Thread Director | 2.5 (V1 "~2-3W Typical") | 0.08 | R15-1 event-driven root + LP Island director (C73) |
| IPU | 0.30 (V1 standby) | 0.005 (A) | camera off; eSRAM as IGZO (R2-IPU-1, C42) |
| Killer S1 / SONAR / Klangkerne / GNA | 0.063 (V1) | 0.063 | unchanged V1 |
| ZAM 2 TB self-refresh | 1.29 (not in V1; floorplan) | 0.129 | 06E-M ≥10× retention (R4-4, C18/C29) |
| Kache | not budgeted in V1 | 0.005 | IGZO tiers, hot tier flushed (K4, C45) |
| Fabric | decided LP-only dark mode | 0.007 | Ember Link (C52) + comb seed F5 (C64) |
| Display / 2DKR at 0 Hz | ~0 | ~0 | — |
| **Total, Druid power-cut (TD page)** | **4.63** | **0.41** | under V1's 0.8 W with ~0.39 W spare |
| Total, hub's 3 W Druid floor | 7.63 | 3.41 | V1's 0.8 W impossible |

## Findings
1. **The route lands at ~0.41 W**, which makes V1's 0.8 W true with ~0.4 W of headroom for the panel controller or radios.
2. The two biggest steps are the Thread Director (2.5 → 0.08 W) and ZAM self-refresh (1.29 → 0.13 W). Together they account for 82% of the line-by-line sum taken from the individual V1 tile figures (~4.6 W).
3. The result needs the TD page's reading (Druid power-cut). With the hub's 3 W Druid floor it cannot be met by any proposal (question 9).
4. These figures agree with the Supersaver ledger (C65, ~248 mW) once that ledger's display-direct and HWTD lines are swapped for this case's.
