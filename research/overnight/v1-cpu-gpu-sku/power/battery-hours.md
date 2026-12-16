# Battery-hours lines on the SKU pages vs Supersaver/Efficiency watts

Research only, not V2; numbers only. The SKU AFFINITY table prints "Runtime / Duty" as **battery Wh ÷ package watts** (`scripts/generate-eventide-skus.js` `affinityTable`): 18.5 Wh for phones (Atom/Atom Ultra), 70 Wh for everything else. Only the Supersaver and Efficiency rows get hours.

| Line | Supersaver W → printed hours | Efficiency W → printed hours |
|---|---|---|
| Atom / Atom Ultra | 0.05 → **~370 h** | 0.3 → ~61.7 h |
| Core 500 / i500 / Ultra / Xeon | 0.5 → **~140 h** | 1.7–5.7 → ~41–12.3 h |

## Checks

- **The arithmetic holds on all 107:** hours = Wh / W exactly. The battery sizes are realistic: 18.5 Wh ≈ a 4,800–5,000 mAh phone cell; 70 Wh is a typical 14–16″ laptop (general knowledge).
- **Package-only watts.** The row text says "screen dimmed", which implies the screen is on, but the watts are package power only. Panel, DRAM self-refresh, radios and PMIC losses aren't in the figure.

## Reading: platform-adjusted hours (S, for context; nothing decided)

Adding a rest-of-platform load (S, general knowledge): phone ~0.5 W in Supersaver / ~0.8 W in Efficiency with the screen on; laptop ~2–3 W (panel + DRAM + board).

| Case | Printed | Platform-adjusted (S) |
|---|---|---|
| Phone Supersaver | ~370 h | ~34 h |
| Phone Efficiency | ~62 h | ~17 h |
| Laptop Supersaver | ~140 h | ~28 h |
| Core 500 Efficiency (1.7 W) | ~41 h | ~17 h |
| X9 Efficiency (5.7 W) | ~12 h | ~8 h |

Even platform-adjusted, these are class-leading: a ~28 h laptop and a ~34 h screen-on phone at the floor rung. V1's 0.5 W package floor plus the 0 Hz refresh-on-demand display (TD page) is what makes it work.

## Mismatches only

- **BH-1 (L)** The "~Nh on a 70 Wh battery" lines are package-only hours beside a "screen dimmed" description. Reading: label them "package-only runtime" or add a platform figure.
- **BH-2 (L)** The TD page's "A Day In The Life · X9-599HKX" prints Supersaver at **0.8 W** (reading on the train), while the X9 SKU prints Supersaver = 0.5 W (= its "Minimum Assured Power"). Reading: 0.5 W is the assured floor and 0.8 W a typical in-rung value, so both fit inside the TD page's 0.5–5 W band. Not a conflict.

Strength: the Supersaver floor (0.5 W Core lines, 0.05 W Atom) is the same number in the generator, the "Minimum Assured Power" row, the AFFINITY chart and the family page. It is consistent everywhere it is printed.
