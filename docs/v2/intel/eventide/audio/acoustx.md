# AcoustX V2 (open acoustic ray-tracing API · spec v1.3 draft)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


Working notes from the "Design Sonoral and AcoustX V2" thread (Dec 17 2026). Document only: API surface, technologies, decisions, sources. No page plans.

**Status: Proposed, round 1.** Nothing here is Kept. Francis decides. V1 is spec v1.2; everything below is a draft for v1.3, and every V1 call and header name stays valid.

> **Superseded figures (round 14 read-back):** X1's example value of 522,000 paths per block is superseded (latest 743k per Core 500 die, round 12). The API items X1–X8 are consolidated in [acx_v13.h](acoustx-v13/acx_v13.h) (round 10).

**Figure sheet:** [FIGURES.md](FIGURES.md). Companion file: [sonoral.md](sonoral.md) (the pipeline that implements this API). Round 2: [acoustx-round-2.md](acoustx-round-2.md) (X9–X16). Round 3: [acoustx-round-3.md](acoustx-round-3.md) (X17–X20). Round 4: [acoustx-round-4.md](acoustx-round-4.md) (X21–X24). Round 5: [acoustx-round-5.md](acoustx-round-5.md) (X25–X27).

## 1. V1 framing (read Dec 17, full text of `Technology/AcoustX`)

Quoted verbatim from `Intel/Eventide/Technology/AcoustX/index.html`.

- Identity: "Open Industry Specification · v1.2", "The open, royalty-free API for hardware acoustic ray tracing."
- Purpose: "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it."
- Promise: "Titles link one binary, target one header pair, and run on any conformant implementation. Intel's Sonoral™ is the first; the specification exists so it will not be the last."
- Layering: "DirectX Raytracing defines the contract, RTX implements it. AcoustX defines source registration, traversal semantics, resolver behavior and IR delivery; each vendor supplies the machine underneath."
- Files: `acx.dll / libacx.so` (royalty-free), `acoustx/listener.h`, `acoustx/compat.h`.
- Headers: "listener.h native · listener-out" and "compat.h shim · source-out". "Both link the same binary. Both hit the same Traversal Engine."
- Feature matrix (listener.h / compat.h): hardware BVH traversal ✓ ✓; distance / air absorption and Doppler ✓ ✓; material coefficient fetch (.ablx 48-preset library) ✓ ✓; hardware UTD edge diffraction (DU) ✓ —; binaural divergence (BDU, Woodworth) ✓ —; codec bridge (Atmos / DTS:X objects) ✓ —; occlusion query callbacks ✓ —; parametric reverb-zone hints ✓ —.
- Principle: "everything listener-only exists downstream of the impulse response — and in the source-out model, the title, not the implementation, owns that stage."
- Migration cascade: "01 Recompile against compat.h", "02 Ship it" ("Identical audible output to the software path at 94% lower power"), "03 Adopt listener.h per feature", "04 Full native" ("+9% power over compat").
- Off switch: "There is no 'AcoustX off' setting, because none is needed." and "Zero watts, from the API's side of the fence." and "Competitive titles that want the 2.9 ms raw path simply don't make the call."
- Benchmark (same content, Sonoral, Core 500): software baseline reference mix 100%; compat.h −94%; listener.h "−94%, then +9% over compat"; "the shim isn't a degraded mode, it's the same output for a twentieth of the power."
- Code samples: `acxSceneCreate( ACX_SCENE_FROM_TLAS )`, `acxListenerCreate`, `acxListenerDesc { .headRadiusM = 0.0875f, .hrtfProfile = ACX_HRTF_DEVICE_DEFAULT }`, `acxSourceRegister`, `acxSourceDesc { .directivity = ACX_DIRECTIVITY_CARDIOID_SH, .bands = ACX_BANDS_OCTAVE_8 }`, `acxSceneCommit` ("IR lands within one audio block"); compat: `acxCompatInit`, `acxCompatAddSource`, `acxCompatProcess`.

Surrounding V1 read: `Technology/Sonoral`, `Tile/Klangkerne` (Sonica™ native API; "Windows mode: App → WinAPI / DirectSound → compatibility header → Klangkerne"; raw mode 31 mW, 2.9 ms; full-RT 6.5 ms; "A title that never links AcoustX never addresses the Traversal Engine ... 1.8 mW"), hub, SKU pages (SoRT Clusters ×1/×2/×4).

## 2. V1 conflicts that touch the API

| # | V1 says | Problem | Proposed V2 handling |
|---|---|---|---|
| A1 | "Zero watts, from the API's side of the fence" | Klangkerne: unaddressed silicon draws "nothing but leakage: 1.8 mW" | Keep the sentence as the API promise (no call = no ungating). Add in V2: "leakage only, 1.8 mW per Klangkerne". Q4 |
| A2 | "Competitive titles that want the 2.9 ms raw path" | 2.9 ms is Klangkerne's raw mode, not an AcoustX mode | Keep, and cross-reference Klangkerne's raw-mode figure. Raw mode is not an AcoustX mode |
| A3 | Sonica™ native API (Klangkerne) vs AcoustX spec with Sonoral as implementation (hub: "Sound API") | Two names for the same API layer | Q4: confirm whether `listener.h` is reached through Sonica |
| A4 | Migration "Recompile against compat.h", "Steam-Audio-era" | Steam Audio is a real product name | Keep as V1 wrote it; no change proposed |
| A5 | Block size implied at 128 samples | SoRT round 1 S8 proposes a 64-sample opt-in | Add `blockSamples` to the listener descriptor (see X4) |

## 3. API surface (proposed additions for v1.3)

Each item keeps V1's two headers and the one-binary rule. Every V1 call stays valid.

**X1. Device capability query (quantity only).** `acxDeviceGetCaps()` returns sound cores, dies, ray-paths per block and max sources. It returns quantities, never feature flags. V1 check: V1's rule "Feature-uniform · quantity-scaled" means titles depend on features, not hardware; this keeps that exactly. A title can read how many rays it has and cannot test for a feature the tier lacks, because every tier has the same features.

Proposed return values by tier (from SoRT round 2 §4): Core 500 = 1 die, 6,144 V1 ray-paths per block (V2 522,000 at SoRT case E), 64 sources (V2 1,024); A/P/I/U = 2 dies, 128 sources (V2 2,048); X = 4 dies, 256 sources (V2 4,096). The V2 numbers are for the SoRT round-2 case E and need Francis's go-ahead (SoRT Q1).

**X2. Block size.** `acxListenerDesc.blockSamples` = 128 (default, 2.67 ms at 48 kHz) or 64 (opt-in, 1.33 ms). V1 check: default unchanged; short block is opt-in only (SoRT S8). Must come true: the handoff fits the shorter slot.

**X3. Deadline status from commit.** `acxSceneCommit` returns a status: `ACX_COMMIT_ON_TIME`, `ACX_COMMIT_LATE_HOLD` (previous IR kept), plus counters `acxDeviceGetStats()` for blocks met and missed. V1 check: V1 says "never allowed to be late" and "IR lands within one audio block". The status reports what happened; it never changes the scheduling domain (V1: "SoRT never arbitrates"). Must come true: HWTD telemetry (SoRT S1) provides the counters.

**X4. Transmission.** `acxMaterialDesc.transmissionDb[8]`, per band, next to the absorption preset. V1 check: V1 has no transmission term. Adds one field, keeps the 48-preset `.ablx` library (presets get a transmission column in the bake). SoRT S3.

**X5. Refit versus re-bake.** `acxSceneRefit()` covers transforms and visibility (V1: "Runtime refit covers transforms and visibility"). `acxSceneNeedsBake()` returns true when geometry has changed beyond TLAS refit granularity (V1: "Fully dynamic geometry ... inherits stale acoustic proxies until the next bake"). V1 check: restates V1's own rule; adds the query so titles know when they are stale. Nothing here re-decimates at runtime.

**X6. Multi-listener and hearing queries.** One scene, many listeners (`acxListenerCreate` per listener). Queries from game AI ("hearing queries") are a separate call that writes to gameplay, never to ears. V1 check: consistent with "SoRT never arbitrates". Flagged in SoRT round 1 S10 for Francis; not proposed for the ear path.

**X7. Power by absence (unchanged).** No new call. V1: "There is no 'AcoustX off' setting". The spec says so explicitly in the migration section. HWTD gating is the implementation's job (SoRT S2).

**X8. Migration tiers (unchanged).** Compat shim, native listener, full native. V2 keeps the +9% figure from V1 and adds no new tier.

## 4. Code sample (proposed, v1.3 draft)

```c
#include <acoustx/listener.h>
acxDeviceCaps caps;  acxDeviceGetCaps(&caps);           /* X1: quantities only */

acxScene * scene = acxSceneCreate( ACX_SCENE_FROM_TLAS );
acxListener * listener = acxListenerCreate(scene, &( acxListenerDesc ){
    .headRadiusM  = 0.0875f,
    .hrtfProfile  = ACX_HRTF_DEVICE_DEFAULT,
    .blockSamples = 128,                                  /* X2: 64 is opt-in */
});
/* ... per block ... */
acxCommitStatus s = acxSceneCommit(scene);                /* X3 */
if (s == ACX_COMMIT_LATE_HOLD) { /* previous IR kept; counted in acxDeviceGetStats */ }
```

Every V1 call in the V1 samples remains; the blocks above are additions.

## 5. Open questions

- **Q1 (API vs silicon).** X1 quotes SoRT round 2 figures (522,000 per die). Needs Francis's go-ahead, because the SoRT Q1 decision is his.
- **Q2 (block size).** X2 adds a 64-sample option. Does Francis want it on the page, or only in the spec?
- **Q3 (hearing queries).** X6 keeps them out of the ear path. Does Francis want them in v1.3 at all?
- **Q4 (Sonica and "zero watts").** Confirm whether `listener.h` is reached through Sonica (Klangkerne's native API). Then decide whether A1 reads "zero watts" or "1.8 mW leakage" on the page.

## 6. Sources used

- V1: `Technology/AcoustX`, `Technology/Sonoral`, `Tile/Klangkerne`, hub, SKU pages.
- SoRT V2 (PR 476, branch `claude/project-thread-ig95ld`): `audio/sort/round-1-proposals.md` (S1, S2, S3, S8, S10), `round-2-energy.md` §4, `v1-conflicts.md`.
- Klangkerne V2 (PR 475): consulted through its notes only; Sonica and raw-mode numbers are V1's.
