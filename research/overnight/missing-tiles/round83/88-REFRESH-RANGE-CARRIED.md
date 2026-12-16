# Round 83: wider IGZO refresh range carried through

Proposed research, not decided. Francis decides.

Round 82 found that tile-tech prices IGZO refresh at 0.1-0.3 pJ/bit (periphery included), against this folder's 0.01-0.1. This round carries the shared 0.01-0.3 pJ/bit range, at a stated tREF of 0.2 s, into the documents Francis reads.

## Edits (this folder only)
- HANDOFF.md: Q17c line (12 GB = 5-155 mW) and the battery line (peaks 6.2 % on 594H, 8.6 % on i500 Efficiency).
- MORNING-BRIEF.md: item 2 refresh figure (5-155 mW, up to 6.2 %). 849 words.
- round37/47-QUESTIONS-FOR-FRANCIS.md: 17c gains the range, its reason (sense-amp + wordline energy) and the 1-4 s bin effect. 17d now says ~0.4-13 mW per live GB, and that 12 GB fully live could take up to ~31 % of the 0.5 W floor.

## Ranking check (ranking/rank_all.py): no change
- **B1:** its Kache tags ride the existing 64 ECC bits whatever the refresh energy. Refresh is a battery cost of the IGZO tiers themselves (decided Kache tech), not of B1. Confidence stays 0.85.
- **PH1-Z:** about ZAM self-refresh (06E-M retention), not IGZO. Unchanged.
- **C7:** MRAM/HZO flop retention, not IGZO. Unchanged.
- Nothing else in the list depends on IGZO refresh energy. The wider range raises the stakes of Q17c/17d (Francis's calls), not any item's score.
