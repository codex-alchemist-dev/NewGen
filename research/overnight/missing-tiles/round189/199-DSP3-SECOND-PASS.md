# Round 189: DSP3 second pass (display-pipe AI scaler + colour engine)

> **Update (round 243):** Third pass: Sony's own BRAVIA 9 II / 7 II release (27 May 2026) confirms independently driven RGB LEDs but names no processor and no video upscaling. The scaler lineage drops back to A (retailer copy only); lineage now reads "Sony BRAVIA per-primary RGB drive". No re-rank. See round243/272-DSP3-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 42, value 0.80, conf 0.8. Status N (partly covered: floorplan 2DKR overlay pipes with scaler + HDR).

## V1 re-check
- Grepped Intel/Eventide/** display, 2DKR and SKU pages (style and script stripped) for scaler, LUT, CSC and tone-map. Results match r134:
  - every SKU page says "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)";
  - the hub's ISP line has "multi-frame HDR tone mapping" (camera, not display);
  - "Material LUT (per cluster)" is a GPU ray-tracing table, unrelated.
- **No display-pipe scaler, CSC or 3D LUT is named.** G.

## New evidence
- **Sony 2026 BRAVIA** (B&H Explora, undated): "XR processing" can "upscale older sources to near-4K quality". It is paired with True RGB mini-LED, "independently controlled red, green, and blue LEDs". G (wording) / A (date unknown).
- This is NewGen (Sony) lineage for a **display-side AI upscaler**, separate from render-time upscaling, sitting next to per-primary backlight drive. It matches DSP3's split: XeSS 5 stays the render upscaler, and DSP3 is the playback/UI scaler.

## What it changes
- The AI-scaler half of DSP3 was A in r134 ("no precedent fetched"). It now has a NewGen-member precedent (Sony XR processing), so it moves to A/G. The lineage line can say "based on Sony BRAVIA XR processing", in product voice.
- The colour half is still covered by real Intel hardware (degamma/CTM/gamma, r134), so novelty stays in (a) RGB->RGBMCY Puretone-sparse mapping and (b) the AI scaler.
- **No re-rank.** Better lineage, same value: impact 1.0 is limited by overlap with the 2DKR overlay pipes and XB1/tile-tech DS1.

## Rule (proposed, unchanged in substance)
- A playback/UI scaler in the Display Engine handles video and UI scaling without waking the GPU or BionzXR.
- The RGB->RGBMCY stage follows Puretone (sparse, no hue moves) and is identity-bypassed for native 96-bit RGB+MCY iDP content.
- HDR tone-mapping in the pipe is an **additional low-power playback path**; BionzXR keeps grading and mastering (V1 "via BionzXR" stands).

## Still open
- Placement (14A-E vs 06E, under the node rule for busy logic).
- Overlap boundary with tile-tech DS1/DS2 (XB1) and the floorplan's 2DKR overlay pipes.
