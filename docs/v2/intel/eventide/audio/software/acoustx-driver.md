# AcoustX™ V2: Intel's acoustic ray-tracing driver and API (spec v1.3 draft)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: Proposed. Francis decides.** AcoustX is software: the API (`listener.h`, `compat.h`), the driver binary (`acx.dll` / `libacx.so`), the loader, the validation and capture layers, and the conformance suite (CTS). Intel owns it, and the source is published. It is royalty-free for titles and for other vendors. Every V1 call and header name stays valid. Hardware quantities are reported by the driver and set by SoRT; none is defined here.

## Driver architecture (proposed)

```
Title
 ├─ listener.h  (native, listener-out)      ─┐
 └─ compat.h    (shim, source-out)          ─┤  one binary: acx.dll / libacx.so
                                             ▼
        AcoustX loader (X21) ── optional layers: validation (X33), capture (X32)
                                             ▼
        Implementation ICD: Intel Sonoral ICD │ other vendors' ICDs │ acx-portable (X34)
                                             ▼
        Intel kernel component (inside the Eventide audio driver; on Alloy OS hosted by Sonica)
                                             ▼
        SoRT queues  →  Klangkerne mix  →  Hallraum
```

- **Power by absence (V1, unchanged).** The loader maps no queue until the first `acxSourceRegister`. A title that never links `acx.dll` never wakes anything. There is still no "AcoustX off".
- **Layers cost nothing when absent.** Validation and capture are loader layers, like Vulkan's. A shipped title loads neither unless the user or developer turns them on.
- **Sonica layering (default taken).** `listener.h` reaches SoRT directly. Sonica (Klangkerne's native runtime) hosts AcoustX on Alloy OS, and AcoustX's IRs feed Sonica's mix. On Windows the same binary sits beside the WASAPI path.
- **Source.** The full driver source is published: loader, Intel ICD user-mode part, kernel component, CTS. "Intel-owned" means Intel controls the spec, the name and the conformance badge.

## API items (v1.3 draft)

All hardware values were removed from the item text. Where a field reports a hardware quantity, the value comes from SoRT.

| Id | Item | Group |
|---|---|---|
| X1 | `acxDeviceGetCaps`: quantities only (dies, paths per block, sources, listener slots, resident store), never feature flags | quantities |
| X2 | `blockSamples`: 128 default, 64 opt-in | timing |
| X3 | `acxSceneCommit` returns ON_TIME / LATE_HOLD; counters in stats. Reported, never arbitrated | timing |
| X4 | Per-band transmission in `acxMaterialDesc`, 16 half-octave bands (model M2) | materials |
| X5 | `acxSceneRefit` / `acxSceneNeedsBake` (V1's refit-vs-bake rule made queryable) | scene |
| X6 | Many listeners per scene (model M5) | listener |
| X7 | No "AcoustX off" (V1) | power |
| X8 | Migration cascade unchanged (compat → native per feature → full native) | migration |
| X9 | Latency mode: Deadline / Race (model M7) | timing |
| X10, X20 | Late pose with timestamp and angular velocity; implementation predicts to ear time (model M6) | listener |
| X11, X19, X27 | Tier-Invariant: `ACX_BUDGET_TIER_LOWEST`, seed, IR readback for CTS (model M8) | determinism |
| X12 | 32 custom material slots in the 128-entry table (86 library, 1 portal, 8 shared door levels, 1 spare, 32 title) | materials |
| X13, X18 | Codec bridge: Atmos, DTS:X, MPEG-H (Sony 360 Reality Audio); up to 128 objects, clustered to each codec's limit | bridge |
| X14 | Fixed feature values readable (HOA 7, diffraction order 3, 8,192 taps, 1/64 sample), identical on every tier | quantities |
| X15 | CTS 1.3 (see below) | conformance |
| X16 | Energy per block from HWTD telemetry | telemetry |
| X17 | SOFA (AES69) personal HRTF import, opaque handle | listener |
| X21 | One loader, many vendors (enumerate / select ICDs) | ecosystem |
| X22 | `acx-ref`: open double-precision reference (model M17) | ecosystem |
| X23 | compat.h parity, including transmission (model M18) | migration |
| X24 | 128-object cap, from the 360RA authoring precedent | bridge |
| X25 | Traced reverb-zone hints, 32 B per zone per block | zones |
| X26 | Batched occlusion records, 20 B per source, same block as the IR | callbacks |
| X28 | Zone Streaming + Horizon Tail (model M10, M11) | zones |
| X29 | `acxSourceSetZone`: source → zone routing for Horizon feeds | zones |
| X30 | `acxSceneGetBakeInfo`: bake identity and SHA-256 | scene |
| X31 | `acxPortalSetOpenness`: doors and destruction (model M12) | zones |
| **X32** | **Capture and replay**: `.acxcap` file (heights H2) | tools |
| **X33** | **Validation layer** (H3) | tools |
| **X34** | **acx-portable**: open CPU/GPU implementation for machines without SoRT (H4) | ecosystem |
| **X35** | **Arrival records**: first-arrival direction and path type per source, for Sound Sight (H5) | callbacks |
| **X36** | **Fair Hearing profile** (H6) | determinism |
| **X37** | **Fit-from-Sweep** bake API (H1) | bake |
| **X38** | **Personal HRTF from ear photos**, SOFA out to X17 (H10) | listener |
| **X39** | **Turn-to-Look** HRTF refinement from head turns, opt-in (round 2) | listener |

Draft header: [`../acoustx-v13/acx_v13.h`](../acoustx-v13/acx_v13.h), which compiles clean as C11; record sizes are asserted in `size_check.c`.

## CTS 1.3: what "AcoustX Conformant" measures

There are 13 families. Golden IRs come from `acx-ref` (X22); scenes ship pre-baked with a SHA-256, and family 13 re-bakes with the vendor's own tool.

| # | Family | Pass rule |
|---|---|---|
| 1 | Traversal | 0 leaks in 10⁹ rays per watertight mesh |
| 2 | Delay taps | ±1/64 sample against acx-ref |
| 3 | Band energy | ±0.25 dB per octave band (specular paths) |
| 4 | Diffraction | UTD within ±1 dB of Biot–Tolstoy–Medwin |
| 5 | Binaural | ITD within ±10 µs of Woodworth |
| 6 | Deadline | 0 missed blocks in 10⁷ blocks at the tier's full quantity |
| 7 | Determinism | bit-identical IR across runs and tiers in invariant mode |
| 8 | Late pose | direction within 0.5° of the predicted pose at a 2,000°/s test yaw |
| 9 | Zone Streaming / Horizon Tail | T30, EDT, C50, C80 within one ISO 3382-1 JND of the whole-scene trace |
| 10 | Occlusion batch | same block as the IR; 20 B layout |
| 11 | Codec bridge | ≤ codec object limit; cluster energy ±0.25 dB |
| 12 | Zone hints | traced RT60 converges to within 5% of acx-ref |
| 13 | Vendor bake | own bake loads, 0 leaks, within one ISO 3382-1 JND |
| **14** | **Arrival records (X35)** | **first-arrival direction within 5° of acx-ref; path type exact** |
| **15** | **Capture replay (X32)** | **replay of a 10,000-block capture is bit-identical in invariant mode** |

Golden regeneration takes ~4.8 h per spec revision on four P-cores (acx-ref is software). Device-run hours depend on each tier's throughput, which SoRT sets.

## Atom / Atom Ultra

The API is identical on Atom: same calls, same features, same capability bits. Only the X1 quantities differ, and SoRT supplies them for Atom's LPDDR6X memory. Nothing in AcoustX names ZAM or Kache Kore.
