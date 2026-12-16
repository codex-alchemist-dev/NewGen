# Round 167: D1 second pass (content-adaptive refresh governor)

> **Update (round 220):** Third pass: Intel IIDT 2.0 + BOE run different refresh rates on different panel regions. Per-region policy has an Intel precedent; only the 2DKR pre-composition hint stays S. Confidence 0.75 -> 0.8, rank 16 -> 14 (round220/241).

Research only; everything here is proposed. Francis decides. D1 is rank 16 (value 2.00, confidence 0.75, status E). It extends V1 Refresh On Demand and the Thread Director display coordination. Its first audit was r112 (round112/117), which grounded the policy on Windows DRR, Android `setFrameRate()` and ProMotion and raised confidence from 0.7 to 0.75. I re-checked numbers across r24, r36, r52 (render side) and r112. Druid is context only. Puretone is untouched, because D1 changes timing, never colour.

## V1 check (first)
- r112's grep stands:
  - Thread Director ROD "drops below the industry's 1Hz floor — to zero" when nothing changes.
  - The Display tile has "Full Adaptive Sync … No upper refresh cap" and a per-display VRR curve.
- V1 covers *static* content (ROD) and VRR as a capability. It names no policy for slowly changing content. D1 stays that policy. Not a re-proposal.

## A/S numbers still open
| # | Number | Label after r112 | Status |
|---|---|---|---|
| 4 | 2DKR exposes per-layer velocity/cadence to HWTD | S | Kept (NewGen step) |
| 5 | 30-48 Hz is smooth enough for typing/token streaming | A | Kept; range check below |
| 6 | **Saving size ("up to 22 %", vendor max)** | A | **Weakest: checked this round** |

## Weakest number: how big the saving is (2026 shipping evidence)
- **Content-adaptive 1-120 Hz laptop panels shipped in 2026.**
  - LG Display mass-produces a 1-120 Hz oxide-TFT LCD. It "detects when screen content changes" and drops to 1 Hz when the image is static (Tom's Hardware, 23 Mar 2026; first shown in Dell XPS at CES 2026).
  - LG claims **48 % greater battery efficiency** vs unnamed "existing solutions". An OLED version follows in 2027.
  - Dell's OLED options run **20-120 Hz**.
- **System result:**

| Test | XPS 14 2026 (1-120 Hz LCD, 70 Wh, 150 nits) | 15-inch M5 MacBook Air |
|---|---|---|
| Light Chrome browsing (Hardware Canucks) | 43 h 03 m, ≈1.6 W average system draw | 14 h 30 m |
| 4K YouTube | 20 h 21 m | 14 h 02 m |

- **What this means for D1:**
  1. **The biggest share of LG's 48 % is static-content 1 Hz.** In NewGen that share is already V1's ROD, not D1. D1's own slice is the *slowly changing* middle (typing, streamed tokens, windowed video). That slice stays A. r112's "up to 22 %" is not raised.
  2. **The magnitude is now grounded at the system level.** In light use the display is a large share of a ~1.6 W system budget, so any honest fraction of panel power is worth hours on battery. **#6 becomes G-context / A-split.**
  3. **The competing route is panel-side detection.** LG's panel works out content change from the frames themselves, *after* they arrive. D1's 2DKR hint knows layer velocity and video cadence *before* composition. That lets it lock to 24/25/30 cadence multiples and pre-step on input without waiting a frame. This lead time is D1's real differentiator now, and it is the S part (#4).
  4. **Range check for #5:** the OLED floor is 20 Hz and the LCD floor is 1 Hz, so a 30-48 Hz band sits inside both. Sub-20 Hz steps need an oxide (IGZO/LTPO) backplane, and D1 should not assume one.
- **Proposed rule:** D1 and panel-side detection should cooperate. The panel handles static content down to 1 Hz (with V1 ROD going to 0). D1 sends cadence and velocity hints over the eDP/iDP side channel so the panel never guesses on moving content.
- Trade-off up front: the hint path needs panel-vendor support (a TCON input). Without it, D1 falls back to stepping the VRR rate from the source side, which still works within the panel's VRR range.

## Verdict
- Confidence stays at 0.75, value at 2.00, rank at 16. #6 is now grounded at system scale, D1's own slice is still A, and the differentiator is sharpened to pre-composition lead time. The panel-cooperation rule is added.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Tom's Hardware, LG mass-production 1 Hz LCD (23 Mar 2026): https://www.tomshardware.com/laptops/lg-produces-the-worlds-first-mass-production-lcd-laptop-display-capable-of-1-hz-to-save-power-oled-version-arriving-in-2027 (fetched).
- Tom's Hardware, XPS 14 43 h browsing: https://www.tomshardware.com/laptops/1hz-laptop-display-reportedly-helps-deliver-outstanding-43-hour-battery-life-on-the-xps-14-during-web-browser-use-beats-the-m5-macbook-air-by-more-than-28-hours-in-the-same-test (fetched; Hardware Canucks figures).
- Microsoft DRR and Android frame-rate guide (via r112).
