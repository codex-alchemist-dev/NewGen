# Round 25: how much the day budgets depend on the assumed panel watts

Research only, not V2. Model: `panel_sensitivity.py` / `.out` (imports round 24's model).
V1 runtimes "do not model display or radio power", so every panel watt in rounds 19-24 is my assumption (A). This round sweeps them:

| Product | Sweep (low / used / high) |
|---|---|
| Atom Ultra phone, inner OLED | 1.0 / 1.3 / 1.8 W |
| 594H 14-inch OLED | 2.0 / 3.0 / 4.5 W |
| X9 16-18-inch | 3.0 / 4.0 / 6.0 W |

Panel watts scale display energy and the display-side savings (D1, D4, C10) together. D2, D3 and the memory-side proposals (H2, PH1-Z, CAM1, C1+C5...) don't move.

Full table: `panel_sensitivity.out`.

## What holds and what flips
1. **The verdicts on whether the pack lasts are robust in both directions except the 594H work day.**
   - The phone typical day fits at every panel watt (60-83 % of the pack), and the phone heavy day never fits (135-174 %).
   - The X9 battery day never fits (123-154 %).
   - The 594H work day fits only while the panel stays under about **3.8 W**. At 4.5 W it needs 109 % of the pack. That is the one result that depends on the panel guess.
2. **Which lever leads flips on the phone.**
   - At 1.3 W the memory-side and display-side savings are nearly tied on the typical day (1.09 vs 1.07 Wh).
   - Above about 1.35 W the display levers lead. At 1.8 W they lead clearly: 1.44 vs 1.09 Wh typical, 1.88 vs 1.69 Wh heavy.
   - Bright outdoor use pushes the phone into display-led territory.
3. **On the 594H, memory leads until the panel reaches about 4.5 W.** At that point the two are tied on the heavy day (7.68 vs 7.65 Wh).
4. **On the X9, memory leads at every panel watt**, by 3-6x. Sleep refresh (PH1-Z) alone is 17.4 Wh, more than any display lever reaches even at 6 W.
5. **Display share of the day:** 47-62 % on the phone, 29-54 % on the 594H, 25-40 % on the X9. "Display is the largest single item" holds at every sweep point. Its narrowest margin is the X9 at 3 W: display 21.4 Wh against ZAM sleep refresh at 19.4 Wh.

## So what
- The round 19-24 conclusions don't hinge on the panel guess, with two exceptions:
  - whether the 594H work day fits (needs a panel under ~3.8 W);
  - whether the phone's best lever is memory or display (the crossover is right at the assumed 1.3 W).
- The most useful single fact Francis could supply is a **panel power figure per SKU**. V1 doesn't give one.
