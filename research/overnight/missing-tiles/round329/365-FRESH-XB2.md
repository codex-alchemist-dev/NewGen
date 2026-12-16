# r329 — Freshness pass, rank 51: XB2 (display-stream AV2 encoder for the XCD-LED link)

**Status:** extension. V1 already claims "World-First AV2 Encode" for Eventide's media engines (MFX on 14A-E, BionzXR on 06E; nodes/04A/V1-FRAMING-DEEP.md l.68, l.83; EVENTIDE-INVENTORY.md l.450). That covers file/stream encode. XB2 is a different use: compressing the live display stream to an XCD-LED panel at 870-1,200 Hz. No v2-docs line covers that. Proposed, Francis decides. No re-score (value 0.42; r195 cut confidence to 0.5).

## Trade-off first
At 870-1,200 Hz the link needs 128-177 Gpx/s of encode, 64-89x the first AV2 hardware decoder IP (8K60/4K240). Any codec adds latency at the panel, which works against the "fastest display" story; VESA DSC-class light compression adds far less. The open link question (r14) stays: use AV2 only if the link really cannot carry DSC-compressed frames at that rate.

## What is new (2026)
- **AV2 is released:** AOMedia announced the AV2 codec and the AV2 v1.0 specification; the first AV2 1.0.0 software encoder claims about 30% better efficiency than AV1, at higher compute cost (TechSpot). SVT-AV2 is in development.
- **Hardware is decode-first:** Chips&Media completed an AV2 hardware decoder IP and signed a next-gen AV2 licensing deal; Allegro DVT's Pulsar decoder IP added AV2 (Jun 2026). Still no AV2 hardware encoder IP announced that I found.
- v2-docs watch: 10 new commits up to b0c9d49 (CPU-core V2 notes: Venusmont 4, Darkmont, Solar Eclipse droop, Lunar Eclipse CACTI sizing). Notes and proposed items only, no tile decisions. New watch base = b0c9d49.

## Effect on XB2
Unchanged score. V1's "World-First AV2 Encode" claim still has no shipping hardware precedent, which is fine for NewGen but means XB2's far larger display-rate encoder stays low confidence.

Sources: https://aomedia.org/press%20releases/Alliance-for-Open-Media-Releases-AV2-Codec/ ; https://phoronix.com/news/av2-1.0-specification-released ; https://www.tweaktown.com/news/111893/the-first-av2-1-0-0-encoder-is-here-promising-30-better-efficiency-than-av1/index.html ; https://techspot.com/news/112690-av2-promises-30-better-compression-than-av1-costs.html ; https://www.edge-ai-vision.com/2026/06/allegro-dvts-pulsar-decoder-ip-adds-support-for-av2-video-codec/ ; https://semiwiki.com/ip/370651-chipsmedia-strengthens-codec-leadership-with-next-gen-av2-licensing-deal/ ; origin/v2-docs nodes/04A/V1-FRAMING-DEEP.md l.68, l.83.
