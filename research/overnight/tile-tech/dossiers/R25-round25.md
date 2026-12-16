# Round 25: top 10 cross-sized on the per-family cases (same basis as missing-tiles r70-r76)

Status: all PROPOSED. Script sims/round25_families.py. SKU power figures come from the V1 SKU pages; I read X7-579HKX directly: Supersaver 0.5 W, Efficiency 4.1 W, Balanced 45 W, Performance 116 W, Unleashed 1,100 W. Others are from missing-tiles r71/r72/r75. ZAM stack counts follow the kept ladder (X9 8, X7/U9 6, C 2). I9-594HX uses DDR6 and P9-599HF LPDDR6X (V1: no ZAM). Per-stack figures are from C66 (A for non-X9 stack heights).

## ZAM-driven items (R4-4, R10-1)
| SKU | ZAM SR std → 10× (share of Supersaver 0.5 W) | Retention needed (C81 basis) | ZAM idle → R10-1 (share of Efficiency) |
|---|---|---|---|
| X9-599HKX | 1.29 → 0.13 W (258% → 26%) | ≥5.9× | 6.4 → 1.76 W (112% → 31% of 5.7 W) |
| X7-579HKX | 0.97 → 0.10 W (193% → 19%) | ≥4.4× | 4.8 → 1.32 W (117% → 32% of 4.1 W) |
| **U9-594H** | 0.97 → 0.10 W (193% → 19%) | ≥4.4× | 4.8 → **1.32 W (53% of 2.5 W)**; + R11-1 1.17 W; + R12-1 **0.99 W (40%)** |
| C9-594H | 0.32 → 0.03 W (64% → 6%) | ≥1.5× | 1.6 → 0.44 W (94% → 26% of 1.7 W) |
| I9-594HX | DDR6, n/a | standard DDR6 SR (A) | n/a |
| P9-599HF | LPDDR6X, n/a (PH1 PASR) | n/a | n/a |

**Findings**
1. **The X9 sets the retention requirement.** At ≥5.9×, every ZAM SKU passes. C9 would need only 1.5×.
2. **U9-594H is the tightest Efficiency case, not X9.** Six stacks against a 2.5 W budget leave ZAM at 53% of Efficiency even with R10-1. Here R11-1 and R12-1 are real margin (→ 40%). Both are strictly power-down states inside powered stacks: every stack stays powered, refresh and contents stay intact, and DVFS keeps full capacity. Neither is gating. Whether R12-1's domain idling fits that rule is still Francis's call (Q7), and U9 is where his answer matters most.
3. Without R10-1, X9, X7 and U9 all exceed their Efficiency budget on ZAM idle alone, and C9 uses 94% of its budget. **R10-1 is needed on every ZAM SKU.**

## The other top-10 items by family
| Item | X9 | X7 | U9-594H | C9-594H | I9-594HX | P9-599HF | Xeon (X9 SKUs) |
|---|---|---|---|---|---|---|---|
| R15-1 / R21-1 directors | yes | yes | yes | yes | yes | R21-1 (PH1) | load case only; idle matters less |
| R4-5 IVR + bypass | required (2 kW) | 1.1 kW: 63 W loss, ~89 °C per r70 (margin) | no Unleashed: n/a | n/a | n/a (115 W board VR) | n/a | dock/server feed; same chain |
| F1 rings | critical both | critical both | battery-critical | battery-critical | battery-critical | battery-critical (fewer λ, A) | critical at load |
| R2-ZAM-1 cool banks | 42 TB/s peak | if ZAM peak docked | n/a | n/a | n/a | n/a | yes |
| A1 V8 Redline | yes | yes (8 UHP, 8-40 ms windows) | no V8 | no V8 | no V8 | no V8 | per Unleashed |
| N2 Draft & Verify | yes | yes | yes | yes | yes | yes (LPDDR: energy/token ×~1) | yes |
| T2 Dispatch Ledger | yes | yes | yes | small | yes | small | **most** (376 cores, storms) |
| R2-IPU-1 IGZO eSRAM | yes | yes | yes | if IPU present | if IPU present | yes | no camera |

**Net:** R4-4, R10-1, F1, N2 and the directors (R15-1/R21-1) apply across the line. R4-5, R2-ZAM-1 and A1 are X9/X7 (and Xeon) only. The one change in emphasis is that **U9-594H, not X9, is where ZAM idle bites hardest.**
