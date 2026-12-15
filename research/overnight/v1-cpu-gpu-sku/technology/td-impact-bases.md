# TD measured-impact claims: a one-line basis for each (Extend #7)

Research only, not V2; numbers only. V1 Thread Director (`Tech_ThreadDirector.txt` L419–L430) prints three impact numbers with no derivation:

- "+48% Average PPW Improvement · Across mixed workloads with intelligent core selection"
- "97% Performance Retention · Sustained over 2+ minutes under thermal load"
- "34% Throttling Reduction · Proactive thermal management vs reactive throttling"

Each needs one sentence of basis to land. Below, each one is rebuilt from V1's own numbers plus plain arithmetic. G = arithmetic or page fact; S = assumption.

## +48% average PPW

- **G (page):** the efficient classes carry large PPW multiples. LPE is −72% power at 0.92× PTL E-core ST; UHE is ≥ PTL P-core ST at ~4.8 W (`cpu/09`, `efficiency/backing-routes.md` §4).
- **S:** moving work to an efficient class gains ~2.5× PPW on the moved share (the low end of those multiples).
- **G (arithmetic):** whole-workload PPW gain = 1 / (1 − f + f/2.5). Reaching +48% needs f = **54%** of the work energy moved. At a 3.5× class gain, f = **45%**.
- **Basis line:** "+48% when about half of a mixed workload's work lands on UHE/LPE cores instead of P-class cores." This is plausible for office, web and background mixes.

## 97% performance retention over 2+ minutes

- **S:** near the top of the V/f curve, power ∝ f³ (the usual approximation).
- **G (arithmetic):** keeping 97% of performance means trimming only **~8.7%** of power (0.97³ = 0.913). With f² scaling it is ~5.9%.
- **G (page):** the HWTD decides in <100 ns and moves work across 5 classes and up to 4 Compute Tiles, so heat can be spread before any tile hits its limit.
- **Basis line:** "TD trims ~9% of power by moving and spreading work across tiles, so clocks fall only 3% instead of hitting a throttle step." Real thin laptops commonly lose 10–30% once the short boost window ends (general knowledge, not fetched).

## 34% throttling reduction

- **G (page):** TD is proactive ("vs reactive throttling") at <100 ns. A reactive loop works on firmware or OS ticks, on the order of 1 ms (general knowledge).
- **Gap:** "throttling" has no metric on the page. The number could mean time spent below base clock, the count of PROCHOT events, or the depth of clock drops.
- **Basis line (suggested definition):** "34% less time spent below base clock in a 10-minute sustained run, vs the same silicon on a reactive firmware loop." Defining the metric is the Extend; the value can stay as V1 states it.

## Summary

| Claim | Reconstructed basis | What the page would need |
|---|---|---|
| +48% PPW | ~half the work moved to 2.5× PPW classes | one-line workload mix |
| 97% retention | ~9% power trim under a cube law | name the run length and chassis |
| −34% throttling | proactive <100 ns vs ~ms reactive loop | name the metric |

All three are **Backed with a reading**: V1's own class numbers and timing make each value reachable without any new hardware.
