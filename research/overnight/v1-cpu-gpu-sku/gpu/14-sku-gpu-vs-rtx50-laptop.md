# GPU per SKU vs the real RTX 50 Laptop lineup (all 107 SKUs)

This is research only, not V2. Druid is V1 analysis only (Druid V2 is Francis's topic). The FP32 and AI figures are V1's own unit math; the physics call is the coordinator's. Real specs were web-checked on Dec 16 2026 from NVIDIA's own laptop compare page (R37). This complements the hub-tiles `DRUID-SCALING.md` (Druid FP32 per watt vs Intel iGPUs) and my `gpu/05` (lineup cards vs desktop RTX) without repeating them.

## Method

- **Elementalist FP32** = shaders × 2 × the SKU "GPU Boost Clock" (generator `gpuBoostClock`, the sustained in-package clock, gpu/07).
- **Druid FP32** = Xe4E cores × 256 × 2 × the SKU Druid clock (`1.6 + 0.03·n`, 1.69–1.87 GHz, GD-6), not the lineup's 2.4 GHz.
- **Druid AI** = cores × 8 XMX4E × ~4.94 TOPS (the constant from gpu/05).
- **Elementalist AI** = the SKU's printed "AI TOPS combined".
- **RTX FP32** = CUDA cores × 2 × boost, at both ends of NVIDIA's listed boost range.

## Real RTX 50 Laptop GPUs (R37, NVIDIA)

| GPU | CUDA cores | Boost (MHz) | FP32 (TFLOPS) at min / max boost | AI TOPS | GPU subsystem power |
|---|---|---|---|---|---|
| RTX 5050 Laptop | 2,560 | 1,500–2,662 | 7.7 / 13.6 | 440 | 35–100 W |
| RTX 5060 Laptop | 3,328 | 1,455–2,497 | 9.7 / 16.6 | 572 | 45–100 W |
| RTX 5070 Laptop | 4,608 | 1,425–2,347 | 13.1 / 21.6 | 798 | 50–100 W |
| RTX 5070 Ti Laptop | 5,888 | 1,447–2,220 | 17.0 / 26.1 | 992 | 60–115 W |
| RTX 5080 Laptop | 7,680 | 1,500–2,287 | 23.0 / 35.1 | 1,334 | 80–150 W |
| RTX 5090 Laptop | 10,496 | 1,597–2,160 | 33.5 / 45.3 | 1,824 | 95–150 W |

## Family summary

| Family | GPU on package | FP32 (TFLOPS) | Real laptop class | Package Max Turbo |
|---|---|---|---|---|
| Atom 500 | Druid D310–D390 | 6.1–13.4 | 5050 Laptop (13.4 ≈ 5050L at max boost) | 2–3 W |
| Atom Ultra 500 | Druid D330–D390 (7–14 cores) | 6.1–13.4 | 5050 Laptop range | 5–12 W |
| Core 500 | Druid | 6.1–13.4 | 5050 Laptop range | 5–15 W |
| Core i500 (non-F) | Druid | 6.1–13.4 | 5050 Laptop range; F parts have no iGPU (real Intel F rule, **Backed**) | 25–130 W |
| Core Ultra 500 (non-HX) | Druid | 6.1–13.4 | 5050 Laptop range | 9–43 W |
| Core Ultra 500 HX | 1× E580 / E770 / E980 / E1080 + Druid | 313–518 peak (locked: no Unleashed; undocked ~23 TFLOPS on E1080 at 15 W, GX-2) | peak 6.9–11.4× a 5090 Laptop | 35–53 W |
| Core Xeon 500 | 1–4× E1080 + Druid LP | 532–2,208 peak (docked); X9 ~90–100 undocked (GX-2) | peak 11.7–48.7×; undocked ~2× a 5090 Laptop | 87–176 W undocked; 750–2,000 W Unleashed |

## Findings

- **GX-1 (correction to R29 and gpu/13): the RTX 5060 Laptop FP32 is a range, 9.7–16.6 TFLOPS.**
  - R29 used Notebookcheck's 952–1,455 MHz boost, which gives 9.68 TFLOPS. NVIDIA's own page lists 1,455–2,497 MHz, which gives 9.7–16.6.
  - So the D390 lineup card (17.2 TFLOPS at 2.4 GHz) is **1.04–1.78×** a 5060 Laptop, not a flat 1.78×. The SKU D390 at 1.87 GHz (13.4 TFLOPS) is 0.81–1.39×. AI is 553 vs 572 TOPS (0.97×).
  - **Reading (Backed with a reading):** "RTX 5060M equivalent" holds on FP32 at the lineup clock against even the top-boost 5060 Laptop, and on AI it is at parity. The earlier "conservative" wording in gpu/13 is softened to "holds".
- **GX-2 (M, V1 framing point): the peak FP32 belongs to the docked mode; undocked gives a fraction of it** (power basis per coordinator, Dec 16 02:46Z).
  - The SKU FP32 above is shaders × 2 × the SKU clock, i.e. **peak**. On X9-599HKX that is ~2.2 PFLOPS (48.7× a 5090 Laptop).
  - Running it inside the undocked package's ~60 W of GPU would take ~25–37 TFLOPS/W, ~140–200× a desktop RTX 5090 (~0.18 TFLOPS/W). The decided V2 route (~8–10× data-movement efficiency, ~300–375 W per E1080 tile) does not reach that.
  - So peak belongs to **docked/Unleashed**, where the V2 basis puts all four E1080s at ~300–375 W each on the 2 kW dock.

  | Mode | GPU power basis | X9-599HKX FP32 | vs 5090 Laptop (45.3) | U9-595HX FP32 (1 tile) |
  |---|---|---|---|---|
  | **Docked / Unleashed (peak)** | V2: 4 × ~300–375 W (V1 generator: 350 W/tile) | ~2,200 TFLOPS (SKU clock) | ~49× | U9 has no Unleashed (PW-1) |
  | **Undocked Performance (sustained)** | V1 generator: 15 W per tile, 60 W on X9 | ~90–100 TFLOPS at the Unleashed rate of ~1.5–1.6 TFLOPS/W (PW-2) | **~2×** | ~23 TFLOPS at 15 W (~0.5×, between a 5070 Ti and a 5080 Laptop at max boost) |

  - **Framing point for Francis:** V1 prints one GPU number per SKU (peak at the SKU clock) next to an undocked Performance watt figure. A per-mode line ("docked peak / undocked sustained") would keep the hero number while stating its power basis. This also revises the more generous undocked reading in `efficiency/backing-routes.md` §2 ("~1.6× an RTX 5090 at ~0.75 GHz in the Performance envelope"). That reading assumed ~11 TFLOPS/W; the coordinator's basis is the Unleashed rate.
  - The locked HX SKUs (U3–U9 HX, X9-597HX) never reach Unleashed (PW-1), so for them only the undocked row applies.
- **GX-3 (Strength): the iGPU-only SKUs sit in the 5050 Laptop class at phone and thin-laptop power.**
  - A9 (D390 at 1.87 GHz, 13.4 TFLOPS) matches a 5050 Laptop at max boost (13.6) inside a 3 W phone package.
  - Every Druid-only SKU (6.1–13.4 TFLOPS) is at or above a 5050 Laptop at its minimum boost (7.7) except the 7-core D310/D330 parts (6.1).
  - Hub-tiles DRUID-SCALING finds the same thing from the watts side (D390 ~4× B390 FP32 per W, backed by the 06E node factor).
- **GX-4 (pointer)**: Druid model names vs core counts (Atom Ultra's "D390" has 12 cores, X7's "D390 LP" 12) is already DR-1. The SKU-vs-lineup clock gap is GD-6.

## Extend openings

- **E-GX-a.** "A phone with RTX 5050 Laptop FP32" (A9 at 3 W). Every number is V1's own, plus NVIDIA's spec page.
- **E-GX-b.** "The entry Core Ultra HX (U3-535HX, $540) carries ~7× an RTX 5090 Laptop's *peak* FP32." Undocked at 35 W, the GX-2 basis gives a fraction of that, so state the mode.

## Per-SKU table (all 107)

| SKU | GPU (tiles) | Elementalist FP32 | Druid (cores, GHz) FP32 | Druid AI TOPS | Elem. AI TOPS | Max Turbo W | RTX 50 Laptop class (peak FP32) | peak vs 5090L max |
|---|---|---|---|---|---|---|---|---|
| A3-533U | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A3-534V | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A3-535UL | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A3-536UXL | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A3-537VL | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A3-538VXL | — | — | D310 (7, 1.69) 6.1 | 277 | — | 2 | below 5050L | 0.13× |
| A5-553U | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A5-554V | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A5-555UL | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A5-556UXL | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A5-557VL | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A5-558VXL | — | — | D330 (10, 1.75) 9 | 395 | — | 2 | above 5050L at min boost | 0.20× |
| A7-573U | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A7-574V | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A7-575UL | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A7-576UXL | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A7-577VL | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A7-578VXL | — | — | D360 (12, 1.81) 11.1 | 474 | — | 3 | above 5060L at min boost | 0.25× |
| A9-593U | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| A9-594V | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| A9-595UL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| A9-596UXL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| A9-597VL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| A9-598VXL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 3 | above 5070L at min boost | 0.30× |
| C3-533U | — | — | D310 (7, 1.69) 6.1 | 277 | — | 5 | below 5050L | 0.13× |
| C3-534H | — | — | D310 (7, 1.69) 6.1 | 277 | — | 9 | below 5050L | 0.13× |
| C3-535V | — | — | D310 (7, 1.69) 6.1 | 277 | — | 5 | below 5050L | 0.13× |
| C5-553U | — | — | D330 (10, 1.75) 9 | 395 | — | 7 | above 5050L at min boost | 0.20× |
| C5-554H | — | — | D330 (10, 1.75) 9 | 395 | — | 10 | above 5050L at min boost | 0.20× |
| C5-555V | — | — | D330 (10, 1.75) 9 | 395 | — | 7 | above 5050L at min boost | 0.20× |
| C7-573U | — | — | D360 (12, 1.81) 11.1 | 474 | — | 9 | above 5060L at min boost | 0.25× |
| C7-574H | — | — | D360 (12, 1.81) 11.1 | 474 | — | 14 | above 5060L at min boost | 0.25× |
| C7-575V | — | — | D360 (12, 1.81) 11.1 | 474 | — | 9 | above 5060L at min boost | 0.25× |
| C9-593U | — | — | D390 (14, 1.87) 13.4 | 553 | — | 10 | above 5070L at min boost | 0.30× |
| C9-594H | — | — | D390 (14, 1.87) 13.4 | 553 | — | 15 | above 5070L at min boost | 0.30× |
| C9-595V | — | — | D390 (14, 1.87) 13.4 | 553 | — | 9 | above 5070L at min boost | 0.30× |
| I3-533H | — | — | D310 (7, 1.69) 6.1 | 277 | — | 32 | below 5050L | 0.13× |
| I3-534HX | — | — | D310 (7, 1.69) 6.1 | 277 | — | 47 | below 5050L | 0.13× |
| I3-535HK | — | — | D310 (7, 1.69) 6.1 | 277 | — | 54 | below 5050L | 0.13× |
| I3-536F | — | — | — (0, —) — | — | — | 50 | no iGPU (F) | 0.00× |
| I3-537T | — | — | D310 (7, 1.69) 6.1 | 277 | — | 25 | below 5050L | 0.13× |
| I5-553H | — | — | D330 (10, 1.75) 9 | 395 | — | 41 | above 5050L at min boost | 0.20× |
| I5-554HX | — | — | D330 (10, 1.75) 9 | 395 | — | 61 | above 5050L at min boost | 0.20× |
| I5-555HK | — | — | D330 (10, 1.75) 9 | 395 | — | 68 | above 5050L at min boost | 0.20× |
| I5-556F | — | — | — (0, —) — | — | — | 65 | no iGPU (F) | 0.00× |
| I5-557T | — | — | D330 (10, 1.75) 9 | 395 | — | 32 | above 5050L at min boost | 0.20× |
| I7-573H | — | — | D360 (12, 1.81) 11.1 | 474 | — | 59 | above 5060L at min boost | 0.25× |
| I7-574HX | — | — | D360 (12, 1.81) 11.1 | 474 | — | 88 | above 5060L at min boost | 0.25× |
| I7-575HK | — | — | D360 (12, 1.81) 11.1 | 474 | — | 99 | above 5060L at min boost | 0.25× |
| I7-576F | — | — | — (0, —) — | — | — | 94 | no iGPU (F) | 0.00× |
| I7-577T | — | — | D360 (12, 1.81) 11.1 | 474 | — | 47 | above 5060L at min boost | 0.25× |
| I9-593H | — | — | D390 (14, 1.87) 13.4 | 553 | — | 77 | above 5070L at min boost | 0.30× |
| I9-594HX | — | — | D390 (14, 1.87) 13.4 | 553 | — | 115 | above 5070L at min boost | 0.30× |
| I9-595HK | — | — | D390 (14, 1.87) 13.4 | 553 | — | 130 | above 5070L at min boost | 0.30× |
| I9-596F | — | — | — (0, —) — | — | — | 122 | no iGPU (F) | 0.00× |
| I9-597T | — | — | D390 (14, 1.87) 13.4 | 553 | — | 61 | above 5070L at min boost | 0.30× |
| P3-533H | — | — | D330 (7, 1.69) 6.1 | 277 | — | 5 | below 5050L | 0.13× |
| P3-534DX | — | — | D330 (7, 1.69) 6.1 | 277 | — | 7 | below 5050L | 0.13× |
| P3-535HL | — | — | D330 (7, 1.69) 6.1 | 277 | — | 5 | below 5050L | 0.13× |
| P3-536HXL | — | — | D330 (7, 1.69) 6.1 | 277 | — | 5 | below 5050L | 0.13× |
| P3-537DXL | — | — | D330 (7, 1.69) 6.1 | 277 | — | 7 | below 5050L | 0.13× |
| P3-538DXXL | — | — | D330 (7, 1.69) 6.1 | 277 | — | 7 | below 5050L | 0.13× |
| P5-553H | — | — | D360 (10, 1.75) 9 | 395 | — | 5 | above 5050L at min boost | 0.20× |
| P5-554DX | — | — | D360 (10, 1.75) 9 | 395 | — | 9 | above 5050L at min boost | 0.20× |
| P5-555HL | — | — | D360 (10, 1.75) 9 | 395 | — | 5 | above 5050L at min boost | 0.20× |
| P5-556HXL | — | — | D360 (10, 1.75) 9 | 395 | — | 5 | above 5050L at min boost | 0.20× |
| P5-557DXL | — | — | D360 (10, 1.75) 9 | 395 | — | 9 | above 5050L at min boost | 0.20× |
| P5-558DXXL | — | — | D360 (10, 1.75) 9 | 395 | — | 9 | above 5050L at min boost | 0.20× |
| P7-573H | — | — | D390 (12, 1.81) 11.1 | 474 | — | 5 | above 5060L at min boost | 0.25× |
| P7-574DX | — | — | D390 (12, 1.81) 11.1 | 474 | — | 9 | above 5060L at min boost | 0.25× |
| P7-575HL | — | — | D390 (12, 1.81) 11.1 | 474 | — | 5 | above 5060L at min boost | 0.25× |
| P7-576HXL | — | — | D390 (12, 1.81) 11.1 | 474 | — | 5 | above 5060L at min boost | 0.25× |
| P7-577DXL | — | — | D390 (12, 1.81) 11.1 | 474 | — | 9 | above 5060L at min boost | 0.25× |
| P7-578DXXL | — | — | D390 (12, 1.81) 11.1 | 474 | — | 9 | above 5060L at min boost | 0.25× |
| P9-593H | — | — | D390 (14, 1.87) 13.4 | 553 | — | 7 | above 5070L at min boost | 0.30× |
| P9-594DX | — | — | D390 (14, 1.87) 13.4 | 553 | — | 12 | above 5070L at min boost | 0.30× |
| P9-595HL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 7 | above 5070L at min boost | 0.30× |
| P9-596HXL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 7 | above 5070L at min boost | 0.30× |
| P9-597DXL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 12 | above 5070L at min boost | 0.30× |
| P9-598DXXL | — | — | D390 (14, 1.87) 13.4 | 553 | — | 12 | above 5070L at min boost | 0.30× |
| P9-599HF | — | — | D390 (14, 1.87) 13.4 | 553 | — | 10 | above 5070L at min boost | 0.30× |
| U3-533U | — | — | D310 (7, 1.69) 6.1 | 277 | — | 9 | below 5050L | 0.13× |
| U3-534H | — | — | D310 (7, 1.69) 6.1 | 277 | — | 14 | below 5050L | 0.13× |
| U3-535HX | E580 ×1 | 313.3 | D310 (7, 1.69) 6.1 | 277 | 11520 | 35 | above 5090L at max boost | 6.92× |
| U3-536HK | — | — | D310 (7, 1.69) 6.1 | 277 | — | 23 | below 5050L | 0.13× |
| U3-537V | — | — | D310 (7, 1.69) 6.1 | 277 | — | 9 | below 5050L | 0.13× |
| U5-553U | — | — | D330 (10, 1.75) 9 | 395 | — | 11 | above 5050L at min boost | 0.20× |
| U5-554H | — | — | D330 (10, 1.75) 9 | 395 | — | 16 | above 5050L at min boost | 0.20× |
| U5-555HX | E770 ×1 | 383.9 | D330 (10, 1.75) 9 | 395 | 13517 | 40 | above 5090L at max boost | 8.47× |
| U5-556HK | — | — | D330 (10, 1.75) 9 | 395 | — | 27 | above 5050L at min boost | 0.20× |
| U5-557V | — | — | D330 (10, 1.75) 9 | 395 | — | 9 | above 5050L at min boost | 0.20× |
| U7-573U | — | — | D360 (12, 1.81) 11.1 | 474 | — | 14 | above 5060L at min boost | 0.25× |
| U7-574H | — | — | D360 (12, 1.81) 11.1 | 474 | — | 20 | above 5060L at min boost | 0.25× |
| U7-575HX | E980 ×1 | 454.7 | D360 (12, 1.81) 11.1 | 474 | 15360 | 46 | above 5090L at max boost | 10.04× |
| U7-576HK | — | — | D360 (12, 1.81) 11.1 | 474 | — | 34 | above 5060L at min boost | 0.25× |
| U7-577V | — | — | D360 (12, 1.81) 11.1 | 474 | — | 13 | above 5060L at min boost | 0.25× |
| U9-593U | — | — | D390 (14, 1.87) 13.4 | 553 | — | 18 | above 5070L at min boost | 0.30× |
| U9-594H | — | — | D390 (14, 1.87) 13.4 | 553 | — | 25 | above 5070L at min boost | 0.30× |
| U9-595HX | E1080 ×1 | 518.1 | D390 (14, 1.87) 13.4 | 553 | 16896 | 53 | above 5090L at max boost | 11.44× |
| U9-596HK | — | — | D390 (14, 1.87) 13.4 | 553 | — | 43 | above 5070L at min boost | 0.30× |
| U9-597V | — | — | D390 (14, 1.87) 13.4 | 553 | — | 14 | above 5070L at min boost | 0.30× |
| X7-577HX | E1080 ×2 | 1000.2 | D390 LP (12, 1.81) 11.1 | 474 | 33792 | 95 | above 5090L at max boost | 22.08× |
| X7-578HK | E1080 ×1 | 531.7 | D390 LP (12, 1.81) 11.1 | 474 | 16896 | 87 | above 5090L at max boost | 11.74× |
| X7-579HKX | E1080 ×2 | 1063.3 | D390 LP (12, 1.81) 11.1 | 474 | 33792 | 116 | above 5090L at max boost | 23.47× |
| X9-597HX | E1080 ×4 | 2072.6 | D390 LP (14, 1.87) 13.4 | 553 | 67584 | 146 | above 5090L at max boost | 45.75× |
| X9-598HK | E1080 ×2 | 1103.9 | D390 LP (14, 1.87) 13.4 | 553 | 33792 | 129 | above 5090L at max boost | 24.37× |
| X9-599HKX | E1080 ×4 | 2207.7 | D390 LP (14, 1.87) 13.4 | 553 | 67584 | 176 | above 5090L at max boost | 48.74× |
