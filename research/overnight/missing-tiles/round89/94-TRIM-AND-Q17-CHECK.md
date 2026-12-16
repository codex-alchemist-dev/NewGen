# Round 89: trim and Q17 end-to-end check

Proposed research, not decided. Francis decides.

## Q17 inconsistencies fixed (round37/47-QUESTIONS-FOR-FRANCIS.md)
| Where | Stale | Now (source round) |
|---|---|---|
| Q17 lead | "~1-10 % of Efficiency (~2-3 % central)" | ~0.5 % at idle temperatures, up to ~10 % with weak cells (r88) |
| Q17 lead, recommended set | "per-die refresh timing" | per-die temperature-binned refresh with a correcting scrub (r86-88) |
| 17c | ~2 % / ~2.8 % shares given as the default | the ~50 mW point is labelled as ~60 °C; idle shares come from the temperature bins (r88) |
| 17c Open | "σ 0.7 at 100 s: tREF ~15 ms, 75-750 mW" (round 63 basis, correct-every-refresh) | σ 0.7: 32-240 mW at ~60 °C (r86 refresh + scrub) |
| 17d | ~4 mW per live GB, 12 GB live ~10 % of 0.5 W | ~1.1 mW per live GB at idle temperatures (~4 at 60 °C); 12 GB ≈ 13 mW, ~2.6 % (up to ~37 % with weak cells) (r88) |
| Recommendation column | "per-die tREF + correcting scrub (~0.13 s / ~3 s default)" | temperature-binned, ~0.5 s / ~12 s at idle |

A grep for 5-155 mW, "0.2 s default", 2.2 / 4 mW per live GB and the 2-2.8 % central shares now finds none in HANDOFF, the brief or Q17. Older round docs keep their numbers, with update notes (round 84 rule).

## Trim
- HANDOFF.md: 718 → 695 words. The stale r82 "6.2 % / 8.6 %" line was replaced by one r82-88 line, and the Open line shortened. No decision or number from rounds 82-88 was lost.
- MORNING-BRIEF.md: 854 → 848 words. The item 2 refresh sentence now gives idle and 60 °C.
