# Sonoral™ V2 round 4: dispatch, multi-die merge, the compat path

**Status: Proposed, round 4 (Dec 17 2026).** Nothing here is Kept. Francis decides. Rulings from round 3 are logged in [sonoral-round-3.md](sonoral-round-3.md). The SoRT treelet cache (S5, R4 route) stays **favoured by Francis, proposed**. Figures come from [`tools/sonoral_model.py`](tools/sonoral_model.py) (round 4 section of the `.out`).

## D1. Ray dispatch across the sound cores

- **What.** The dispatcher deals each block's ray-paths to the sound cores (SoRT S4) by a fixed hash of (source cluster, ray index). The same rays go to the same cores every block, so cores keep their treelets warm in L0 (SoRT round 2) and Tier-Invariant mode (AcoustX X11) needs no extra mechanism.
- **Figures.** At case E a die runs 522,466 ray-paths per block, **16,327 per core**. With independent path costs, a static partition leaves the slowest core about **0.8–3.1% behind** the mean (2σ, path-cost spread 0.5–2× the mean). Deadline clocking (round 1 P2) absorbs that as guard band.
- **Why not work stealing.** Stealing would move rays between cores at run time. That breaks treelet locality and makes the ray-to-core map vary per block. Under 3% imbalance is cheaper than either.
- **V1 check.** One deadline, one scheduling domain, fixed function. "SoRT never arbitrates" holds: the dispatcher deals rays inside the block.
- **Must come true.** Path costs inside one block are not strongly correlated by core. A hot spot (one source behind complex geometry) spreads, because the hash scatters that source's rays over every core.

## D2. X9: four dies, one impulse response

- **What.** On Xeon / X9 (4 SoRT dies in two 2-high stacks, Francis N2), each die traces its share of the sources and assembles a partial IR. Partial IRs merge by adding taps at the same delay before the handoff to Klangkerne. Taps are fixed point in Tier-Invariant mode, so the sum is the same in any order.
- **Figures** (8,192 taps × 20 B per listener, three dies sending to the merging die):

| Listeners | Data per block | Bandwidth | Bond energy at 0.05 pJ/bit |
|---|---|---|---|
| 1 | 480 KB | 0.18 GB/s | 0.07 mW |
| 4 | 1.9 MB | 0.74 GB/s | 0.29 mW |
| 16 (X9 listener slots) | 7.5 MB | **2.95 GB/s** | **1.2 mW** |

- **V1 check.** V1 shows 1–4 clusters scaling one IR budget. This states how four dies make one IR.
- **Must come true.** The bond carries ~3 GB/s between stacked SoRT dies or through the Klangkerne base. That is small for a hybrid bond (the copper Foveros pitch question belongs to the FOveros 2.0 log). The 0.05 pJ/bit figure is an estimate for hybrid bonding.

## D3. The compat.h path on Sonoral V2

- **What.** The source-out path (V1: "the title still owns its mix") gets V2's speed with the V1 split kept exactly: everything upstream of the IR is accelerated, everything listener-only stays native-only.

| Capability | V1 compat | V2 compat (proposed) | Why |
|---|---|---|---|
| Traversal, distance, air absorption, Doppler, materials | ✓ | ✓ | V1 |
| Wall transmission (round 1 P4) | — | ✓ | A material property, upstream of the IR; same class as V1's material fetch |
| UTD diffraction | — | — | V1 keeps it listener-only; unchanged |
| Binaural divergence, Timewarp, HOA, codec bridge | — | — | Downstream of the IR; V1 principle |

- **Figures.** Power on the reference scene ≈**5.4 mW** vs 1,840 mW software (**−99.7%**; V1 −94%). Per-source buffers to the title, mono FP32 at 48 kHz: 49 MB/s at 256 sources, **197 MB/s at 1,024**, 786 MB/s at 4,096. All well inside memory bandwidth.
- **V1 check.** V1: "The split is principled, not promotional." Transmission joins compat only because it sits upstream of the IR, the same test V1 applies.

## D4. Race inside Tier-Invariant mode (answers Klangkerne round 8, PR 571)

**The conflict.** Klangkerne round 8: Tier-Invariant output is bit-exact only if IR swaps land on a fixed partition. Free Race picks the IR up at the next 64-sample partition after the trace ends. The trace ends sooner on a tier with more dies, so the swap partition, and the output, would differ by tier.

**Coordinator's proposed rule:** in Tier-Invariant mode, Race pickup is off and swaps land on the fixed partition (the block boundary). Latency cost: Race's 4.4 ms worst / 3.7 ms mean becomes **5.1 ms** with the short block, or **6.4 ms** with the default block.

**Alternative (proposed): Deterministic Race.** Race still traces at once, but the swap lands exactly **K partitions after the commit** on every tier. K is fixed when the scene is created, from the pinned budget's worst-case trace time on the lowest tier (Core 500), so it is the same number everywhere. The commit is already block-aligned, so commit + K partitions is deterministic.

| Pinned budget (ray-paths) | Worst trace on Core 500 (32 cores, case E) | K (64-sample partitions) | Motion-to-ear, fixed on every tier |
|---|---|---|---|
| 6,144 (V1 reference scene) | 0.03 ms | 1 | **4.4 ms** |
| 100,000 | 0.51 ms | 1 | **4.4 ms** |
| 400,000 (largest invariant budget) | 2.04 ms | 2 | **5.7 ms** |

Latency cost against free Race: the mean rises from 3.7 to 4.4 ms (+0.7 ms), because the worst case becomes the fixed case. The worst case itself does not change. Against the coordinator's rule it saves 0.7 ms (short block) to 2.0 ms (default block) for budgets up to about 200,000 paths (K = 1). The trace time includes no guard band beyond case E; the deadline guarantee at Core 500's worst corner should add one, which can push K from 1 to 2 near 200,000 paths.

**Accepted by the coordinator (Dec 17)** and sent to Klangkerne as the fixed IR-swap answer; still proposed for Francis. Deterministic Race in Tier-Invariant mode; free Race everywhere else. Round 5 M4 moves the K computation to the Atom package, the lowest tier with measured locality. Klangkerne confirmed (PR 591): K is read from the scene record only; on an overrun the old IR stays until the next K boundary and a CTS failure is logged; the IR crossfade uses Q1.15 fixed point. Both keep V1's default untouched and nothing arbitrates.

## Sources (D1–D4)

- SoRT V2 (PR 476): S4 cores, round 2 case E, N2 die stacks.
- V1: `Technology/AcoustX` (compat split), `Technology/Sonoral` (clusters, IRA).
