# Round 60: the "Start here" set as one package

Research only, not V2. Everything is **proposed**; Francis decides. Script: `package_loop.py` / `.out` ((A) = assumption).
The set: B1, A2, C7 + MF4, TH2, A3 + MF1, AUD1 (with AEC), ST4 + ST5. Several of these share the PSM, the HWTD director cores and the LP Island. This round checks whether one of them wakes something another keeps asleep, especially against tile-tech R4-4's Supersaver rule that only the HWTD root director stays awake.

## Conflicts found and the rule that removes each
| Item | Conflict | Rule (proposed) | Standby cost after the rule |
|---|---|---|---|
| **A3 margin agents** | Round 1 had them "read every ~1 ms". In standby that is 1,000 director wakes/s ≈ **5 mW, half of PH1's 10 mW**, and it breaks R4-4's root-only rule. | An agent is read only while its own tile is powered. The LP Island's agents ride A2's once-a-second FIFO wake. | 0 extra wakes |
| **MF1 in-field scan** | Each scan holds a compute core for up to 200 ms (Intel IFS), which wakes a compute tile out of Supersaver. | Scan on the charger, or during active use, never in Supersaver. The phone needs only ~4 core-seconds a day (~0.6 mWh). | 0 |
| **TH2 thermal ping** | Round 31's undocked ping is a 20 W step on an idle tile. That is impossible on a phone, whose on-battery profiles are 0.05/0.3 W in V1, and it would wake a tile. | Measure from steps that happen anyway (app launches, bursts). Never inject a ping in standby, and on phones never inject one at all. | 0 |
| **C7 flop retention** | Every power-cut costs a save (4-8 µJ, round 41). | None needed: at 10-50 cuts/s in light use the save costs 0.04-0.4 mW, much less than the leakage the cuts remove. | only while cuts happen |

## No conflict
- **B1** checks tags only on memory accesses, and standby traffic is refresh only.
- **ST4+ST5** act only on storage I/O.
- **AUD1 + AEC** run only during capture and calls, when Klangkerne is already on.
- **PSM signing load**: MF4 signs once at export, and A3's health log is signed once a day (ML-DSA-87, ms-class, A). That is under 1 J a day, with no standby wakes.

## Net effect
- With three rules (A3 agents follow their tile's power, MF1 never runs in Supersaver, TH2 never injects a ping in standby), the whole set adds **only A2's ~0.05 mW** to phone standby, and stays within R4-4's root-only director rule.
- **Without the A3 rule, the set would spend half the phone's standby budget.** That is the one interaction worth stating in the brief's A3 line.
- No status changes.
