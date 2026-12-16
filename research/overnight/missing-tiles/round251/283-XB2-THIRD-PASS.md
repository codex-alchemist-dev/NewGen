# Round 251: XB2 third pass (display-stream AV2 encoder for XCD-LED)

Item: XB2, rank 52, value 0.42, conf 0.5 (cut in r195). Second pass: round195/207.

## Movable assumption
AV2 maturity: r195 found decoder IP (Chips&Media, May 2026) but no encoder IP, and no confirmed final spec. A frozen spec would remove one risk; it would not fix the 64-89x throughput gap.

## Fresh source (G)
Phoronix, "AV2 v1.0 Specification Released For Next-Gen Video Coding" (31 May 2026), fetched: AOMedia released the AV2 v1.0 specification (reference software AVM; spec at av2.aomedia.org). "It will likely be a while before seeing new GPUs with built-in AV2 support." dav2d is a CPU decoder in progress.

## Overlap check (read-only origin/v2-docs)
AV2 appears in kept docs only as a **media codec**: BionzXR's 8 multi-codec encode/decode engines (floorplan areas, tiles_x9.json) and V1's "World-First AV2 Encode" badge (04A V1-FRAMING-DEEP.md). No kept display-stream AV2 mode. **No overlap.** G.

## What it changes
- Spec risk is gone: AV2 v1.0 is final (May 2026). G.
- The real blocker is unchanged: the 870-1,200 Hz band at 16K needs 128-177 Gpx/s, ~64-89x first-generation AV2 hardware (r195), and Phoronix expects GPU AV2 support to take "a while". Eventide's own BionzXR AV2 engines (media path) are the natural place for a future slice-parallel display mode, which avoids a separate block. A/S.
- Puretone check: any codec on the link must be visually lossless in chroma, and Meridian's RGBMCY split keeps pure tones pure. Unchanged.
- Reliability rule: no runtime cost when unused. Compliant.
- No re-rank. Q11 lean unchanged: iDP 1.0 + VESA VDC-M by default.
