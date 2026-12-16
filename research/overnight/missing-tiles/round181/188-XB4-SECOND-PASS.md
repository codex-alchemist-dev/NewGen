# Round 181: XB4 second pass (Hexa RAW 6-channel path in IPU 8.2, for the α0)

> **Update (round 233):** Third pass: the DNG SDK cap is verified (kMaxSamplesPerPixel = kMaxColorPlanes = 4; kMaxCFAPattern = 8). Hexa RAW ships as a 6-colour CFA mosaic DNG; the six linear planes stay inside IPU 8.2. No re-rank. See round233/259-XB4-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 31, value 1.17, conf 0.7. Status N.

## V1 re-check
- Grepped Intel/Eventide/** and Sony/** (style and script stripped) for hexa RAW/Bayer/CFA, 6-channel or six-channel RAW, and RGBMCY sensor.
  - Eventide: no hits. The IPU is still Bayer-only, so the gap stands. G.
  - Sony/ILCE-0 lists **"Hexa RAW"** as a Log profile next to S-Log4 and S-Cinetone ("TONE PIPELINE S-Log4 / Hexa RAW curves"). It also lists "6-ch simultaneous capture", ΔE <0.4, and "ZAM to CFexpress direct". G (verbatim).
  - Sony/CRT-VR has only "Hexa-Index" (beam-landing sensing), which is unrelated.
- New nuance: on the α0 page, Hexa RAW is named as a **tone curve or profile**, not only a container. The XB4 host path must therefore carry the Hexa RAW curve metadata (a per-channel transfer function) as well as six planes. G (V1 wording) / A (interpretation).

## New evidence
- The Adobe DNG SDK (dng_tag_values.h, Android AOSP mirror) defines colour keys **Red 0, Green 1, Blue 2, Cyan 3, Magenta 4, Yellow 5, White 6**. All six RGBMCY primaries already have standard codes in the open raw format's CFA vocabulary. G.
- That file does not state a maximum colour-plane count. I recall the DNG SDK capping colour planes at 4 (kMaxColorPlanes), but I have not verified it here. If true, a 6-plane linear DNG needs an extension. A.

## What it changes
- r124 open item 3 ("α0 Hexa RAW exposes per-layer data to the host") gets a partial ground. A host-readable 6-primary raw needs no new colour vocabulary, only a higher plane count plus Hexa RAW curve tags. The interchange is now A/G instead of pure A.
- **No re-rank.** Reach (α0 owners with RGBMCY displays) and cost are unchanged.

## Rule (proposed)
XB4 ingests Hexa RAW as six linear planes tagged with the DNG R/G/B/C/M/Y colour keys, plus the α0's Hexa RAW curve as per-channel metadata. It is linearised once in IPU 8.2 and then mapped to the display through the Puretone-sparse 6x6 (r124: a pure captured M drives only display M, with no hue moves).

## Still open
- Placement (IPU 8.2 or the BionzXR tile) is Francis's call.
- Verify the DNG plane cap (kMaxColorPlanes).
