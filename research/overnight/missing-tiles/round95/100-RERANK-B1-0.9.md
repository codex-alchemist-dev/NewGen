# Round 95: B1 confidence back to 0.9

Proposed research, not decided. Francis decides.

- ranking/rank_all.py: B1 confidence 0.875 → 0.9, with a reason comment. Round 78 cut it for two unknowns. Round 92 settled LPDDR6: 16 standard metadata bits per 32 B. Round 94 grounded the TDX owner-bit route with Intel doc 869103 and US 12,066,888. Only the DDR6 ECC layout is still open, and it affects one family (Core i500), which has a fallback (reserved bits or a 3.1 % carve-out). That is why it returns to round 31's 0.9 rather than going higher.
- Regenerated with /tmp/regen.py: **B1 4.50, TH2 4.25, MF4 3.60.** The order is unchanged from round 93 (B1 alone at #1), and the top-5 set is unchanged.
- HANDOFF re-rank line updated (704 words). The brief has no score line, so it is unchanged.
