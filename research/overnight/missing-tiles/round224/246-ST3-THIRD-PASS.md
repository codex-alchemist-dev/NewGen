# Round 224: ST3 third pass (guaranteed-hibernate battery reserve, TB-memory SKUs)

Rank 21. Research only, proposed; Francis decides.

## The assumption that could move
r173: on 1-2 TB SKUs hibernation becomes the routine overnight path (self-refresh floor), so ST3's trigger is "after a set standby time or at the reserve, whichever first". This assumes the OS will hibernate on a policy that fits ST3's reserve; if Windows kept hibernation rare, ST3 would fight the OS.

## New evidence
- Windows Latest (8 Aug 2026), Windows 11 Insider Build 28120.2630 (26H1 Experimental, 31 Jul 2026, controlled rollout): an adaptive hibernate policy, "less hibernation while the battery is above 80% and hibernating sooner when the battery is below 10%", to "increase battery preservation at the low end of the battery". Battery-level thresholds only; no time timer stated; stable release "still likely months away".

## What changes
- Microsoft is moving the same way as ST3 (hibernate sooner when low). The 10 % OS threshold is far above ST3's reserve (0.1-1.3 Wh is ~0.1-2 % of a 70 Wh pack), so the two layer cleanly: the OS hibernates at 10 %, and ST3's hardware reserve guarantees the write still completes if the OS policy is late, disabled or the drain is faster than expected (TB SKUs at the ungated floor, r173).
- The time-based trigger r173 proposed is still not in Windows' policy; on TB SKUs it stays an Eventide firmware/HWTD addition.

## Verdict
- Confidence kept at 0.7. Rank 21 holds; top 10 unchanged.
