# Round 20: Atom at 3 W, D390 vs D360, and LPDDR6X (answers to the round 19 challenges)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


Script: `round20/round20.py`, output `round20/results.txt`. Same 06E alpha-power fit and constants as round 13 (D390 V2 22 W anchor, 0.20 V floor = 1.05 GHz, 10% planning leakage) and round 18's DRAM traffic (2.05 GB per Cyberpunk-class frame, Atom has no Kache). New assumption [A]: Druid can use 80% of the LPDDR6X bus. All figures are estimates and proposals.

**The headline finding.** Round 19 treated Atom's 3 W frame as power-bound with a 14.8–18.5 ms render. That is wrong. On LPDDR6X the frame is **memory-bound**. A floor sprint would need 111–138 GB/s against a usable 47–50 GB/s. Fixing this adds **D30, bandwidth-matched width**, and the Atom 3 W figure becomes **21.8–22.1 fps** (was 22.7).

## (a) Does the wider die win at 3 W? Operating points

| | D390 (20 cores) | D360 (16 cores) |
|---|---|---|
| V/f point at 3 W | 0.20 V / 1.05 GHz, floor-then-cut, duty 34% | 0.20 V / 1.05 GHz, floor-then-cut, duty 42% |
| Floor knee (all cores at the floor) | 8.9 W | 7.1 W |
| Compute-only render time | 14.8 ms | 18.5 ms |
| Cut residual per frame | 108 µJ | 76 µJ (of 132 mJ) |

- The wider die can only win by running at a lower V/f point than the narrower one. Below its knee it cannot: neither die goes under the 0.20 V floor (06E's SRAM assist cell is specified there). Both run the same point, so the energy per operation is identical: 424 mW per GHz per core, of which 19% is leakage.
- The extra cores' leakage is paid only while they run. Four more cores finish the frame sooner, so leakage per frame is the same.
- **Payoff budget.** D390 beats D360 by +0.1% at 5–7 W. The gap opens at D360's knee: +2.3% at 7.5 W, +5.1% at 8 W, +10% at 9 W, +12% at 15 W and +14% at 22 W. The wide die pays above ~7.5 W of GPU power. Atom's Druid limit is ~3 W.

## (b) What sets the 3 W frame: power, render or memory?

Memory sets it. Traffic per frame is 2.05 GB, so:

| | Needed during the sprint | Usable LPDDR6X (80%) |
|---|---|---|
| D390, all cores at the floor for 14.8 ms | 138 GB/s | 47.0 (9800) / 49.9 (10400) GB/s |
| D360, all cores at the floor for 18.5 ms | 111 GB/s | same |

- The memory cap on frame rate is **23.0 fps** (9800) or **24.4 fps** (10400). The power cap at 3 W is 22.7 fps. They nearly coincide, so the render takes the **whole frame (41–44 ms)** whichever die is used.
- Naive floor-then-cut at full width leaves the cores stalled for two-thirds of the render. They are clock-gated but still leak 84 mW each, which costs a third of the budget:
  - D390 drops to **16.5–16.9 fps**.
  - D360 drops to **18.0–18.4 fps**.
  - The narrower die does better here.

**D30 Bandwidth-matched width (proposed).** HWTD already reads the DRAM-traffic counters (V1 telemetry). On families without Kache it sets the active core count, in D14 sets of 4, to the fewest cores whose floor rate just fills the usable bus. Compute and memory balance at about 7 cores, so it picks 8.

| Atom 3 W, Cyberpunk-class | fps | Render | GPU W |
|---|---|---|---|
| D30, 8 cores, LPDDR6X-9800 | **21.8** | 43.5 ms | 3.00 |
| D30, 8 cores, LPDDR6X-10400 | **22.1** | 41.0 ms | 3.00 |
| 12 cores | 19.7–20.0 | 41–43.5 ms | 3.00 |
| 4 cores | 13.5 | 74 ms (compute-bound) | 1.82 |

- With D30, **both dies run the same 8 cores**. For a heavy title at 3 W on Atom, die width makes no difference to fps, energy or latency.
- This does not break the Lunar rule. The frame is already memory-paced, so adding cores cannot shorten it.

## (c) Do the PPW figures move?

- **The 4.03× lead, the 3.05× derived low case and 3.43× with uncounted levers do not move.** They are at 22 W on ZAM and Kache families (Core, Core Ultra, Xeon), where Druid's allocation is 256/400 GB/s.
- **Atom's own figure** at 3 W falls from 22.7 to 21.8–22.1 fps, −3 to −4%. Against V1 (13.7 fps at 3 W, same floor and gating) that is **1.59–1.61×**, down from 1.66×. This is an upper bound: V1 was not given a memory cap, and V1 moves more bytes per frame, so on the same bus it would be capped too.
- The phone battery figure (5.5–10.2 h, casual 3D at 60 fps) does not move. Those loads need at most 18 GB/s, 31% of the bus.
- The A3 low end (D310 at 1–2 W, 7.5–15 fps) does not move: it needs 15–31 GB/s.

## (d) Is LPDDR6X enough for D390?

For heavy titles, no. LPDDR6X caps Druid long before the die does.

- D390 at its 8.9 W knee would need 138 GB/s.
- Cyberpunk-class at 30 fps needs 61 GB/s average, more than the whole 58.8 GB/s bus.
- What fits:

| Load on Atom | 30 fps | 60 fps |
|---|---|---|
| Browser WebGL | 0.6 GB/s (1%) | 1.2 (2%) |
| Light 3D | 1.8 (3%) | 3.7 (6%) |
| Mobile-class 3D | 4.9 (8%) | 9.8 (17%) |
| Older AAA at low | 9.2 (16%) | 18.4 (31%) |
| Cyberpunk Ultra | 61 (104%) | 123 (209%) |

Any floor sprint on LPDDR6X is memory-paced, because traffic scales with work. So on Atom the render time is set by the bus for every load, and die width buys nothing in fps or latency. A bigger Druid class on Atom Ultra pays only through what cuts bytes per frame: more L2 (D1, D29), compression (D4) and lower-traffic rendering. It does not pay through cores.

## Changes
- Round 19's "same 22.7 fps; 18.5 vs 14.8 ms render" is replaced by the figures above. The Atom 500 top-die default (D360, with D390 on Atom Ultra only) stands, and the case for it is now stronger: the extra cores cannot be fed.
- New proposal D30 (bandwidth-matched width on non-Kache families) goes on the open-decisions list.
