# Round 233: XB4 third pass (Hexa RAW 6-channel path in IPU 8.2)

Item: XB4, rank 31, value 1.17, conf 0.7. Second pass: round181/188.

## Movable assumption
r181 recalled, without checking, that the DNG SDK caps colour planes at 4. If that is wrong, a 6-plane Hexa RAW fits stock DNG. If it is right, XB4 needs an interchange extension.

## Fresh source (G)
Adobe DNG SDK, dng_sdk_limits.h (AOSP mirror, nougat-dr1-release), fetched verbatim:
- `const uint32 kMaxSamplesPerPixel = 4;`
- `const uint32 kMaxColorPlanes = kMaxSamplesPerPixel;`
- `const uint32 kMaxCFAPattern = 8;`

This is an older SDK snapshot, and I did not check whether a 2026 SDK release raises the cap. The A from r181 is now G for this SDK version.

## What it changes
- With stock DNG tooling, six linear planes (R/G/B/C/M/Y) cannot be written as one linear DNG. The DNG colour vocabulary (keys 0-5) is fine. The plane count is the gap.
- The CFA repeat of 8 is enough for a 6-colour mosaic pattern such as 2x3 or 6x6 tiles, so **mosaic** (un-demosaiced) Hexa RAW still fits DNG with a CFA of six colours. G (limits) / A (whether readers accept 6-colour CFAs).
- Proposed rule refinement: the α0 writes Hexa RAW as a 6-colour CFA mosaic DNG (in-spec plane count of 1). The IPU 8.2 XB4 path demosaics to six linear planes internally, which never leave the chip in DNG form. A linear 6-plane export, if wanted, uses Sony's own container (V1: "ZAM to CFexpress direct").
- No re-rank. Conf stays 0.7. Interchange risk is now bounded, not open.
