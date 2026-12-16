# Round 86: IGZO refresh energy from first principles, and a refresh-vs-scrub catch

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

## 1. Energy per refreshed bit (igzo_refresh_energy.py/.out)
A 2T0C row refresh = read (precharge + partial discharge of the read bitline) + local sense + write-back on the write bitline with a boosted write wordline, amortised over the row.
- G: bitline charge dominates DRAM row and refresh energy; DRAM model defaults are 40 fF sense-amp and 10 fF cell (Ha 2018, Stanford). imec gives >1,000 s retention and <10 ns write for 2T0C, but no voltages, capacitances or energy.
- A: short BEOL bitlines 20-50 fF, 0.7-1.0 V read, 1.0-1.5 V write, write WL 2-3 V from a 30-50 % pump, 512-1,024 bits per row.

| Case | Read | Write | Sense | WL | Total |
|---|---|---|---|---|---|
| Low | 4 fJ | 10 | 3 | 1 | **0.018 pJ/bit** |
| Central | 14 | 25 | 6 | 4 | **0.049 pJ/bit** |
| High | 50 | 113 | 10 | 24 | **0.197 pJ/bit** |

So an in-array refresh is **0.02-0.2 pJ/bit, ~0.05 central**. Tile-tech R18-3's 0.1-0.3 matches a refresh that goes out to the line ECC engine and back (S: +~0.1-0.2 pJ/bit of wire and decoder).

## 2. The catch: round 63's tREF assumed correction on every refresh
Round 63 sized tREF by counting failures inside one refresh window. That only holds if every refresh writes back **corrected** data. A plain in-array 2T0C refresh rewrites what it reads, so a decayed bit stays flipped and flips pile up until something corrects them. Two ways to make it right (refresh_vs_scrub.py/.out, 12 GB, same 100 FIT target and TEC-QED code as round 63):

| Retention (median, σ) | (a) Correct on every refresh, at round 63's tREF | (c) In-array refresh + correcting scrub (best mix) |
|---|---|---|
| 100 s, 0.5 (default bin) | tREF 0.22 s: 89-184 mW | refresh 0.12-0.15 s, scrub 1.5-7 s: **21-179 mW, ~50 central** |
| 1,000 s, 0.5 | 2.4 s: 8-17 mW | 1.3-1.7 s / 15-66 s: 1.9-16 mW |
| 100 s, 0.3 | 2.6 s: 7-15 mW | ~2 s / 36-91 s: 1.3-12 mW |
| 1,000 s, 0.7 | 0.18 s: 107-221 mW | 0.09-0.13 s / 0.7-2.5 s: 32-240 mW |

- (c) wins in almost every case, by ~2× at the central energy. Only at the highest energy with a very wide tail does (a) edge ahead.
- **Proposed rule:** cheap in-array refresh every ~0.13 s, plus a correcting scrub through the line code every ~3 s, on the default bin. Good bins stretch to 1-2 s and 30-90 s. Both periods are set per die from test profiling (RAIDR-style), like round 63's tREF.
- Round 63's tREF figures stay correct as the **scrub-safe single-window limits**. What changes is that a correcting pass has to run on a schedule.

## 3. What this does to the numbers (12 GB, central)
- ~50 mW: ~2 % of U9-594H's 2.5 W Efficiency, ~2.8 % of I9-594HX's 1.8 W. Worst case 7.4 % / 10 %.
- Supersaver: ~4 mW per live GB (1.8-15). All 12 GB live is ~10 % of 0.5 W (up to ~37 %), so Q17d's "gate only empty or clean banks" still matters.
- X9 at 176 W / 2 kW: a rounding error, as before.
- R18-3 (context only): at 1 s with in-array refresh, 64 MB is ~0.03 mW and 256 MB ~0.1 mW; it would still need a scrub schedule.

## Edits
- Q17c/17d and the Q17 lead in round37/47-QUESTIONS-FOR-FRANCIS.md, plus HANDOFF.md (710 words) and MORNING-BRIEF.md (851 words), now use these numbers.
- Update note on round63/68. SOURCES-VERIFICATION entry. Ranking unchanged: the cost belongs to the decided IGZO tiers, not to any ranked item.

## Open
Real 2T0C bitline and wordline capacitance, and voltages at array scale. No public array-level energy figure was found. Whether retention flips are independent; round 63's interleave + row-sparing rule covers clusters.
