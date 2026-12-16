# Round 54: PW5+PH5 (fuel gauge + brownout limit) with the tile-tech items they touch

Research only, not V2. Everything is **proposed**; Francis decides. Script: `brownout.py` / `.out`. Tile-tech items were read from its INDEX (read-only). Battery ageing and cold multipliers are assumptions (A).

## V1 check first
- **V8 HyperBOOST is off on battery.** V1 (SKU/X9-599HKX): "requires external PSU + cooler, auto-disabled the instant the system goes on battery". PH5 therefore never limits V8. Round 7's PH5 line said "clipping V8-style bursts", which read as if it did. It now names UHE turbo, radio and Druid/LPNPU peaks, and says V8 is off on battery. **One wording fix, no verdict change.**
- **On battery the phone runs only Supersaver (0.05 W) or Efficiency (0.3 W).** V1 lists Balanced (6 W) and Performance (10 W) as charger-only. So the peaks that can brown a phone out on battery are radio uplink and camera flash on top of Efficiency, plus whatever on-battery profile question 14 might add.

## Who owns which limit
| Limit | Owner | Battery or dock |
|---|---|---|
| Battery impedance R and state of health | **PW5** (fuel gauge, PSM/LP Island, SoH model on GNA) | battery |
| I_max = (V_ocv − V_min)/R, enforced in µs on bursts | **PH5** (HWTD current-limit loop) | battery |
| Fast per-core rail response under a clipped burst | tile-tech **D2** per-core LDO rails (LP Island) | battery |
| The 0.5 W / 0.05 W floors | tile-tech **R4-4** (Supersaver route) | battery; PH5 never caps below it |
| Package regulation 12-20 V → die | tile-tech **R4-5** IVR, bypassed under ~300 W (tile-tech round 8) | dock |
| Sub-ms V8 firing cycle | tile-tech **A1** V8 Redline | dock only, never on battery |

No overlap: PW5 and PH5 are the only battery-current owners, and every tile-tech item in the table is either a rail or a dock item.

## Headroom on the phone (round 11's base R, scaled)
| Battery state | P_max at the terminal | V1 Efficiency + 5G uplink peak + flash (7.3 W, A) | With a 5 W on-battery gaming profile (12 W, question 14) |
|---|---|---|---|
| New, 10 %, 0 °C | 18.6 W | OK | OK |
| Aged (80 % SoH), 10 %, 0 °C | 11.6 W | OK | **brownout** |
| Aged, 10 %, −20 °C | 5.3 W | **brownout** | **brownout** |

## Findings
1. **Under V1's own battery profiles, PH5 matters only for an old battery in deep cold.** There, radio and flash peaks alone can brown the phone out. PH5 would stagger them (flash waits ~ms for the uplink slot), or the HWTD would clip them.
2. **PH5's value depends on question 14.** If Francis adds an on-battery gaming profile, an aged phone at 10 % and 0 °C needs PH5 to stay up. PW5's measured R is what tells the HWTD where the edge is.
3. **No conflict with V1 or tile-tech.** V8 stays dock/PSU-only, and the floors stay tile-tech R4-4's.

## Net effect
- No status changes. One wording fix in round 7 (PH5 no longer implies V8 on battery).
- PW5+PH5's value is now tied to question 14, noted there.

> **Update (round 106):** A higher-resistance phone pack (~0.2 Ω at 0 °C; Battery University pack "ca. 130 mΩ" at room temperature) gives ~7.2 W. That already reaches the 7.3 W radio + flash peak with a new battery. PH5 matters for more phones than only aged packs at −20 °C. See round106/111.
