**REJECTED (Francis, Dec 18): every unapproved V2 proposal is rejected pending a verbatim V1 audit. See `V1-AUDIT.md`. Decisions Francis picked himself still stand.**

# BionzXR V2: family pages over SKU pages (Dec 18)

Status: every item PROPOSED. Arithmetic: `family_calc.py`.

Ruling (Francis, Dec 18): the SKU pages were generated and partly wrong, so where they conflict, the V1 **family page** wins.

## Family facts, re-checked against `Family/*`

| Family | Family page says | BionzXR in V2 | Memory behind the tile |
|---|---|---|---|
| Core Xeon 500 | "8× BionzXR media cores" | 8 standard cores | ZAM + Kache Kore |
| Core Ultra 500 | "BionzXR media cores (up to 4)" | 2–4 standard cores (U3 2, U5 3, U7/U9 4) | ZAM + optional DDR6 |
| Atom Ultra 500 | "BionzXR + QuickSync ISP camera pipeline" | 1 standard core | LPDDR6X, no ZAM, no Kache Kore |
| **Atom 500** | **"BionzXR + QuickSync ISP camera pipeline"** | **1 Compact core (new, BX-27)** | LPDDR6X, no ZAM, no DDR6 |
| Core 500 | "No BionzXR media cores" | none (MFX) | ZAM on package |
| Core i500 | "No BionzXR" | none (MFX) | DDR6, no ZAM, no NPU |

Only Atom 500 changes: the earlier default (0 cores, from the SKU blocks) is replaced by the family page.

## BX-27 Compact core (Atom 500)

The same BIONZ XR-class core with half the pixel lanes and 4K-wide line buffers. Same codecs, same ISP stages, same per-pixel energy; HWTD gates it like any other core.

| Figure | Compact core | Standard core |
|---|---|---|
| Area | **1.96 mm²** (half the logic, 2 MB line buffers) | 4.39 mm² |
| Peak rate at 1,875 MHz | **0.50 Gpx/s = 4K60** | 1.0 Gpx/s = 4K120 / 8K30 |
| Peak power (2.26 nJ/px) | **1.12 W** | 2.25 W |
| 4K30 video, 0.30 V | **250 mW** (938 MHz) | — |
| 1080p30 call | **4.3 mW** (same path as BX-22) | 4.3 mW |
| Always-on Replay | **1080p60, 87 mW** at 0.25 V; 450 MB per 5 min at 12 Mb/s | 1440p60, 154 mW |
| 50 MP stills burst | **10 fps** at peak (stills run in column strips, so line width never limits them) | 20 fps |
| LPDDR6X traffic at peak | **2.4 GB/s** | 4.8 GB/s |

Phone ladder: Atom 500 = one Compact core (4K60), Atom Ultra 500 = one standard core (4K120 / 8K30), Core Ultra = 2–4 standard, Xeon = 8.

Assumption: the core reaches 938 MHz at 0.30 V and 469 MHz at 0.25 V (round 2 already ran a standard core at 413 MHz on 0.25 V).

## V1 conflicts, re-defaulted

- #5 Atom 500: family page "BionzXR + QuickSync ISP" vs hub "QuickSync MFX camera pipeline (2 cores, compact)" and 0-core SKU blocks → **one Compact core** (family page wins). The hub's "compact" reads as this core.
- #6 Atom Ultra "Single BionzXR core (tiny)" (hub) → stays one standard core; the Compact core is now the smallest step.
