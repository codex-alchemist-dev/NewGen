# Round 77: Q17 consolidated

Q17 had collected sub-points over rounds 61-76. In `round37/47-QUESTIONS-FOR-FRANCIS.md` it is now rewritten as one question, "memory ECC organisation and where B1's tags live, per family", with six sub-choices. Every earlier fact is kept, and each sub-choice has its own default:

| Sub-choice | Topic | Default |
|---|---|---|
| 17a | ZAM chipkill + tags at 25 % | Yes; −10 % usable ZAM |
| 17b | Kache TEC-QED + tags | Yes, on all tiers, at zero area |
| 17c | IGZO tREF | Per die, 0.2 s default |
| 17d | IGZO in Supersaver | Gate only empty or clean banks; K4/R18-3 banks stay live |
| 17e | Atom LPDDR6X and i500 DDR6 | Reserve metadata bits, with a carve-out + tag cache as the fallback |
| 17f | Xeon TDX MAC | Cached MAC table, owner bit folded into the ECC encoding |

HANDOFF and the brief now point to 17a-f. The brief stays at ~850 words.
