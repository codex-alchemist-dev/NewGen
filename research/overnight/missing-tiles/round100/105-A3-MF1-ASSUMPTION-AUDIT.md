# Round 100: A3+MF1 assumption audit

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

A3+MF1 (rounds 1, 13, 60, 61): silicon lifecycle agents (margin and aging monitors) plus HWTD-scheduled in-field scan and NPU known-answer tests.
- Standby rules: agents sleep with their tiles; MF1 never runs in Supersaver; docked, MF1 skips armed V8 cores.

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | A scan holds a core ≤200 ms | **G** | Linux IFS doc: a test takes "up to 200 milliseconds"; SBAF batches 100-200 ms; "ALL THREADS ON THE CORE ARE EFFECTIVELY OFFLINE". The doc advises moving latency-sensitive work off the core first, which is exactly what the HWTD scheduling in MF1 does | No. Round 61's V8 rule (no scans on armed UHP cores, because 200 ms ≫ an 8-40 ms V8 window) stands on grounded numbers |
| 2 | Scan cadence: ~1 scan per core per day (X9 ~370/day; U9 56/day) | A, precedent G | Meta's Ripple runs fleet tests of "hundreds of milliseconds" on a per-service cadence, ~2.5 B test seeds a month, reaching ~70 % of common SDC coverage in ~15 days (vs ~6 months for out-of-production testing). The kernel doc gives no interval | No. Our cadence is Ripple-class. Proposed note: rotate test seeds across days, because coverage builds over ~2 weeks, not per scan |
| 3 | 3 W per core during a scan (r71) | A | Not public | No. Energy per day stays ~0.01 % of a laptop pack (r71) even at 2× |
| 4 | Lifecycle agents are cheap and useful | G (precedent) | proteanTecs margin agents: 448 per chip in a TSMC 5 nm case study, "minimal impact on area", **9-14 % power saved** by margin-driven voltage scaling (10.77 % in the case) | No. This supports A3's value, and the power saving is a benefit A3 hadn't counted |
| 5 | Agents sleep at ~0.05 mW in standby (r60) | A | No public per-agent standby figure found | Small. Even 10× would be 0.5 mW, which is already gated by the "agents sleep with their tiles" rule |
| 6 | IFS exists on client parts | **G: today it's Xeon only** | Intel's IFS support article and the kernel driver target Xeon | No. Extending it to client and phone families is the NewGen addition; the HWTD makes it schedulable there |

## Verdict
A3+MF1 holds on grounded scan-time and fleet-testing precedent. Two notes are added:
- Rotate scan seeds across days, since coverage accumulates over ~2 weeks (Meta).
- The lifecycle agents' margin-driven voltage scaling is a 9-14 % power lever (proteanTecs). Round 31's value figure did not count it.

**Confidence stays 0.9.** I don't raise the impact score here: the 9-14 % comes from vendor case studies, and the DVFS policy is Francis's. It is listed as an upside for the next re-rank.

## Edits
- SOURCES entry, appendix and README. No HANDOFF change; A3+MF1's rules stand.
