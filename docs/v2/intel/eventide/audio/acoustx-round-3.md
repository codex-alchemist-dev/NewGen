# AcoustX V2 round 3: profiles, object counts, determinism at the boundary

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 3 (Dec 17 2026).** Nothing here is Kept. Francis decides. Builds on [acoustx.md](acoustx.md) (X1–X8) and [acoustx-round-2.md](acoustx-round-2.md) (X9–X16). Every v1.2 call stays valid.

## X17. HRTF profile import (V1 design debt 03, through the API)

- **What.** `acxHrtfProfileImport(const void *sofa, size_t bytes, acxHrtfProfile *out)` takes a personal HRTF in **SOFA** (AES69, the Audio Engineering Society's standard file format for HRTFs) and returns an opaque handle. `acxListenerDesc.hrtfProfile` accepts that handle, next to V1's `ACX_HRTF_DEVICE_DEFAULT`. The head radius in the SOFA file fills the BDU's `headRadiusM` (V1: "Head radius is a runtime parameter").
- **Figures.** V1's base set: 720 directions × 2 ears × 256 taps at 24 bit ≈ 1.1 MB, loaded "from ZAM in under 0.2 ms". The import also derives the 7th-order HOA-to-binaural decoder for Timewarp: 64 channels × 2 ears × 256 taps × 24 bit ≈ **98 KB** per profile.
- **V1 check.** V1: "Photogrammetry personalization (a delta layer over the base set, first-party tier)"; Klangkerne V1 "individualized HRTF slot", "custom HRTF profiles". X17 adds an open import path; the photogrammetry delta stays V1's first-party route.
- **Security (zero-cost).** The handle never returns the data to the title. The profile stays on the device under V1's memory encryption (TME-MK) and is reached through the OS permission that already guards the user's audio settings. No added hardware.
- **Precedent.** SOFA / AES69 is how research HRTF databases ship; major engines and HRTF tools read it.

## X18. Codec bridge object counts

The bridge (V1: "Atmos / DTS:X objects from the parametric domain", plus MPEG-H in X13) emits **up to 128 objects per stream** and clusters (SoRT S6) down to each target's own limit:

| Target | Limit the bridge clusters to | Source |
|---|---|---|
| Dolby Atmos, PC / console renderer | 128 (118 dynamic + 10 beds) | Wikipedia |
| Dolby Atmos, home spatial coding | 16 elements | Wikipedia |
| DTS:X | 32 | V1 Klangkerne |
| MPEG-H 3D Audio, Main profile Level 5 | 128 core channels | Wikipedia |
| Sony 360 Reality Audio | 10 / 16 / 24 by level | Sony 360RA content creation guideline (verified round 4) |

`acxCodecBridgeDesc.maxObjects` defaults to the target's limit; a title can ask for fewer. V1 check: same bridge; the count is stated.

## X19. Where determinism is defined (answers the K15 question)

Tier-Invariant mode (X11) is bit-exact:
- at **`acxSceneReadbackIR`** (new, CTS use): the IR SoRT hands over;
- at **Klangkerne's mix output on the on-tile clock**, provided the Doppler ASRC (K15) runs its ratio and phase in fixed point and Klangkerne sums sources in source-ID order in this mode (asks sent through the coordinator).

It is **not** bit-exact across an asynchronous clock (USB, Bluetooth, Wi-Fi headsets), because K15 then follows measured drift. The CTS determinism family tests the first two points only.

Cost on Core 500: +23 µW on the reference scene, no added latency (Sonoral round 3 C3).

## X20. Pose prediction in the spec

`acxListenerSetPoseEx` (X10) carries angular velocity. v1.3 states that a conformant implementation applies the pose **predicted for the time the sample reaches the ear**, not the last measured pose. On Sonoral with Klangkerne: wired head turn ≈1.3 ms physical, ≈0 perceived (prediction error ≈0.005°, against a ~1° minimum audible angle); Wi-Fi headsets 4–6 ms physical, ≈0.1° error. Precedent: VR late latching and timewarp to predicted display time.

## Open questions (round 3)

- **Q8. With Francis.** X17: should SOFA import be open to every title, or only to the first-party tier, as V1's photogrammetry is?
- **Q9. With Francis.** X18: is 128 objects per stream the right cap, given home Atmos codes to 16 elements? Round 4 adds Sony's own precedent for it.

## Sources

- SOFA / AES69: https://aes.org/publications/standards/preview.cfm?ID=99 and https://www.oeaw.ac.at/isf/forschung/hoeren/laufende-projekte/sofa-spatially-oriented-format-for-acoustics
- Object limits: see sonoral-round-3.md C4.
- Klangkerne round 6 (PR 546) for the latency and prediction figures.
