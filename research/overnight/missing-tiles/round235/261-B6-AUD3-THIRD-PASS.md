# Round 235: B6=AUD3 third pass (audio-haptic sync + haptic TDM channel)

Item: B6=AUD3, rank 34, value 1.08, conf 0.9. Second pass: round183/191.

## Movable assumption
r183 open item: does Windows carry haptics as audio (like Android's HAPTIC_A/B channels)? If not, the Klangkerne haptic TDM slot only helps Android-class devices, and reach falls for laptops and handhelds.

## Fresh source (G)
Microsoft Game Dev blog, "GameInput PC v2.2 Adds Support for Haptics, Motion and More" (Sep 2025), fetched:
- "The API can now represent haptics information for audio-driven devices"
- "The API provides information about the audio endpoint associated with the gamepad"
- "The audio endpoints can then be targeted via audio APIs like WASAPI."

## What it changes
- Windows also drives advanced haptics as **audio endpoints** through WASAPI. The audio-carried haptic model now holds on both Android and Windows, which covers Eventide's laptops and handhelds (Atom / Core 500 handheld-class SKUs). Open item moves A -> G for gamepad-class devices. Integrated touchpad haptics on Windows still use the HID haptics path (the Input Haptics Implementation Guide search result, not fetched), so that part stays A.
- Proposed refinement: Klangkerne exposes the haptic TDM slots as a separate WASAPI render endpoint on Windows (and as HAPTIC_A/B on Android), sample-locked to the speaker endpoint.
- No re-rank: conf is already 0.9, reach unchanged. iOS (Core Haptics + AHAP) not checked.
