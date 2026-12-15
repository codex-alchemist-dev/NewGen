# Round 27: one energy-lever map per product (rounds 19-26 combined)

Research only, not V2. Everything is **proposed**; Francis decides. Model: `lever_map.py` / `.out`.

## Lever groups
- **SoC + memory:** the non-display proposals from rounds 19-22, for example H2, PH1-Z(a), CAM1, XB6, C1, C5 and H1.
- **Display:** D1-D4 from round 24, plus C10. These are scaled to panel watts, as in round 25.
- **Radio:** R1-R3 from round 26.

The groups act on separate energy terms, so they are summed to first order. Overlaps are small: R1 and H2 both touch background wakes on the phone, and D3 and D2 both cut layer reads, which round 24 already netted.

## Map (Wh per day saved, share of the total in brackets)

| Day | V1 Wh | SoC+memory | Display | Radio | All | Pack % V1 -> all | All, low / high panel W |
|---|---|---|---|---|---|---|---|
| Phone typical (18.5 Wh) | 12.7 | 1.09 (41 %) | 1.08 (41 %) | 0.47 (18 %) | **2.64** | 69 % -> **54 %** | 47 % / 66 % |
| Phone heavy | 27.7 | 1.69 (47 %) | 1.40 (39 %) | 0.54 (15 %) | **3.63** | 150 % -> **130 %** | 117 % / 151 % |
| 594H work day (70 Wh) | 62.7 | 6.55 (57 %) | 4.22 (37 %) | 0.75 (7 %) | **11.5** | 90 % -> **73 %** | 62 % / 90 % |
| 594H heavy day | 87.6 | 7.65 (56 %) | 5.18 (38 %) | 0.88 (6 %) | **13.7** | 125 % -> **106 %** | 92 % / 126 % |
| X9 battery day (70 Wh) | 93.2 | 19.0 (79 %) | 4.44 (18 %) | 0.57 (2 %) | **24.0** | 133 % -> **99 %** | 90 % / 116 % |
| X7 docked (wall) | 6.54 kWh | C1 + C5 −1.81 kWh | <1 % | <1 % | −35.8 % | n/a | n/a |

## What the map says
1. **The X9 battery day just fits with everything on** (133 % -> 99 % of the 70 Wh pack). Most of that comes from sleep refresh, PH1-Z(a). It only holds while the panel stays at or under about 4 W; at 6 W it is 116 %.
2. **The 594H heavy day comes within 6 % of fitting** (106 %). With a 2 W panel it fits (92 %).
3. **The phone heavy day never fits** (117-151 %). Even the best case needs another ~3 Wh, which points at gaming energy. That is still question 14 for Francis.
4. **Which lever leads depends on the product:**
   - On the phone, the SoC+memory and display levers are tied (41 % each), with radio a real third (18 %).
   - On the laptops, SoC+memory leads at 56-57 %.
   - On the X9, SoC+memory is 79 % of the savings, almost all of it sleep refresh.
   - On the X7 workstation, it is all memory bandwidth (C1 + C5).
5. **The one input that moves the most verdicts is the panel watts per SKU.** V1 doesn't give them, and they swing the X9 and 594H heavy verdicts both ways.

## Caveats
- Every panel and radio watt is my assumption (A). Speculative items (D4, C10, XB6) are included in the totals.
- Without the speculative items, the totals fall by about 1.1 Wh on the phone typical day (D4, C10, XB6), 2.9-3.6 Wh on the 594H and 3.1 Wh on the X9. The X9 then lands at about 103 %.
