# Round 205: B1 third pass (memory tagging in ECC bits, checked at the MC)

Rank 1. Research only, proposed; Francis decides. Third pass = one movable assumption, one fresh source.

## The assumption that could move
r152 named ChkTag tag geometry (assumed MTE-like, 4 bits per 16 B granule) as B1's weakest number (A). Only a wider tag hurts the fit (r152 sensitivity table: 8 b/16 B pushes ZAM from chipkill to the SEC-DED fallback and costs ~2.8 % on Kache arrays).

## New evidence
- Intel's Linux patch series "x86: Simplifying LAM" (Maciej Wieczor-Retman, v1 Feb 2026 to v6 Apr 2026; LWN article 1059658) shortens the default LAM tag width from 6 to 4 bits, stating: "ChkTag will use 4-bit tags and since that's the direction other memory tagging implementations seem to be taking too (for example Arm's MTE) ... it's reasonable to converge lam in linux to the same specification." 6-bit tags stay as a debugfs debug option.
- So the tag WIDTH is now grounded at 4 bits (G, from an Intel engineer's upstream patch). The granule (16 B assumed) is still not public (A).

## Verdict
- The bad rows of r152's sensitivity table (8 b per granule) are now ruled out for width. Only a coarser or finer granule remains open, and 4 b/32 B fits more easily; 4 b/8 B would double tag bits (same cost as the 8 b/16 B row, already costed as fallback).
- No re-rank: confidence stays 0.9 (the granule and DDR6 layout are still open). Rank 1 holds. Top 10 unchanged.
