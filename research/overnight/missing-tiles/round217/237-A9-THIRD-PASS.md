# Round 217: A9 third pass (camera privacy engine)

Rank 13. Research only, proposed; Francis decides.

## The assumption that could move
r162 rule 1: the camera indicator is drawn by a PSM-owned secure overlay plane (Apple pattern). r162 cited Schneier's March 2026 commentary from a search result without fetching it. If expert commentary had judged on-screen indicators weaker than a wired LED, rule 1 would need demoting.

## New evidence
- Schneier, "Apple's Camera Indicator Lights" (30 Mar 2026, fetched): calls the indicator "really well-designed, and important". He grants that an on-screen indicator could be faked by privileged malware drawing over the pixels, and that this would be "completely valid" for a simple implementation, but says Apple's is "far from simplistic". No criticism in the post itself; reader comments raise complexity, lack of a separate LED, and trust in the vendor.

## What changes
- The citation is now verified. The concern Schneier names (privileged code drawing over the indicator) is exactly what the PSM-owned plane must prevent: the plane must sit above every OS-controlled plane in the compositor order, and its pixels must be blended in hardware after all OS planes, so no OS surface can cover it. Added as an explicit requirement on 2DKR/Druid (A, design).
- The reader-comment concern (no separate LED) is already covered by r162's optional hard-cut on privacy SKUs.

## Verdict
- Confidence kept at 0.9. Rank 13 holds; top 10 unchanged.
