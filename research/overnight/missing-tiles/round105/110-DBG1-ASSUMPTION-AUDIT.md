# Round 105: DBG1 assumption audit (cross-tile trace hub, Jank Ledger trigger)

Research only; everything here is proposed. Sources: round13/22 (origin), round69/74 (trace depth), ranking r78 (impact 2.5 -> 3.0 for ~7 pre-trigger frames). Script `dbg1_sens.py`, output `.out`.

## In short
The trace-hub pattern is well grounded: Intel Trace Hub, Intel PT with TSC/MTC/CYC timestamps, Arm CoreSight with ETR sinks and a cross-trigger matrix. One number was optimistic. The perf manual says PT makes "hundreds of megabytes per second per core", and round 69 used 100 MB/s, the low end. At 300 MB/s per core, the 64 MB ring holds ~2.4 frames before the trigger, not ~7. **Fix:** size the armed ring to the measured trace rate. That means 64-192 MB, taken from K2's quota only while a trace is armed, which is ≤~5 % of X9's 4 GB Kache. Above that rate, ZAM spill becomes the default. This keeps the ~7 frames. **Verdict:** holds with a sizing fix. Impact 3.0 and confidence 0.9 are kept, so there is no re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Cross-tile trace hub with one global timestamp is a known pattern | **G** | Intel Trace Hub. Intel PT TSC/MTC/CYC timing packets: "MTC packets provide finer grain timestamp information than TSC" (perf-intel-pt man page). CoreSight: "CTIs … arranged in a star topology via the CTM", with funnels collecting per-CPU ETMs into a sink (kernel CoreSight doc). |
| 2 | Global timestamp rides FOveros 2.0 | **E** | Extends tile-tech 20's kept fabric timestamp domain (rank_all status). It is not a new clock. |
| 3 | Per-core trace rate 100 MB/s | **A, low end** | perf manual: "hundreds of megabytes per second per core"; easyperf: "at least 100 MB/s". Swept 100-500 MB/s below. |
| 4 | 64 MB ring gives ~7 frames before the trigger | **A, rate-dependent** | 8 cores at 100 MB/s: 7.2 frames. At 200: 3.6. At 300: 2.4. At 500: 1.4 (120 Hz, 75 % of the ring before the trigger). |
| 5 | Ring size for 7 frames | **A** | 62 MB at 100, 124 MB at 200, 187 MB at 300, 311 MB at 500 MB/s/core. 2× compression halves these. That is 0.8-7.8 % of a 4 GB Kache, and only while armed. |
| 6 | ZAM spill for long captures | **G-pattern / A** | Like a CoreSight ETR or PT ToPA writing to system memory. At 8×500 MB/s, 1.2 pJ/bit (kept) costs 38 mW, and 16 GB holds 4 s. |
| 7 | Jank Ledger as trigger | **E** | Tile-tech A1' Jank Ledger flags deadline misses (PresentMon-class frame metrics in hardware). Caveat kept from r69: subtle jank the ledger doesn't flag needs a manual trigger. |
| 8 | Locked by the PSM in production, signed debug-token unlock | **G-pattern** | Same as Intel's debug-unlock / DCI policy. No change. |
| 9 | Never over UPI | **A (rule)** | Keeps trace off the coherency links between Xeon sockets. Each socket traces locally, and the global timestamp aligns the sockets offline. |
| 10 | Atom: 256 MB LPDDR6X carve-out, ≤1 GB/s | **A** | Unchanged. At 1 GB/s Atom traces ~2-3 cores at real PT rates. That is enough for a frame's critical path on a phone. |

## r69 arithmetic check
The r69 script mixed MB and MiB. It printed 78.1 ms where 64 MB / 0.8 GB/s = 80 ms. The ~2-7 % difference changes no verdict.

## Changes (proposed)
- DBG1 default: rate-sized ring of 64-192 MB from K2's quota, only while armed. When the measured rate exceeds what 192 MB can hold for 7 frames, use ZAM spill (X9, Core 500) or a DDR6 spill (Core i500/Ultra).
- Wording: "~7 frames" becomes "~7 frames with a rate-sized ring".

## Sources
- perf-intel-pt(1) man page (Arch Linux): https://man.archlinux.org/man/perf-intel-pt.1.en
- Linux kernel, "Coresight - HW Assisted Tracing on ARM": https://docs.kernel.org/trace/coresight/coresight.html
- easyperf, "Intel Processor Trace" (r69).
