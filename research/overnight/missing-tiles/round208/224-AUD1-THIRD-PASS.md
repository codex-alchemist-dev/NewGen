# Round 208: AUD1 third pass (named capture path + multichannel AEC via a Klangkerne reference tap)

Rank 4. Research only, proposed; Francis decides.

## The assumption that could move
r154 left 2 pJ/MAC for the DSP/GNA datapath as the weakest number (A), with a ≥28x margin to break-even against waking an LPE core (X9 57 pJ/MAC).

## New evidence (this round)
- Cadence's HiFi 1 white paper (always-on / TWS DSP) still gives only relative figures: 14 % more energy-efficient than HiFi 3 on LC3 decode, >60 % better energy on a TFLM wake word, >63 % on Person Detect; core 16 % smaller. No µW/MHz or pJ/MAC.
- A Sept 2025 arXiv KWS system study (2509.07051, STM32 N6/H7/U5) also gives no per-MAC energy.
- So vendors still don't publish absolute audio-DSP energy. #1 stays A.

## Verdict
- The direction of the new data helps AUD1: newer always-on DSP cores cut energy 14-63 % against the previous generation, so 2 pJ/MAC is not trending worse. The ≥28x break-even margin from r154 is what carries the verdict, not the exact number.
- Confidence kept at 0.9. Rank 4 holds; top 10 unchanged. No further search on this number is planned.
