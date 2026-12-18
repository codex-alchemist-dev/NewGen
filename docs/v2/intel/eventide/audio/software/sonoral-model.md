# Sonoral™ V2: the open-source sound ray-tracing model

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: Proposed. Francis decides.** Sonoral is software. It is the published model of how sound travels through a scene: the resolver maths, the impulse-response (IR) assembly, the bake and the `.ablx` file. SoRT is the hardware that runs this model at the 2.67 ms deadline. Every rate, ray-path count, power figure and store size belongs to SoRT (`../sort/`). Every ear latency belongs to Klangkerne.

V1 lines this work is checked against are in [v1-framing.md](v1-framing.md). Headline and identity wording for V2 is Francis's to set; nothing here proposes it.

## The model at a glance

| | V1 | V2 model |
|---|---|---|
| Resolvers | 7 | **7** (transmission folds into Material Fetch) |
| Material table | "64 × 8 bands × 16-bit = 8 KB"; library "48 material presets … extendable to 64" (Klangkerne) | **8 KB as V1 states (Francis, Dec 18)**; SoRT owns the LUT layout (128 entries). V1's 48-preset library stands. |
| Bands | "8-octave-band payload per ray"; `ACX_BANDS_OCTAVE_8` | **8 octave bands, as V1** (in `.ablx`, the API and the IR) |
| Diffraction | "UTD edge-diffraction coefficients per band; edges flagged at bake, evaluated only where flagged" | **UTD to 3rd order** |
| Ambisonics | HOA encode: "Emits scene-agnostic soundfield components for downstream mixers and the codec bridge" | **7th order (64 channels)** on every tier |
| IR window | "2,048-tap staging buffer" | **8,192 taps (171 ms at 48 kHz)** |
| Delay-tap resolution | "high-precision path length (the delay tap is the geometry)" | **1/64 sample (0.11 mm of path)** |
| Listeners per scene | not stated in V1 | **many, inside the one block** |
| Determinism | "A title tuned against one tier behaves identically on every other. That determinism is the point." | **bit-identical on every tier (Tier-Invariant)** |
| Big scenes | not stated in V1; BLAS "14–60 MB" in bLLC | **resident neighbourhood + Horizon Tail** |
| Moving walls | "inherits stale acoustic proxies until the next bake … it does not re-decimate" | **doors and destruction as portal openness** |
| Reference code | — | **`acx-ref`, open source, double precision** |
| Scene file | `.ablx` 14–60 MB | **`.ablx` V2, ~33 B per triangle (2.3× smaller)** |

Feature values are the same on every tier. How many paths a tier can trace per block is a SoRT quantity that the driver reports (AcoustX X1).

## Items

**M1. The seven resolvers, published as equations.** `sonoral-core` publishes each resolver as reference maths with test vectors:
- Distance: spherical spreading (1/r) plus ISO 9613-1 per-band air absorption.
- Doppler: the time derivative of path length, mapped to a resample ratio.
- Material Coefficient Fetch: per-band absorption, scattering and transmission (M2).
- UTD edge diffraction: Kouyoumjian–Pathak coefficients per band.
- Woodworth ITD, frequency-dependent head-shadow ILD and a creeping-wave LF shelf, with head radius as a runtime parameter.
- Source directivity: spherical-harmonic cardioid family.
- HOA encode: direction to SH weights.

V1 check: these are V1's seven, unchanged in role. Publishing them is what makes "open" concrete.

**M2. Transmission inside Material Fetch.** Each material holds 16 half-octave values each of absorption, transmission and scattering (scattering is now per band). Thin partitions carry a flag set at bake. The resolver count stays at seven. V1 had no transmission term; walls now pass sound the way real walls do.

**M3. Higher-order diffraction.** UTD is chained to 3rd order around edges that the bake flagged. Edges are still "evaluated only where flagged" (V1).

**M4. IR assembly.** Delay taps carry a 6-bit fraction (1/64 sample). The IR window is 8,192 taps per listener. V1's 8-frame temporal accumulation with exponential decay and the dirty-flag flush on TLAS refit stay. SoRT sizes its staging buffer to this window.

**M5. Many listeners, one block.** Each listener gets its own IR from the same traced scene, in the same block. This covers split-screen, VR plus spectator, and remote co-op. There is no second scheduling domain, so V1's "SoRT never arbitrates" holds.

**M6. Acoustic Timewarp™.** The direct path and first-order reflections depend most on head pose. The model re-applies the newest pose to those terms after tracing, using the pose predicted for the moment the sound reaches the ear. Later terms keep the traced pose, because a few milliseconds of head movement doesn't change a diffuse tail. Based on: reprojection in VR video (asynchronous timewarp). Ear latency figures come from Klangkerne.

**M7. Deadline and Race delivery.** Deadline mode (default) delivers the IR at the block boundary, as V1 does. Race mode delivers it as soon as it's ready, and the title chooses. Both are reported, never arbitrated.

**M8. Tier-Invariant mode.** This makes "behaves identically" literal: the same IR, bit for bit, on every tier.
- Fixed-point accumulation.
- A seeded ray generator.
- A fixed partition of paths into K groups, merged in a fixed order.
- The path budget is pinned to the lowest tier's quantity, which SoRT supplies. The Atom value is being redone by SoRT for LPDDR6X.

**M9. Deterministic Race.** In Tier-Invariant mode, Race swaps the IR only after whole partitions commit, with K read from the scene record. On overrun, the previous IR is held to the next boundary.

**M10. Zone Streaming.** Big scenes are split into zones joined by portals. The model ranks zones by how soon the listener can reach them (250 ms look-ahead by default) and keeps the top ones resident. Titles can pin zones. How much fits is a device quantity from SoRT. Refills come from system memory: ZAM on tiers that have it, LPDDR6X on Atom. The model never depends on either.

**M11. Horizon Tail.** A ray that leaves the resident neighbourhood through a portal sees the diffuse field of the zone behind it. Coupled-room acoustics needs two numbers per band to play that field:
- a **view gain G_b**: the summed throughput of rays crossing the portal
- an **onset delay t₀**

The model emits a 40-byte horizon record per far zone per listener. Klangkerne plays that zone's tail, fed by its own sources (AcoustX X29). The IR stays complete at any scene size. How much energy goes past the horizon is measured by SoRT.

**M12. Portal openness.** The bake cuts doorways and destructible regions into portal quads. Doors map angle to openness through a baked 8-entry τ table. Destruction steps from 0 to 1. Either lands in the next block, with no rebuild. This answers V1 Design Debt 02 for the common cases.

**M13. Source clustering.** Sources within 5° and 2 dB of each other, as seen from the listener, merge into one voice. The source and voice counts per tier are SoRT quantities.

**M14. Fork-to-Field (option).** The binaural fork stays per V1 (direct and first-order paths per ear). As an option, the title can take the HOA field instead of ear signals, for speaker arrays and codec bridges.

**M15. The bake pipeline** (open source, runs on the developer's machine). The steps are:
1. QEM decimation to the acoustic proxy.
2. Diffraction-edge flagging.
3. Material assignment.
4. Zone and portal cutting.
5. Low-frequency handoff to Klangkerne's Tiefton solve.
6. Tree build in the format SoRT walks.
7. Foliage as volumes.

Measured on one 2.1 GHz Xeon core (`../sort/tools/bake/bench.py`, moved there by SoRT): decimating 2.1 M → 8,400 triangles takes 5.1 s, and edge flagging takes 7.7 ms. Tree-build timings are SoRT's (`../sort/`).

**M16. `.ablx` V2.** The same file and the same role ("an acoustic BLAS the Traversal Engine walks directly"). It keeps every V1 field and adds transmission, zones, portals and a surface palette. The material index grows from 6 to 7 bits for the 128-entry table. That is ~33 B per proxy triangle against ~76 B implied by V1, so V1's 14–60 MB scenes shrink to 6.1–26 MB ([`../ablx-v2.md`](../ablx-v2.md)). The loader converts V1 files.

**M17. `acx-ref`.** The model in executable form: an open-source, double-precision reference that produces the golden IRs for conformance (AcoustX CTS). It is deliberately slow and exact.

**M18. compat.h gains transmission.** The source-out shim (V1 step "Ship it") picks up M2 automatically, with no title change.

## Atom / Atom Ultra

The model is identical on Atom. V1: "a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays." Nothing in M1–M18 reads ZAM or Kache Kore. How many rays Atom gets, and where its acoustic BLAS lives on LPDDR6X, are SoRT's to set.

## Moved to SoRT (cited, not modelled here)

Paths per block per tier, energy per path, power for the V1 reference scene, store sizes, UTD evaluations per second, tree gains (T7/T8), locality and how much energy leaves the resident set. See `../sort/`.
