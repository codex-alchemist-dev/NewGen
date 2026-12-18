# AcoustX V2, round 10: v1.3 header consolidation

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. The draft header is [`acoustx-v13/acx_v13.h`](acoustx-v13/acx_v13.h). It compiles alone (C11, `-Wall -Wextra -pedantic`, no warnings). [`acoustx-v13/size_check.c`](acoustx-v13/size_check.c) asserts the record sizes stated in earlier rounds:

> **Superseded figures (round 14 read-back):** The 340k figure for `pathsPerBlockLowestTier` is superseded by 303k (SoRT round 5, round 12).
- `acxZoneHint` is 32 B
- `acxOcclusionRecord` is 20 B
- 48 presets plus 16 custom slots equal V1's 64 LUT entries

## Why one header

V1 promises: "Titles link one binary, target one header pair". Rounds 1–9 added 28 items across nine files. This header is the v1.3 delta that `listener.h` would absorb, so the API reads as one spec. Every V1 call stays valid and unchanged.

## Capability bits describe the implementation, not the tier

V1's rule is "Feature-uniform · quantity-scaled". The `ACX_CAP_*` bits therefore never vary by tier. They exist only because of X21: once the loader can find a v1.2 implementation or another vendor's, a title needs to know which spec level it got. A conformant v1.3 implementation sets all of `ACX_CAP_V13_ALL` on every tier. Tiers differ only in the quantities in `acxDeviceCaps`.

## Item map

| Item | Symbol(s) | Cap bit |
|---|---|---|
| X1 quantities | `acxDeviceGetCaps`, `acxDeviceCaps` | — (V1.3 base) |
| X2 block | `acxListenerDesc.blockSamples` | — |
| X3 deadline status | `acxSceneCommit` → `acxCommitStatus`, `acxDeviceStats.blocksMet/Missed` | — |
| X4 transmission | `acxMaterialDesc.transmissionDb` | `ACX_CAP_TRANSMISSION` |
| X5 refit / bake | `acxSceneRefit`, `acxSceneNeedsBake` | — |
| X6 multi-listener | `acxListenerCreate` per listener; hearing queries stay out (flagged) | — |
| X7 / X8 | no call (no "AcoustX off"; migration tiers unchanged) | — |
| X9 latency mode | `acxListenerDesc.latencyMode` | `ACX_CAP_LATENCY_MODE` |
| X10 / X20 late pose, prediction | `acxListenerSetPoseEx` | `ACX_CAP_LATE_POSE` |
| X11 / X19 / X27 Tier-Invariant | `acxSceneDesc.invariantBudget = ACX_BUDGET_TIER_LOWEST`, `.seed`, `acxSceneReadbackIR` | `ACX_CAP_TIER_INVARIANT`, `ACX_CAP_IR_READBACK` |
| X12 custom materials | `acxMaterialRegisterCustom`, slots 48–63 | `ACX_CAP_CUSTOM_MATERIAL` |
| X13 / X18 codec bridge | `acxCodecBridgeOpen`, `acxCodecBridgeDesc.maxObjects` (≤128) | `ACX_CAP_CODEC_MPEGH` |
| X14 features | fixed fields in `acxDeviceCaps` (HOA 7, UTD 3rd order, 8,192 taps, 1/64 sample) | — |
| X15 CTS 1.3 | no symbol; tests through the calls above | — |
| X16 energy telemetry | `acxDeviceStats.energyPerBlockUJ`, `.avgPowerMw` | `ACX_CAP_ENERGY_STATS` |
| X17 SOFA HRTF | `acxHrtfProfileImport` | `ACX_CAP_HRTF_SOFA` |
| X21 loader | `acxDeviceEnumerate`, `acxDeviceSelect`, `acxImplInfo` | — |
| X22 acx-ref / X23 compat parity / X24 360RA precedent | no new symbols | — |
| X25 zone hints | `acxZoneCreate`, `acxZonePortal`, `acxZoneHint` | `ACX_CAP_ZONE_HINTS` |
| X26 occlusion batch | `acxSceneSetOcclusionCallback`, `acxOcclusionRecord` | `ACX_CAP_OCCLUSION_BATCH` |
| X28 Zone Streaming + Horizon Tail | `acxSceneSetZoneStreaming`, `acxZonePin`, `acxDeviceStats.zoneSwaps/horizonTailEnergyShare`, `acxDeviceCaps.residentStoreBytes` | `ACX_CAP_ZONE_STREAMING` |

## What consolidation found

1. **Stale example in round 1 X1.** acoustx.md gives `pathsPerBlock` as 522,000 (SoRT round 2, case E). The latest figure is 768,000 for Core 500 (SoRT round 4, with T7), per FIGURES.md. The round 1 text stays as history, and the header comment uses the latest figure.
2. **`ACX_BUDGET_TIER_C` is gone.** X27 replaced it. The header has only `ACX_BUDGET_TIER_LOWEST`. A new field, `acxDeviceCaps.pathsPerBlockLowestTier`, tells a title what that budget resolves to: about 340k with SoRT round 4 figures.
3. **Two gaps filled.**
   - X26 named a callback but no setter. The header adds `acxSceneSetOcclusionCallback`.
   - X13 named a bridge but no entry point. The header adds `acxCodecBridgeOpen`.
   Both are the minimum the earlier text implied.
4. **X25 portal centre.** The .ablx portal record (ablx-v2.md) stores a centre, but the round 5 call had only an area. `acxZonePortal` now takes a centre, which X28 needs to rank portals by distance.
5. **Still with Francis.** Whether X17 SOFA import is open to all titles. The 128-object cap. Listener slots on 1-die parts (4 or 8): `listenerSlots` carries whichever he picks.
