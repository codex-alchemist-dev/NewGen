# MFX · round 4: sizing the MX-2 decode fix · PROPOSED

MX-2 asks for AV2 at AV1's energy per pixel: 8K120 AV2 decode at 1.0 W instead of V1's 1.2 W. This sizes it.

## What is needed

- Cut: 0.2 W at 8K120 (3.98 Gpx/s) = **0.05 nJ/px**, or **−16.7%** of the AV2 decode energy (0.30 → 0.25 nJ/px).

## Precedent: newer codecs have raised hardware decode energy

| Comparison | Decode energy | Source |
|---|---|---|
| Hardware AV1 vs hardware VP9 | about +117.5% | arXiv 2402.09001 (abstract) |
| Hardware HEVC vs hardware VP9 | about +6.06% | arXiv 2402.09001 |
| Hardware vs optimised software decode | under 9% of the software energy | arXiv 2402.09001 |

V1's +20% for AV2 over AV1 is mild by this history. MX-2 asks for 0%, so it needs a design lever, not just a newer node.

## Levers

| Lever | Saving | Cost | Status |
|---|---|---|---|
| L1. Wide-slow decode lanes: 10 lanes at 0.4 Gpx/s in place of 8 at 0.5 Gpx/s (same 4.0 Gpx/s) | −16.7% needs voltage × 0.913 (E ∝ V²: √0.833). Assumed: a 20% clock cut allows −8.7% voltage. | +25% lane area and +25% lane leakage (MX-4 area not sized). Leakage share unknown, so the net saving is below 16.7%. | Sizeable from physics; carries an area cost |
| L2. AV2-native entropy and transform blocks | Not sized | Not sized | No source read |
| L3. Lossless reference-frame compression | Not sized | Not sized | No sourced ratio read |
| L4. HWTD per-frame clock and voltage from the MX-5 stall counter | Lowers the average on easy frames | Zero area | Does not move the 8K120 peak figure |

## Options for Francis (V1 CHANGE, on the morning list)

- **Option A: keep V1, 1.2 W.** No area cost. AV2 costs 20% more decode energy per pixel than AV1 and saves 22.8–29.8% of the bits (MX-10).
- **Option B: wide-slow lanes (L1), 1.0 W.** Two more lanes (+25% lane area). This trades area for efficiency, so it falls under the area rule (no meaningful area cost) and needs Francis.
- L4 applies under either option.

Recommendation: A for the page figure, with L4. B only if Francis accepts the lane area.

## Source

- arXiv 2402.09001: https://arxiv.org/abs/2402.09001
