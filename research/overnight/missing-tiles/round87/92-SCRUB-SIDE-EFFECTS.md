# Round 87: side effects of round 86's refresh + correcting scrub

Proposed research, not decided. Francis decides. A = assumption. Script: scrub_side.py/.out.

## 1. Scrub traffic vs Kache bandwidth
The in-array refresh stays inside each tier's row periphery and uses no data path. Only the correcting scrub crosses the line ECC engine.
- 12 GB every 3 s, including check bits: **4.5 GB/s**. That is 0.013 % of the ~35 TB/s X9 Kache estimate (v1-hub-tiles/KACHE-BANDWIDTH.md, read only). At an assumed quarter of that bandwidth on U9/i500 it is 0.06 %, and at an eighth on C9 it is 0.11 %.
- **No collision with game traffic.** Proposed anyway: patrol-scrub style idle-slot scheduling per slice, with a deadline so a busy slice still finishes inside its period. This is standard server memory practice.

## 2. Supersaver wake cost
- Proposed: the scrubber is an autonomous engine in the Kache controller's always-on slice, like DRAM self-refresh plus a patrol scrubber. It is power-gated between bursts. It wakes **nothing else**: no HWTD director cores, LP Island or CPU.
- A: scrubber + ECC engine 30 mW while active, 100 GB/s local, 10 µJ per power-up.
- 1 GB live: an 11 ms burst every 3 s, **0.12 mW**, against 4.2 mW of refresh. 12 GB live: 135 ms bursts, 1.35 mW, against 50 mW. That is ~3 % on top. Round 86's 50 mW already counts the scrub's data-path energy.
- **Watch item:** if the scrubber is left powered and leaks 2-5 mW (A), that alone equals 0.5-1.2 GB of live refresh. Gating it between bursts is part of the rule.

## 3. Smaller SKUs (V1 L4 IGZO size, round 86 central and range)
| SKU | IGZO | Refresh + scrub | Share of Efficiency |
|---|---|---|---|
| C9-594H (1.7 W) | 3 GB | 12.6 mW (5.2-45) | 0.74 % (0.3-2.6 %) |
| U9-594H (2.5 W) | 4 GB | 16.8 mW (7-60) | 0.67 % (0.3-2.4 %) |
| I9-594HX (1.8 W) | 4 GB | 16.8 mW (7-60) | 0.93 % (0.4-3.3 %) |

At V1's own L4 sizes, every family stays under ~1 % central and under ~3.3 % worst case. The 12 GB V2 room figures (2-2.8 % central) are the upper case.

## Edits
- Q17c gains one sentence: the scrubber is autonomous, power-gated and wakes no other tile.
- No HANDOFF or brief change: the numbers stand. Ranking unchanged.

> **Update (round 91):** the "2-2.8 % central" figure is the ~60 °C case (round 88). At idle temperatures 12 GB is ~0.5 % of 594H Efficiency.
