# 338 · Plan + first watch of new kept decisions (round 303)

## Plan for the next block
1. **Watch origin/v2-docs (read-only fetch) each block** for new kept decisions, and re-check any item they touch. Rounds 296-302 swept against ebd39b4; v2-docs is now e408aaa.
2. Then a freshness pass on value ranks 31-40 (XB1, PW3+PW4, B6, P3, H1, PW1, B4, PH1, R2, DSP3), one per round, kept-check first.

## Watch result: ebd39b4 -> e408aaa (8 commits, Dec 16 PH evening)
| Commit | What changed | Touches | Effect |
|---|---|---|---|
| #325, #323 | **Francis:** external DRAM (DDR/LPDDR/CAMM/LPCAMM) is optional OEM RAM on the third memory controller, which is one fixed unit on every SKU, so every SKU supports up to 2 TB (FRANCIS-DECISIONS.md follow-up, Dec 16 23:15 PH) | ST3 (hibernate reserve for TB-memory SKUs), B1 (tags checked at the MC) | **ST3:** TB-class memory is now possible on more families, so reach (3) could rise. Not re-scored: what is fitted is board-dependent and phones (Atom) won't carry it; reach 3 -> 4 would move ST3 from rank 20 to rank 10 and push PW5+PH5 out, which is too large a move on a judgment call. Flagged for the coordinator. **B1:** the third controller must check tags on external DRAM too; B1 already says "every engine" at the MC, so no change. |
| #322 | Frame-Time Lanes on the Xe5 front end and V8 burst paths (Francis card) | DBG1 (Jank Ledger trigger) | Complementary: lanes act on frame time, DBG1 records why a frame missed. No change. |
| #324, #326 | Dense FP4 AI headline; 16 XMX5 per core, wide-and-slow | C1, C5 | No change to placement/decode proposals. |
| #327, #329 | New **memory V2 notes** doc (docs/v2/intel/eventide/memory/NOTES.md): a note-collecting file, explicitly "nothing here is a design, a decision". It lists missing-tiles C5 and tile-tech Z2-Z5 as candidates and records open questions: ZAM retention above 85 °C unverified (l.106), idle floor ~6.4 W mostly refresh (l.110), decode gap (l.152) | PH1-Z, C5, C1, H1 | Not kept decisions, so no score change. PH1-Z's TCSR extension now has a named open gate (85-105 °C ZAM retention). |

**Result:** no re-scores. One flag (ST3 reach) for the coordinator. Top 10 unchanged.

Sources: origin/v2-docs e408aaa: FRANCIS-DECISIONS.md (follow-up Dec 16 23:15 PH), elementalist/README.md, eventide/memory/NOTES.md l.1-8, l.100-152.
