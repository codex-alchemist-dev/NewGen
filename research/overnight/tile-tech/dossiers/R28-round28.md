# Round 28: cross-check against the other two overnight folders (v1-hub-tiles, v1-cpu-gpu-sku)

Status: check only. No new items. Every row lists my item, their finding, and the result.

| My item / check | Their file and finding | Result |
|---|---|---|
| ZAM energy 1.2 pJ/bit (all ZAM checks) | hub-tiles MEMORY-POWER: V1 "−75% vs GDDR7" ≈ 1.1 pJ/bit; "V1 and V2 agree" | **Consistent.** |
| R4-4 / R10-1 / C75 (Supersaver 0.8 W vs 0.5 W) | cpu-gpu-sku INCONSISTENCIES BH-2: the 0.8 W is an in-rung value and 0.5 W the assured floor, "not a conflict" | **Consistent.** C75 treats 0.8 W as the reading case and C65 as the floor. |
| Q9 Druid power-cut vs floor; R18-3 context | INCONSISTENCIES M8 (Druid "3W sustained active floor" vs SKU "max ~3W active") and **L20** (D390 "no shutdown" vs "GPU-switch Safe (instant on/off)") | **Adds evidence to Q9.** V1 itself also says "instant on/off", which supports the power-cut reading with a fast resume. R18-3 stays context only. |
| R15-1 / R21-1 (director retention in 06E NV flops) | INCONSISTENCIES TD-4 / DM-4: V1 places the TD on 04A in some places and 14A-E in others | **Consistent with V2.** The project notes record the TD moved to 06E (approved). V1's node conflict is already settled there, and R21-1's use of the 06E flops follows it. |
| A1 V8 Redline, R25 family split (V8 only on X9/X7) | INCONSISTENCIES DN-4: 46 SKUs print a V8 clock, but only the 12 unlocked HK/HKX parts reach Unleashed | **Consistent.** R25 already limits A1 to the unlocked parts. |
| R13 fabric below the battery rung; F1 | hub-tiles FABRIC-LOAD: V1 448 Tbps × 0.08 pJ/bit = 35.8 W at full load; V1's "0.08 pJ/bit" may not include laser wall-plug | **Consistent and complementary.** R13's finding (the comb pump is the hidden floor) is the same open point as their laser wall-plug question, approached from the low-load side. The decided 10 fJ/bit stack is the V2 input. |
| C72 CPU line (Darkmont 0.18 W/core) | cpu-gpu-sku efficiency/cpu-backing-routes §4: 0.18 W backed at ~0.55 V, 0.8 GHz on 06E | **Consistent.** It agrees with the McPAT scaling in C72. |
| Lunar Eclipse UHE in the reading route (none) | hub-tiles LP-ISLAND-POWER: is "1.2-8 W" per core or per island? "Idle <0.2W (gate off)" | **No effect.** The reading route uses LPE only, as V1 says. |

**Net:** there are no conflicts with either folder. One piece of evidence strengthens a Francis question: V1's own "GPU-switch Safe (instant on/off)" bears on Q9. INDEX Q9 now cites it.
