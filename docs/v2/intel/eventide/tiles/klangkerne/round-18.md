# Klangkerne V2 · Round 18: 16-band material data from SoRT (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


All Proposed. Trigger: the SoRT thread's round 10 (PR 773, audio/sort/round-10-lut.md) fills V1's 8 KB Material LUT (size chosen by Francis, per the SoRT thread) with **16 half-octave bands per material** instead of 8 octave bands. SoRT's IR now carries 16 band gains per tap.

## Klangkerne's choice

| Path | Bands used | Why | Cost on Klangkerne |
|---|---|---|---|
| Early IR (taps assembled in V1's IR Assembler, then K4 partitioned convolution) | **All 16** | Half-octave resolution is where material colour is heard (a carpet against a tile floor differs most between 250 Hz and 4 kHz). The bands are shaped during assembly, before the IR reaches Klangkerne. | **None.** K4's cost depends on IR length and partition count, not on how many bands made the IR. |
| Late tail (FDN, Horizon banks, S7 decay envelopes) | **8 octave bands, unchanged** | RT60 varies slowly across frequency; round 14 fits the 8 values with 3 biquads within ≈0.5 dB. Doubling the FDN bands would add filters per delay line for no audible gain. | None. |
| If SoRT ever sends S7 in 16 bands | Fold adjacent pairs (energy sum: one add per pair) to 8 | Keeps the FDN unchanged | ≈16 adds per listener per zone every 2.67 ms; negligible. |

## What changes elsewhere
- Round-1 handoff ("delay taps + per-band gains"): per-band now means 16 half-octave bands for taps. Nothing else in the handoff changes.
- V1 conflict #8 (8 KB vs 1 KB table): answered on SoRT's side. The 8 KB table holds the 16-band layout.

## Must come true
- The IR Assembler (SoRT, D3) shapes 16 bands per tap within its V1 power. That is SoRT's figure.
- A listening test confirms the 8-band late tail is not audibly coarser than 16 bands (expected, since late-tail RT60 is smooth across frequency).

**V1 restored (Dec 18, V1 audit):** V1 ray budgets apply (Sonoral and every SKU page): Core 500 ×1 cluster, 6,144 ray-paths per 128-sample block, 64 sources; Atom, Atom Ultra, Core i500 and Core Ultra ×2, 12,288, 128; Xeon ×4, 24,576, 256. The earlier V2 path counts are withdrawn. V1's 8 octave bands apply everywhere ("8-octave-band payload per ray", "64 × 8 bands × 16-bit", ".ablx … eight 8-bit values", `ACX_BANDS_OCTAVE_8`); the 16-band adoption in round 18 is withdrawn.
