# Round 93: B1 re-rank after round 92

Proposed research, not decided. Francis decides.

- ranking/rank_all.py: B1 confidence 0.85 → 0.875, with a reason comment. Round 78 cut it from 0.9 for two unknowns, the LPDDR6/DDR6 metadata layout and the Xeon TDX fit. Round 92 settled the LPDDR6 half: JEDEC's packet has 16 metadata bits per 32 B. DDR6 and TDX remain open, so it is not restored to 0.9.
- Regenerated with rank_all.py and the value-view refresh in 23-CONSOLIDATED-RANKING.md.
- **Order change:** B1 now leads alone at 4.38 (impact 5.0, reach 6, cost 1.0); TH2 is second at 4.25. Round 78 had them tied. Nothing else moves, and the top-5 set is unchanged.
- HANDOFF re-rank line updated; HANDOFF trimmed to ≤~700 words. The brief has no tie wording, so it is unchanged.
