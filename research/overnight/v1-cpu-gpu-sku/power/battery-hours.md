# Battery-hours lines on the SKU pages vs Supersaver/Efficiency watts

Research only, not V2; numbers only. The SKU AFFINITY table prints "Runtime / Duty" as **battery Wh ÷ package watts** (`scripts/generate-eventide-skus.js` `affinityTable`): 18.5 Wh for phones (Atom/Atom Ultra), 70 Wh for everything else. Only the Supersaver and Efficiency rows get hours.

| Line | Supersaver W → printed hours | Efficiency W → printed hours |
|---|---|---|
| Atom / Atom Ultra | 0.05 → **~370 h** | 0.3 → ~61.7 h |
| Core 500 / i500 / Ultra / Xeon | 0.5 → **~140 h** | 1.7–5.7 → ~41–12.3 h |

## Checks

- **The arithmetic holds on all 107:** hours = Wh / W exactly. The battery sizes are realistic: 18.5 Wh ≈ a 4,800–5,000 mAh phone cell; 70 Wh is a typical 14–16″ laptop (general knowledge).
- **Package-only watts.** The row text says "screen dimmed", which implies the screen is on, but the watts are package power only. Panel, DRAM self-refresh, radios and PMIC losses aren't in the figure.

## Reading: platform-adjusted hours as a range (re-run 00:15Z, coordinator check)

The first pass used ~0.5 W screen-on for a phone, which was too low: 34 h from 18.5 Wh means ~0.54 W in total. Re-run with a sourced panel range.

**Panel power sources:**
- Galaxy S III (4.8″ Super AMOLED) measured **300–600 mW at 50% brightness**, depending on content, and **1,124 mW** for a full white screen at max ([Carroll & Heiser, "The Systems Hacker's Guide to the Galaxy"](https://trustworthy.systems/publications/nicta_full_text/7044.pdf)). R27.
- Today's 6.1–6.9″ panels have ~1.6–2× that area; newer emitters and LTPO pull the other way (general knowledge).
- Phone panel range used: **0.3–1.5 W** at typical brightness, plus ~0.2 W for radios/DRAM/PMIC (S).
- Laptop panel range: **2.0–4.5 W** (14″ OLED) and **3.0–6.0 W** (X9 16–18″). These are the missing-tiles thread's sweep (`../missing-tiles/round25/37-PANEL-WATT-SENSITIVITY.md`, its own assumption A); here +0.5 W for the rest of the platform (S).

| Case | Printed (package only) | Platform-adjusted range (S) |
|---|---|---|
| Phone Supersaver (0.05 W) | ~370 h | **~11–34 h** |
| Phone Efficiency (0.3 W) | ~62 h | **~9–23 h** |
| Laptop Supersaver (0.5 W) | ~140 h | **~13–23 h** |
| Core 500 Efficiency (1.7 W) | ~41 h | **~10–17 h** |
| X9 Efficiency (5.7 W, 16–18″) | ~12 h | **~6–8 h** |

**Reading:** with the screen on, the panel dominates. Package power is 3–10% of the phone total at the Supersaver rung, so V1's 0.05 W floor buys hours mainly when the screen is off. Even at the bright end, a ~13 h laptop and ~11 h screen-on phone at the floor rung are strong, and at the dim end they are class-leading.

**Cross-reference:** the missing-tiles thread found the same missing input. "The most useful single fact Francis could supply is a panel power figure per SKU. V1 doesn't give one" (round 25). That is OQ 54 here.

## Mismatches only

- **BH-1 (M)** The "~Nh on a … Wh battery" lines are package-only hours beside a "screen dimmed" description. With a sourced panel range the screen-on figure is ~11–34 h (phone) and ~13–23 h (laptop) in Supersaver, not 370/140 h. Reading: label them "package-only runtime", or add a platform figure once V1 has panel watts per SKU (OQ 54).
- **BH-2 (L)** The TD page's "A Day In The Life · X9-599HKX" prints Supersaver at **0.8 W** (reading on the train), while the X9 SKU prints Supersaver = 0.5 W (= its "Minimum Assured Power"). Reading: 0.5 W is the assured floor and 0.8 W a typical in-rung value, so both fit inside the TD page's 0.5–5 W band. Not a conflict.

Strength: the Supersaver floor (0.5 W Core lines, 0.05 W Atom) is the same number in the generator, the "Minimum Assured Power" row, the AFFINITY chart and the family page. It is consistent everywhere it is printed.
