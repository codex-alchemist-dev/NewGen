# Round 125: PW3+PW4 assumption audit (charge-aware AFFINITY + bypass charging)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Items (round11/20, lines 48-49), rank 33: PW3 = the HWTD splits one skin budget between the charger and the tiles; PW4 = bypass charging (adapter powers the package, battery idles at ~50-80 %).
Labels: G grounded (source checked), A assumption, S speculative. PW5+PH5 (brownout) were audited in round 106; PW1 is next.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** (incl. SKU pages) for bypass, charg*, USB PD, EPR, battery health, charge limit, AFFINITY+battery/charger:
  - **"bypass" appears only in CPU/GPU contexts** (µOP cache bypasses decode; sparse-activation skipping). **No bypass charging in V1.** G.
  - "EPR" hits are substrings (e.g. "rEPResent"); **V1 names no USB PD / EPR input standard.** G.
  - V1 phone (SKU/P9-597DXL): Balanced 7 W "Charger"; Performance 12 W "On charger — sustained ceiling"; "Phone vapor chamber, throttles under sustained load"; 18.5 Wh pack. Laptop (U7-576HK): Balanced/Performance on "ADAPTER"; "Unleashed ... requires external PSU + cooler, auto-disabled on battery"; 70 Wh pack. G (verbatim).
- Consequence: V1 already ties the high AFFINITY modes to the charger, which is exactly when charging heat and SoC heat compete. PW3/PW4 extend that; not a re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| **Sony** Xperia "HS power control": runs the phone from the cable while gaming; "The battery doesn't get charged when this feature is ON"; reduces thermal stress, steadier game performance | G | Sony support article 00264201 |
| Samsung "Pause USB Power Delivery" (bypass): needs a **USB PD PPS** charger, battery >20 %, a game in the foreground via Game Launcher; reduces heat and cycle wear | G | Android Authority |
| ASUS ROG Phone bypass charging since ROG Phone 3 (Game Genie) | G (title) | XDA |
| All shipping bypass modes are **app-triggered** (game launcher), not load-predicted | G | the three above |

Sony and ASUS/ROG are both NewGen members, so this is in-lineage. G.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| Phone skin budget ~5 W (PH3) | A (audited r120: tau 9 min, 5 W at 45 C) | Consistent |
| 80 W charging dissipates ~4.7 W in phone (charge pump + pack I2R) | A | Not re-sourced; ~2 W at 97.5 % pump efficiency plus pack I2R is plausible |
| V1 Performance 12 W on charger already exceeds a 5 W skin budget | G (V1 numbers) + A (budget) | So with charging heat added the throttle comes sooner; bypass is what keeps the V1 "sustained ceiling" honest |
| Bypass needs PPS/AVS input | G | Samsung requires PPS |

## 4. Trade-offs (up front)
- **PW4 alone is not novel** (Sony, Samsung, ASUS ship it). Eventide's new part is **PW3**: the HWTD decides bypass vs fast-charge from predicted load, instead of an app list. A.
- Holding the pack at 50-80 % in bypass means less charge when the user unplugs; needs a user-visible "charge first" override. A.
- Bypass requires a PPS/AVS-capable charger; on a plain fixed-voltage charger it must fall back to normal charging. G.
- Laptops: one 240 W EPR input leaves only ~19 W for charging at X9 Performance (round 11), so PW4 matters more there; links to PW1 (next round). A.

## 5. Ranking
Kept at **1.12** (rank 33). Strong precedent was already in the 0.9 confidence; the novelty is narrowed to PW3's predictive policy, which the value already assumed. No change to rank_all.py.

## 6. What would have to come true
1. The PD controller exposes PPS/AVS setpoints to the PSM/LP Island fast enough for HWTD decisions (ms scale). A.
2. A per-chassis model of charging heat (pump efficiency + pack impedance from the fuel gauge, see r106). A.
3. Francis names an input standard for laptops (V1 says only "ADAPTER"). Open (PW1).

> **Update (round 182):** The "all bypass is app-triggered" claim is outdated. OPPO/OnePlus all-scenario bypass (ColorOS 16, Dec 2025) and ROG Ally plugged-in bypass + Instant Full-Charge 24 h exist. Neither is load-predicted, so PW3's novelty is narrower but intact. No re-rank. See round182/189-PW3-PW4-SECOND-PASS.md.
