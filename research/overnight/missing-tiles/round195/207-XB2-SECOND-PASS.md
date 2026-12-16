# Round 195: XB2 second pass (display-stream AV2 encoder for XCD-LED)

> **Update (round 251):** Third pass: AV2 v1.0 spec released May 2026 (Phoronix), so spec risk is gone. Hardware AV2 is still expected to take "a while", and the 64-89x throughput gap stands. Kept docs use AV2 only as a BionzXR media codec, so there is no overlap. No re-rank. See round251/283-XB2-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 49 -> **52**. Conf 0.6 -> **0.5**, value 0.50 -> **0.42**. Status N. Morning Q11: XCD-LED link, AV2 over iDP 1.0 or add eDP 2.5?

## V1 re-check
"AV2" appears on 111 V1 files:
- 107 SKU pages (media engine line);
- the Eventide hub (5), Tile/BionzXR (9) and Tile/MFX (3), all as a media codec;
- Sony/XCD-LED (5): "AV2 / eDP2.5 / PCIe 6.0", "AV2 Decode On-die" in Meridian.

r139 stands: AV2 exists in V1 as media encode/decode and as the XCD-LED panel's decode, but not as a display-stream mode on Eventide. G.

## New evidence
- **Chips&Media AV2 hardware decoder IP** (Design & Reuse, May 12 2026): WAVE series, RTL available May 2026, configurable to targets "such as **4K@240fps or 8K@60fps**". No AV2 encoder IP is mentioned. G.
- Context (search listing only): YouTube targets early 2027 for AV2 web streams (TechPowerUp, Oct 2026, not fetched). A.

## Arithmetic (G)
- 16K frame = 15,360 x 9,600 = **147.5 Mpx**.
- r139 showed AV2 is only needed above ~870 Hz of new frames; below that, VESA VDC-M fits iDP 1.0. That range is **128-177 Gpx/s** (870-1,200 Hz).
- The first AV2 hardware IP (8K60 or 4K240) is **~2.0 Gpx/s**. So XB2's top range needs **64-89x** the throughput of the first AV2 decoder, on both sides of the link (Eventide encode and Meridian decode).

## What it changes
- r139 narrowed XB2 to the 870-1,200 Hz band. This pass shows that band sits **~65-90x beyond first-generation AV2 hardware**, and no AV2 encoder IP has been announced at all. Even with many parallel slice engines, that is a large stretch for a sub-frame-latency display link. S.
- That weakens the AV2 display-stream route specifically, not AV2 in V1 as a media codec (BionzXR/MFX), which is unaffected.
- **Re-rank:** conf 0.6 -> 0.5 (documented on the rank_all.py line). Value 0.42, rank 49 -> 52.

## Rule (proposed), and lean for Q11
- Default link: **iDP 1.0 + VESA VDC-M**, covering new-frame rates up to ~870 Hz with codecs Eventide's display engine already speaks (V1 names DSC 1.2a).
- AV2 display-stream (XB2) stays a later option for the 870-1,200 Hz band, once AV2 encode hardware exists.
- Any codec on this link must be visually lossless in chroma, and Meridian's RGBMCY split follows Puretone (no hue moves).
- This aligns the two NewGen pages without calling either wrong. It is a link choice for Francis.

## Still open
Q11 (Francis).
