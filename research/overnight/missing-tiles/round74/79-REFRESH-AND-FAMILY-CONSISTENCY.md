# Round 74: HANDOFF and brief refresh (rounds 65-73), plus a family consistency check

## Refresh
**HANDOFF.md:** the "Late findings" section now covers rounds 61-73:
- TH2: 50 ms window, 5 sensor pairs, per-SKU abort lines; no pad on U9-594H.
- DBG1: Jank Ledger trigger and Atom carve-out.
- U9-594H: IGZO refresh is up to 2.1 % of Efficiency.
- Phone: B1 via metadata or carve-out.

**MORNING-BRIEF.md:** the Start-here, B1 and Test lines are updated. The "2032 horizon" line and two minor clauses moved out (they are still in the appendix) to stay at ~850 words.

## Family consistency (round 49's table vs rounds 70-73)
| Item | Round 49 | Rounds 70-73 | Action |
|---|---|---|---|
| TH2 | "dock use on X9/HB SKUs" | X9 and X7-579HKX (V8) have the pad, with per-SKU lines; U9-594H (no V8, no Unleashed) has none | Consistent. Note added |
| B1 | "tags ride ECC on LPDDR6X/DDR6 too" | Unverified on LPDDR6X (round 72); carve-out fallback (round 73) | Note already added in round 72; extended |
| DBG1 | Every package | Atom uses an LPDDR6X carve-out, not Kache | Note added |
| A3+MF1 | ◐ on Core i500 | Unchanged; MF1 runs on the adapter or while charging on 594H and phones | Consistent |
| A2, AUD1, C7→MF4, ST4+ST5 | ● everywhere | Unchanged | — |

No dot changed, so the family fit stands.

> **Update (round 84):** at the 0.3 pJ/bit basis (round 82) this is up to 6.2 % (594H) and 8.6 % (i500).
