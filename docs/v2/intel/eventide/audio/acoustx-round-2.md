# AcoustX V2 round 2: spec v1.3 draft, deeper

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 2 (Dec 17 2026).** Nothing here is Kept. Francis decides. Builds on round 1 ([acoustx.md](acoustx.md), X1–X8). Figures for Sonoral come from [sonoral-round-2.md](sonoral-round-2.md). Every v1.2 call and both headers stay valid.

> **Superseded figures (round 14 read-back):** `ACX_BUDGET_TIER_C` (X11) is replaced by `ACX_BUDGET_TIER_LOWEST` (X27, round 5). All items are consolidated in [acx_v13.h](acoustx-v13/acx_v13.h) (round 10).

V1 purpose kept: "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it." Two headers, one binary, royalty-free.

## Headline figures (proposed)

| Figure | V1 (v1.2) | v1.3 draft |
|---|---|---|
| compat.h power vs software baseline | −94% ("a twentieth of the power") | **−99.7%** on Sonoral V2 (5.4 mW vs 1,840 mW) |
| listener.h premium over compat | +9% | **about +4%** on Sonoral V2 |
| Material slots | ".ablx 48-preset library" | **48 presets + 16 title slots = 64**, the V1 LUT's 64 entries *(Superseded Dec 18: Francis chose the 8 KB LUT as V1 states; 128 entries × 16 half-octave bands, see [sort/round-10-lut.md](sort/round-10-lut.md).)* |
| Codec bridge | Atmos / DTS:X | **Atmos / DTS:X / MPEG-H 3D Audio** |
| Determinism | "A title tuned against one tier behaves identically on every other." | **Bit-exact IRs on every tier** in Tier-Invariant mode |
| Conformance | not stated | **AcoustX CTS 1.3**: 7 test families, a 10-million-block soak with zero misses |

## X9. Latency mode

`acxListenerDesc.latencyMode = ACX_LATENCY_DEADLINE` (default) or `ACX_LATENCY_RACE` (opt-in). Deadline is the lowest-power mode: the IR lands just before the block ends. Race asks the implementation to finish at once. On Sonoral, Race plus the 64-sample block gives 4.4 ms worst-case motion-to-ear (Sonoral round 2 R5). V1 check: default unchanged; nothing arbitrates.

## X10. Late pose (Acoustic Timewarp)

`acxListenerSetPose` gains an optional timestamp and angular velocity: `acxListenerSetPoseEx(listener, pos, orient, timestampNs, angVel)`. The spec requires conformant implementations to apply the newest pose to the direct and first-order ear terms at the latest point before output. On Sonoral, with Klangkerne's low-latency Hallraum profile, head turns reach the ear in 2.3 ms (3.2 ms default; round 3 corrects the earlier 3.0 ms). V1 check: `acxListenerSetPose` from V1 keeps working; the Ex call adds fields.

## X11. Tier-Invariant mode

- **What.** `acxSceneDesc.invariantBudget = ACX_BUDGET_TIER_C` pins the ray budget to the Core 500 figure and seeds the ray generator. The implementation accumulates the IR in fixed point. Result: **the same IR, bit for bit, on every tier**, whatever the core count and however HWTD spreads rays over cores.
- **Why it works.** Floating-point sums depend on the order of addition; integer and fixed-point sums do not. With a fixed seed and a fixed budget, the set of rays is identical, and fixed-point accumulation makes the order irrelevant.
- **V1 check.** V1: "A title tuned against one tier behaves identically on every other. That determinism is the point." This makes the sentence exact.
- **Use.** Competitive titles, replays, anti-cheat audits, conformance tests.
- **Precedent.** Deterministic lockstep simulation in games; fixed-point audio DSP.

## X12. Custom material slots

V1's LUT has 64 entries and the `.ablx` library has 48 presets. v1.3 opens the other **16 slots** to the title: `acxMaterialRegisterCustom(scene, slot, &desc)` with 8-band absorption, scattering and transmission (round 1 X4). V1 check: no change to the LUT or the library, only access to the 16 entries V1 already has.

## X13. Codec bridge: MPEG-H 3D Audio

V1 bridges Atmos and DTS:X objects "from the parametric domain". v1.3 adds **MPEG-H 3D Audio**, the codec behind Sony 360 Reality Audio. Sony is a NewGen member, so this adds Sony's immersive format to the same parametric bridge. V1 check: same bridge, one more target. Object counts follow each codec's own limits (Atmos carries up to 128 tracks, bed plus objects, in its cinema format; verify per format before any page figure).

## X14. Capability fields (round 1 X1, filled)

Features (identical on every tier, so titles never test for them): `hoaOrder = 7`, `diffractionOrderMax = 3`, `tapsPerListener = 8192`, `tapFractionBits = 6`, `timewarp = true`, `raceMode = true`, `transmission = true`.
Quantities (scale by tier): `dies`, `pathsPerBlock`, `sourcesMax`, `listenerSlots` (4 / 8 / 16), `diffractionEvalsPerSec`.
V1 check: "feature-uniform and quantity-scaled" becomes a rule of the API.

## X15. Conformance: AcoustX CTS 1.3

"AcoustX Conformant" (V1 badge on Sonoral) gets a measured meaning. Seven test families:

| Family | Pass rule |
|---|---|
| Traversal | Watertight: zero ray leaks on the reference meshes |
| Delay taps | Within ±1/64 sample of the reference path length |
| Band energy | Specular paths within ±0.25 dB per band of the reference tracer |
| Diffraction | UTD within ±1 dB of a Biot–Tolstoy–Medwin reference on the edge set |
| Binaural | ITD within ±10 µs of the Woodworth model (656 µs at 90°, 87.5 mm head) |
| Deadline | **Zero missed blocks in a 10,000,000-block soak** (7.4 hours at 2.67 ms) |
| Determinism | Bit-exact IRs across runs and tiers in Tier-Invariant mode |

Precedent: Khronos conformance test suites (Vulkan, OpenXR) define "conformant" by passing published tests. V1 check: V1 shows the badge and the working group; this defines what earns the badge.

## X16. Audio energy telemetry

`acxDeviceGetStats` adds energy per block and blocks met/missed, read from the HWTD sensors that already exist. Zero hardware cost (shared HWTD telemetry rule). Titles and benchmarks can show measured audio power.

## API-level benchmark, round 2 (proposed)

| Path | Audible result | Power vs software baseline | Feature ceiling |
|---|---|---|---|
| Software baseline (middleware, CPU) | Reference mix | 100% | Faked diffraction, per-source occlusion rays |
| compat.h | Matches software output | **−99.7%** (V1: −94%) | Hardware traversal, distance, materials |
| listener.h | Full physical acoustics | **−99.7%, then about +4% over compat** (V1: +9%) | + 3rd-order UTD, binaural divergence, Timewarp, 7th-order HOA, codec bridge |

"The shim isn't a degraded mode, it's the same output for a twentieth of the power" (V1) becomes: the same output for about **1/340th** of the power.

## Open questions (round 2)

- **Q5. Answered (coordinator, Dec 17).** MPEG-H stays as a proposal citing the Sony 360 Reality Audio lineage; it is on Francis's list.
- **Q6. Answered (coordinator, Dec 17).** Tolerances are documented here only; page placement is Francis's to plan.
- **Q7.** Tier-Invariant mode pins rays to the Core 500 budget. Allow pinning to any tier's budget instead?

## Sources

- V1: `Technology/AcoustX` (headers, feature matrix, −94%, +9%, ".ablx 48-preset library"), `Technology/Sonoral` (LUT 64 entries).
- MPEG-H 3D Audio and Sony 360 Reality Audio: https://www.iis.fraunhofer.de/mpeg-h and https://digitalmedia.fraunhofer.de/en/veranstaltungen/ibc-2020/trendbrochure/360-reality-audio-immersive-music-services-devices-announced-with-mpegh.html
- Dolby Atmos: https://en.wikipedia.org/wiki/Dolby_Atmos
