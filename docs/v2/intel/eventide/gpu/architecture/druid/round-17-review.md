# Druid V2 round 17: review pass (Dec 18 2026, all proposed)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


Script: `round17/round17.py`, output `round17/results.txt`. Tags in the script: [C] carried, [A] assumed, [S] sourced. Every item is a pitch; Francis decides.

## 1. Frame generation at or under native latency: D26 Just-in-time generation (proposed)

**The problem.** Rounds 7–8 counted the generated frames *before* the next real frame: Cyberpunk at 22 W with XeSS Quality is 10.7 ms native, 12.0 / 13.3 / 14.6 ms at ×2 / ×3 / ×4 extrapolation.

**Three schemes checked.**

| Scheme | Reaches ≤ 10.7 ms? | Why |
|---|---|---|
| Late-warp from real input (display tile, already kept) | Camera only | Every generated frame is warped from the newest mouse/stick sample: camera turn ~0.7 ms in every mode. Game state (shots, hits) still waits for a real frame. |
| Predict the real frame (extrapolate game state) | No | The GPU cannot know the next game state; extrapolated frames already are predictions, and they cannot show a click that has not been simulated. |
| **Reflex-style pacing: D26 Just-in-time generation** | **Yes, when generation fits in the CPU frame** | XeLL starts the next CPU frame when the GPU will be free. D26 schedules the (N−1) generated frames *inside* that CPU frame, so the real frame's GPU start is unchanged. |

**D26 rule.** Generation is latency-neutral when (N − 1) × 1.30 ms ≤ CPU frame time. The driver and HWTD pick N max = 1 + floor(CPU ms / 1.30) per title, from the frame timestamps they already have.

| Title class (CPU frame) | ×2 | ×3 | ×4 | With D19 band racing (×4) |
|---|---|---|---|---|
| Cyberpunk-class (4.0 ms) | 10.7 ms (+0.0) | 10.7 (+0.0) | **10.7 (+0.0)** | **8.5 ms** |
| Mid CPU (2.5 ms, assumed) | 9.2 (+0.0) | 9.3 (+0.1) | 10.6 (+1.4) | 8.4 |
| Esports (1.2 ms, assumed) | 8.0 (+0.1) | 9.3 (+1.4) | 10.6 (+2.7) | 8.4 |

(Serial basis for comparison, Cyberpunk-class: 12.0 / 13.3 / 14.6 ms.)

**Proposed default (replaces round 16's).**
- Frame generation is **on, latency-neutral**: the D26 rule caps N so it adds no game-state latency. Cyberpunk-class titles get ×4 at native latency.
- **Off for latency-sensitive play** (esports titles and the esports mode), where the CPU frame is too short to hide even one generated frame. Native there is already 2.75–3.6 ms.
- Any higher N is the user's choice, shown with its added latency.

**Precedent.** NVIDIA Reflex and Intel XeLL already start the CPU frame just in time; D26 only places the generation work in that slack. Generated frames run on XMX4E (1.3 ms each) and need no ISA change.
**Must come true.** The driver's per-title CPU-time estimate is within ~0.3 ms; a mis-estimate adds at most the overshoot to one frame, never a queued frame.

## 2. Cold wake ≤ 5 µs: D27 Retained hot slice + D28 Run-on-cold (proposed)

**The problem.** Round 15's full-cut wake is 17 µs for an AAA title, and 98% of it is refilling 16 MB of L2 from Kache before the first frame starts.

- **D27 Retained hot slice.** When Druid is fully cut, keep **2 MB** of L2 in retention instead of parking it: the hottest lines, chosen from D23's hot-set table. This also follows Francis's "power cutting stuff like memory is bad". Cost: ~0.1 mW per MB at 85 °C (from deep-cut's 1.7 mW for 16 MB), so the full cut is **~0.25 mW** for its first ~25 ms (see slice policy below).
- **D28 Run-on-cold.** Cores start as soon as they can run (0.40 µs: rail 49 ns + HWTD 50 ns + NV restore 5 ns + D24 clock 0.1 µs + shader warm 0.2 µs). The rest of L2 streams back from Kache in the background, in hot-set order. A miss before its line lands goes to Kache (~100 ns extra) and is hidden by the threads in flight.
- **Prefetch during the rail ramp.** The L2 island ramps first and the refill engine runs on the fabric clock, so streaming starts during HWTD sequencing. This saves ~0.2 µs; D28 already takes the refill off the critical path.

| First frame | Round 15 (D23–D25) | D27 + D28 |
|---|---|---|
| WebGL canvas (1 MB) | 1.45 µs | **0.40 µs** (fits in the slice) |
| Light game (4 MB) | 4.60 µs | **0.49 µs** |
| AAA (16 MB) | 17.2 µs | **~2.6 µs** (0.40 + ~2.2 µs of early-miss stall) |

**Assumptions [A].** The first microseconds of a frame touch lines 10× faster than the frame average. Druid keeps 256 misses in flight. A Kache miss costs 100 ns more than an L2 hit. The background stream lands the remaining 14 MB in 14.7 µs at 1 TB/s.
**Must come true.** Kache holds the parked lines (as before). L2 tags and the hot-set table survive the cut (GPU Blink). Retention works on the 06E assist cell at 0.2 V.
**Slice policy.** Refilling 2 MB from Kache costs ~5 µJ, and the slice costs 0.2 mW, so HWTD parks the slice after **~25 ms** of cut. Long idle returns to **~0.05 mW** (the static-canvas figure stands). An AAA wake after a long cut, with D28 alone, is **~3.2 µs**, still under 5 µs.
**Break-even.** Unchanged in direction: a full cut still wins after a few ms; D27 adds 0.2 mW to the cut state and removes most of the refill energy for the first frame.

## 3. The conservative line: a derived figure, and what lifts it to 4.0×

**What 3.4× was.** It is round 2's chain (×1.06 regulators, 30% leakage, an Inversa-library factor), which round 3 superseded. It had no current derivation.

**A derived conservative line.** I take each step of the 4.03× chain at the low end of its own uncertainty: **3.05×**.

| Step | Lead | Low | What proves the lead value | Lift | Running |
|---|---|---|---|---|---|
| (low case) | | | | | **3.05×** |
| D10 wide and slow | ×1.855 | ×1.72 | 06E alpha-power fit holds at 0.26 V (Vt 0.12 V) | ×1.078 | 3.29× |
| Leakage, +43% area | ×0.914 | ×0.88 | leakage share ≤ 10% hot (bottom-up 0.9%) | ×1.039 | 3.42× |
| D1 16 MB L2 | ×1.08 | ×1.04 | L2 hit-rate trace, 3 titles | ×1.038 | 3.55× |
| 06E micro-voltage | ×1.12 | ×1.08 | 06E Vmin Ladder silicon point at 0.25 V | ×1.037 | 3.68× |
| RT compression in Kache | ×1.03 | ×1.00 | Kache RT trace | ×1.030 | 3.79× |
| D17 + D18 | ×1.07 | ×1.04 | RF-cache hit rate on Xe4E traces | ×1.029 | 3.90× |
| D14 Stacked Islands | ×1.086 | ×1.06 | stack balance under real titles (88% → 92.3%) | ×1.025 | 3.99× |
| D2 lane groups | ×1.01 | ×1.00 | lane trace (already measured) | ×1.010 | **4.03×** |

The first two proofs (D10's voltage fit and the leakage share) take the line from 3.05× to 3.42×, so they are what the old 3.4× stood for.

**Levers outside the chain** (they raise both lines): the resonant clock-mesh reserve ×1.05, D11 VRS tier 2 in titles that use it ×1.05, and D12 cross-draw wave packing ×1.02. Together ×1.125, giving **3.43× conservative** and **4.54× lead**.

**Proposed.** Keep the ~4.0× lead and ~3.4× conservative, now with a basis: the low-case chain of 3.05× plus the uncounted levers, or the low case plus the D10 and leakage proofs. Each proof is a model run or trace, not new hardware.
