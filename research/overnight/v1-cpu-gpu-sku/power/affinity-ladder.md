# AFFINITY™ profile ladder: all six V1 rungs against all 107 SKUs

Research only, not V2; numbers only. Every V1 rung is kept: Supersaver, Efficiency/Casual, Balanced, Performance, **Performance+**, Unleashed. Performance+ is a V1 profile (Thread Director page) and stays in the ladder.

## The rungs as V1 states them

| Rung | TD page (`Tech_ThreadDirector.txt` L286–L316) | Overview (L1539–L1565) | SKU pages (generator) |
|---|---|---|---|
| Supersaver | Battery, 0.5–5 W | 0.5–5 W, LPE only | printed ("Minimum Assured Power") = `tdp.floor` |
| Efficiency / Casual | "Casual", 1–12 W | "Efficiency", battery casual daily use | printed as "Efficiency" = `tdp.efficiency` |
| Balanced | 15–45 W (capped on battery) | adapter | printed = `tdp.balanced` |
| Performance | 55–175 W | adapter, 15–175 W context | printed = `tdp.performance` |
| **Performance+** | **Dock, 175–300 W** | (not named; docked context) | **not printed on any SKU page** |
| Unleashed | Dock, up to 2,000 W, V8 enabled | docked, up to 2,000 W | printed on unlocked SKUs = `tdp.unleashed` |

The bands are drawn for X9-599HKX ("A Day In The Life · Core™ Xeon® 9 599HKX", "AFFINITY™ Operating Envelopes · Core™ Xeon® 9 599HKX"). TD-12 already logs that they miss most per-SKU watts.

## Ladder per family (generator, all 107 SKUs)

| Family | Supersaver | Efficiency | Balanced | Performance | Performance+ | Unleashed |
|---|---|---|---|---|---|---|
| Atom 500 | 0.05 | 0.3 | 1–2 | 2–3 | — | — |
| Atom Ultra 500 | 0.05 | 0.3 | 3–7 | 5–12 | — | — |
| Core 500 | 0.5 | 1.7 | 3–9 | 5–15 | — | — |
| Core i500 | 0.5 | 1.8 | 14–72 | 25–130 | (300 on HK, see reading 2) | 300 (HK) |
| Core Ultra 500 | 0.5 | 2.0–3.1 | 5–24 | 9–53 | (300 on HK, see reading 2) | 300 (HK) |
| Core Xeon 500 | 0.5 | 3.5–5.7 | 34–55 | 87–176 | 175–300 band (between Perf and Unleashed) | 750–2,000 (HK/HKX) |

## Checks

- **Order holds on all 107:** Supersaver < Efficiency < Balanced < Performance < Unleashed (where present). This is a strength.
- **Supersaver floor:** 0.5 W on every Core line, matching "0.5 W"; 0.05 W on Atom/Atom Ultra, matching the Atom family's "0.05W Idle floor". Both are Backed by their own pages.
- **Against the X9 bands** (expected misses, TD-12): Atom/Atom Ultra/Core 500 run every rung below the X9 bands, as phones and fanless parts should. X9-599HKX lands in-band on every rung except Performance, 176 vs 175 W (PW-6).

## Readings for Performance+ (nothing decided)

1. **Performance+ is the X9 docked middle rung.** On X9 it sits between Performance (176 W) and Unleashed (2,000 W): 175–300 W docked, with no V8, which the TD page enables only under Unleashed. This is the rung missing from X9's printed ladder.
2. **On Core i500/Ultra HK, "Unleashed" = the Performance+ ceiling.** All 8 HK parts print Unleashed = **300 W**, exactly the top of the Performance+ band. On those SKUs the dock rung behaves as Performance+, while the 2,000 W Unleashed band belongs to Xeon.
3. **Gap:** no SKU page prints a Performance+ value. Every SKU page lists five profiles ("Supersaver / Efficiency / Balanced / Performance / Unleashed"), while the TD page lists six (TD-10). Adding the rung to the generator would put the X9 ladder at 0.5 / 5.7 / 55 / 176 / ~300 / 2,000 W.
4. **Naming:** the TD page's "Casual" and the overview/SKU pages' "Efficiency" are the same battery rung (1–12 W band; Core SKUs print 1.7–5.7 W in it).

Mismatches only: Performance+ absent from all 107 SKU pages (AF-1); the 8 HK "Unleashed" values equal the Performance+ ceiling (AF-2); Casual vs Efficiency naming (AF-3, = TD-10).
