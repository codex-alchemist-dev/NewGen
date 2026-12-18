# Druid V2 round 14: a WebGL canvas inside a 2D Kanvas desktop (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


Script: `round14/round14.py`, output `round14/results.txt`. This uses the same model as round 13: all 20 cores at the 0.20 V floor (8.85 W), 40 mW of uncore while awake, D15 cut-and-wake 0.5 µJ, shader warm 39 nJ per core (round 3 §5b), and residuals of 3.7 mW (warm) and 1.7 mW (deep) at 85 °C. Assumed: WebGL work per full 1080p frame is 1% of a Cyberpunk Ultra frame, scaled by canvas area. These are estimates.

## What V1 already does (not new)
The 2D Kanvas page routes "DirectComposition / DWM → 2DKR (all desktop compositing)" and "Direct3D 11/12 → Arc Xe5 / Xe4E (3D rendering)". The split happens "at the API layer, before command buffer submission, with zero latency overhead". A browser's WebGL canvas therefore already goes to Druid as its own surface, and 2DKR composes it into the desktop on one of its "16 hardware layers". The desktop never moves to Druid. This round sizes Druid's side of that case under V2's cuts.

## 1. One animated canvas, warm-cut between frames (D16 floor-then-cut, per canvas frame)
| Canvas | 60 Hz | 120 Hz | Render time | Wake + warm share of frame energy |
|---|---|---|---|---|
| 640×360 animated ad or widget | **12.6 mW** | 21.4 mW | 16 µs | 0.6% |
| 1280×720 map or browser game | **38.9 mW** | 74.1 mW | 66 µs | 0.2% |
| 1920×1080 full-window WebGL | **82.8 mW** | 161.8 mW | 148 µs | 0.1% |

- An animated 640×360 canvas at 60 Hz costs Druid about **a quarter of V1's "Standby draw <50mW"**.
- Waking Druid for every canvas frame costs under 1% of the frame's energy. Per-frame race-to-floor plus cut is the right policy even for a tiny canvas.
- Render times of 16–148 µs sit far inside 2DKR's "<0.3ms Frame Latency". Wake (~104 ns) is inside V1 TD's 100–500 ns path swap, so this adds no latency.

## 2. D22. Vsync pre-wake (proposed)
- **What.** Between periodic canvas frames, HWTD uses deep-cut, with the PLL also off, instead of warm-cut. The display tile knows the next vsync, and a browser's `requestAnimationFrame` fires on it. HWTD starts the ~1.5 µs fast PLL lock about 2 µs before that vsync, so the clock is ready when the commands arrive.
- **Figures.** Druid power drops by 2.0 mW: −16% on the small canvas, −5% at 720p and −2% at full window. Pre-wake energy is ~4 nJ per frame. Added latency is 0.
- **Where it applies.** It applies only when the frame cadence is periodic and tied to vsync. Otherwise HWTD stays on warm-cut, which is round 3's default.
- **V1 check.** V1 TD pre-scales Druid DVFS from the last frame ("Druid DVFS is pre-scaled before the next command buffer arrives"). D22 extends the same predictive idea to the cut state's PLL, so it builds on V1 behaviour rather than replacing it.
- **Precedent.** Vsync-aligned wake-up in mobile SoCs (display-driven GPU DVFS in phones). Fast-lock PLLs.

## 3. Static or slow canvases (restated after coordinator review)
For a 1280×720 canvas, by redraws per second:

| Redraws per second | 60 | 10 | 1 | 0 |
|---|---|---|---|---|
| Druid power | 36.9 mW | 7.6 mW | **0.80 mW** | **~0.05 mW** |
| State between redraws | deep-cut, L2 retained | deep-cut, L2 retained | full cut, L2 dropped | full cut, L2 dropped |

- **With no 3D work, Druid is fully cut** (Francis: "no 3d? Only the 2dkr actually needs to run"). The finished canvas surface lives on 2DKR's overlay layer, so Druid holds nothing anyone needs. What is left is power-switch leakage, ~0.05 mW (assumed). HWTD's sensing is shared telemetry, not Druid's.
- **What the old 1.7 mW was.** It was the deep-cut residual: sensors and isolation ~1 mW plus L2 retention 0.7 mW. That is the right state for short gaps. For a static page it is wrong, because the gap exceeds round 3's L2 break-even of ~0.24 s hot. Past that point HWTD drops the L2 and cuts fully.
- **Cold-wake cost, paid on the next redraw:** rail recharge and state 0.5 µJ, shader warm, a 1.6 µs PLL lock, and an L2 refill from ZAM of 0.16 mJ and up to ~75 µs. At 1 redraw per second that gives the 0.80 mW above.
- **Latency.** The first redraw after a long idle takes up to ~0.14 ms (66 µs render plus up to 75 µs refill), still inside 2DKR's "<0.3ms Frame Latency". This is round 3's existing L2 rule, not a new cost. Gaps under ~0.24 s keep the L2 and see no refill.

## 4. Not proposed
Moving desktop composition onto Druid whenever a canvas is visible would contradict V1's DWM → 2DKR routing.
