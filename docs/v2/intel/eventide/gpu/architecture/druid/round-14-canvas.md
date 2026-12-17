# Druid V2 round 14: a WebGL canvas inside a 2D Kanvas desktop (proposed, awaiting Francis)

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

## 3. Static or slow canvases
For a 1280×720 canvas, by redraws per second:

| Redraws per second | 60 | 10 | 1 | 0 |
|---|---|---|---|---|
| Druid power | 36.9 mW | 7.6 mW | 2.3 mW | 1.7 mW |

Pages that redraw only on change cost almost nothing. 2DKR keeps the last canvas surface on its overlay layer, and Druid stays deep-cut. After about 0.24 s hot, HWTD's L2 rule (round 3 §5) may drop the L2 retention as well. That removes 0.7 mW, at a 0.16 mJ refill on the next redraw.

## 4. Not proposed
Moving desktop composition onto Druid whenever a canvas is visible would contradict V1's DWM → 2DKR routing.
