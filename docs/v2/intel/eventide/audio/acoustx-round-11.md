# AcoustX V2, round 11: CTS 1.3 test-vector plan

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. This round turns X15's seven test families into concrete vectors. It adds five families for the v1.3 items in [acx_v13.h](acoustx-v13/acx_v13.h). This is a plan for the conformance suite, not page content. V1 shows the "AcoustX Conformant" badge, and this plan defines what earns it.

## Scene set

| Id | Scene | Why | Source |
|---|---|---|---|
| S-ref | V1 reference scene (64 sources × 32 rays × 3 bounces) | V1's own figures | V1 Sonoral |
| S-rooms / S-museum / S-urban | SoRT's three locality scenes | worst-case locality, LOD and late energy | SoRT round 4 |
| S-edge | Wedge and edge set | UTD against Biot–Tolstoy–Medwin | X15 |
| S-head | Rigid sphere, 87.5 mm | ITD against Woodworth | X15 |
| S-zones | 40 zones in a portal chain, 15 to 25 rooms | X28 streaming and Horizon Tail | new |
| S-leak | Closed watertight meshes, 10⁹ random rays | traversal leak test | X15 |

The golden outputs come from acx-ref (X22) in double precision, at 10⁸ paths per scene: ~87 s each. The planned 200 scene and pose variants regenerate in **~4.8 h** on four P-cores.

## Families (X15's seven, made concrete)

| # | Family | Vector | Pass rule |
|---|---|---|---|
| 1 | Traversal | S-leak: 10⁹ rays per mesh, 12 meshes | **0 leaks** |
| 2 | Delay taps | S-ref + S-rooms specular paths up to order 3 | every tap within **±1/64 sample** of acx-ref |
| 3 | Band energy | the same specular paths | **±0.25 dB** per octave band. Specular paths are deterministic, so Monte Carlo noise doesn't enter. |
| 4 | Diffraction | S-edge: 24 wedge angles × 8 bands, up to 3rd order | UTD within **±1 dB** of BTM |
| 5 | Binaural | S-head: 72 azimuths | ITD within **±10 µs** of Woodworth (656 µs at 90°) |
| 6 | Deadline | S-rooms at the tier's full `pathsPerBlock`, Race + Tier-Invariant on, zone streaming on | **0 missed blocks in 10⁷ blocks** (7.4 h per tier) |
| 7 | Determinism | all scenes, `ACX_BUDGET_TIER_LOWEST`, fixed seed | `acxSceneReadbackIR` bit-identical across runs and tiers; Klangkerne mix bit-identical on the on-tile clock (X19) |

## New v1.3 families

| # | Family | Vector | Pass rule |
|---|---|---|---|
| 8 | Late pose (X10/X20) | S-head, synthetic yaw at **2,000°/s**, pose stamped every 125 µs | Rendered direction within **0.5°** of the pose predicted for ear time (≈4.5 µs ITD). A test-only rate: at 300°/s an unpredicted 1.3 ms lag is only 0.39°, below what ITD can resolve (1.1° per 10 µs near the front). |
| 9 | Zone Streaming / Horizon Tail (X28) | S-zones, listener path at 1.5 / 6 / 30 / 80 m/s, store limited to 3.8 rooms and to 15 | T30, EDT, C50 and C80 within **one ISO 3382-1 JND** of the whole-scene trace (5% / 1 dB, the same bar SoRT used for bounce LOD). Zero missed blocks on zone swaps. `horizonTailEnergyShare` reported. |
| 10 | Occlusion batch (X26) | S-rooms, 1,024 sources | Records arrive for the **same block** as the IR. 20 B layout. Bit-identical in invariant mode. |
| 11 | Codec bridge (X13/X18) | S-ref objects → Atmos / DTS:X / MPEG-H at each level | Object count ≤ the codec limit or `maxObjects`. Energy per object cluster within ±0.25 dB of the unclustered sum. |
| 12 | Zone hints (X25) | S-zones with deliberately wrong RT60 priors (×0.5, ×2) | The traced RT60 converges to within 5% of acx-ref, the 5% T30 JND, inside the blend window. |

## Effort

- Golden regeneration: ~4.8 h once per spec revision (acx-ref, double precision).
- Device run per tier: the deadline soak dominates (7.4 h). Families 1–5 and 7–12 add under 1 h in total, because they reuse the soak scenes for determinism and occlusion.
- Three tiers (×1, ×2, ×4) plus Atom: **about 34 device-hours** per implementation. This is in line with a Khronos CTS run.

## Waits on

- SoRT's measurement of energy leaving the N = 4 and N = 15 resident sets (asked in round 9). This sets how hard family 9 is. If the leak is small, Horizon Tail is rarely used and family 9 passes easily. If it is large, family 9 is the real test of the parametric tail.

V1 check: the badge, the working group and "any conformant implementation" are unchanged. This plan defines what "conformant" measures.
