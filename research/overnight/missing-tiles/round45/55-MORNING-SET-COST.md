# Round 45: what the suggested morning set costs, all together

Research only, not V2. Everything is **proposed**; Francis decides. Script: `morning_set.py` / `.out`.
The set is round 42's suggested order: B1, A2, C7 + MF4, TH2, A3+MF1, AUD1 and ST4+ST5. X9 areas come from the round 1 cards, Atom areas from round 15. MF4's store is from round 44 and A2's load from round 43. Rows marked (A) are assumptions.

| Item | Hosts | Atom mm2 | X9 mm2 | Phone standby mW | Active W |
|---|---|---|---|---|---|
| B1 tags in ECC bits | all cores, Kache, MC | 0.30 | 0.66 | 0.00 | 1.00 |
| A2 sensor front end | LP Island (06E) | 0.75 | 0.75 | 0.05 | 0.00 |
| C7 flop retention (04A/14A-E) | compute, GPU, I/O tiles | 0.50 | 2.70 | 0.00 | 0.00 |
| MF4 store (256 KB MRAM) | PSM | 0.19 | 0.19 | 0.00 | 0.00 |
| TH2 thermal-path R | HWTD firmware + V1 DTS | 0.00 | 0.00 | 0.00 | 0.00 |
| A3+MF1 controller | PSM | 0.80 | 0.80 | 0.00 | 0.05 |
| A3 agents (0.35 % per tile, A) | every tile | 0.51 | 8.75 | 0.00 | 0.00 |
| AUD1 capture path | Klangkerne + V1 GNA (routing) | 0.00 | 0.00 | 0.00 | 0.00 |
| ST4+ST5 inline crypto | I/O + PSM | 0.30 | 0.50 | 0.00 | 0.40 |
| **Total** | | **3.35** | **14.35** | **0.05** | **1.45** |

## Reading it
- **Atom: ~3.4 mm², 2.3 % of V1 Atom silicon.** That is about a third of round 15's all-proposals figure (9.8 mm²). It fits inside round 15's 3-level stack option and doesn't change the Atom packaging question (question 12).
- **X9: ~14 mm², 0.34 % of the B6c package.** Most of it is the A3 margin agents spread across every tile (~8.8 mm², A) and C7 flop retention (2.7 mm²). No new tile, so the locked B6c layout is untouched.
- **Phone standby: +0.05 mW** (0.5 % of PH1's ~10 mW), all of it A2. C7 lowers standby elsewhere by holding tile state through power-cuts; that saving isn't credited here.
- **Active: ~1.5 W at 176 W (0.8 %).** That is mostly B1's tag checks and ST4's crypto at full storage rate.
- **Not counted in area: question 17's memory cost.** If Francis chooses chipkill-class ZAM with tags in the ECC bits, usable ZAM falls ~10 % (round 40). With SEC-DED-class ECC plus tags, the cost is the 12.5 % already budgeted, but there is no chipkill.
- **Two requirements on nodes, not area:** an embedded NVM option on 14A-E, either MRAM or HZO ferroelectric (C7 and MF4, round 44), and B1 tag checks in every engine that touches memory, which needs driver work (round 31).

## Net effect
No status changes. The whole morning set costs under 3 % of Atom silicon and well under 1 % of X9 silicon. Its real asks are the question 17 decision and the 14A-E NVM option.
