# Round 22: Xeon 7 579HKX docked workstation day (Dec 16)

Research only, not V2. Every item is proposed; Francis decides. Model: `x7_dock_model.py` → `x7_dock_model.out`.

## Correction first
V1 gives the X7 a **1,100 W** Unleashed ceiling on the dock (X7-579HKX; X7-578HK is 750 W and X7-577HX is locked). The 2 kW case belongs to X9. So this round models X7 at 1,100 W, and shows X9 at 2 kW only for the heat comparison at the end.

## Inputs
- V1: 2× Elementalist E1080 (33,792 AI TOPS combined), Performance 116 W and Balanced 45 W on the adapter, V8 HyperBOOST 10 GHz, ZAM 1 TB, Kache 3 GB.
- Kept V2: the X7 ZAM ladder is 6 stacks at ~5.3 TB/s peak each. Sustained use is assumed at half clock (~15.9 TB/s), as the Elementalist doc keeps for X9 (A). ZAM costs 1.2 pJ/bit plus 0.08 pJ/bit of fabric.
- Day (all docked, A): render 3 h at the 1,100 W ceiling; build 2 h at ~400 W; LLM serving 3 h at ~750 W (70B INT4, batch 32, 8k context per user, kept XMX5 paged FP4 KV); office 4 h at Balanced 45 W; sleep 12 h.

## Result
| Activity | kWh | Share |
|---|---|---|
| Render | 3.30 | 50 % |
| LLM serving | 2.25 | 34 % |
| Build | 0.80 | 12 % |
| Office + sleep | 0.19 | 3 % |
| **Package total** | **6.54** | |

| Proposal | kWh/day | % of day | Note |
|---|---|---|---|
| **C1 + C5 on LLM serving** | **−1.81** | **−27.7 %** | Same tokens served in less time: 9,090 → 46,519 tok/s (5.1×). C1 alone 1.6×, C5 alone 2.7×. C5 is S (0.4 pJ/bit internal read) |
| **PW2 + A4**: DrGaN stages in the 48 V on-package chain | −0.32 | −4.9 % | R11: VR-chain loss 13.65 % → 8.7 % of load |
| **H1** ZAM row-grain activation | −0.16 | −2.5 % | R4: ~18.6 % of ZAM I/O energy; ZAM I/O is 13 % of the day |
| A4 schedule-aware regulators (+2.5-8 % V8 burst) | −0.04 | −0.6 % | Builds finish sooner |
| PH1-Z (a) in docked sleep | −0.01 | −0.1 % | Matters on battery, not on the dock |
| **All** | **−2.34** | **−35.8 %** | |

## Heat freed at the ceiling
| Package | PW2 conversion heat | H1 ZAM power | Total returned to CPU/GPU |
|---|---|---|---|
| X7 at 1,100 W | 54 W | 30 W | **85 W (7.7 % of the ceiling)** |
| X9 at 2,000 W (floorplan ZAM 20 TB/s) | 99 W | 38 W | **137 W (6.9 %)** |

## What matters at the high end
1. **LLM serving is where the memory proposals pay.** In batch serving the KV cache (21 GB a step here) rivals the weights (35 GB), so C1's eviction plus Kache placement gives 1.6× on its own, and C5's base-die GEMV stacks on top to 5.1×. On the phone and laptop these items were worth ~1-3 % of a day; on a serving workstation they are worth ~28 %.
2. **Power delivery is the steady win.** PW2 + A4 save ~5 % of every docked kWh and return ~7-8 % of the ceiling as usable compute watts. H1 adds ~30-38 W.
3. **Rendering, half the day, has no proposal of ours.** Path-tracing efficiency belongs to the Elementalist V2 work (kept RTU5, compression and stacked-SRAM items), so I don't propose anything there.
4. Battery items (PH1-Z, C10, CAM1) don't matter on the dock.

## Must come true
- Serving watts, render and build watts and the hours are assumptions (A). The serving result assumes the package drops to idle once the same tokens are served (energy ∝ time per step).
- C5's 3.2× needs ZAM internal reads at ≤0.4 pJ/bit (S). C1's Kache placement needs ~10 TB/s from Kache (floorplan budget; no V1 figure). The 4.2 GB of evicted KV fits the IGZO tiers (~9 GB on 3 GB Kache), not the SRAM hot tier.
- X7's 1,100 W thermal case has not been floorplanned (the floorplan thread covers X9). The heat-freed numbers are budget arithmetic, not HotSpot runs.
