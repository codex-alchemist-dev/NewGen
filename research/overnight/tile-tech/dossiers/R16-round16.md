# Round 16: V1's "0.8W · Reading on the train", sourced line by line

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
1. With V1's own printed figures, "reading on the train" sums to ~4.6 W, about 6× V1's 0.8 W. The TD (2.5 W) and ZAM self-refresh (1.29 W) are 82% of it.
2. **With the proposals it sums to ~0.41 W**, so V1's 0.8 W becomes true with ~0.4 W to spare. The four lines that do it are R15-1 (TD), R4-4 (06E-M retention), the LPNPU retention/always-on watch handoff, and R2-IPU-1.
3. The result needs the TD page's reading (Druid power-cut). With the hub's 3 W Druid floor it cannot be met by any proposal (question 9).
4. These figures agree with the Supersaver ledger (C65, ~248 mW) once that ledger's display-direct and HWTD lines are swapped for this case's.
