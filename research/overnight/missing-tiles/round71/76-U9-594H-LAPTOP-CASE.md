# Round 71: "Start here" set on the 594H laptop (U9-594H)

This is research only, and everything here is proposed. The script is `u9_594h.py` and its output is in `.out`.

**V1 inputs (SKU page U9-594H, Core Ultra 500):**
- 56 physical cores and 60 threads, 8 of them UHP.
- ZAM is 512 GB at 4,125 GB/s. L4 is "~20 MB SRAM + 4 GB".
- 70 Wh pack.
- On battery: Supersaver 0.5 W and Efficiency 2.5 W, fanless. On the adapter: Balanced 14 W (passive) and Performance 25 W (fan).
- Unleashed is "Not available" (locked multiplier). V8 HyperBOOST is "Unleashed AFFINITY™ only", so this SKU has no V8.

## Per item
| Item | On U9-594H | Verdict |
|---|---|---|
| Q17 → B1 | Compares draw 6.4 mW, and only at full ZAM traffic. Chipkill would cost ~51 GB of the 512 GB usable | Fine. Q17's cost is the same 10 % as everywhere |
| B1 in Kache (TEC-QED) | Zero area | Fine |
| IGZO refresh at 0.2 s | 1.8-18 mW for V1's 4 GB L4; 5-53 mW for round 51's 12 GB V2 room. That is **0.2-2.1 % of the Efficiency 2.5 W budget** | **This SKU is where per-die profiled tREF matters most.** A good bin at 1-4 s cuts it 5-20× |
| IGZO in Supersaver | Left fully live, 1-11 % of 0.5 W | The round 63 conditional rule (gate empty or clean banks, keep K4/R18-3 banks live) matters here |
| MF1 | 11 core-s a day, 56 scans. Run on battery, that is ~0.009 Wh a day (0.013 % of the pack; A: 3 W per core under IFS stress) | Fine. Proposed: run scans on the adapter when possible; never in Supersaver (round 60) |
| TH2 dock ramp gate | **No thermal-gate pad**: no Unleashed and no V8, and Francis's rule gives the pad only to top-end and V8 units | **Does not apply.** TH2's in-chassis role (TIM and vapor-chamber resistance) still applies, especially fanless at 2.5 W |
| DBG1 | Off unless armed. When armed, the ring is 64 MB, 1.6 % of the 4 GB L4 | Fine |
| A3 | Agents sleep with their tiles, ~0.05 mW, 0.01 % of Supersaver | Fine |
| A2, AUD1, C7 → MF4, ST4 + ST5 | As in the family fit (round 49) | Unchanged |

## Answer
- **Nothing in the Start-here set is harmful on U9-594H.**
- **One part is pointless:** TH2's dock ramp gate, because this SKU has no thermal-gate pad. Only TH2's in-chassis monitoring applies, so the 10 RTDs are not needed here.
- **The battery item to watch is IGZO refresh in Efficiency** (up to 2.1 % at the default tREF). That makes per-die retention profiling worth more on this laptop than on X9, where refresh is a rounding error at 2 kW.

## Flag
- U9-594H's V2 IGZO room is assumed to be round 51's 12 GB for Core Ultra. V1's L4 is 4 GB. Both are shown.

> **Update (round 82):** at tile-tech's 0.3 pJ/bit basis, 12 GB IGZO refresh at 0.2 s is up to 6.2 % of Efficiency (not 2.1 %). Tile-tech R25 also finds ZAM at 53 % of this SKU's Efficiency. See round82/87-CROSS-FOLDER-CHECK.md.
