# Round 283: freshness pass, rank 14, D1 (content-adaptive refresh governor)

Research only. Last checked in r167 (LG 1-120 Hz panel-side detection already shipping), r241 (BOE Winning Display 1 Hz + Intel IIDT 2.0 per-region refresh; confidence 0.75 -> 0.8) and r258 (power-side policy on Francis's kept display-tile XeLL scheduler).

## Search (Dec 16 2026)
- "laptop OLED 1Hz variable refresh LTPO Windows dynamic refresh rate 2026 power saving" (standard).
- Newer result data: Tom's Hardware (2 Apr 2026): a Dell XPS 14 with LG's 1-120 Hz oxide LCD ran **43 h 3 min** of light web browsing at 150 nits (Hardware Canucks), against 14 h 30 min for a 15-inch M5 MacBook Air; 4K YouTube 20 h 21 min vs 14 h 2 min. The article does not say whether the OS, the driver or the panel picks the 1 Hz moments. LG says an OLED version follows in 2027 (Tom's Hardware, TechRadar). LG mass production of the panel: TechPowerUp, 23 Mar 2026.
- Nothing newer than Apr 2026 on per-layer or source-side hints.

## Effect
- No re-score (confidence 0.8, rank 14).
- The XPS 14 numbers show how much low refresh is worth on battery, which is D1's power case. D1's own part is unchanged: the 2DKR per-layer velocity hint to HWTD, so the panel drops rate exactly when content allows rather than by guessing. The panel-side 1 Hz itself is shipping and is not D1's claim.

Sources: https://www.tomshardware.com/laptops/1hz-laptop-display-reportedly-helps-deliver-outstanding-43-hour-battery-life-on-the-xps-14-during-web-browser-use-beats-the-m5-macbook-air-by-more-than-28-hours-in-the-same-test ; https://www.techpowerup.com/347627/lg-display-becomes-worlds-first-to-mass-produce-1-120-hz-laptop-panel ; https://www.tomshardware.com/laptops/lg-produces-the-worlds-first-mass-production-lcd-laptop-display-capable-of-1-hz-to-save-power-oled-version-arriving-in-2027
