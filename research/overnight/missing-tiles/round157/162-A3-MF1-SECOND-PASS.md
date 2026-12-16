# Round 157: second pass on A3+MF1 (silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests)

> **Update (round 213):** Third pass: Intel BFF driver (Aug 2026) manages a new hardware "bitfix filter" for aging stuck bits, Xeon Diamond Rapids first. Client gap stands; filters need an agent (fits A3). Rank 9 unchanged (round213/231).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r1, r13: the original items.
- r60: agents sleep with their tiles.
- r61: no scans on armed V8 cores.
- r71: ~3 W per core during a scan; energy ~0.01 % of a pack.
- r100 (round100/105): assumption audit.
  - Grounded: IFS ≤200 ms per scan (Linux IFS doc); Meta Ripple-class cadence; proteanTecs agents.
  - Added: seed rotation, plus a 9-14 % margin-scaling upside.

## A/S numbers left
- #2: cadence of ~1 scan per core per day (A, Ripple-class precedent).
- #3: 3 W per core during a scan (A, bounded at 2x in r71).
- #5: agent standby ~0.05 mW (A, gated by the sleep rule).

**#2 is the weakest number that decides how well MF1 works.** It is also the one with fresh 2026 data.

## Fresh evidence (web, this round)
SemiEngineering, "Silent Data Errors Redefine Test Coverage And Fleet Maintenance Strategies" (10 Sep 2026):
- Silent data errors run at about **1 in 1,000 servers (100-1,000 DPPM)** (Google and Meta early analyses).
- An estimated **80 % come from time-zero test escapes**. Only 20 % involve intermittency and aging.
- **Intel, 1.2 M processors over five generations:** >1,000 DCDiag tests plus ~5,000 stress tests were needed to catch all of them. **5 % of the tests catch ~50 % of defective parts.** More than half of the tests are needed to reach 90 %, and >70 % of defects are caught by only one test.
- Practice is to test at boot, in maintenance windows, or when resources are idle (Synopsys). Meta Ripple runs ms-to-s patterns in production.
(G)

## What it means for MF1's cadence
1. **Front-load the schedule.** With 80 % of escapes present from day zero, MF1 should run a dense **early-life campaign**: the full seed set rotated over the first ~2-4 weeks of ownership, in idle and on-charger windows. After that it tapers to the steady ~1 scan per core per day for the 20 % aging/intermittent share.
   - Laptop energy: still ~0.01 % of a pack per day at 2x density (r71's bound), and only during the campaign.
2. **Rotate the seeds, confirmed.** With >70 % of defects caught by exactly one test, a fixed daily seed would miss most of them. r100's rotation note becomes a requirement.
3. **Expect a long tail.** 5 % of tests catch half the defects, so a cheap daily pattern finds the common half quickly. The full set takes the campaign window. That matches Meta's ~70 % coverage in ~15 days (r100 #2).
4. On consumer devices the fleet is the user base. At ~100-1,000 DPPM, a 10 M-unit family carries ~1,000-10,000 affected parts. That is the case for MF1 reaching client and phone SKUs (r100 #6: IFS is Xeon-only today).

## Verdict
- **Confidence kept at 0.9.** The cadence is now shaped by fleet data: front-loaded early-life campaign, mandatory seed rotation, then taper.
- Value 2.34, rank 9. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md. HANDOFF's MF1 rules (agents sleep with tiles, skip armed V8 cores, never in Supersaver) all stand.
