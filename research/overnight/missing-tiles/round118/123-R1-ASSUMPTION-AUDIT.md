# Round 118: R1 assumption audit (tail-aware radio traffic batching)

Research only; everything here is proposed. Source: round26/38 (R1: HWTD + LP Island hold deferrable transfers and release them while the radio is already awake; ~-3 mW of an 18.9 mW phone standby). Status **N**, confidence 0.7, value 1.40 before this round.

## V1 check first (re-grepped every Intel/Eventide page)
- The Thread Director page has "Network Channel Flow Analysis: SYN/ACK cadence flags interactive traffic; large TCP windows flag bulk transfers. Killer S1 packet steering happens in-fabric, with latency-sensitive flows routed to the fastest path."
- That is classification and *routing*. V1 has no deferral or batching in time, no TWT/DRX policy, and no tail-awareness. **R1 is not a re-proposal.** It reuses V1's flow classes to decide what may wait.

## In short
- **The OS already does most of R1 (G).** Android Doze "Suspends network access", defers alarms, syncs and jobs, and "Periodically… exits Doze… [the] maintenance window… runs all pending syncs, jobs, and alarms, and lets apps access the network." Time-sensitive pushes get temporary network access.
- That is the batching R1 described. Round 26's ~3 mW saving compared against *unbatched* wakes, so on Android (and Windows Modern Standby's network-standby limits) much of it is already taken.
- **What stays new is the radio-state hint.** The OS schedules maintenance windows on a timer and doesn't see the modem's actual RRC/DRX state. R1 becomes the Killer S1 modem reporting "radio already awake / tail in progress" to the HWTD. Deferred work then piggybacks on the tail of a wake that happened anyway, such as a push or a user action, instead of opening a new one. It is a hardware hint *under* the OS batching, not a replacement.
- **Re-rank:** confidence goes from 0.7 to 0.6. The baseline is already batched by the OS, so the incremental mW is smaller and unmeasured (A). Value goes from 1.40 to 1.20 (rank_all.out).

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Cellular tails cost seconds at ~0.5-1 W per wake | **A (literature, not re-fetched)** | Huang et al. MobiSys 2012 (LTE RRC tail). The PDF link fetched an unrelated page, so the figure is carried from round 26. |
| 2 | Batching background transfers saves standby energy | **G** | Android Doze maintenance windows. |
| 3 | Baseline is unbatched | **Wrong (fixed)** | The OS already batches. R1's saving is incremental on top of Doze-class policy. |
| 4 | Modem knows its tail/DRX state; the OS mostly doesn't | **A** | The basis for the hint. Standard modems expose RRC state only coarsely. |
| 5 | Calls and messages bypass | **G** | Doze lets time-sensitive pushes have temporary network access, and alarm-clock alarms still fire. |
| 6 | ~3 mW of 18.9 mW | **A, now an upper bound** | Applies only versus unbatched. True incremental saving is smaller. |

## Changes (proposed)
- R1 is reframed as a "radio-awake hint (Killer S1 → HWTD/LP Island) that aligns OS maintenance windows and deferred work to existing radio wakes". The ~3 mW is an upper bound.

## Sources
- Android Developers, "Optimize for Doze and App Standby".
- Huang et al., MobiSys 2012 (cited, not re-fetched).
- V1 Thread Director page (repo).

> **Update (round 179):** Xu et al. SIGCOMM 2020: 5G NSA tail ~20 s vs ~10 s LTE, 1.67x short-burst energy. This supports the mechanism. No re-rank because NSA-era numbers may not hold on SA/RRC_INACTIVE. See round179/185-R1-SECOND-PASS.md.
