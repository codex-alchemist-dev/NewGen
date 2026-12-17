# Eventide V2: new-page pitches (round 1)

Status: **PROPOSED** for Francis. Nothing here is decided. Docs only: no page plans, no section layouts. Page planning is Francis's job. Each pitch gives content: what the page is, why it earns its own page, the V2 technologies it features, the new technologies it introduces, and the sources it draws on.

Scope: pages that V1 Eventide never had. Every V1 technology is listed as V1 and is not pitched as new. Pitches that touch kept V2 decisions say so.

## Method

- Read: V1 Eventide hub, all tile pages, the three GPU pages, the Technology pages (Thread Director, Sonoral, AcoustX), the five CPU pages, the six family pages, and the SKU pages (grep for every term before calling it missing).
- Read on `v2-docs`: FUTURE-V2-PAGES.md, FRANCIS-DECISIONS.md, EVENTIDE-INVENTORY.md, the Elementalist `api-feature-audit.md` and `gaming-extras.md`, the Lunar Eclipse `ppw-ledger.md`, and the 14A-E and 06E node notes.
- Checked against V1 text (no hits in V1 for memory tagging, post-quantum, sensor hub, splat, shading cache, flip metering, KV-cache engine, or a Display-tile warp).
- Open PRs 469, 474, 475, 476 are Druid, 2D Kanvas, Klangkerne and SoRT threads. Their content is not repeated here. Where a pitch touches their tile, it is linked.

## Pitch index

| # | Pitch | Kind | Overlaps a kept decision? |
|---|---|---|---|
| 1 | Xe-sync (advanced variable refresh, Intel gaming) | New feature page | Extends the Elementalist display-tile items (flip metering, XeLL) |
| 2 | Intel gaming features, V2 additions | New feature page | Builds on kept Elementalist V2 items; V1 XeSS 5.0 / XeFG 3.0 / Xe-MFG 2.0 / XeLL Pro+ are V1 and are not re-pitched |
| 3 | Efficiency: phone battery life in a laptop | New story page | Built from the Lunar ledger and kept 06E node figures |
| 4 | Display refresh on demand | New feature page | Coordinates with the Display tile V2 thread; uses the kept display-tile XeLL scheduler |
| 5 | Accelerator tile page (QAT, DSA, IAA, DLB; V1 technologies) | Tile page for V1 technologies | DSA is decided for every SKU (Francis, PR 396) |
| 6 | Platform sensor hub (LP Island) | New tile | Extends kept Island Sense Mesh and kept ageing monitors |
| 7 | Hardware memory tagging | New ISA feature | Shares ECC bits with kept ECC and scrub on memories (open question) |
| 8 | LLM context engine | New Kache Kore peripheral | Uses kept IGZO gain-cell Kache tiers; figures corrected (see 8) |
| 9 | Vision and XR processing tile | New tile | Feeds the kept late-warp engine on the display tile |
| 10 | Post-quantum crypto engine | New PSM block | Extends the approved 14A-E TPM 2.0 v1.85 PQC decision |

Figures marked **to size** have no sourced number yet. Figures marked **precedent** are taken from a cited external product or paper, from the research files, and have not been re-checked in this round.

## Open questions for the coordinator (round 1)

1. Resolved (coordinator): V1 Elementalist gives the GPU-side cache as Kache Kore's 4 GB. `gaming-extras.md` says 512 MB, which V1 does not state. Pitch 2 cites the V1 figure and flags the 512 MB for reconciliation.
2. Resolved (coordinator): memory tagging shows both figures, with the ECC-shared option as the default.
3. LLM context engine: the earlier figure of 289 to 1,240 tok/s (research C1) is superseded by round 18: 2.05× against the kept XMX5 paged FP4 KV path (732 to 1,500 tok/s, 8B at 128k). Full-KV-in-Kache only wins if Kache reaches about 24 TB/s, and no V1 page gives a Kache bandwidth. Pitch 8 is written on the corrected figure.
4. Resolved (coordinator): state both. The 5 W all-office-work figure is Francis's target; the 2.8 to 4.3× ledger is the current figure, and the low end is still short.
5. Xe-sync: the name is proposed here. It is not in V1 or in any V2 note. Francis to confirm the name before any page copy.

Pitch documents: [PITCHES.md](PITCHES.md)
