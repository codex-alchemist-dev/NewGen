# Round 31: laser-to-detector loss budget (proposed, research only; not V2)

R29 found the decided 10 fJ/bit needs <=~6 dB from comb to detector. This round adds up a real path. Per-element losses are typical silicon-photonics literature ranges (assumption), best / typical / poor.

## Result (C89, sims/round31_link_loss.*)
- Path totals: best 4.1 dB, typical 9.2 dB, poor 17.5 dB.
- **The decided 10 fJ/bit is reached through five path requirements (<=5.5 dB, below).** For contrast only: an unoptimised typical path (9.2 dB) would put the laser at 13.9 fJ/bit at 30% WPE. Best case 4.1 dB: 4.3 fJ/bit (34 W at Unleashed).
- The biggest items are the modulator's own insertion loss (1.5 dB), ring pass-by on long buses (1.3 dB), and the two package couplers plus package waveguide (2.6 dB together).

## What closes 9.2 -> <=6 dB (all proposed, sizing on existing items where they exist)
1. Short buses, <=8 rings per bus: -1.0 dB. Costs more waveguides, which fits the decided "wide-slow" style.
2. One evanescent FOveros 2.0 coupler pair at ~0.3 dB each (vs 0.8 typical): -1.0 dB. This is the load-bearing package requirement.
3. Comb on the sending tile, so light never crosses the package before modulation: -0.5 dB.
4. Low-loss SiN package waveguides, ~0.05 dB/cm: -0.7 dB.
5. Receiverless margin 1.0 -> 0.5 dB: -0.5 dB.
Together: 5.5 dB, so laser ~6 fJ/bit at 30%, inside the decided 10 fJ/bit with ~0.5 dB spare.

## Cross-check with R30 under "wide-slow"
- Laser fJ/bit does not depend on lane rate. Ring trim does: trim W per ring is fixed, so fJ/bit scales as 1/rate.
- At 32 Gbps lanes instead of 112: F1's ~1 uW/ring = 0.06 fJ/bit (fine). Athermal + small heater (60 uW) = 3.75 fJ/bit, above the trim share. So under wide-slow, F1's non-volatile trim is even more clearly required.

## Requirements (proposed)
- Comb on the sending tile; <=8 rings per bus; FOveros 2.0 coupler <=0.3 dB per crossing; package waveguide <=0.05 dB/cm. Each is grounded in demonstrated parts (evanescent/adiabatic couplers, low-loss SiN); hitting all together at package scale is the speculative part.
