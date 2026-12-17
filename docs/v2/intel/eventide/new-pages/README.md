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
| 5 | Accelerator tile (QAT, DSA, IAA, DLB home) | New tile | DSA is decided for every SKU (Francis, Dec 16) |
| 6 | Platform sensor hub (LP Island) | New tile | Extends kept Island Sense Mesh and kept ageing monitors |
| 7 | Hardware memory tagging | New ISA feature | Shares ECC bits with kept ECC and scrub on memories (open question) |
| 8 | LLM context engine | New Kache Kore peripheral | Uses kept IGZO gain-cell Kache tiers; figures corrected (see 8) |
| 9 | Vision and XR processing tile | New tile | Feeds the kept late-warp engine on the display tile |
| 10 | Post-quantum crypto engine | New PSM block | Extends the approved 14A-E TPM 2.0 v1.85 PQC decision |

Figures marked **to size** have no sourced number yet. Figures marked **precedent** are taken from a cited external product or paper, from the research files, and have not been re-checked in this round.

## Open questions for the coordinator (round 1)

1. Gaming pages: `gaming-extras.md` puts the GPU L3 at 512 MB. Kept decisions put the CPU L3 at 24 MB per compute tile (96 MB on X9). These are different caches, but the GPU capacity should be stated once. Which number is the GPU L3?
2. Memory tagging: research gives both a 3.1% carve-out (62.5 GB of tags at 2 TB) and "~10% capacity" when tags share ECC bits (research item Q17). Which one holds once kept chipkill ECC is counted?
3. LLM context engine: the earlier figure of 289 to 1,240 tok/s (research C1) is superseded by round 18: 2.05× against the kept XMX5 paged FP4 KV path (732 to 1,500 tok/s, 8B at 128k). Full-KV-in-Kache only wins if Kache reaches about 24 TB/s, and no V1 page gives a Kache bandwidth. Pitch 8 is written on the corrected figure.
4. Efficiency page: the 5 W platform figure comes from the Lunar ledger. Should the page state it as a platform goal, or stay with the ledger ratio (2.8 to 4.3×)?
5. Xe-sync: the name is proposed here. It is not in V1 or in any V2 note. Francis to confirm the name before any page copy.

Pitch documents: [PITCHES.md](PITCHES.md)
