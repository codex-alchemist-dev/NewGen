# Sonoral™ V2 round 3: itemised, latency to the eardrum, bake measured

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 3 (Dec 17 2026).** Nothing here is Kept. Francis decides. Answers the coordinator's four review challenges and adds the bake and Tiefton-handoff items. The SoRT treelet cache (S5, R4 route) stays **favoured by Francis, proposed**. Models: [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py) (`.out` beside it) and [`sort/tools/bake/bench.py`](sort/tools/bake/bench.py) (measured on this container).

> **Superseded figures (round 14 read-back):** The 85× / 94× / 522,000 / 5.6 mW figures are superseded (round 5: 76×; round 12: ~121×, 743k per die, 4.7 mW). The method (85× = energy ratio × cache gain, counted once) still holds. Latest values are in [FIGURES.md](FIGURES.md).

**Correction carried from round 2.** Round 2 put Acoustic Timewarp at 3.0 ms (V1 raw path + 0.1 ms). That left out pose sensing and transport. Klangkerne K16 (PR 540) and round 6 (PR 546) give the agreed figures below; round 2 is edited to match.

## C1. The 5.6 mW, itemised (V1 reference scene, Core 500, mid values)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#c1-the-56-mw-itemised-v1-reference-scene-core-500-mid-values-from-audiosonoral-round-3md). Sonoral cites it; it does not model hardware.

## C2 / T1. Acoustic Timewarp waterfall, to the eardrum

Boundary (agreed with Klangkerne K16): **Klangkerne rotates the HOA field** at output; **direct and first-order paths (the BDU fork) get their late update on the Sonoral side** at the hybrid-bond handoff.

| Stage | Round 5 (K16) | Wired, 8 kHz IMU (Klangkerne round 6) | Push to ≤1 ms (proposed ask) |
|---|---|---|---|
| IMU sample age | in 1.0 | 0.0625 (8 kHz) | 0.0625 |
| Fusion | in 1.0 | 0.05 | 0.05 |
| Transport, wired | in 1.0 | 0.06 | 0.06 |
| HOA rotation micro-block (K16) | 0.33 (16 samples) | 0.17 (8 samples) | 0.17 |
| K15 ASRC | 0 (on-tile clock) | 0 | 0 on the on-tile clock; Doppler ASRC runs per source, before the mix and the rotation |
| **Hallraum output** | 1.9 default / 0.95 low-latency | 0.95 | **≤0.25**: minimum-phase 512-tap inversion run sample-wise on 8-sample micro-blocks |
| Driver + 1 cm to the eardrum | ~0.03 | ~0.03 | 0.03 |
| **Head turn to ear, physical** | 3.2 / 2.3 | **≈1.3** | **≈0.6** |
| Perceived, with pose prediction to t_ear | — | ≈0 (error ≈0.005°) | ≈0 |

**Blocking stage: the Hallraum output.** At 0.95 ms it is 73% of the 1.3 ms wired figure. Every stage before it is already under 0.2 ms. Getting below 1 ms needs Hallraum to stop buffering a block. Ask for the Klangkerne thread: run the low-latency Hallraum profile per sample on the 8-sample micro-block.

Other cases (Klangkerne round 6): Wi-Fi headset about **4–6 ms** physical, ≈0 perceived (error ≈0.1°); speakers with camera pose 8–17 ms.

**The fork paths (Sonoral side).** The BDU re-evaluates ITD and ILD for direct and first-order taps at the handoff with the pose predicted to t_ear. Those taps then pass Klangkerne's convolution (K4 folds the HRTF into the IR). Two options for Francis:
- **Fork stays binaural (recommended default).** Full HRTF accuracy on direct sound. Rotation of direct sound lands one handoff later than the field, so prediction must cover the longer horizon (still well under 1° per Klangkerne's error table up to 15 ms).
- **Fork-to-Field (Timewarp mode).** Direct and first-order taps are encoded into the 7th-order HOA field, so K16 rotates everything at output and the whole scene gets the ≤1.3 ms figure. Cost: direct-sound localisation is bounded by 7th order, which is exact up to about **4.4 kHz** for an 87.5 mm head (N·c / 2πr), with magnitude-least-squares decoding above that.

## C3. Tier-Invariant mode on the lowest tier (Core 500)

| Cost | Figure |
|---|---|
| Fixed-point IRA (32-bit per band, record 20 B → 36 B) | +7.7 pJ per ray-path: **+23 µW** on the reference scene |
| Seeded ray generator | none (the generator already exists; the seed is a register) |
| Largest pinned budget | **400,000 ray-paths per block**: 77% of case E, leaving a 23% guard band so the deadline still holds at Core 500's worst corner. About **273 mW** on Core 500, under the 346 mW die peak |
| Latency | **0 added**: same block, same handoff; Race still allowed |

**Does bit-exactness survive K15's Doppler ASRC?**
- **Through SoRT: yes.** Fixed seed, fixed budget and fixed-point accumulation make the IR bit-exact on every tier.
- **Through K15 on the on-tile clock: yes, if two conditions hold.** The Doppler ratio is computed in fixed point from the bit-exact delay taps, and the ASRC's phase accumulator is fixed point. Then the ratio sequence is identical on every tier.
- **Through Klangkerne's frequency-domain sum: only with a fixed order.** K4 sums sources in the frequency domain in floating point. Ask for Klangkerne: in Tier-Invariant mode, sum sources in source-ID order. The Klangkerne tile is the same on every SKU, so the same order gives the same bits.
- **Across an asynchronous clock (USB, Bluetooth, Wi-Fi headset): no.** K15 then also tracks measured clock drift, which differs per device and per run. Nothing can be bit-exact across such a boundary.
- **Proposed rule for the CTS:** determinism is tested at the IR readback and at Klangkerne's mix output on the on-tile clock. External clock domains are excluded.

## C4. Object limits (also in acoustx-round-3.md)

| Target | Limit | Source |
|---|---|---|
| Dolby Atmos, PC and console renderer | 128 objects (118 dynamic + 10 beds) | Wikipedia, Dolby Atmos |
| Dolby Atmos, home spatial coding | up to 16 concurrent elements | Wikipedia, Dolby Atmos |
| Dolby Atmos, Klangkerne V1 | "up to 7.1.4" | V1 Klangkerne |
| DTS:X | 32 objects | V1 Klangkerne: "Object audio passthrough (up to 32 discrete audio objects)" |
| MPEG-H 3D Audio, Main profile | Level 1–5: 8 / 16 / 32 / 64 / 128 core channels (24–64 loudspeakers) | Wikipedia, MPEG-H 3D Audio |
| Sony 360 Reality Audio (MPEG-H) | Level 1 / 2 / 3: up to 10 / 16 / 24 objects (640 / 1,024 / 1,536 kbps) | **verified** against Sony's 360 Reality Audio content creation guideline (round 4) |
| **AcoustX codec bridge (proposed)** | **up to 128 objects per stream**, clustered (SoRT S6) down to each target's limit | — |
| Sources upstream (SoRT S6) | 1,024 / 2,048 / 4,096 by tier | SoRT round 2 |

## B1. The bake, measured

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#b1-the-bake-measured-from-audiosonoral-round-3md). Sonoral cites it; it does not model hardware.

## B2. The Tiefton handoff, from Sonoral's side

- **Band plan.** V1: "8-octave-band payload per ray" without centres. Proposed: ISO octave centres **125, 250, 500, 1k, 2k, 4k, 8k, 16k Hz**. The 125 Hz band is kept on purpose: V1's blend runs "across the 140–220 Hz region", so the blend needs ray energy from 140 Hz up.
- **Crossover.** V1: "180 Hz, blended at 24 dB/oct". A 4th-order Linkwitz-Riley pair is 24 dB/oct and sums to a flat magnitude with both branches in phase. Proposed as the named crossover (Klangkerne implements it).
- **Time alignment.** SoRT passes each source's direct-path delay (1/64-sample resolution, round 2 R6) across the handoff, so Tiefton's modal output starts on the same sample as the ray-traced direct sound.
- **V1 check.** Boundary unchanged: "SoRT does not pretend to trace where rays are not physics."

## Open questions (round 3)

- **Q8. Ruled (coordinator, Dec 17).** Fork paths stay binaural; Fork-to-Field is recorded as an option.
- **Q9. Sent (coordinator, Dec 17).** Hallraum per-sample ask and the two bit-exact asks are with the Klangkerne thread.
- **Q10. With Francis.** C8 (118 mW vs a full-rate TE): which V1 figure gives way?

## Sources

- V1: `Technology/Sonoral`, `Tile/Klangkerne` (DTS:X 32 objects, 7.1.4, Tiefton 180 Hz / 24 dB/oct, 48 resonators, .ablx fields).
- Klangkerne V2 (PR 475 branch): round 3 (K4 frequency-domain sum, K15 ASRC), round 5 (K16, PR 540), round 6 (8 kHz IMU, prediction, PR 546).
- SoRT V2 (PR 476): cases A and E, S6, S9.
- Dolby Atmos: https://en.wikipedia.org/wiki/Dolby_Atmos
- MPEG-H 3D Audio: https://en.wikipedia.org/wiki/MPEG-H_3D_Audio
- 360 Reality Audio levels (secondary): https://webiano.digital/knowledge-base/audio/spatial-audio/360-reality-audio/
- pyfqmr (fast quadric mesh reduction), SciPy `eigsh`.
