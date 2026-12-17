# Sonoral™ V2 round 3: itemised, latency to the eardrum, bake measured

**Status: Proposed, round 3 (Dec 17 2026).** Nothing here is Kept. Francis decides. Answers the coordinator's four review challenges and adds the bake and Tiefton-handoff items. The SoRT treelet cache (S5, R4 route) stays **favoured by Francis, proposed**. Models: [`tools/sonoral_model.py`](tools/sonoral_model.py) (`.out` beside it) and [`tools/bake_bench.py`](tools/bake_bench.py) (measured on this container).

> **Superseded figures (round 14 read-back):** The 85× / 94× / 522,000 / 5.6 mW figures are superseded (round 5: 76×; round 12: ~121×, 743k per die, 4.7 mW). The method (85× = energy ratio × cache gain, counted once) still holds. Latest values are in [FIGURES.md](FIGURES.md).

**Correction carried from round 2.** Round 2 put Acoustic Timewarp at 3.0 ms (V1 raw path + 0.1 ms). That left out pose sensing and transport. Klangkerne K16 (PR 540) and round 6 (PR 546) give the agreed figures below; round 2 is edited to match.

## C1. The 5.6 mW, itemised (V1 reference scene, Core 500, mid values)

### SoRT die

| Line | mW | V1 assumption it retires |
|---|---|---|
| Traversal + node fetch (case E: S5/L0 hits, sorting, compressed BVH8 inside the 26 pJ/step) | 2.52 | "The acoustic BLAS lives in shared bLLC" / "One cache. One exception." (S5, favoured); V1's unstated node format |
| Resolvers (distance, material ×3, Doppler, directivity, HOA 3rd order) | 0.12 | none: V1's seven resolvers, priced |
| IRA tap accumulate | 0.02 | none |
| DU at V1's rate (6,400 evaluations per block) | 0.09 | none |
| BDU forks (448) | 0.002 | none |
| Clock tree and control (30%) | 0.83 | none |
| Leakage: one awake sound core, the S5 banks for one room, shared IRA | 2.05 | "Absence of a caller is the power switch" as the only gate: HWTD per-core gating (round 1 P3) |
| **SoRT total** | **5.63** | |
| Source clustering (SoRT S6) | 0 at 64 sources | V1 tier-table column "Max concurrent sources" (64 on Core 500) per cluster: clustering pays off only above 64 |

**Counted once.** SoRT's "~85×" is 2,187 pJ/step (V1's stated 96M steps/s at 210 mW) ÷ 26 pJ/step (case E). It splits into **2.1×** (V1's stated step energy sits above SoRT's own model of V1's memory design, case A at 1,044 pJ/step) and **40×** (case A ÷ case E: treelet cache, L0, sorting, compression). The "94×" is the same ratio at 0.1 pJ/bit bLLC energy, a sensitivity, not an extra factor. In the 5.6 mW figure the saving appears **only** as lower energy per step at V1's ray count. In the 522,000-paths figure it appears **only** as more rays at V1's power. The two are never multiplied. Same scene at case A: 101 mW of traversal alone.

**MAC-energy sensitivity.** The model uses 0.1 pJ/MAC on 04A; Klangkerne uses 2 pJ/MAC on 14A-E. At 2 pJ/MAC the SoRT total becomes **7.4 mW**, because traversal dominates and does not depend on MAC energy.

### Whole audio chain (Klangkerne lines are Klangkerne's figures, cited)

| Line | mW | Owner, V1 assumption retired |
|---|---|---|
| SoRT (above) | 5.6 | Sonoral |
| Klang Cores and FDN | ~25 | Klangkerne |
| Convolution + HRTF, frequency-domain sum, HRTF folded into the IR (K4, round 3) | ~1.8 | Klangkerne; retires one inverse FFT per source and the separate HRTF stage |
| Hallraum digital | ~5 | Klangkerne |
| Tiefton | 0.9 | V1 |
| Late HOA rotation (K16) | 0.3 | Klangkerne |
| Doppler and stream ASRC (K15, 64 streams) | ~0.8 | Klangkerne |
| Analog output, normal listening | ~7 | Klangkerne (headphone drive stated separately) |
| **Chain total** | **≈46 mW** (Klangkerne's own range gives 47–63) | |

The ray tracer is now one of the smallest lines in the audio budget. The largest is the Klangkerne mixer.

### New V1 conflict found while itemising

- **C8.** The reference scene needs 6,144 × 42 ≈ 258,000 ray-steps per block = 96.7 M steps/s, which is V1's full TE rate ("96M ray-steps/s @ 210 mW peak"). Yet V1 prints 118 mW for the whole audio workload, below the TE's 210 mW peak. Either the 42 steps per path is high or the 118 mW is a time-average. Logged for Francis. V2's per-path figures use 42 steps as the upper bound, so the V2 total does not depend on how this is resolved.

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

Measured on this container (one core of a 2.1 GHz Xeon). V1 states the bake as "roughly 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine, plus the proxy build itself".

| Stage | Measured here | Notes |
|---|---|---|
| QEM decimation, 2.1 M → 8,400 triangles (V1's 250:1) | **5.1 s** (0.41 M triangles/s) | pyfqmr (fast quadric mesh reduction), one core |
| Diffraction-edge flagging on the proxy | **7.7 ms** (10,550 shared edges, 3,705 flagged at >20°) | dihedral test, NumPy |
| Low-frequency modal solve, 100 m³ room, 4,536 nodes, 48 modes | **0.37 s** | finite differences + shift-invert Lanczos (SciPy). Tiefton's own solve is FEM and belongs to Klangkerne |

Reading: the proxy build, not the modal solve, is the longest bake stage on a single core. Both parallelise by region.

**Data for SoRT S9 (runtime re-decimation on the Symbiotic BVH Pipeline, not on SoRT):** a 50,000-triangle destruction region at the measured rate takes 0.12 s on one core, about 46 blocks; spread over 8 CPU cores, about 15 ms, about **6 blocks** (linear scaling, estimate).

**Cross-thread note for Klangkerne (Tiefton).** In this coarse solve, 48 modes of a 100 m³ room reached only about 128 Hz, short of the 180 Hz crossover. V1's "48 biquad resonators" may not cover a small room up to 180 Hz. Klangkerne owns Tiefton and should check with its FEM.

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
