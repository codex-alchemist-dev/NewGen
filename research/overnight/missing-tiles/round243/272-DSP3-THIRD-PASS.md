# Round 243: DSP3 third pass (display-pipe scaler + colour engine)

Item: DSP3, rank 42, value 0.80, conf 0.8. Second pass: round189/199.

## Movable assumption
r189's lineage line rests on an **undated** B&H Explora piece ("XR processing" upscales older sources to near-4K, alongside True RGB backlights). If Sony's own release doesn't back it, the AI-scaler lineage drops back toward A.

## Fresh source (G)
Sony Electronics press release, "The Future of Color and Sound is Here: Sony Electronics Introduces BRAVIA 9 II and BRAVIA 7 II RGB TVs and the BRAVIA Theater Trio" (San Diego, **27 May 2026**), fetched:
- "independently driven red, green, and blue LEDs for precise color reproduction"; "RGB Backlight Master Drive Pro ... drives each LED with high precision, improving brightness, reducing blooming".
- **No processor is named and no video upscaling is described.** The only upscaling is audio ("3D Surround Upscaling").

## What it changes
- The True RGB line is now dated (May 2026) and is G from Sony itself. Per-primary backlight drive is Sony lineage for DSP3's colour half and for Puretone-style per-primary control. Rule check: DSP3's RGB->RGBMCY stage stays Puretone-sparse (no hue moves); Sony's independent-LED drive is consistent with that.
- The **AI-upscaler** half is only backed by B&H's retailer copy, not Sony's release. It goes back from A/G to **A** (retailer wording). The lineage line should be "based on Sony BRAVIA per-primary RGB drive", not "based on XR upscaling", until a Sony source names the scaler.
- Reliability rule (Francis, 16 Dec): a playback-path block with no runtime cost to other blocks; compliant.
- No re-rank: impact 1.0 was already limited by overlap with 2DKR overlay pipes and XB1. Conf stays 0.8.
