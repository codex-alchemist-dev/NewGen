# Sonoral™ and AcoustX V2, round 13: Horizon Tail end to end

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. This round folds in Klangkerne's answers (tiles/klangkerne/round-14.md, PR 674) to the round 12 asks ([sonoral-round-12.md](sonoral-round-12.md)). SoRT's hardware answers (portal flag, T7, pJ per hit) are still pending and will be folded in when they arrive.

## 1. The chain

| Stage | Owner | What | Cost (estimate) |
|---|---|---|---|
| Portal proxy hit, path ends | SoRT | flagged quad in the resident BLAS | ~17 pJ per hit (SoRT to confirm) |
| Per-portal accumulator | SoRT | 8-band throughput + energy-weighted length, integer | 2–9 KB SRAM; 0.05–1.24 mW |
| Horizon record | SoRT → Klangkerne | 40 B per far zone per listener (8 B header + G_b + RT60 prior) | 10 KB per block at 64 × 4 |
| Far-zone feed | Klangkerne | the zone's sources summed mono into one shared 300 ms delay line per zone, in ZAM | 28.8 KB per zone, 1.8 MB for 64; ~31 MB/s, ~0.3 mW |
| Per-listener tap at t₀ | Klangkerne | cross-faded when t₀ moves | in the above |
| Band shaping G_b | Klangkerne | 3-biquad shaper per listener-zone (≈0.5 dB) | ~0.37 mW at 64 × 4 |
| Horizon FDN banks | Klangkerne | up to 8 per listener, clustered by RT60 prior; a far zone with G_b above about −10 dB gets its own FDN | ~0.09 mW per bank; 2.9 mW at 4 × 8 |

**Totals.** The worst case (64 far zones × 4 listeners) is about 3.5 mW on Klangkerne plus up to 1.2 mW on SoRT. A typical Atom scene with 8–16 audible far zones, where HWTD prunes G_b below about −40 dB, costs about **1–2 mW** on Klangkerne. On SoRT, the traversal that Horizon Tail frees outweighs its cost (round 12).

**Where it matters.** On S5 tiers (N = 15 zones) the horizon carries 0.04–6.9% of path energy at 3 bounces, so the tail is a refinement there. On Atom (N = 4) it carries 10.5–18%, and up to 57% at 16 bounces, so on Atom this chain is the late field.

## 2. X29: source-to-zone membership (AcoustX, proposed)

Klangkerne routes each far zone's sources into that zone's feed, because SoRT carries no audio. It needs a 16-bit zone id per source, sent once and again when it changes. `acxSourceSetZone(scene, sourceId, zoneId)` has been added to [acx_v13.h](acoustx-v13/acx_v13.h). `ACX_ZONE_AUTO` (the default) lets the implementation infer the zone from the source position, using the .ablx zone bounds. Titles override it only for edge cases, such as a source sitting in a doorway.

V1 check: it follows the X25 zone model, one more field per source, and there is no new header.

## 3. Edge cases (agreed with Klangkerne)

- **Far → resident.** When a zone becomes resident again, its rays continue past the portal and its Horizon feed fades out over one block. There is no click and no double-counting.
- **Tier-Invariant.** The inputs are fixed point and changes land on block boundaries, so the mix stays bit-exact (X19).
- **Parts without ZAM.** The delay lines are capped at what fits in Kache/bLLC, about 8 zones in core memory. This is a quantity limit only: the feature stays the same on every tier. **Correction (Dec 18):** Atom and Atom Ultra have no Kache Kore and no ZAM; their delay lines sit in LPDDR6X (see [sort/V2-REPORT.md](sort/V2-REPORT.md) §0).

## 4. What still has to come true

- The clustering error (≤10–15% RT60 per band, against a 5–10% difference limen) must stay inaudible for tails 10–20 dB down. This needs listening tests. CTS family 9 tests the metrics but not perception.
- SoRT has to confirm the portal-proxy hardware cost.

## 5. Header fix found this round

[acx_v13.h](acoustx-v13/acx_v13.h) labelled the 8 bands as 63 Hz – 8 kHz. FIGURES.md (round 3) fixed them at **125 Hz – 16 kHz (ISO)**, and the header comment now matches.
