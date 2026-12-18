# Open items, defaults taken, and what moved to SoRT

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: Proposed.** Defaults are taken so the work keeps moving. Francis can overrule any of them.

## Questions for Francis

| # | Question | Default taken |
|---|---|---|
| Q1 | Roles. V1 (Sonoral page): "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack … AcoustX is the open specification, Sonoral is the vendor implementation." V1 (AcoustX page): "Open Industry Specification · v1.2" · "AcoustX Working Group". Francis, Dec 18: "Sonoral and AcoustX … they're just the open sourced model and intel-prioprietary (but open sourced) drivers for sound rt" | **Francis's call. No default, no recommendation.** |
| Q2 | V1 Sonoral page line 1 calls Sonoral "the silicon, firmware and driver stack" | Docs treat Sonoral as software (glossary + Francis). Page wording is Francis's to lead; no proposal made |
| Q3 | acx-portable (H4): ship an open CPU/GPU AcoustX for machines without SoRT? | Yes, never loaded on Eventide; badge only if it passes CTS |
| Q4 | Fair Hearing (H6): a league-auditable profile | In v1.3 |
| Q5 | Sound Sight (H5): arrival records for accessibility | In v1.3, CTS family 14 |
| Q6 | Fit-from-Sweep (H1) and ear-photo HRTF (V1's photogrammetry personalization, first-party tier): bake-time and on-device tools | In the open-source Sonoral tools |
| Q7 | Kept from the rejected pitch: SOFA import open to all titles (opaque handle), 128-object cap, hearing queries deferred to v1.4, 64-sample block in spec only, Sonica hosts AcoustX natively (V1) | Kept as before |

## Moved to SoRT (this thread no longer states them)

Paths per block per tier, energy per path, reference-scene mW (V1 118 mW) and per-tier power, UTD evaluations per second, store sizes, Atom's acoustic BLAS home on LPDDR6X, the Tier-Invariant ceiling, tree gains (T7/T8) and their bake timings, locality, and the energy share leaving the resident set. The headline "×" figure is SoRT's too.

## Moved to Klangkerne

Every ear latency (6.4 vs 6.5 ms, Race, Timewarp, Stream profile), the late-tail playback cost, listener-slot cost, "zero watts" vs 1.8 mW leakage. One note for Klangkerne: in the rejected pitch the Horizon Tail far-zone line lived "in ZAM". Atom has no ZAM, so its home on Atom is Klangkerne's call.

## V1 conflicts that stay with this thread

| # | V1 | Handling |
|---|---|---|
| A2 | "the 2.9 ms raw path" on the AcoustX page | 2.9 ms is Klangkerne's raw mode; cross-reference only |
| A4 | "Steam-Audio-era" | kept as V1 wrote it (Steam Audio is now Apache 2.0, which helps compat.h) |
| A5 | block size implied | `blockSamples` (X2) |
