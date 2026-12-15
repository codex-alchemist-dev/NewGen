# Round 13: FOveros 2.0 below the battery rung (light load, links still lit)

Status: all PROPOSED. **Not re-proposed:** the decided fabric DVFS ladder (battery ~0.1 Pbps/~1 W, docked ~1 Pbps, Unleashed ~8 Pbps, demand-scaled) and the decided LP-only mode (links dark, wake over copper). This round covers only the space between the battery rung and dark mode. It builds on the earlier proposals A2 Lane Dimmer, F1 rings and F5 comb seed. Script sims/round13_fabric.py. A = assumption.

**Load:** Efficiency-mode traffic (A) is CPU↔Kache/ZAM 10 GB/s + 4K60 scan-out 1.9 + compositing 3 + I/O 0.2 + control 0.1 ≈ **0.12 Tbps**. That is about 0.1‰ of the 0.1 Pbps rung, and dynamic energy at 10 fJ/bit is ~0.5 mW. At light load, **fabric power is all static: lit wavelengths and the light source.**

| Option (links lit, traffic flowing) | Lit λ | Fabric W | Efficiency package (C70 4.61 W base) |
|---|---|---|---|
| Battery rung (decided) | ~893 | 1.00 | 4.61 |
| A2 Lane Dimmer floor: 1 λ per direction per link (40 links, A) | 80 | 0.054 + source | — |
| **R13-1 Skeleton Fabric**: only a spanning tree through the Kache hub is lit (19 links for 20 tiles); other links dark, traffic multi-hops | 38 | 0.026 + source | — |
| Skeleton + comb at full pump (~0.3 W, A) | 38 | **0.31** | 3.92 |
| **Skeleton + R13-2 Near-threshold comb** (pump held just above Kerr threshold, ~20 mW wall, A) | 38 | **0.033** | **3.64** |
| Skeleton + discrete DFB lines (1.5 mW each, A) | 38 | 0.070 | 3.68 |

## Findings
1. **The hidden floor is the light source, not the lanes.** Lane Dimmer alone leaves the comb pump running (~0.3 W, A), so below the rung the fabric stalls at ~0.3 W.
2. **R13-2 Near-threshold comb (PROPOSED):** at light load, drop the comb pump to just above oscillation threshold and light only the skeleton lines. Precedent: ultra-high-Q SiN microcombs with sub-mW to few-mW thresholds (G for threshold; S for holding line power and stability at the edge). It differs from F5 (seed only, no traffic, Supersaver) because the lines still carry traffic. Fallback: a few discrete DFB lines for the skeleton (~70 mW).
3. **R13-1 Skeleton Fabric (PROPOSED):** lighting a spanning tree instead of every link halves the lit λ. The cost is extra hops: each adds F 27.5 ps + 0.5 ns packet router (decided hop model), so ~1-2 ns on cross-tree paths. That is well inside battery latency budgets, and the HWTD's <100 ns wake is unaffected because the control path is copper.
4. **Burst Light (batching bulk flows onto duty-cycled lanes) is dropped.** Once the skeleton is lit it saves ~1 mW and needs a ~255 KB buffer, so it is not worth it.
5. **Ledger:** Efficiency mode goes 4.61 → **~3.64 W** (~2.1 W margin under V1's 5.7 W). ZAM (1.32 W) and CPU (0.9 W, A) are again the top lines.
