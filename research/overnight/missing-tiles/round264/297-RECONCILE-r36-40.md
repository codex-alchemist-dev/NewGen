# Round 264: kept-decision reconciliation, next 5 (H1, R1-R7, PW1, B4, PH1)

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| H1 ZAM row-grain activation | Kept ZAM 1.2 pJ/bit (floorplan input, Dec 15); ZAM's own V2 topic owns the design | Whole item. 1.2 pJ/bit is the kept number; H1 is a way to beat it, offered to the ZAM V2 topic | none |
| R1-R7 RAS bundle | Kept (Dec 16): ECC + scrub on IGZO/ZAM/SRAM, upset counters to HWTD (l.52); HWTD spare director cores (l.5); DICE latches at HWTD/regulator/PLL control; approved FOveros lane spare map; 30-yr life at no runtime cost | Poison containment and chipkill-class ZAM ECC. Patrol scrub, Kache ECC, lockstep root (R5) and FOveros sparing are covered | impact 3.5 -> 2.0, value 1.05 -> 0.60, rank 37 -> 47 |
| PW1 dual-EPR input aggregation | None (kept regulators are downstream) | Whole item; joins the platform-power group with PW3+PW4 and A4+PW2 | none |
| B4 802.15.4ab narrowband UWB | None | Whole item (extends V1 Killer S1) | none |
| PH1 phone-tier budget inside Connected Standby | Kept "every chip idles below 1 W" (l.11, l.20) | Whole item. The kept 1 W is the ceiling; PH1 targets tens of mW inside it (r241 modem DRX figures still apply) | none |

## Result
- One re-score: R1-R7, because most of the bundle is now kept by Francis. R5 lockstep withdrawal stays a Francis question (r256 a), now with the kept spare director cores as the reason.
- Top 10 unchanged.
