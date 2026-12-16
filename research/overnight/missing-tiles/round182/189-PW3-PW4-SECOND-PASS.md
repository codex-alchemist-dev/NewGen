# Round 182: PW3+PW4 second pass (charge-aware AFFINITY + bypass charging)

> **Update (round 234):** Third pass: OnePlus bypass is now load-reactive ("any high-demand task", Android Authority, Jan 2026). Samsung ML charge timing (Mar 2026) is a charge predictor, not bypass. Forecast-driven bypass with a shared skin budget is still unfound. No re-rank. See round234/260-PW3-PW4-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 33, value 1.12, conf 0.9. Status N.

## V1 re-check
Grepped Intel/Eventide/** (style and script stripped) for bypass charg*, battery health, charge limit, pass-through and direct power. Zero hits. r125 stands: V1 ties Balanced/Performance to "Charger"/"ADAPTER" and Unleashed to the "external PSU + cooler". It has no bypass or charge-limit mechanism. G.

## New evidence
- **OPPO/OnePlus "all-scenario bypass charging"** (Notebookcheck, Dec 8 2025; ColorOS 16 rollout). Bypass was "previously limited to CPU-intensive tasks such as gaming". It can now be enabled "in all scenarios" (chatting, video, browsing, livestreaming) on Find X9/X8/X7/N5, Reno 14/13, OnePlus 15/13/12 and others. No activation rule or heat figures are given. G. **OPPO/BBK is a NewGen member**, so this is in-lineage.
- **ASUS ROG Ally** guide (rog.asus.com): when playing plugged in, the battery is bypassed to protect its lifespan. Battery Care Mode caps charge at 80 %. **Instant Full-Charge Mode** charges to 100 % and stays in effect for 24 h. G (paraphrased by the fetch tool).

## What it changes
- r125 said all shipping bypass modes are **app-triggered**. That is now outdated. OPPO's is a user-enabled, all-scenario mode, and the Ally's appears automatic whenever plugged in. Correction: shipping bypass is app-triggered, user-toggled, or always-on while plugged in, but **none is load-predicted or shares a skin budget with the tiles**. PW3's novelty survives but is narrower. G (sources) / A (no shipping product was found that does predictive splitting; absence is not proof).
- r125's proposed "charge first" override already ships as ROG's Instant Full-Charge Mode (24 h), so that trade-off has a direct ASUS precedent. G.
- **No re-rank.** r125 already scored PW4 as non-novel, and the value rests on PW3's predictive policy, which still has no shipping equivalent. Confidence stays 0.9.

## Rule (proposed)
- PW4 ships with the ROG pattern: bypass whenever the adapter can carry the package load, an 80 % care cap by default, and a time-limited full-charge override.
- PW3 adds the Eventide part: the HWTD forecasts load and splits the chassis skin budget between charger heat and tiles. Bypass is chosen when the forecast says charging heat would force a throttle below the V1 "sustained ceiling".

## Still open
Laptop input standard (PW1). PD controller latency to the PSM/LP Island.
