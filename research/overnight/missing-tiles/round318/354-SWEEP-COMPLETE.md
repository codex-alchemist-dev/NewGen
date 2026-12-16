# 354 · Kept-decision sweep complete (rounds 296-317)

**Why the sweep ran:** most of this research was written before Francis's Dec 16 post-lock decisions. r296 found Wi-Fi 8 already kept, so every row was checked against every kept V2 file on origin/v2-docs (e408aaa): first by keyword (r301-r302), then by full line-by-line reads (r313-r317), because r312 showed keywords miss lines like "10GbE". Everything is proposed; Francis decides.

| Round | Row | Change | Reason |
|---|---|---|---|
| r296 | C9=W1 | **Dropped** (already kept) | 14A-E roster S1: Wi-Fi 8 on the Killer S1 |
| r298 | PH1-Z | Re-framed, no score change | Kept Heat-Aware Refresh Ladder (IGZO); ZAM TCSR is an extension of it; periphery gating stays new |
| r301 | A8 | Cost 4.0 -> 2.0 | Roster P8: 56G Ethernet + 224G Ultra Ethernet PHYs on the I/O tile |
| r312 | A8 | Impact 1.7 -> 1.0 | Roster S4: 10GbE on the I/O tile is kept; only RDMA + IEEE 1588 remain |
| r317 | D2 | Impact 0.3 -> 0.2 | Kept "lossless compression on every memory path" |
| r301 | C4 | Note only (merged row) | CXL 3.0 PHY kept; dock pooling protocol remains |
| r303 | ST3 | **Flag for the coordinator**, not applied | External DRAM up to 2 TB on every SKU widens reach; 3 -> 4 would move ST3 into the top 10 |
| r308 | H1 | Refined, no score change | RoMe (arXiv 2512.01541): MC picks row grain per request so AI streams keep full rows |
| r297, r311 | R1, PH1 | **Possible Francis radio question** | 3GPP Rel-19 LP-WUS receiver on the Killer S1 would help both |
| r316 | P1 | Note | FOveros "link encryption, awaiting Francis" is adjacent (in flight vs at rest); share PSM keys if both are taken |
| r314 | MF4 | Note | RMA black box could log service swaps of the kept replaceable regulator and light tiles |

**Unchanged:** the top 10 (B1, TH2, MF4, AUD1, TH1=T4, ST4+ST5, DBG1, XB6, A3+MF1, PW5+PH5) and the live count of 53. No kept decision duplicates any top-10 row.

**Files read in full:** FRANCIS-DECISIONS.md, 06E DECISIONS.md, 04A DECISIONS-LOG.md, 14A-E tech-roster.md + DECISIONS.md, FOveros DECISIONS.md, all four SECURITY.md, Elementalist kept lines (23 files), memory V2 NOTES.md.

**Not changed in the brief files:** HANDOFF.md is at 709 words (cap ~710) and MORNING-BRIEF.md at 852 (cap ~850), so no pointer was added. HANDOFF's merge line already marks C9 as kept (r300). The coordinator should read this file alongside HANDOFF.
