# Round 226: PH2 third pass (instant verified cold/update boot)

Rank 23. Research only, proposed; Francis decides.

## The assumption that could move
After r172 grounded UFS 5.0 inline hashing as host-side (verify ≈ read time, ~9 ms), the dominant remaining number is #4: LPDDR training ~200 ms per cold boot, cut by a PSM-MACed training cache (coreboot MRC-cache pattern). If shipping cached-training boots still cost seconds, PH2's "instant" claim moves.

## New evidence (this round)
- AMD's Memory Context Restore is the shipping desktop analogue; a December 2026 explainer on slow DDR5 training (gamingpcguru, 5 Dec 2026) says user reports show "large reductions in boot time" with it, but states "We have not timed a bench of our own... no boot-time figures appear here."
- AMD patents US 11,176,986 / 11,682,445 ("Memory context restore, reduction of boot time ... by reducing double data rate memory training") confirm the mechanism (G), not a timing.
- No public millisecond figure found. #4 stays A.

## Verdict
- No change: confidence 0.8, rank 23. The training cache is a grounded mechanism; its exact time (and the ~59 ms total) stays A until measured on Eventide's MC.
