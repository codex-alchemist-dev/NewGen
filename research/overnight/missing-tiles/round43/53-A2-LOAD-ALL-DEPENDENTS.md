# Round 43: A2 sized for all four items that depend on it

Research only, not V2. Everything is **proposed**; Francis decides. Script: `a2_load.py` / `.out`. Per-operation energies are assumptions (A).
Round 42 found that A2 (sensor front end + batching into V1's GNA, extends V1 LP Island) unblocks four items: G1, A7 (with tile-tech R5-3), PH3+TH3 and TH4. This round checks that one A2 carries all four at once.

## A2's own load, by use case
| Use case | A2 + what it feeds | Share of PH1's ~10 mW | Share of V1 Supersaver 0.05 W |
|---|---|---|---|
| Phone standby: IMU 50 Hz batched, 8 skin sensors at 1 Hz, GNSS off | **0.05 mW** | 0.5 % | 0.1 % |
| Navigation: G1 at 10 % duty + IMU 100 Hz dead reckoning | 1.56 mW (G1's radio is 1.5 of it) | 15.6 % | 3.1 % |
| XR / head-tracked audio: IMU at 2 kHz, fused, for A7 and tile-tech R5-3 | 0.32 mW (hub wakes are most of it) | 3.2 % | 0.65 % |
| Laptop fan masking (TH4): mic into V1 GNA's acoustic context, + skin | 1.1 mW (GNA's own <1 mW standby figure is most of it) | n/a (laptop) | n/a |

Only the first row is a standby state; the other rows use the same yardsticks for scale.

## What it shows
- **One A2 carries all four.** The dependents add firmware and a FIFO, not silicon. Area stays at the round 1 card's 0.75 mm² on 06E (A).
- **A2 itself is never the big line.** In navigation the cost is G1's radio; in fan masking it is V1's GNA. A2's own share is tens of µW.
- **The case for A2 gets stronger with the dependents.** Without it:
  - standby sensing on an LPE core costs 9-18 mW (deep/ATOM-PHONE-GAP), roughly the whole PH1 budget;
  - a 2 kHz IMU on an LPE core can't sleep between 0.5 ms samples, so it costs at least V1's 0.18 W Darkmont minimum. That is ~555× A2's 0.32 mW.
- **Design note for A7 / R5-3 (A).** At 2 kHz, waking the hub on every 8th sample (250 wakes/s) is ~0.25 mW of the 0.32 mW. If A7's pose predictor can take 4 ms batches, wakes halve. Tile-tech R5-3 wants 32-sample audio sub-blocks (~0.67 ms at 48 kHz), so it needs fresh IMU data on every sub-block. The fix is for Klangkerne to read A2's FIFO directly over the fabric, with no hub wake at all (A).

## Net effect
- No status changes. A2 stays E, and its value case now counts its dependents (round 42).
- One small design note for A7 / R5-3: Klangkerne reads A2's FIFO directly.
