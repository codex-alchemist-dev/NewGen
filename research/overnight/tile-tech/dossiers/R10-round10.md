# Round 10: Supersaver floor ledger (do the battery items fit together?)

Status: PROPOSED. V1 promises Supersaver at 0.5-5 W ("0.8 W reading on the train"). This adds every battery-tagged proposal in its always-on state into one 0.5 W ledger. Script: sims/round10_supersaver_ledger.py. A = assumption.

| mW | Item (check) |
|---|---|
| 129 | ZAM 8 stacks in self-refresh with 06E-M ≥10× retention (R4-4; C18, C29) |
| 60 | FOveros rings parked: athermal rings + NV trim, servo only (F1; C30, C40) |
| 22 | Event Overlay / display-direct path on a static screen (R5-1; C25 lower bound; panel excluded) |
| 20 | HWTD root director awake (A) |
| 5 | Comb standby seed laser (F5; C64, must be ≤5 mW) |
| 5 | Kache IGZO tiers kept, hot tier flushed, periphery included (K4; C45, A) |
| 4 | Always-on sensing: spiking lane + GNA analog front end + 802.11bf (N5-N7; C61) |
| 2 | Ember Link copper control (A3'; C52) |
| 1 | IPU eSRAM as IGZO (R2-IPU-1; C42) |
| <1 | LP Island retention + mailbox, Foresight predictor |
| **~248** | **≈50% of the 0.5 W floor**, leaving ~252 mW for a CPU cluster, PMIC/VR quiescent power and the Wi-Fi keepalive |

**Without the proposals:** ZAM self-refresh alone is 1.29 W. Parked rings with heaters cost 106 W, or the rings go dark and µs wake is lost. SRAM Kache costs 4.1-41 W and SRAM IPU eSRAM 1.3-12.8 W. So the V1 0.5 W floor is only reachable with them.
**They compound, with no conflicts found.** The largest single line is ZAM self-refresh, and it depends entirely on the 06E-M retention target (≥10×), which makes that the one requirement the floor rests on. This is consistent with C18's ~0.34 W SoC estimate.

## R10-1 · ZAM Fast Power-Down (active idle on battery) — PROPOSED
Flag from the missing-tiles research (round21 X9 laptop day): the floorplan's ZAM active idle is 0.80 W × 8 = 6.4 W, which by itself is more than V1's whole 5.7 W X9 Efficiency package power.
Script: sims/zam_powerdown.py. Assumed split of the 0.80 W (A): DRAM core standby 0.40, base die/controller 0.25, PHY/link 0.15.

| State (all stacks powered, never gated) | W/stack | ×8 | Exit | vs HWTD <100 ns |
|---|---|---|---|---|
| Active idle (floorplan) | 0.80 | 6.40 | 0 | — |
| **Power-down, fast exit** (precharge power-down; core ~15%, base die clock-gated ~20%, PHY bias + lock kept ~30%) | **0.155** | **1.24** | **~18 ns** (tXP 7.5 + PHY ~10) | inside |
| Power-down, slow exit (PHY bias off) | 0.097 | 0.78 | ~0.5 µs | outside, so not used under HWTD |
| Self-refresh | 0.161 (0.016 at 06E-M 10×) | 1.29 (0.13) | ~0.3-0.4 µs (A) | Supersaver only |

- **Efficiency mode (5.7 W) with light traffic:** cold stacks drop into fast power-down between accesses (A: 90% residency), so ZAM is ~**1.76 W** with full 8-stack interleave. That is ~31% of the package, down from 6.4 W.
- Steering light traffic to 1-2 stacks only reaches 1.43-1.63 W, because the power-down floor of the other stacks dominates. Not worth the remapping, so full interleave stays.
- The fast exit (~18 ns) hides under the HWTD's <100 ns wake, so the HWTD can issue the wake in parallel with its scheduling decision.
- With 06E-M ≥10× retention, the refresh share inside power-down also drops. The base die and PHY then dominate, which is the next lever: per-channel PHY sleep with copper wake (Ember Link, C52).
- **Ledger impact:** the Supersaver ledger (C65) is unchanged, since ZAM is in self-refresh there. A new Efficiency line is ~1.2-1.8 W ZAM, leaving ~3.9-4.5 W of the 5.7 W for compute, display path and radios. **Case: battery.**
