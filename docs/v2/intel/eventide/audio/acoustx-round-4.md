# AcoustX V2 round 4: so it will not be the last

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 4 (Dec 17 2026).** Nothing here is Kept. Francis decides. V1's promise is the frame: "Intel's Sonoral™ is the first; the specification exists so it will not be the last." Round 4 is about what a second implementation needs. Rulings from round 3 are logged in [acoustx-round-3.md](acoustx-round-3.md).

## X21. One loader, many implementations

- **What.** `acx.dll` / `libacx.so` becomes a thin **loader** published by the AcoustX Working Group. Each vendor ships an implementation driver (Intel's is Sonoral). The loader enumerates conformant implementations, and `acxDeviceEnumerate()` lists them. A title links the loader once and runs on whichever implementation the machine has.
- **V1 check.** V1: "Titles link one binary, target one header pair, and run on any conformant implementation." The loader is how that sentence works when two vendors exist.
- **Precedent.** Vulkan loader + installable client drivers; OpenXR loader + runtimes; OpenCL ICD loader.
- **Cost.** None in silicon.

## X22. acx-ref: the reference implementation behind the CTS

- **What.** An open-source, double-precision CPU tracer, `acx-ref`, implements the full v1.3 feature set offline. It generates the golden outputs the CTS (round 2 X15) compares against: band energies (±0.25 dB), delay taps (±1/64 sample), UTD (±1 dB against a Biot–Tolstoy–Medwin reference). It is a conformance oracle, not a product path: it does not run in real time.
- **Figures.** At V1's own CPU software rate (96.7 M ray-steps/s on 4 P-cores), a golden scene of 10⁸ ray-paths takes about **87 s** in double precision; a 200-scene CTS takes about **4.8 hours** to regenerate.
- **V1 check.** V1: "There is no 'AcoustX off' setting." Unchanged. Titles on machines without a conformant implementation keep their own middleware, as V1's migration cascade assumes.
- **Precedent.** Khronos ships reference implementations and CTS sources alongside its specifications.

## X23. compat.h parity (detail in sonoral-round-4.md D3)

v1.3 compat adds **wall transmission**, because it is a material property upstream of the IR. UTD, binaural divergence, Timewarp, HOA and the codec bridge stay native-only, as V1's split requires. On Sonoral V2: compat −99.7% against software, native about +4% over compat.

## X24. The 128-object cap has Sony precedent

Sony's 360 Reality Audio content creation guideline: the authoring tool handles up to **128 objects**, which are rendered down to the delivery level's limit before export (Level 1 / 2 / 3: **10 / 16 / 24 objects** at 640 / 1,024 / 1,536 kbps). AcoustX X18 does the same: up to 128 objects per stream, clustered down to each codec's limit. This supports the cap now on Francis's list.

## Sources

- Sony 360 Reality Audio content creation guideline: https://www.sony.co.jp/Products/create360RA/assets/360_Reality_Audio_content_creation_guideline_JP.pdf
- V1: `Technology/AcoustX` (one binary, any conformant implementation, no "AcoustX off").
