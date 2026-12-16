# Round 260: kept-decision reconciliation, ranks 16-20

Research only. Checked read-only against origin/v2-docs (FRANCIS-DECISIONS.md, nodes/*, foveros-2/*, elementalist). All items stay "proposed"; Francis decides.

| Rank | Item | Kept decision touched | Remains new | Score |
|---|---|---|---|---|
| 16 | P1 PSM memory integrity + anti-replay | Zero-cost security rule (04A/06E/14A-E/FOveros 2.0 SECURITY.md, Dec 16); kept GPU confidential computing (Elementalist) | Whole item. It needs integrity-tree/MAC metadata area and bandwidth, so under the kept rule it is a Francis question, not an addition | none |
| 17 | AUD2(+XB5) speaker protection | None found in v2-docs (no speaker/excursion hits) | Whole item, as an extension of V1 Klangkerne | none |
| 18 | C10 = tile-tech I2 event-sensor port | Island Sense Mesh is on-die sensing only; no camera/event-sensor decision | Whole item (merged into tile-tech I2) | none |
| 19 | CAM3-4 S-Log3 preset, APV codec | None found | Whole item | none |
| 20 | PH1-Z ZAM sleep refresh | **Kept: ZAM long-retention 06E-M cells (>=10x JEDEC, 640 ms) + active power-down states** (FRANCIS-DECISIONS.md l.24; ZAM's own V2 topic owns the design) | Temperature-compensated self-refresh and gating the 06E periphery floor (r166: SR is floor-dominated, so 10x retention alone gives 1.4-5.3x) | impact 3.0 -> 2.0, value 1.80 -> 1.20, rank 20 -> 29 |

## Result
- One re-score: PH1-Z, because its core (long retention + power-down) is now a kept Francis decision. What remains is a note for the ZAM V2 topic, not a tile.
- P1 joins ST4+ST5 and P2 on the "needs area, Francis question" list.
- Top 10 unchanged; MORNING-BRIEF and HANDOFF not edited.
