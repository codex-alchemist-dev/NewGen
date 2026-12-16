# Round 227: PH3+TH3 third pass (skin-temperature limit + predictive skin throttle)

Rank 24. Research only, proposed; Francis decides.

## The assumption that could move
r175: 48 °C for >1 min contact (IEC 62368-1 TS1) is G; the stricter ~43 °C for very long contact (laptop on the lap, phone held for hours) is still A.

## New evidence
- SL Power / Advanced Energy application note "Maximum allowable temperature" (2019, PDF downloaded and text-searched) reproduces IEC 60601-1:2005 Tables 23/24 (medical equipment): parts in contact with a patient for **10 min ≤ t** are limited to **43 °C** for all material classes (48 °C for shorter contact). The companion AE blog places IT-equipment limits in "table 38 of IEC 62368-1 2nd Ed." but its table is an image with no text.
- So the 43 °C long-contact figure is grounded, but in the medical standard (IEC 60601-1), not yet confirmed in IEC 62368-1.

## What changes
- Proposed: PH3+TH3 uses 43 °C as the design target for long-contact surfaces (lap underside, phone grip) citing IEC 60601-1 as the conservative body-contact basis, and 48 °C (IEC 62368-1 TS1, >1 min) as the compliance limit. With Ceraluminesium's metal-class conductivity (r175), the 43 °C target applies to every material zone, the same as 60601-1's "all materials" row.

## Verdict
- #2 moves from A to G-basis (medical standard), A for the IT-standard row. Confidence kept at 0.8. Rank 24 holds; top 10 unchanged.
