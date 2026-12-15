# Hero numbers: the 6 family flagships (V1, as the SKU pages print them)

Research only, not V2. Source: `skus/sku-matrix.csv` (= `scripts/eventide-sku-model.js` on main e240fba, byte-identical to the pages). The flagship is the highest-priced SKU in each family. Comparison parts are general knowledge unless an R-number is given. This file gives numbers only. Physics is the coordinator's call.

Sys TOPS on the SKU pages = HNPU + LPNPU + GNA. It excludes the Elementalist (XMX5) and Druid (XMX4E) TOPS, which are printed separately (AI-1…AI-6).

| | C9-594H | I9-595HK | U9-595HX | X9-599HKX | A9-596UXL | P9-598DXXL |
|---|---|---|---|---|---|---|
| Family | Core 500 | Core i500 | Core Ultra 500 | Core Xeon 500 | Atom 500 | Atom Ultra 500 |
| Price | $409 | $510 | $800 | $9,480 | $348 | $994 |
| Cores / threads | 9 / 9 | 16 / 24 | 56 / 60 | 376 / 400 | 8 / 8 | 10 / 10 |
| Top CPU clock | UHE 4.6 | UHP 5.9, V8 9.9 | UHP 5.9, V8 9.8 | UHP 6.0, V8 10.0 | UHE 3.7 | UHE 5.1 |
| Kache | 3 GB | 4 GB | 4 GB | 4 GB | — | — |
| Elementalist | — | — | 1× E1080 @ 2.30 | 4× E1080 @ 2.45 | — | — |
| GPU shaders | — | — | 112,640 | 450,560 | — | — |
| GPU TOPS (XMX5) | — | — | 16,896 | 67,584 | — | — |
| Druid | D390 14 cores @ 1.87 | D390 @ 1.87 | D390 @ 1.87 | D390 LP @ 1.87 | D390 @ 1.87 | D390 @ 1.87 |
| HNPU / LPNPU / GNA | 36 / 88 / 5 | 0 / 0 / 5 | 224 / 32 / 7 | 256 / 88 / 8 | 0 / 88 / 5 | 0 / 88 / 5 |
| Sys TOPS | 129 | 5 | 263 | 352 | 93 | 94 |
| Memory | ZAM 72 GB, 4,125 GB/s | DDR6 256 GB | ZAM 512 GB + DDR6 1 TB, 4,813 GB/s | ZAM 2 TB + DDR6 1 TB, 5,500 GB/s | LPDDR6X 48 GB | LPDDR6X 56 GB |
| Displays / max | 2, 5K@240 | 2, 5K@240 | 4, 8K@480 | 6, 16K@1200 | 2, 5K@240 | 2, 5K@240 |
| PCIe | 6.0 | 6.0 | 6.0 | 7.0 | 6.0 | 6.0 |
| Balanced / Perf / Unleashed W | 9 / 15 / — | 72 / 130 / 300 | 21 / 53 / — | 55 / 176 / 2,000 | 2 / 3 / — | 7 / 12 / — |

## One line per flagship against today's parts

- **C9-594H ($409, 9 W)**: 9 cores and 129 Sys TOPS at 9 W, with 72 GB of ZAM at ~4.1 TB/s. Today's thin-and-light parts run LPDDR5X at ~0.1–0.14 TB/s, so the memory number is the hero, ~30–40× (general knowledge).
- **I9-595HK ($510)**: 16C/24T, 5.9 GHz, and V8 9.9 GHz under the 9,206 MHz helium record (R23). The 285K ($589, 24C/24T, 5.7 GHz) is the price anchor. The hero is clock and SMT (Intel's own SMT returns in 2028, R22).
- **U9-595HX ($800)**: one full E1080 (112,640 shaders, ~5× a 5090 by unit math, GD-1) plus 56 cores and 512 GB ZAM. The nearest real part is the Ryzen AI Max+ 395 (16C, 40 CU, 128 GB unified; general knowledge). The hero is a desktop-class-plus GPU in a laptop SoC at $800.
- **X9-599HKX ($9,480, 2 kW)**: 376 cores (vs 6990E+ 288, R23), 4 tiles as one GPU (routes in `efficiency/gpu-backing-routes.md`), 2 TB ZAM, PCIe 7.0 and 16K@1200. The hero is workstation plus AI box in one package.
- **A9-596UXL ($348, 2–3 W)**: 8 cores, 88 TOPS LPNPU and a D390 at phone power. The hero is TOPS per watt (LPNPU route in `efficiency/backing-routes.md`).
- **P9-598DXXL ($994)**: 10 cores with UHE 5.1 GHz at 7 W balanced, PTL P-core clock parity (UHE route), 56 GB LPDDR6X. The hero is laptop-class single-thread in a phone-class envelope.

## Things to know before quoting a hero number (all already logged)

- X9 GPU TOPS prints 67,584 on the SKU but 67,830 on the lineup (GD-4: 9.6 vs 9.635 per unit).
- E1080 SKU boost (2.30 / 2.45) sits below the lineup's 2.5–3.3 GHz. The reading is sustained in-package vs rated tile boost (`gpu/07-sku-clock-readings.md`).
- I9 has an HNPU of 0 and Sys TOPS of 5, so it is the lowest-AI flagship despite costing more than C9. Its AI is Druid XMX4E only (AI-5/AI-6 context).
- The 16K@1200 output holds on only 2 SKUs, X9-597HX and X9-599HKX (DI-1).
- The Atom "ZAM GB/s" field is model-internal; its pages don't print bandwidth (ME-2).
