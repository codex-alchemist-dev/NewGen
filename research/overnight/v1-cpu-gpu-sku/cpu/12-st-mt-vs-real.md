# CPU single-thread and multi-thread: V1's own claims turned into real-benchmark equivalents

This is research only, not V2, and gives numbers only. The physics behind the numbers is the coordinator's call. Real scores were web-checked on Dec 16 2026 (R36).

V1 never quotes a benchmark. It states per-core IPC and clocks against Panther Lake (dossier `cpu/07-derived-numbers.md`). This pass turns those claims into **Cinebench 2024 equivalents** by anchoring them on the real Core Ultra X9 388H, then lines them up against real 2025–26 laptops.

## Method (every step is an assumption, stated)

- **ST anchor.** The 388H (Cougar Cove at 5.1 GHz) scores **129.8** in CB24 single-thread and **3,020** in Geekbench 6 single-thread (R36). A V1 core's ST factor is its stated IPC multiplied by its clock ratio, exactly as in cpu/07 §1. A SKU's ST is that of its fastest core class.
  - UHP: 1.18 × turbo/5.1.
  - DP: 1.38 × turbo/5.1.
  - UHE: 1.52 × PTL LP-E. The PTL LP-E ST is taken as 0.85 × 3.7/5.1.
  - LPE: 1.22 × Darkmont.
- **E-core weight.** Darkmont IPC is taken as **0.85×** Cougar Cove (assumption). That makes a PTL E-core worth 0.85 × 4.0/5.1 = 0.67 P-core.
- **SPE.** About 1.0× Darkmont IPC (cpu/07 §1), giving 0.85 × turbo/5.1.
- **MT anchor.** The 388H scores **1,172** CB24 multi-thread. Its 4P + 8E + 4LP-E add up to 11.8 P-core equivalents, which gives **99.3 CB24 points per P-core equivalent**. A V1 SKU's MT is the sum of its cores' weights × 99.3.
- **DP P-SMT.** The second thread is shown at 1.0× (no gain), **1.3×** (central) and 2.0× (V1's "both threads at full execution width").
- **What this ignores.** MT is the capacity at each core's max turbo, with *no* power limit applied. The last column shows what that capacity would mean per watt of the SKU's printed Maximum Turbo Power.

## Real reference scores (R36)

| Part | CB24 ST | CB24 MT | GB6 ST | GB6 MT |
|---|---|---|---|---|
| Core Ultra X9 388H (Panther Lake) | 129.8 | 1,172 | 3,020 | 17,694 |
| Apple M5 (10-core) | 199 | 962 (Air) / 1,172 (MBP 14) | 4,195 | 16,995–18,054 |
| Apple M5 Pro (18-core) | 201 | 2,347 | 4,295 | 28,436 |
| Snapdragon X2 Elite Extreme | 151 | 1,761 | 3,826 | 23,204 |
| Core Ultra 9 275HX (160 W MTP) | — | 1,931 | — | 19,270 |
| Ryzen 9 9955HX | — | 2,026 | — | 19,725 |
| Threadripper PRO 9995WX (96C, 350 W TDP) | — | R23 173,452 (stock). CB24 not found. At an assumed R23:CB24 ratio of ~17–18 that is ~9,600–10,200 | — | — |

## Family ranges (central case, DP SMT 1.3×)

| Family | CB24 ST eq. | CB24 MT eq. | Nearest real part |
|---|---|---|---|
| Atom 500 | 61–94 | 279–498 | — |
| Atom Ultra 500 | 104–129 | 442–771 | P9 ST = 1.0× the 388H, which matches the UHE "≥ PTL P-core single-thread" claim (**Backed**) |
| Core 500 | 106–117 | 268–640 | — |
| Core i500 | 158–179 | 792–2,510 | I9-595HK at 2,510 is 1.24× a 9955HX (2,026) and 1.30× a 275HX (1,931) |
| Core Ultra 500 | 162–179 | 1,578–4,558 | U9 at ~4,500 is 1.9× an M5 Pro (2,347) |
| Core Xeon 500 | 179–183 | 15,046–28,394 | X9-599HKX at ~28,400 is ~2.8–3.0× a stock Threadripper PRO 9995WX (assumed conversion) |

## Findings

- **SM-1 (M): ST lands at Apple M5 level, and the lead over M5 comes from V8.**
  - V1's own IPC and clock claims put the best Eventide core at about **1.41× the 388H**. That is CB24 ~179–183 and GB6 ~4,250.
  - Against 2025 Apple parts that is **0.90–0.92× in CB24** (M5 199, M5 Pro 201) and **~1.0× in GB6** (4,195–4,295). It is ahead of X2 Elite Extreme (151 / 3,826) and the 388H.
  - In V1's 2028 launch year it meets M7-class parts (`skus/launch-landscape-2028.md`).
  - V8 HyperBOOST (2.31×, cpu/07) would give CB24 ~300, but it lasts only 8–40 ms per burst, so a sustained ST benchmark would not show it.
  - DN-1 still applies: DP (1.41×) edges UHP (1.39×).
  - These are numbers only. Whether to raise the UHP IPC claim or keep V8 as UHP's edge is Francis's call.
- **SM-2: MT capacity per printed watt is backed by the decided node factors (coordinator physics read, Dec 16 01:46Z).**
  - X9-599HKX is ~28,400 CB24-eq at 176 W, i.e. ~161 per W. A 275HX is 1,931 at 160 W (~12 per W) and a 9955HX ~2,026, so X9 is **~13×** per watt.
  - U9-595HX is ~4,480 at 53 W (~85 per W). I9-595HK is ~2,510 at 130 W (~19 per W).
  - Per core, X9 is ~74 CB24-eq at ~0.4 W, against the 275HX's ~92 at ~6.7 W. That is ~80% of the per-core throughput at ~1/16 of the power, about 13× per-core efficiency.
  - **Route (decided canon):**
    - 04A Dirac-source steep slope plus 06E Inversa NC-FET (~0.3–0.4 V) restore Dennard scaling, worth ~3–4× in V².
    - 04A's ~3× energy factor.
    - Wide-but-slow cores at the efficiency point (288 SPE cores carry ~60% of X9's P-core equivalents).
    - Together these give ~10–15×.
  - **Condition: GPU, NPU and ZAM mostly idle.** The hub-tiles roll-up (`research-overnight/v1-hub-tiles/POWER-ROLLUPS.md` §1) shows that at 176 W with the 4 E1080s (60 W), ZAM (45–54 W) and the rest at full load, the 376 cores get only **29–53 W** (0.08–0.14 W per core). That is ~1/5–1/3 of the ~0.4 W per core the full capacity assumes. With ZAM idle the cores get 0.22–0.26 W each. On the dock (Unleashed 2,000 W), the same roll-up leaves 460–482 W for cores (~1.2–1.3 W each), which covers full MT capacity.
- **SM-3 (Strength / Extend): a laptop-package workstation.** At its capacity, X9's MT is ~3× a 96-core Threadripper PRO 9995WX, and U9's is ~1.9× an M5 Pro. These are the strongest CPU hero lines V1's own numbers support.

## Per-SKU table (all 107)

| SKU | Cores (UHP/DP/SPE/UHE/LPE) | ST × PTL P | CB24 ST eq. | CB24 MT eq. (DP SMT 1.0 / 1.3 / 2.0) | Max Turbo W | MT eq. per W |
|---|---|---|---|---|---|---|
| A3-533U | 6 (0/0/0/0/6) | 0.47 | 61 | 279 / **279** / 279 | 2 | 140 |
| A3-534V | 6 (0/0/0/0/6) | 0.47 | 61 | 279 / **279** / 279 | 2 | 140 |
| A3-535UL | 6 (0/0/0/0/6) | 0.49 | 63 | 291 / **291** / 291 | 2 | 146 |
| A3-536UXL | 6 (0/0/0/0/6) | 0.49 | 63 | 291 / **291** / 291 | 2 | 146 |
| A3-537VL | 6 (0/0/0/0/6) | 0.47 | 61 | 279 / **279** / 279 | 2 | 140 |
| A3-538VXL | 6 (0/0/0/0/6) | 0.47 | 61 | 279 / **279** / 279 | 2 | 140 |
| A5-553U | 7 (0/0/0/1/6) | 0.61 | 79 | 387 / **387** / 387 | 2 | 194 |
| A5-554V | 7 (0/0/0/1/6) | 0.59 | 76 | 373 / **373** / 373 | 2 | 186 |
| A5-555UL | 7 (0/0/0/1/6) | 0.61 | 79 | 387 / **387** / 387 | 2 | 194 |
| A5-556UXL | 7 (0/0/0/1/6) | 0.61 | 79 | 399 / **399** / 399 | 2 | 200 |
| A5-557VL | 7 (0/0/0/1/6) | 0.59 | 76 | 385 / **385** / 385 | 2 | 192 |
| A5-558VXL | 7 (0/0/0/1/6) | 0.61 | 79 | 387 / **387** / 387 | 2 | 194 |
| A7-573U | 8 (0/0/0/2/6) | 0.64 | 84 | 455 / **455** / 455 | 3 | 152 |
| A7-574V | 8 (0/0/0/2/6) | 0.64 | 84 | 443 / **443** / 443 | 3 | 148 |
| A7-575UL | 8 (0/0/0/2/6) | 0.66 | 86 | 459 / **459** / 459 | 3 | 153 |
| A7-576UXL | 8 (0/0/0/2/6) | 0.66 | 86 | 471 / **471** / 471 | 3 | 157 |
| A7-577VL | 8 (0/0/0/2/6) | 0.64 | 84 | 455 / **455** / 455 | 3 | 152 |
| A7-578VXL | 8 (0/0/0/2/6) | 0.64 | 84 | 455 / **455** / 455 | 3 | 152 |
| A9-593U | 8 (0/0/0/3/5) | 0.7 | 91 | 482 / **482** / 482 | 3 | 161 |
| A9-594V | 8 (0/0/0/3/5) | 0.68 | 89 | 466 / **466** / 466 | 3 | 155 |
| A9-595UL | 8 (0/0/0/3/5) | 0.7 | 91 | 482 / **482** / 482 | 3 | 161 |
| A9-596UXL | 8 (0/0/0/3/5) | 0.72 | 94 | 498 / **498** / 498 | 3 | 166 |
| A9-597VL | 8 (0/0/0/3/5) | 0.7 | 91 | 482 / **482** / 482 | 3 | 161 |
| A9-598VXL | 8 (0/0/0/3/5) | 0.7 | 91 | 482 / **482** / 482 | 3 | 161 |
| C3-533U | 4 (0/0/0/2/2) | 0.84 | 109 | 276 / **276** / 276 | 5 | 55 |
| C3-534H | 4 (0/0/0/2/2) | 0.9 | 117 | 292 / **292** / 292 | 9 | 32 |
| C3-535V | 4 (0/0/0/2/2) | 0.82 | 106 | 268 / **268** / 268 | 5 | 54 |
| C5-553U | 6 (0/0/0/3/3) | 0.84 | 109 | 414 / **414** / 414 | 7 | 59 |
| C5-554H | 6 (0/0/0/3/3) | 0.9 | 117 | 437 / **437** / 437 | 10 | 44 |
| C5-555V | 6 (0/0/0/3/3) | 0.82 | 106 | 402 / **402** / 402 | 7 | 57 |
| C7-573U | 8 (0/0/0/4/4) | 0.84 | 109 | 552 / **552** / 552 | 9 | 61 |
| C7-574H | 8 (0/0/0/4/4) | 0.9 | 117 | 583 / **583** / 583 | 14 | 42 |
| C7-575V | 8 (0/0/0/4/4) | 0.82 | 106 | 536 / **536** / 536 | 9 | 60 |
| C9-593U | 9 (0/0/0/4/5) | 0.84 | 109 | 606 / **606** / 606 | 10 | 61 |
| C9-594H | 9 (0/0/0/4/5) | 0.9 | 117 | 640 / **640** / 640 | 15 | 43 |
| C9-595V | 9 (0/0/0/4/5) | 0.82 | 106 | 588 / **588** / 588 | 9 | 65 |
| I3-533H | 6 (4/2/0/0/0) | 1.33 | 172 | 787 / **866** / 1051 | 32 | 27 |
| I3-534HX | 6 (4/2/0/0/0) | 1.38 | 179 | 816 / **899** / 1091 | 47 | 19 |
| I3-535HK | 6 (4/2/0/0/0) | 1.38 | 179 | 816 / **899** / 1091 | 54 | 17 |
| I3-536F | 6 (4/2/0/0/0) | 1.35 | 176 | 802 / **883** / 1071 | 50 | 18 |
| I3-537T | 6 (4/2/0/0/0) | 1.22 | 158 | 720 / **792** / 962 | 25 | 32 |
| I5-553H | 10 (6/4/0/0/0) | 1.33 | 172 | 1313 / **1471** / 1839 | 41 | 36 |
| I5-554HX | 10 (6/4/0/0/0) | 1.38 | 179 | 1362 / **1526** / 1910 | 61 | 25 |
| I5-555HK | 10 (6/4/0/0/0) | 1.38 | 179 | 1362 / **1526** / 1910 | 68 | 22 |
| I5-556F | 10 (6/4/0/0/0) | 1.35 | 176 | 1337 / **1498** / 1875 | 65 | 23 |
| I5-557T | 10 (6/4/0/0/0) | 1.22 | 158 | 1201 / **1346** / 1685 | 32 | 42 |
| I7-573H | 12 (8/4/0/0/0) | 1.33 | 172 | 1575 / **1733** / 2101 | 59 | 29 |
| I7-574HX | 12 (8/4/0/0/0) | 1.38 | 179 | 1633 / **1797** / 2181 | 88 | 20 |
| I7-575HK | 12 (8/4/0/0/0) | 1.38 | 179 | 1633 / **1797** / 2181 | 99 | 18 |
| I7-576F | 12 (8/4/0/0/0) | 1.35 | 176 | 1604 / **1765** / 2141 | 94 | 19 |
| I7-577T | 12 (8/4/0/0/0) | 1.22 | 158 | 1440 / **1585** / 1923 | 47 | 34 |
| I9-593H | 16 (8/8/0/0/0) | 1.33 | 172 | 2101 / **2417** / 3155 | 77 | 31 |
| I9-594HX | 16 (8/8/0/0/0) | 1.38 | 179 | 2181 / **2510** / 3278 | 115 | 22 |
| I9-595HK | 16 (8/8/0/0/0) | 1.38 | 179 | 2181 / **2510** / 3278 | 130 | 19 |
| I9-596F | 16 (8/8/0/0/0) | 1.35 | 176 | 2141 / **2464** / 3216 | 122 | 20 |
| I9-597T | 16 (8/8/0/0/0) | 1.22 | 158 | 1923 / **2214** / 2891 | 61 | 36 |
| P3-533H | 7 (0/0/0/2/5) | 0.8 | 104 | 442 / **442** / 442 | 5 | 88 |
| P3-534DX | 7 (0/0/0/2/5) | 0.84 | 109 | 470 / **470** / 470 | 7 | 67 |
| P3-535HL | 7 (0/0/0/2/5) | 0.8 | 104 | 452 / **452** / 452 | 5 | 90 |
| P3-536HXL | 7 (0/0/0/2/5) | 0.82 | 106 | 456 / **456** / 456 | 5 | 91 |
| P3-537DXL | 7 (0/0/0/2/5) | 0.84 | 109 | 470 / **470** / 470 | 7 | 67 |
| P3-538DXXL | 7 (0/0/0/2/5) | 0.86 | 112 | 484 / **484** / 484 | 7 | 69 |
| P5-553H | 8 (0/0/0/2/6) | 0.86 | 112 | 510 / **510** / 510 | 5 | 102 |
| P5-554DX | 8 (0/0/0/2/6) | 0.9 | 117 | 542 / **542** / 542 | 9 | 60 |
| P5-555HL | 8 (0/0/0/2/6) | 0.86 | 112 | 522 / **522** / 522 | 5 | 104 |
| P5-556HXL | 8 (0/0/0/2/6) | 0.88 | 114 | 526 / **526** / 526 | 5 | 105 |
| P5-557DXL | 8 (0/0/0/2/6) | 0.9 | 117 | 542 / **542** / 542 | 9 | 60 |
| P5-558DXXL | 8 (0/0/0/2/6) | 0.92 | 119 | 558 / **558** / 558 | 9 | 62 |
| P7-573H | 10 (0/0/0/2/8) | 0.88 | 114 | 627 / **627** / 627 | 5 | 125 |
| P7-574DX | 10 (0/0/0/2/8) | 0.92 | 119 | 667 / **667** / 667 | 9 | 74 |
| P7-575HL | 10 (0/0/0/2/8) | 0.88 | 114 | 643 / **643** / 643 | 5 | 129 |
| P7-576HXL | 10 (0/0/0/2/8) | 0.9 | 117 | 647 / **647** / 647 | 5 | 129 |
| P7-577DXL | 10 (0/0/0/2/8) | 0.92 | 119 | 667 / **667** / 667 | 9 | 74 |
| P7-578DXXL | 10 (0/0/0/2/8) | 0.94 | 122 | 687 / **687** / 687 | 9 | 76 |
| P9-593H | 10 (0/0/0/4/6) | 0.94 | 122 | 712 / **712** / 712 | 7 | 102 |
| P9-594DX | 10 (0/0/0/4/6) | 0.98 | 127 | 751 / **751** / 751 | 12 | 63 |
| P9-595HL | 10 (0/0/0/4/6) | 0.94 | 122 | 724 / **724** / 724 | 7 | 103 |
| P9-596HXL | 10 (0/0/0/4/6) | 0.96 | 124 | 732 / **732** / 732 | 7 | 105 |
| P9-597DXL | 10 (0/0/0/4/6) | 1 | 129 | 759 / **759** / 759 | 12 | 63 |
| P9-598DXXL | 10 (0/0/0/4/6) | 1 | 129 | 771 / **771** / 771 | 12 | 64 |
| P9-599HF | 9 (0/0/0/3/6) | 0.94 | 122 | 631 / **631** / 631 | 10 | 63 |
| U3-533U | 21 (2/2/9/4/4) | 1.27 | 165 | 1529 / **1605** / 1782 | 9 | 178 |
| U3-534H | 21 (2/2/9/4/4) | 1.33 | 172 | 1615 / **1694** / 1878 | 14 | 121 |
| U3-535HX | 21 (2/2/9/4/4) | 1.38 | 179 | 1666 / **1748** / 1940 | 35 | 50 |
| U3-536HK | 21 (2/2/9/4/4) | 1.38 | 179 | 1696 / **1779** / 1971 | 23 | 77 |
| U3-537V | 21 (2/2/9/4/4) | 1.24 | 162 | 1503 / **1578** / 1751 | 9 | 175 |
| U5-553U | 32 (4/2/18/4/4) | 1.27 | 165 | 2254 / **2330** / 2507 | 11 | 212 |
| U5-554H | 32 (4/2/18/4/4) | 1.33 | 172 | 2383 / **2462** / 2647 | 16 | 154 |
| U5-555HX | 32 (4/2/18/4/4) | 1.38 | 179 | 2458 / **2540** / 2732 | 40 | 64 |
| U5-556HK | 32 (4/2/18/4/4) | 1.38 | 179 | 2504 / **2586** / 2778 | 27 | 96 |
| U5-557V | 32 (4/2/18/4/4) | 1.24 | 162 | 2224 / **2298** / 2471 | 9 | 255 |
| U7-573U | 43 (6/2/27/4/4) | 1.27 | 165 | 2979 / **3055** / 3232 | 14 | 218 |
| U7-574H | 43 (6/2/27/4/4) | 1.33 | 172 | 3152 / **3231** / 3415 | 20 | 162 |
| U7-575HX | 43 (6/2/27/4/4) | 1.38 | 179 | 3251 / **3333** / 3525 | 46 | 72 |
| U7-576HK | 43 (6/2/27/4/4) | 1.38 | 179 | 3311 / **3394** / 3586 | 34 | 100 |
| U7-577V | 43 (6/2/27/4/4) | 1.24 | 162 | 2944 / **3018** / 3191 | 13 | 232 |
| U9-593U | 56 (8/4/36/4/4) | 1.27 | 165 | 3957 / **4108** / 4462 | 18 | 228 |
| U9-594H | 56 (8/4/36/4/4) | 1.33 | 172 | 4184 / **4342** / 4711 | 25 | 174 |
| U9-595HX | 56 (8/4/36/4/4) | 1.38 | 179 | 4318 / **4482** / 4866 | 53 | 85 |
| U9-596HK | 56 (8/4/36/4/4) | 1.38 | 179 | 4393 / **4558** / 4941 | 43 | 106 |
| U9-597V | 56 (8/4/36/4/4) | 1.24 | 162 | 3912 / **4060** / 4406 | 14 | 290 |
| X7-577HX | 204 (16/12/144/16/16) | 1.38 | 179 | 14553 / **15046** / 16198 | 95 | 158 |
| X7-578HK | 204 (16/12/144/16/16) | 1.38 | 179 | 14854 / **15348** / 16499 | 87 | 176 |
| X7-579HKX | 204 (16/12/144/16/16) | 1.41 | 183 | 14924 / **15427** / 16601 | 116 | 133 |
| X9-597HX | 376 (32/24/288/16/16) | 1.38 | 179 | 26710 / **27697** / 29999 | 146 | 190 |
| X9-598HK | 376 (32/24/288/16/16) | 1.38 | 179 | 27250 / **28237** / 30540 | 129 | 219 |
| X9-599HKX | 376 (32/24/288/16/16) | 1.41 | 183 | 27388 / **28394** / 30742 | 176 | 161 |

Script: `cpu/12-st-mt-vs-real.js.txt` (calls `buildModel()` on every code; the generator is not run).
