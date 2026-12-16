# Round 158: PW5+PH5 second pass (impedance fuel gauge + brownout current limit)

> **Update (round 214):** Third pass: no primary numeric −20 °C ratio found (MSR 2026 covers 15-55 °C; Batteries 2025 figure only). ×3.5 stays A; low-SOC rise (+29 % at 15 % SOC, 15 °C) confirmed. Rank 10 unchanged (round214/232).

Research only; everything here is proposed. This builds on round 11 (origin), round 54 (fuel gauge + brownout), round 55 (profile sweep) and round 106 (assumption audit, which corrected the laptop figure to ~55-120 W). Per the round 149 lesson, I grepped round*/ for PW5's numbers first. Nothing here contradicts the earlier rounds.

## V1 check (first)
- V1 already sells **SilCa (silicon-carbon) cells** with cold-operation claims. The B&O wH105 page (V1 NewGen lineage, not an Eventide page) says "−40 °C storage, −20 °C operational. SilCa chemistry maintains ion mobility at sub-zero temperatures". Eventide SKU pages also carry battery lines.
- V1 has no impedance-tracking gauge or brownout current limit on any Eventide page, and no tile, SKU or B6c block for one. This stays an extension, not a re-proposal.
- V1 battery profiles are unchanged: X9 on battery runs only Supersaver 0.5 W and Efficiency 5.7 W. V8 is auto-disabled on battery.

## A/S numbers still open
| # | Number | Label | Status after this pass |
|---|---|---|---|
| 1 | Phone R 0.08-0.21 Ω at 10 % / 0 °C | A | r106 sweep; kept |
| 2 | Laptop pack 0.18-0.43 Ω cold → 55-120 W | A | r106 correction; kept |
| 3 | Ageing ×1.6 | A | Direction only (Apple, Battery University); kept |
| 4 | **−20 °C ×3.5** | A (weakest) | **Searched this round, see below** |
| 5 | 7.3 W radio + flash peak; 12 W on-battery gaming (Q14) | A | Unchanged; Q14 still open for Francis |
| 6 | Learned SoH model on GNA, mW | A | Small; kept |

## Weakest number: the −20 °C resistance multiplier (×3.5)
- An EV BMS explainer chart says internal resistance at −20 °C "can be 3-5× higher than at 25 °C". It is highest near empty SoC and lowest at 50-70 % SoC. This is a secondary source with no citations, so it counts only as consistent, not as proof. r54's ×3.5 sits at the low end of that 3-5× band.
- Honor's 2025 silicon-carbon battery guide markets the exact PH5 corner: on a Magic6 Pro at −20 °C, "up to 11 minutes of video recording when the battery is at just 10%". Vendors treat the 10 % / −20 °C corner as a selling point. That is the corner where the round 54 table shows brownout without a current limit. This supports PH5's reach on phones.
- **Sensitivity:** at ×5 instead of ×3.5, the phone P_max at an aged 10 % / −20 °C pack falls roughly by 1/1.43. The round 54 "brownout" cells stay brownout and the "OK" cells near 7.3 W tip over. Here are both readings:
  - Where ×3.5 is optimistic, PH5 matters more, not less.
  - Where silicon-carbon's cold ion mobility (V1 claim) holds, the multiplier shrinks toward ×3. PH5 is then still needed for the 12 W on-battery gaming case.
- **Trade-off up front:** the limiter costs peak performance at cold or low charge. The alternative is an unexpected shutdown, which Apple's HT208387 names as the reason for the same pattern.

## Verdict
- Confidence stays at 0.9, impact at 3.0, value at 2.25 and rank at 10. No re-rank.
- Proposed doc tweak: quote the 3-5× band next to r54's ×3.5 and label it A (secondary). No other changes.
- The top-10 second pass is complete with this round (r150-r158). No top-10 or top-5 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- "Internal Resistance (R_int) vs Temperature", EV-blog BMS concepts: https://ansh-bohrey.github.io/EV-blog/assets/bms-concepts/rint-temperature-chart.html (fetched; 3-5× at −20 °C; uncited, secondary).
- Honor, "Best phone battery features for you": https://www.honor.com/uk/shop/buying-guide/best-phone-battery-features-for-you/ (fetched; −20 °C charging, 11 min video at 10 % on Magic6 Pro).
- Apple HT208387 (via r106).
- V1 SilCa lines (local grep, read-only).
