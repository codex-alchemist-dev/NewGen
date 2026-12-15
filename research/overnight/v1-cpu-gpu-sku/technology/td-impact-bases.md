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

**Named metric (proposed): Time Below Base (TBB).** TBB is the share of a 10-minute sustained all-core run during which any active core runs below its rated base clock. It is measured on the same silicon twice: once with HWTD proactive control, once with a reactive firmware loop. −34% means TBB falls by a third (for example 15% of the run → 10%).

Basis, step by step:

| Step | | Basis |
|---|---|---|
| A reactive loop sees a thermal or power excursion only after its sample tick, ~1 ms, and then drops a whole P-state step | G (general knowledge) | firmware/OS power-limit loops run at ms ticks; P-state steps are ~100 MHz |
| HWTD decides in <100 ns, ~10,000× sooner, and its first move is migration or spreading across 5 classes and up to 4 Compute Tiles, not a clock cut | G (page) | TD page "<100ns", "thermal budget allocation", "Proactive thermal management vs reactive throttling" |
| Throttle time has two parts: fast transients (load spikes shorter than the reactive tick plus its settling time) and slow saturation (the heatsink filling up) | S | standard split for sustained-load traces |
| HWTD removes the transient part by acting before the excursion lands; slow saturation still needs a clock trim, and the 97% retention claim already budgets that at ~9% power | S | ties to the 97% line above |
| So −34% TBB = transients are about a third of reactive throttle time | S | the one number that a measured trace would have to confirm |

**Basis line:** "34% less time below base clock in a 10-minute sustained run. HWTD catches the fast spikes ~10,000× sooner than a reactive loop and moves work instead of cutting clocks; only slow heat soak still trims clocks."

Mark: **Backed with a reading.** The page's own <100 ns and migration story produces the effect. The metric (TBB) and the one-third transient share are the parts the page would add.

## Summary

| Claim | Reconstructed basis | What the page would need |
|---|---|---|
| +48% PPW | ~half the work moved to 2.5× PPW classes | one-line workload mix |
| 97% retention | ~9% power trim under a cube law | name the run length and chassis |
| −34% throttling | Time Below Base: transients ≈ 1/3 of reactive throttle time, removed by <100 ns migration | print the TBB metric |

All three are **Backed with a reading**: V1's own class numbers and timing make each value reachable without any new hardware.
