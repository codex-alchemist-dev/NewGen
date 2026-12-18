**REJECTED (Francis, Dec 18): every unapproved V2 proposal is rejected pending a verbatim V1 audit. See `V1-AUDIT.md`. Decisions Francis picked himself still stand.**

# BionzXR round 5: cutting the 1080p30 call encode line (PROPOSED)

Status: **Proposed, awaiting Francis.** Arithmetic: `../ipu/round5_calc.py`.

The families active ledger (PR 616) books BionzXR 1080p30 call encode at **143 mW** (2.3 nJ/px × 62.2 Mpx/s), the largest line in the call case. The 2.3 nJ/px is BX-3: V1's 18 W peak at 8K240, all eight cores at full voltage. A call needs one core at about 1/16 of that core's throughput.

## Checks against V1 and precedent
- V1's own "1.2 mW/MHz during 1080p120 AV2 encode", at one pixel per clock (assumption), gives 1.2 nJ/px, or **75 mW** at 1080p30. V1 itself points to about half the ledger figure for small-frame encode.
- ISSCC 2015: "A 0.5 nJ/Pixel 4K H.265/HEVC Codec LSI for Multi-Format Smartphone Applications". A 2015 phone codec already ran at 0.5 nJ/px.

## Routes

| Route | 1080p30 encode | Cut | V1 impact |
|---|---|---|---|
| Today (ledger) | 143 mW | — | — |
| **B1.** One core on the 06E low rail, E ∝ V² from an assumed 0.45 V at the 8K240 peak. 0.30 V | 64 mW | 2.2× | None (V1 power-cuts the other seven) |
| B1 at 0.25 V (Vmin Ladder) | **44 mW** | **3.2×** | None |
| B1 at 0.20 V | 28 mW | 5.1× | None |
| **B2.** Call preset (one reference, low delay, narrow search, no lookahead): −30% (assumption, to measure), with B1 at 0.25 V | **31 mW** | **4.6×** | None (BX-8 preset ladder) |
| B2 at 0.20 V | 20 mW | 7.2× | None |

- Clock check: 06E Ion at 0.20 V is 9.7 against 61 at 0.45 V (06E ELECTRICAL.md), so the core runs at about 0.16× clock, about 0.16 Gpx/s. That is 2.6× the 62 Mpx/s a call needs. At 0.25 V, about 0.30 Gpx/s.
- At 0.25 V the figure is 0.71 nJ/px, still above the 2015 phone codec's 0.5. The cut is conservative against precedent.

## Memory traffic
- Encode reads input, one reference (after the on-tile search window) and writes the reconstruction: about 4.8 B/px. At 1080p30: **2.9 mW** on ZAM (1.2 pJ/bit), **1.0 mW** with Kache-resident references. Memory is not the lever for call encode. The logic voltage is.

## Recommendation
- **B1 at 0.25 V + B2:** 31 mW. The call case drops from about 334 mW to about **222 mW**. No V1 change; the preset loss in quality per bit is the figure to measure (BX-8).
- 0.20 V (20 mW) if the Vmin Ladder holds the core's timing at the base step.

## Sources
- [ISSCC 2015, 0.5 nJ/pixel 4K HEVC codec LSI](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........4237a07f3493efd5831e6195d5e3fa3a) (title only).
- V1: BionzXR page ("1.2 mW/MHz", "18W peak").
- V2: BX-3, BX-8; 06E ELECTRICAL.md (Ion vs V), DECISIONS.md (Vmin Ladder 0.20/0.25/0.30 V); families ACTIVE-LEDGER.md (PR 616).
