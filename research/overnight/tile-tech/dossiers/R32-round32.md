# Round 32: full per-bit fabric ledger (proposed, research only; not V2)

Closes R29-R31: every part of a FOveros 2.0 bit against the decided ~10 fJ/bit attojoule stack (comb laser, EO rings, receiverless, wide-slow).

## Ledger (C90, sims/round32_ledger.*), fJ/bit at 112G / 32G lanes
| Item | 112G | 32G |
|---|---|---|
| Laser: QD comb 30%, 5.5 dB path (R29, R31) | 5.91 | 5.91 |
| Ring trim, F1 (R30) | 0.02 | 0.06 |
| Ring modulator drive (10 fF, 0.5 V, driver x2) | 1.25 | 1.25 |
| Serialiser/deserialiser in 04A | 1.0 | 0.4 |
| Receiverless front end (photodiode to latch) | 0.4 | 0.4 |
| Forwarded clock + phase align | 0.5 | 0.3 |
| **Total** | **9.1** | **8.3** |

- The decided ~10 fJ/bit is reached with ~1-1.7 fJ/bit spare. Wide-slow lanes help because serialiser and clocking shrink.
- Rung watts at 32G lanes: battery 0.83 W (of ~1 W), docked 8.3 W (of ~10), Unleashed 67 W (of ~80).
- The laser is ~2/3 of every bit, so the path requirements (R31) and the comb's WPE (R29) set the budget. Every other line has 2x slack.

## Conditions (all from R29-R31, no new items)
QD-class comb >=30% on the sending tile; <=5.5 dB path incl. ~0.3 dB FOveros 2.0 couplers; F1 non-volatile trim; ring modulator <=~10 fF at 0.5 V swing; no full CDR (forwarded clock). Values are typical literature ranges (assumption).
Also: QD combs run without a TEC to high temperature, which the budget assumes (no cooler power counted).
