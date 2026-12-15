# Power per tier: the TDP formulas vs core and GPU counts (V1, main e240fba)

Research only, not V2; this file gives numbers only. Source: `scripts/eventide-sku-model.js` L401–L411. The rows are in `power2.txt` (script `power.js.txt`).

## Formulas (verbatim intent comment: "The flagship Core™ Xeon® 9 599HKX is the reference point: Balanced 55W, Performance 175W, Unleashed 2,000W")

- Efficiency = floor + (0.15 or 1.0) + 0.3·CT + 0.5·GPU + 0.9·HNPU/256 + 0.3·LPNPU/256
- Balanced = tdpBase × suffix.tdpMult
- Performance = Balanced × (1.7 + 0.1·CT) + **15 W per Elementalist tile**
- Unleashed (unlocked only) = min(2000, 200 + 100·CT + **350 W per Elementalist tile**)

## Family ranges (W)

| Family | Efficiency | Balanced | Performance | Unleashed |
|---|---|---|---|---|
| Atom 500 | 0.3 | 1–2 | 2–3 | — |
| Atom Ultra 500 | 0.3 | 3–7 | 5–12 | — |
| Core 500 | 1.7 | 3–9 | 5–15 | — |
| Core i500 | 1.8 | 14–72 | 25–130 | 300 (HK) |
| Core Ultra 500 | 2.0–3.1 | 5–24 | 9–53 | 300 (HK) |
| Core Xeon 500 | 3.5–5.7 | 34–55 | 87–176 | 750–2,000 |

## SKUs with an Elementalist tile or an Unleashed mode

| SKU | Cores | CT | GPU tiles | Bal | Perf | Unleashed | FP32 TFLOPS per W of GPU term, Performance (15 W/tile) | Same, Unleashed (350 W/tile) |
|---|---|---|---|---|---|---|---|---|
| U3-535HX | 21 | 1 | 1 | 11 | 35 | locked | 20.9 | — |
| U9-595HX | 56 | 1 | 1 | 21 | 53 | locked | 34.5 | — |
| U9-596HK | 56 | 1 | 0 | 24 | 43 | 300 | — | — |
| X7-577HX | 204 | 2 | 2 | 34 | 95 | locked | 33.3 | — |
| X7-579HKX | 204 | 2 | 2 | 45 | 116 | 1,100 | 35.4 | 1.52 |
| X9-597HX | 376 | 4 | 4 | 41 | 146 | locked | 34.5 | — |
| X9-598HK | 376 | 4 | 2 | 47 | 129 | 1,300 | 36.8 | 1.58 |
| X9-599HKX | 376 | 4 | 4 | 55 | 176 | 2,000 | 36.8 | 1.58 |

For reference, RTX 5090 is ~0.18 TFLOPS/W (104.8 TFLOPS / 575 W board power). FP32 comes from `gpu/05-derived-numbers.md`.

## Findings

- **PW-1 (M).** In Core Ultra, the GPU parts and the Unleashed parts don't overlap. Every Elementalist SKU (U3–U9 HX) is locked and tops out at 35–53 W for the whole package. Every Unleashed SKU (U3–U9 HK, 300 W) has no Elementalist. So the 1-tile E1080 in U9-595HX never gets the 350 W per-tile term the generator assigns for Unleashed. The same holds for X9-597HX: 4 E1080 tiles are locked at 146 W.
- **PW-2 (data).** The Performance formula gives each Elementalist tile 15 W. At the SKU boost clocks, that implies ~21–37 FP32 TFLOPS per GPU watt, ~115–200× an RTX 5090. At Unleashed's 350 W/tile it is ~1.5–1.6 TFLOPS/W, ~8.5× an RTX 5090. These are numbers for the coordinator. The Elementalist V2 thread already worked the Unleashed case (~300–375 W/tile).
- **PW-3 (L).** The Efficiency profile is almost flat within a family: 0.3 W for every Atom / Atom Ultra, 1.7 W for every Core 500, 1.8 W for every Core i500. It doesn't scale with tier the way Balanced does.
- **PW-4 (data).** Atom A9 Performance is 3 W with a D390 (lineup "3W – 22W") and UHE up to 5.1 GHz (DN-3). The SKU Druid card says "max ~3W active" (M8).
- **PW-5 (L).** Core i500 HK parts get the same 300 W Unleashed as Core Ultra HK (no GPU term on either). I9-595HK goes from 130 W Performance to 300 W Unleashed, a 2.3× step. U3-536HK goes from 23 W to 300 W, a 13× step.
- **PW-6 (L).** X9-599HKX Performance is 176 W, against the comment's "175W" reference and the overview's 15–175 W On Adapter band. That's rounding (175.5 → 176), and it duplicates TD-6.
