# Round 102: A2 assumption audit (sensor front end into GNA)

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

A2 (rounds 1, 3, 7, 12; hub item in round 42) is the sensor I/O and batching front end that feeds GNA. It also takes skin, hinge and free-fall inputs. It unblocks G1, A7, PH3+TH3 and TH4.

**Scope and duplicate check:**
- V1 has GNA ("microwatt-class... sensor streams"), LPE "ambient sensor processing" and an LPNPU that "never sleeps". No block owns raw sensor I/O and batching (round 5).
- Tile-tech R5-3 (Audio Late-Latch) shares A2's kHz IMU feed but does a different job.
- R15-1 (event-driven root director) is the wake path A2 signals into.
- R18-1 (VAD-gated mics) is the audio counterpart.
- Tile-tech already checked these as consistent (their R18 cross-check). No duplicate.

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | Hub runs at ~0.1-0.5 mW continuous (deep/ATOM-PHONE-GAP; 0.5 mW in r7's 19 mW standby budget) | A, **lower end optimistic for full fusion** | Bosch BHI260AB, a discrete hub with a 32-bit MCU at 1.8 V: **1.0 mA (~1.8 mW) for IMU fusion at 100 Hz**, 1.2 mA at 800 Hz, 8 µA standby | No. A discrete part on an older node does full fusion at ~1.8 mW; integrated on 06E always-on logic it is plausibly ~0.2-0.5 mW (A). Batching-only modes (FIFO fill, no fusion) sit near the standby end. Proposed: quote A2 as **~0.05-0.5 mW batching, ≤~2 mW with continuous fusion** |
| 2 | The alternative is waking LPE: 9-18 mW at 50-200 Hz (V1 Darkmont 0.18 W minimum per core) | G (V1) + A (burst length) | V1 Darkmont page | No. Even at the discrete part's 1.8 mW, A2 is 5-10× cheaper than LPE wakes |
| 3 | Standby gain on a 5,000 mAh Atom phone: +20-54 % (r3) | A | It used V1's 0.05 W Supersaver floor as the baseline draw (caveat already stated) | No new change; the caveat stands |
| 4 | FIFO and batching sizes | A | Not stated in V1. The Bosch page gives no FIFO size either | No. Proposed: size the FIFO for ≥1 s of a 1 kHz IMU plus G1 fixes, ~16-32 KB (A) |
| 5 | Wake latency into GNA / R15-1 | A + tile-tech | R15-1 gives <2 ns director wake. The sensor side is bound by sample periods (ms) | No |
| 6 | Area ~0.1-0.3 mm² (r1) | A | No public hub die area | No |

## Verdict
A2 holds. The one correction is its power for continuous fusion. That should be quoted as up to ~2 mW, grounded on a shipping discrete hub, alongside the ~0.05-0.5 mW batching figure. It is still 5-10× below LPE wakes, and it still fits the 0.05 W Supersaver floor at ≤4 %. **Confidence stays 0.9; no re-rank.** A2 stays the hub item (round 42).

## Edits
- Update note on deep/ATOM-PHONE-GAP.md. SOURCES entry, appendix, README.

> **Update (round 161):** #1 grounded tighter: ST ISPU 6-axis fusion 226 µA (~0.41 mW), event detectors 4-27 µA. Quote A2 as ~10-50 µW batching/events, ≤~0.4 mW fusion; 2 mW is the pessimistic discrete bound. Proposed: accept smart-sensor events as well as raw streams. See round161/166.
