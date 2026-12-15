# Round 19: Atom Ultra 9 599HF "day in the life" energy budget (Dec 16)

Research only, not V2. Every item is proposed; Francis decides. Model: `day_model.py` → `day_model.out`. Labels: V1 = V1 page, R = earlier overnight round, A = my assumption, G = sourced, S = speculative.

## V1 inputs (SKU/P9-599HF, the foldable flagship)
- 18.5 Wh "representative phone pack". V1's runtime figures (Supersaver 0.05 W ≈ 370 h, Efficiency 0.3 W ≈ 61.7 h) **"do not model display or radio power"**, so this model adds them.
- On battery V1 lists only Supersaver and Efficiency. Balanced (6 W) and Performance (10 W) are listed as charger contexts. Gaming on battery below is my assumption of a skin-limited ~5 W (round 11). **Open question for Francis:** what does the 599HF run on battery while gaming?
- LPDDR6X-9800, 28 GB; Druid D390 (0.3-3 W); LPNPU 88 TOPS (<1.5 W); IPU 8.2 ingests sensors over "native USB-C / Thunderbolt"; Killer S1 has no GNSS; V1 Darkmont page: music playback ~0.4 W.

## Two days
| | Typical day | Heavy day |
|---|---|---|
| Hours | standby 17, light use 3.5, camera 0.4, LLM 0.6 (20k tokens), navigation 0.5, music 2 | standby 14.5, light 3.5, camera 0.75, gaming 1.5, LLM 1.0 (60k tokens), navigation 1.25, music 1.5 |
| V1 energy | **12.7 Wh (69 % of 18.5 Wh)** | **27.7 Wh (150 %)** |
| Biggest activity | light use 55 % | gaming 37 % |
| Display share (A: inner OLED 1.3 W, 2.0 W outdoors) | 54 % | 42 % |
| All proposals on | 11.4 Wh (−1.32 Wh, **−7.1 %**, ~39 min more screen-on) | 25.8 Wh (−1.92 Wh, **−10.4 %**, ~58 min) |
| Without XB6 (ordinary Bluetooth headphones) | −4.4 % | −8.4 % |

The heavy day does not finish on 18.5 Wh with or without the proposals: it needs ~26-28 Wh. That gap is gaming and the display, and nothing in the proposal list touches either of those much.

## Which proposals move battery life most
| Rank | Proposal | Typical day | Heavy day | Confidence |
|---|---|---|---|---|
| 1 | **H2** LPDDR6-PIM for on-device LLM decode | −0.19 Wh (−1.0 %) | **−0.56 Wh (−3.0 %)** | Vendor claim (Samsung ~70 % energy), JEDEC LPDDR6-PIM not yet dated. Per token 48.6 → 15.0 mJ (3B INT4, 4 pJ/bit assumed) |
| 2 | **CAM1** in-chassis camera ports (C-PHY) instead of USB4/TB-class sensor links | −0.22 Wh (−1.2 %) | −0.42 Wh (−2.3 %) | A: ~0.6 W for a USB4-class link at both ends vs ~0.04 W C-PHY at 15 Gbps |
| 3 | **XB6** Killer S1 → Klangkerne direct audio (LP cores stay gated) | −0.50 Wh (−2.7 %) | −0.38 Wh (−2.0 %) | S, and only with NewGen Wi-Fi headphones (wH105); zero with Bluetooth |
| 4 | **C10** event-sensor attention dimming (5 % of screen-on time) | −0.23 Wh (−1.2 %) | −0.23 Wh (−1.2 %) | S (behaviour assumption); sensor costs only 36 µW |
| 5 | **ST1b** decoder IP for asset decompression | ~0 | −0.15 Wh (−0.8 %) | R10 |
| 6 | **PH1+A2** standby floor 18.9 → 10.2 mW | −0.15 Wh (−0.8 %) | −0.13 Wh (−0.7 %) | R7. Small in a day; its real value is standby days (41 → 76) |
| 7 | AUD1, G1 | < 0.06 Wh each | | |
| cost | C10 sensor, OX3 gas sensor | +0.001 / +0.003 Wh | | G |

**Answer:** in a typical day the proposals buy back ~4-7 % (about 40 min of screen-on use). On a heavy day they buy back ~8-10 % (about an hour). The two that are grounded and SKU-wide are **H2** (when the LLM is used a lot) and **CAM1** (whenever the camera is on). XB6 and C10 can be as large but are speculative or depend on accessories.

## What this says about the gap list
1. **The display is half the day** (42-54 %). V1 already has Refresh On Demand below 1 Hz, so the remaining levers are the panel itself (not an Eventide tile) and C10-style attention dimming.
2. **Gaming on battery has no efficiency proposal of its own.** At the ~5 W skin limit, 1.5 h of gaming is ~10 Wh. Only ST1b touches it (−1.5 %). If Francis wants phone gaming on battery, the lever would be energy per frame on Druid (render scale plus the display-pipe scaler DSP3, or frame generation), not a new tile. I have not proposed one, to avoid re-proposing what the Druid V2 work may cover.
3. **On-device LLM energy is memory-bound on Atom.** There is no Kache on Atom, so C1 does not apply; H2 is the Atom route. At 60k tokens a day the LLM costs ~2.6 Wh (9 % of the heavy day).
4. **Standby is already small** (0.3 Wh/day). PH1 matters for days on the shelf, not for a day in the hand.

## Must come true
- Display and radio watts are assumptions (A). A 1.0 W or 1.6 W panel shifts the totals ±1 Wh but not the proposal ranking.
- CAM1's saving assumes V1's USB-C/TB sensor ingest runs a USB4-class PHY while recording (A). If V1 meant MIPI inside the chassis, CAM1 saves nothing in energy (it stays a bandwidth and latency item).
- H2 needs a JEDEC LPDDR6-PIM part and the ~70 % memory-energy cut Samsung claims (vendor figure).
