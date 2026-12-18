# AcoustX V2 round 5: zones, occlusion, the lowest tier

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 5 (Dec 17 2026).** Nothing here is Kept. Francis decides. Every v1.2 call stays valid.

> **Superseded figures (round 14 read-back):** X27's figures (Atom 405,500 vs Core 500 467,000; maximum 312,000) are superseded. The latest figures are Atom 393k vs Core 500 743k and a maximum of 303k (round 12). The rule itself (pin to the lowest tier) is unchanged.

## X25. Reverb-zone hints that learn from the trace

- **V1.** "Parametric reverb-zone hints" are a listener-only feature in V1's matrix. V1 leaves the late tail to Klangkerne's FDN.
- **What.** A title declares zones (`acxZoneCreate(scene, &desc)` with volume, per-band RT60 prior, level) and the portals between them (`acxZonePortal(zoneA, zoneB, areaM2)`). SoRT's deep paths (SoRT S7) measure each zone's decay per band every block. The handoff carries **traced** RT60 and level per band per zone, blended with the title's prior until the trace has enough late energy. The title's hint is a starting point that the geometry corrects.
- **Figures.** 8 bands × (RT60 + level) × 16-bit = **32 B per zone per block**; 64 zones per listener = 2 KB per block.
- **V1 check.** Same feature, same owner of the tail (Klangkerne FDN). The hint is now checked against the scene.
- **Precedent.** Wwise Rooms and Portals; Schissler et al., ray-parameterized reverberation filters (UNC, US patent 9,940,922).

## X26. Occlusion results, batched per block

- **V1.** "Occlusion query callbacks" (listener-only).
- **What.** At the end of each block, one callback delivers a record per source: per-band occlusion/transmission gain (8 × 16-bit), number of diffracted paths, and the audible fraction of traced rays. **20 B per source.** Results belong to the same block as the IR, so they never lag the audio. Deterministic in Tier-Invariant mode.
- **Figures.** 64 sources: 1.2 KB per block (0.5 MB/s). 1,024 sources: 20 KB per block (7.7 MB/s). 4,096 sources: 80 KB per block (31 MB/s).
- **V1 check.** Same callback, defined contents. Hearing queries for game AI remain flagged (X6) and are not part of this.

## X27. Tier-Invariant pins to the lowest tier, whichever it is

`ACX_BUDGET_TIER_C` (round 2) becomes `ACX_BUDGET_TIER_LOWEST`. With measured locality, the lowest tier is the Atom package (405,500 paths per block), not Core 500 (467,000). The largest pinned budget is **312,000 paths** (23% guard band), with Deterministic Race at K = 2. A title asking for the lowest tier keeps working if a future tier changes the ordering.

## Sources

- V1: `Technology/AcoustX` feature matrix.
- Sonoral round 5 (M1–M4) for the figures.
- Ray-parameterized reverberation filters, US 9,940,922: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9940922
