# Round 156: second pass on DBG1 (cross-tile trace hub with global timestamp; Jank Ledger trigger)

> **Update (round 211):** Third pass: UCIe 3.0 adds runtime recalibration + deterministic priority sideband. Rule: re-measure tile offsets on every link recal and stamp a sync epoch in the trace. Rank 7 unchanged (round211/228).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r13: the original item.
- r69: trace depth.
- r78: impact raised for ~7 frames of pre-trigger trace.
- r105 (round105/110): assumption audit. It fixed the trace rate to "hundreds of MB/s per core" and made the ring rate-sized (64-192 MB, ZAM/DDR6 spill).

## A/S numbers DBG1 still depends on
- r105 #2: a **global timestamp domain** on FOveros 2.0 (labelled E).
- #3-5: rate and ring sizing. These are swept, so they are bounded.
- #10: Atom carve-out.

**#2 has never had a precision figure, and its basis needed checking.**

## Basis check (this round)
- The rank status says "E tile-tech 20 FOveros 2.0 fabric global timestamp domain (kept latency timestamps)". In the tile-tech dossier (20-foveros-2-fabric.md) the global timestamp domain is a **side benefit of F3 "Comb Clock"**, and F3's verdict is **"PROPOSED (medium)"**, not kept. What is kept is the end-to-end latency timestamps, not a package-wide time base.
- No FOveros 2.0 V2 doc on v2-docs mentions a timestamp (read-only grep, 0 hits).
- **So DBG1 extends a proposal (F3), not a decision.** This wording correction is noted here. Confidence is handled below.

## Fresh evidence (web, this round)
Qualcomm US 11,625,064 B2 (granted Apr 2023), "sleep clock edge-based global counter synchronization in a chiplet system":
- A master chiplet preloads a sync value into each slave's global counter. A broadcast pulse loads it on a shared PMIC sleep-clock edge.
- Stated skew is at most two crystal-oscillator cycles, with some embodiments under one cycle (~52 ns).
- Its stated purpose is a shared time base for **chiplet timestamps and debug traces** after resets, crashes or cross-trigger halts. It replaces software resync, which takes µs.
(G)

## What precision DBG1 needs
| Use | Needs | Conventional chiplet sync (~52 ns, G) | F3 comb clock (ps-class, proposed) |
|---|---|---|---|
| Jank Ledger: which frame and which stage missed (DBG1's main job) | µs | **Plenty** | Plenty |
| Ordering events across tiles (cause and effect over one fabric hop, 2.6-2.9 ns) | <~1 ns | **Not enough** (~20x too coarse) | Enough |
| Aligning Xeon sockets offline (r105 #9) | µs | Enough | n/a |

**Route without F3:** fabric links are deterministic (fixed 2.6-2.9 ns hops, the floorplan model). A two-way exchange on each link, the PTP idea at package scale, measures each tile's offset. That should give sub-ns alignment from an ordinary counter (A). It is also the fallback if F3 isn't adopted.

## Verdict
- **Confidence kept at 0.9.** DBG1's main value (frame-level jank capture) needs only µs alignment, which shipping-pattern chiplet sync already exceeds by 20x+. Cross-tile ns ordering is a bonus that needs F3 or two-way link calibration.
- Wording correction: DBG1's "E" is an extension of proposed F3 plus the kept latency timestamps, **not** a kept timestamp domain. The rank_all status string should read "E (extends proposed tile-tech F3 + kept latency timestamps)". This is a text fix for the coordinator only; the value is unaffected.
- Value 2.70, rank 7. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md.
