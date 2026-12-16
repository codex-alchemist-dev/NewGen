# Day budgets, all four products (rounds 19-22)

Sources: `round19/day_model.out`, `round20/laptop_day_model.out`, `round21/x9_day_model.out`, `round22/x7_dock_model.out`. Every item is proposed; Francis decides. Watts for display, radios and hours are assumptions (A) in every model.

| Product (V1) | Day | V1 energy | All proposals | #1 mover | #2 | #3 | Biggest item no proposal touches |
|---|---|---|---|---|---|---|---|
| Atom Ultra 9 599HF phone, 18.5 Wh | typical | 12.7 Wh (69 %) | −7.1 % (−4.4 % without XB6) | XB6 direct audio (S, Wi-Fi headphones only) | C10 attention dimming (S) | CAM1 camera ports | Display (54 %) |
| | heavy | 27.7 Wh (150 %) | −10.4 % | H2 LPDDR6-PIM | CAM1 | XB6 (S) | Gaming (37 %; on-battery gaming is assumed, V1 lists it charger-only, Q14) |
| Core Ultra 9 594H laptop, 70 Wh | work | 62.7 Wh (90 %) | −11.3 % | PH1-Z (a) sleep refresh, −6.2 % | C10 (S) | CAM1 / H1 | Display (~half of office load) |
| | heavy | 87.6 Wh (125 %) | −13.3 % | PH1-Z (a), −5.4 % | C10 (S) | C5 | Build on battery (A: V1 Balanced/Performance are adapter-only) |
| Xeon 9 599HKX laptop, 70 Wh | battery day | 93.2 Wh (133 %) | −29 % | PH1-Z (a), **−24.8 %** | C10 (S) | H1 | Display |
| Xeon 7 579HKX workstation, docked (1,100 W) | docked day | 6.54 kWh | −35.8 % | C1 + C5 on LLM serving, **−27.7 %** | PW2 + A4, −4.9 % | H1, −2.5 % | Rendering (50 %) |

## Which proposal leads where
| Proposal | Phone | 594H laptop | X9 battery | X7 dock |
|---|---|---|---|---|
| PH1-Z (a) 06E-M ≥10× retention + temperature-compensated refresh | n/a (LPDDR; PH1 −0.8 %) | **#1** | **#1** | ~0 |
| C1 + C5 (KV eviction/Kache + ZAM base-die GEMV) | n/a (no Kache or ZAM) | small (−0.6 to −2.3 %) | small | **#1** |
| H2 LPDDR6-PIM | **#1 on heavy AI days** | n/a | n/a | n/a |
| CAM1 camera ports | top 3 | top 4 | small | ~0 |
| PW2 + A4 power delivery | ~0 | ~0 | ~0 | **#2** (+7-8 % of the ceiling as heat headroom) |
| H1 ZAM row-grain | n/a | ~1.2-1.5 % | ~1 % | 2.5 % |
| C10 attention dimming (S) | ~1.2 % | ~2 % | ~2 % | ~0 |

## Pattern
- **Memory is the lever at every tier, but a different item at each.** Phone: H2 (LPDDR PIM). Laptops: PH1-Z (refresh energy grows with ZAM capacity, so X9 gains most). Workstation: C1 + C5 (bandwidth per token).
- **The display is the largest item on every battery product,** and only C10 (speculative) touches it.
- **Three gaps belong to other workstreams:** phone gaming energy (Druid), rendering (Elementalist) and on-battery gaming/build power, which V1 doesn't state. They are listed as questions, not proposals.

## Update (round 27): all levers combined
With SoC+memory, display (r24) and radio (r26) proposals together: phone typical 69 % -> 54 % of the pack, phone heavy 150 % -> 130 %, 594H work 90 % -> 73 %, 594H heavy 125 % -> 106 %, X9 battery day 133 % -> **99 %** (fits only with a panel at or under ~4 W). Memory leads on laptops and the X9, ties display on the phone; radio is a real third only on the phone. Full map: `round27/39-ENERGY-LEVER-MAP.md`.
