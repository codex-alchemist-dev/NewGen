# Evidence briefs (Dec 16, research only, not V2)

One brief per TOP-10 product question. **Start with `DEPENDENCIES.md`** for a suggested ruling order (some answers change what others mean). `IMPACT.md` counts the SKU pages each option touches. Each lays out what V1 says on every side (verbatim where possible), the SKU-model facts, readings V1 supports (Backed / Backed with a reading / Extend), the points that need a call, and options. **No rulings**: every answer is Francis's.

| # | Question | Brief | Headline fact |
|---|---|---|---|
| 1 | Which GPU lineup is canon? | `H1-gpu-lineup-evidence.md` | Only E1080 and D390 agree everywhere; overview ladder is self-consistent (E770 48 cores ↔ "rivals 5090" ↔ E1080 ~5×); SKU model's small `GPU_CLASS` entries are unused |
| 2 | Undocked vs docked | `Q2-undocked-vs-docked-evidence.md` | V1 already defines battery / adapter / dock with E1080 tile counts per profile (Balanced 1, Performance 1–2, Unleashed 4); X9-597HX has 4 tiles and no dock mode |
| 3 | Xeon mobile or socketed | `Q3-xeon-form-factor-evidence.md` | Family: "Mobile supercomputer, OEM/SI workstation channel"; SKU: FCLGA, 1S–8S, 4 UPI, datacenter cooling |
| 4 | i500 without LP Island | `Q4-core-i500-no-lp-island-evidence.md` | 9 SKU rows need LP cores, LPNPU or BionzXR that the family page removes |
| 5 | Unleashed + GPU | `Q5-unleashed-plus-gpu-evidence.md` | Below Xeon no SKU has both; V1's legend already defines HKX = "Unlocked mobile with higher end GPU" |
| 6 | ST lead core | `Q6-st-lead-core-evidence.md` | DP 1.41× vs UHP 1.39× PTL at turbo; UHP at 6.5 GHz would be 1.50× |
| 7 | Atom core counts | `Q7-atom-core-counts-evidence.md` | Family: P7 7-core foldable, UHE ≤ 2; model: A9 3+5, P9 4+6, P9-599HF 3+6 foldable (legend agrees with model) |
| 8 | V8 scope | `Q8-v8-scope-evidence.md` | Same "all 8 UHP" row on 46 SKUs, 25 with < 8 UHP, 34 locked |
| 9 | Wi-Fi 7 or 8 | `Q9-wifi8-evidence.md` | Wi-Fi 8 is a reliability/latency generation; Killer S1's own features already aim there |
| 10 | Kache per tier | `Q10-kache-per-tier-evidence.md` | Architecture: 4 GB, ~8 ns; SKUs: 0.5–4 GB, 9/12 ns; X7 3 GB < U9/I9 4 GB |

## Runners-up

| Topic | Brief | Headline fact |
|---|---|---|
| NPU headline + Core Ultra NPUs | `R1-npu-headline-evidence.md` | 256 = HNPU (INT2), 344 = +LPNPU, 352 = +GNA; Core Ultra tops out at 237 with a 20–32 TOPS LPNPU |
| XMX5 TOPS basis | (open in V2; V1 facts in `ai/tops-precision.md`, `gpu/09-second-sweep.md` SW-2) | not re-briefed here: Francis already has it in the V2 queue |
| SPE AVX-512 FMA ports | `../cpu/10-spe-avx512-flops.md` (already brief-shaped) | 1 port = 33 TFLOPS FP32 on X9 at 3.6 GHz, 2 ports = 66; "Server Farm" Backed either way |
| Camera ceiling | `../media/media-display-vs-real.md` MV-3 | IPU 160–201 MP vs a real 2026 phone ISP at 320 MP |
| Max memory (DDR6 +1 or +2 TB) | (open in V2; ZAM 2 TB approved Dec 16) | not re-briefed here |

New IDs logged while writing these: DK-1..4 (dock context, unused GPU classes), NC-6..10 (spelling and per-row name issues) in INCONSISTENCIES.md.
- [SPOT-AUDIT-0857Z.md](SPOT-AUDIT-0857Z.md): brief counts re-checked against the model; all match.
