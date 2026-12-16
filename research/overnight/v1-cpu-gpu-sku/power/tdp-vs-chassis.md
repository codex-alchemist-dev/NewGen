# V1 package power vs real chassis classes (all 107 SKUs)

This is research only, not V2, and gives numbers only. The thermal physics call belongs to the coordinator.

V1's "Processor Base Power" and "Maximum Turbo Power" come from the generator (`tdp.balanced` and `tdp.performance`). They are **whole-package** watts, covering the CPU, GPU tiles, NPU and everything else on the package. The real comparisons below are therefore made against the whole system budget of each chassis class: CPU plus iGPU for thin designs, and CPU plus dGPU for HX and workstation designs. All real figures were web-checked on Dec 16 2026 (R34).

## Real chassis classes (R34)

| Class | Real reference | Sustained | Burst |
|---|---|---|---|
| Phone | Compact phone skin limit ~6 W sustained ([wccftech](https://wccftech.com/new-results-show-smartphone-thermal-capabilities-have-hit-a-wall-in-cooling-chipsets/amp/)); Snapdragon 8 Elite Gen 5 at ~19 W CPU multi-core and ~12 W GPU ([Notebookcheck](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html)) | ~4–6 W | 15–30 W |
| Fanless tablet / thin | Core Ultra 7 258V: Minimum Assured Power 8 W, base 17 W, Maximum Turbo Power 37 W ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/240957/specifications.html)) | 8 W fanless | 37 W |
| Thin-and-light (2026) | Core Ultra X9 388H (Panther Lake): minimum 15 W, base 25 W, PL2 80 W ([Notebookcheck](https://www.notebookcheck.net/Intel-Core-Ultra-X9-388H-Processor-Benchmarks-and-Specs.1148259.0.html)) | 15–25 W | 80 W |
| 16" HX (CPU only) | Core Ultra 9 275HX: base 55 W, Maximum Turbo Power 160 W, Minimum Assured Power 45 W, 105 °C ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/242293/intel-core-ultra-9-processor-275hx-36m-cache-up-to-5-40-ghz/specifications.html)) | 55 W | 160 W |
| 18" flagship (whole system) | MSI Titan 18 HX AI: ~261 W combined CPU and GPU sustained (285HX at 200 W PL1 / 220 W PL2, RTX 5090 Laptop at 175 W), 400 W adapter, CPU drops to 55 W on battery ([Notebookcheck](https://www.notebookcheck.net/MSI-Titan-18-HX-AI-A2XWJG-Review-No-holds-barred-Core-Ultra-9-285HX-and-175-W-RTX-5090-Laptop-performance.1010632.0.html)) | ~260 W | ~260 W+ |

## V1 per family and suffix (generator, package watts)

| Family (Use Conditions) | Suffix | Base W | Max Turbo W | Real class | Base vs class sustained | Turbo vs class burst |
|---|---|---|---|---|---|---|
| Atom 500 (Phone / Tablet) | U, UL, UXL, V, VL, VXL | 1–2 | 2–3 | Phone | 0.2–0.5× of ~4–6 W | 0.1–0.2× |
| Atom Ultra 500 (Phone / Tablet) | H, HL, HXL | 3–4 | 5–7 | Phone | 0.5–1.0× | 0.2–0.5× |
| | DX, DXL, DXXL | 4–7 | 7–12 | Phone | 0.7–**1.75×** | 0.2–0.8× |
| | HF (foldable) | 6 | 10 | Phone / foldable | 1.0–1.5× | 0.3–0.7× |
| Core 500 (Tablet / Laptop) | U, V | 3–6 | 5–10 | Fanless tablet | 0.4–0.75× of 8 W | 0.1–0.3× of 37 W |
| | H | 5–9 | 9–15 | Fanless / thin | 0.6–1.1× of 8 W | 0.2–0.4× |
| Core Ultra 500 (Premium Laptop / Tablet) | U, V | 5–10 | 9–18 | Thin-and-light | 0.2–0.6× of 17–25 W | 0.1–0.5× |
| | H | 8–14 | 14–25 | Thin-and-light | 0.3–0.8× | 0.2–0.7× |
| | HX (Elementalist) | 11–21 | 35–53 | Thin-and-light | 0.4–1.2× | 0.4–0.7× of 80 W |
| | HK (Unleashed 300 W docked) | 13–24 | 23–43 | Thin-and-light | 0.5–1.4× | 0.3–0.5× |
| Core i500 (Laptop) | H | 18–43 | 32–77 | 16" H/HX | 0.3–0.8× of 55 W | 0.2–0.5× of 160 W |
| | HX | 26–64 | 47–115 | 16" HX | 0.5–1.2× | 0.3–0.7× |
| | HK | 30–72 | 54–130 | 16" HX | 0.5–1.3× | 0.3–0.8× |
| | F, T (vertical "Desktop") | 14–68 | 25–122 | Desktop | n/a | n/a |
| Core Xeon 500 (Workstation Laptop / Workstation) | HX | 34–41 | 95–146 | 18" flagship system | 0.13–0.16× of ~260 W | 0.4–0.6× |
| | HK | 38–47 | 87–129 | 18" flagship system | 0.15–0.18× | 0.3–0.5× |
| | HKX | 45–55 | 116–176 | 18" flagship system | 0.17–0.21× | 0.45–**0.68×** |

## What the check shows

- **The whole V1 ladder fits real chassis on the undocked rungs (Backed).** Every family's Maximum Turbo Power sits inside the real burst budget of its class. The only SKUs whose *base* reaches or passes a real sustained limit are the top phone parts (P9 DX/DXL/DXXL at 7 W, P9-599HF at 6 W, against ~4–6 W). They exceed the ~6 W upper figure by at most ~1 W, and the 4 W lower figure by up to 3 W.
- **Eventide's numbers include the GPU, but the real HX numbers do not.** The I9-595HK flagship runs the whole package at 130 W turbo, which is below a 275HX's CPU-only 160 W. X9-599HKX at 176 W uses 0.68× of what a real 2025 18" flagship system sustains for CPU plus dGPU (~261 W). This lines up with the 176 W undocked figure that is already canon (floorplan notes: 176 W laptop, Tj max 105 °C). So V1 claims its 4-tile GPU performance (GD-1, hero numbers) *inside a smaller real power envelope* than today's 18" machines use.
- **Atom is very conservative.** At 1–2 W base and 2–3 W turbo, it uses about a third of a real phone's sustained budget. That fits the Atom "efficiency-first, 06E only" positioning (Extend: Atom has ~3–4 W of real phone headroom left unused). **Cross-reference:** the hub-tiles thread's `ATOM-POWER.md` shows the other side. The *envelope* fits a phone, but V1's laptop-scale tile figures (Thread Director ~2–3 W typical, Druid 3 W floor, IPU 8.5 W active) don't fit *inside* Atom's 2–3 W. So the unused headroom is also where Atom's rescaled tile budgets would have to live.
- **The real "minimum assured" rung is higher than V1's floor.** Real Intel parts print a Minimum Assured Power of 8 W (258V), 15 W (388H) and 45 W (275HX). V1 prints 0.5 W (Core lines) and 0.05 W (Atom) under the label "Minimum Assured Power (Supersaver)". The two use the same words for different things: Intel's figure is the lowest PL1 an OEM may set, while V1's is the Supersaver floor. See TS-3.

## Findings

- **TS-1 (L): the HK vs HX order flips between families.** In Core Ultra and Xeon, HX has the higher Maximum Turbo Power (U9-595HX 53 W vs U9-596HK 43 W; X9-597HX 146 W vs X9-598HK 129 W), while HK has the higher base. In Core i500, HK is higher on both (I9 HK 72/130 vs HX 64/115). This extends L21.
  - *Reading (Backed with a reading):* in Core Ultra and Xeon, HX is the locked Elementalist tier (PW-1), so its undocked turbo has to carry a GPU tile. HK's headroom instead lives on the dock (Unleashed 300 W / 750–2,000 W). Core i500 has no Elementalist on HX, so HK leads there.
- **TS-2 (L): the F and T SKUs mix desktop and laptop labels.** All 8 Core i500 F/T SKUs print Vertical Segment "Desktop (F — Requires Discrete Graphics)" / "Desktop (T — Power-Optimized)", while Use Conditions says "Laptop". They are also the only SKUs with T Junction Max 100 °C; the other 99 print 105 °C. This matches the real Intel pattern, where desktop F/T parts run at 100 °C and mobile parts at 105 °C (Backed), so the item to settle is only the Use Conditions label.
- **TS-3 (L): "Minimum Assured Power" means two different things.** Real Intel uses it for the lowest PL1 an OEM may configure (8 / 15 / 45 W, R34). V1 uses it for the Supersaver floor (0.5 / 0.05 W). Both readings are internally consistent. This is a naming collision only, logged with the AF items.
- **TS-4 (pointer): how the thermal-solution text splits across SKUs.**
  - 6 Xeon SKUs: "Datacenter liquid / air, OEM-specified" (already M18 / skus.md #22).
  - 8 HK SKUs (Core i500, Core Ultra): "Unleashed dock (liquid-assisted) or OEM cooler".
  - The other 93: "OEM-specified".
  - Recorded as printed. The dock cooling canon is owned elsewhere (floorplan notes).

## Extend openings

- **E-TS-a.** "Flagship-laptop GPU performance at 0.68× a real 18" flagship's sustained power". This uses V1's own 176 W against the web-checked ~261 W.
- **E-TS-b.** "A 130 W whole-package i9 vs a 160 W CPU-only HX". This uses only numbers V1 already prints.

## Sources

- [Intel ARK: Core Ultra 9 275HX](https://www.intel.com/content/www/us/en/products/sku/242293/intel-core-ultra-9-processor-275hx-36m-cache-up-to-5-40-ghz/specifications.html)
- [Intel ARK: Core Ultra 7 258V](https://www.intel.com/content/www/us/en/products/sku/240957/specifications.html)
- [Notebookcheck: Core Ultra X9 388H](https://www.notebookcheck.net/Intel-Core-Ultra-X9-388H-Processor-Benchmarks-and-Specs.1148259.0.html)
- [Notebookcheck: MSI Titan 18 HX AI review](https://www.notebookcheck.net/MSI-Titan-18-HX-AI-A2XWJG-Review-No-holds-barred-Core-Ultra-9-285HX-and-175-W-RTX-5090-Laptop-performance.1010632.0.html)
- [Notebookcheck: Snapdragon 8 Elite Gen 5 efficiency](https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html)
- [wccftech: phone thermal limits](https://wccftech.com/new-results-show-smartphone-thermal-capabilities-have-hit-a-wall-in-cooling-chipsets/amp/)
