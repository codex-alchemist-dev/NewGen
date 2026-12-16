# Round 120: PH3+TH3 assumption audit (skin-temperature limit + predictive skin throttle)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Items: PH3 (round7/16, line 23) predictive skin throttle on phones; TH3 (round12/21, line 31) skin-temperature AFFINITY limit.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of all V1 Eventide pages (hub, tiles, CPU/GPU, 107 SKU pages) for skin / surface / touch temperature / palm rest: **no skin-temperature limit anywhere** (hits were ROB, skinned geometry, skin tones). G.
- V1 states Tj max 105 C and the phone line "vapor chamber, throttles". Throttling is by junction temperature, not by surface temperature. G.
- Kept decisions: TH2 (audited r96) and A2 skin inputs (audited r109) already cover the *sensor inputs*. PH3+TH3 is only the *control law* on top. Not a re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Intel Core Series 3 (Panther Lake) datasheet has a "Skin Temperature Control (STC)" section under Thermal Management Features | G (title/menu only; body not loaded) | edc.intel.com, doc 913965 |
| Intel DTT/DPTF already runs skin-temperature participants and power-limit policies in platform firmware/OS | G | kernel.org intel_dptf sysfs doc; coreboot DPTF doc; AnandTech DPTF article |
| Android Thermal HAL 2.0 exposes skin, battery, GPU, CPU, USB sensors; calls skin "the most important system to track"; 7 throttle levels NONE..SHUTDOWN | G | source.android.com thermal-mitigation |
| Android NDK AThermal_getThermalHeadroom(forecastSeconds) forecasts headroom ahead in time | G (NDK reference page title; signature from memory) | developer.android.com/ndk/reference/group/thermal |
| IEC 62368-1 TS1 touch limits ~43 C for long continuous contact, ~48 C for metal held for short periods (Table 38 class) | A (exact table values not loaded; preview PDFs only) | IEC 62368-1 previews, UL touch-temp tech brief |

**Consequence:** on-SoC skin control is no longer novel by itself (Panther Lake STC, DTT). PH3+TH3 must be framed as an **extension**: the HWTD runs the RC skin model in hardware (director cores, <100 ns decisions per V1) and hands a *forecast* (seconds to the touch limit) to AFFINITY and to the OS headroom API, instead of a reactive firmware loop.

## 3. Numbers re-checked
Lumped phone model (A): 150 g at c ~0.9 J/g.K, 4 K/W skin-to-ambient, 25 C ambient, 45 C limit -> tau = 9.0 min.
| Power | Steady skin | Time to 45 C |
|---|---|---|
| 10 W | 65 C | 6.2 min |
| 8 W | 57 C | 8.8 min |
| 6 W | 49 C | 16.1 min |
| 5 W | 45 C | never |
Matches round 7 (6/9/16 min, ~5 W sustainable). Atom 2-3 W SKUs never reach the limit, so value sits on Core 500/i500 handheld-class and laptop palm rests. G (arithmetic) on A inputs.
- If the stricter ~43 C TS1 long-contact value applies, sustainable drops to ~4.5 W and 10 W time-to-limit to ~5.3 min (A).

## 4. Trade-offs (up front)
- Predictive ramp (10 -> 5 W over the last ~60 s) trades ~2-4 % of burst energy for no hard step at the limit. A.
- A wrong RC model (case, grip, pocket) can over- or under-throttle; needs per-chassis calibration by the OEM, as DTT does today. A.
- Duplicates OS policy (Android thermal service, Windows DTT) unless the HWTD forecast is exported *to* them rather than competing. S.

## 5. Ranking
Kept at **1.33** (rank 25). Precedent raises grounding but removes novelty; the two cancel. No change to rank_all.py.

## 6. What would have to come true
1. OEMs supply an RC skin model per chassis (exists today in DTT tables). G.
2. HWTD exposes a forecast-seconds headroom value to the OS. S.
3. TS1 class values confirmed from the full IEC 62368-1 Table 38. A.

> **Update (round 175):** TS1 is partly grounded. The UL brief gives > 1 min = 48 °C for both metal and plastic, and 10 s-1 min = 51 °C for metal vs 60 °C for plastic. 43 °C long contact is still A. Proposed: use metal-class limits for the Ceraluminesium sapphire shell (high conductivity). See round175/180.
