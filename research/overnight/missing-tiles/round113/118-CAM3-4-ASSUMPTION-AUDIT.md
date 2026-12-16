# Round 113: CAM3-4 assumption audit (S-Log3 preset + APV codec)

Research only; everything here is proposed. Source: round8/17 (CAM3, CAM4); genlock was merged into tile-tech B3. Status **N**, confidence 0.9, value 1.80 (rank_all.out).

## V1 check first (re-grepped every Intel/Eventide page)
- **Codecs.** BionzXR lists AV2, AV1, H.266, H.265, H.264, VP9, VP8, MPEG-4, VC-1, VRV1/VRV2, **ProRes** ("First Non-Apple ProRes", 8K120) and **ProRes RAW** (6K120). There is no APV.
- **Colour.** IPU stage 7 says "Rec. 2020 color space preparation" and "ProRes or BionzXR intermediate encoding with full color grading applied". No log curve, S-Log, S-Gamut or S-Cinetone appears on any Intel page.
- **Neither item is a re-proposal.**

## In short
- **CAM4 (APV) is real and fast-moving (G).** APV is a "royalty-free video codec designed for professional-level high-quality video recording and post production", with "intra frame only coding", 10-16-bit, and 4:2:2/4:4:4/4:4:4:4. Supporting facts:
  - It is in Android 16 and Samsung Galaxy flagships "starting with Galaxy S26".
  - It is in FFmpeg and DaVinci Resolve 20.2, and listed with Snapdragon 8 Elite Gen 5.
  - Wikipedia lists RFC 9924 as its base standard.
- **One framing fix for CAM4.** V1 already has hardware ProRes, which is the same class of intra mezzanine codec. So APV's value is not a new capability. It is **Android-ecosystem interchange plus royalty-free licensing**: Atom phones on NewGen OS/Android record APV, and Core/Xeon edit it natively. This narrows the pitch and does not change the value.
- **CAM3 (S-Log3) is a LUT preset (G pattern), as round 8 said.** Phone log recording ships (Apple Log 2 was round 8's trigger). Sony's own Xperia 1 VI page names S-Cinetone but not S-Log3, so "S-Log3 on a Sony phone" is not confirmed (A). The Sony-lineage argument stands on V1's BionzXR/α tethering pages, not on Xperia.
- **Verdict:** holds. Confidence 0.9, value 1.80, no re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | APV is an open, royalty-free intra pro codec | **G** | Wikipedia (APV): royalty-free, intra-only, 10-16-bit, 4:2:2+, Academy Software Foundation OpenAPV. |
| 2 | APV is gaining ecosystem support | **G** | Android 16, Galaxy S26, FFmpeg encoder, DaVinci Resolve 20.2, Blackmagic Camera for Android. |
| 3 | APV hardware is cheap next to AV2 | **A** | Intra-only, no motion search, so it is smaller than the inter codecs BionzXR already has. |
| 4 | APV adds a new capability | **Reframed** | ProRes already covers the mezzanine role (V1). The value is Android interchange plus royalty-free. |
| 5 | S-Log3 / S-Gamut3.Cine is a LUT in IPU stage 7 | **G (pattern)** | Log curves are 1D/3D LUT transforms; no silicon change. |
| 6 | Sony phones ship S-Log3 | **A (not confirmed)** | The Xperia 1 VI feature page names S-Cinetone only. |
| 7 | Add S-Cinetone alongside S-Log3 | **New, small** | S-Cinetone is the ready-to-view Sony profile on Xperia. Same LUT mechanism, so it should be one preset pair. |

## Changes (proposed)
- CAM4 pitch: "APV for Android interchange + royalty-free", not "a missing pro codec".
- CAM3: preset pair S-Log3/S-Gamut3.Cine + S-Cinetone. The S-Cinetone side is backed by Sony's Xperia page.

## Sources
- Wikipedia, "Advanced Professional Video" (citing Android Developers, Phoronix, Samsung).
- Sony Xperia 1 VI feature page (sony.com.tw).
- V1 BionzXR and IPU tile pages (repo).

> **Update (round 169):** #6 is resolved. The Xperia 1 VII help guide has "S-Cinetone for mobile" and no S-Log3 anywhere, so S-Log3 on a NewGen device would be Sony's pro log where Sony's phone has none (a stronger lineage pitch). APV in 2026: Galaxy S26 Ultra, Snapdragon 8 Elite Gen 5, 8K30, APV Log, 422 HQ/LQ. See round169/174.
