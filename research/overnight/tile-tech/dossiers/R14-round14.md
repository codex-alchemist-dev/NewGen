# Round 14: Efficiency-mode CPU line (replacing the 0.9 W assumption)

Status: check only, no new proposal. Script sims/round14_cpu.py; McPAT inputs from C17.
**V1 Darkmont:** "0.18W per core", "Min Power / Core · Lowest in lineup", "1–5W System Active Draw · LPE island only".

- **McPAT (C17), A9-class core at 22 nm LOP:** 1.19 W at 0.8 V / 2.0 GHz, 0.65 W at 0.7 V / 1.6 GHz, 0.34 W at 0.6 V / 1.19 GHz.
- **Scaled to a Darkmont-class 06E core** (A: ×0.35 for node, ×3 for wider work per cycle): ~0.36 W per core busy at 0.6 V. That is the same order as V1's 0.18 W per-core minimum, so V1's figure is consistent.
- **Light load, 2 cores at 20-40% busy** (0.18-0.36 W busy, 15 mW retention idle, A): **0.10-0.31 W**. With the proposed Whisper NTV (E1, 0.48× at 0.6 V), 2 cores 40% busy at 0.36 W come to **0.16 W**.
- **The 0.9 W ledger line was about 3× too high.** At 0.3 W, the Efficiency ledger goes 3.64 → **~3.04 W**, against V1's 5.7 W.

## Efficiency ledger now (~3.0 W)
| Line | W |
|---|---|
| ZAM (R10-1 + R11-1 + R12-1) | 1.32 |
| Druid idle / 2DKR compositing (A) | 0.40 |
| HWTD director cores (A) | 0.30 |
| CPU, 2 Darkmont light load | 0.30 |
| I/O + Killer keepalive (A) | 0.25 |
| Kache, PMIC quiescent (A) | 0.30 |
| LP Island/LPNPU/GNA/sensing, display path, fabric (R13) | 0.17 |

**Finding:** ZAM is now ~44% of Efficiency mode, and everything else is a list of assumed lines between 0.1 and 0.4 W. The next useful checks are the assumed ones: Druid idle (0.4 W, A) and HWTD directors (0.3 W, A).
