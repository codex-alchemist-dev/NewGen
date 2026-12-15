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
