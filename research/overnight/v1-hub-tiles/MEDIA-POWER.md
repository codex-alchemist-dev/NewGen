# Media and imaging power: MFX, BionzXR and IPU vs real systems (reference only)

This is overnight research, not V2. The sibling media/ folder covers display and IPU features, not watts. Nothing here is a decision.

## V1 figures
- **MFX** (14A-E, decode-focused; MFX fact sheet):
  - H.264 4K60: 0.6 W
  - VP9 4K60: 0.7 W
  - HEVC 8K60: 0.8 W
  - AV1 8K120: 1.0 W
  - AV2 8K120: 1.2 W
  - Typical streaming: 0.8–1.2 W
  - "−35% vs PTL QuickSync"
- **BionzXR:** 8K120 ProRes and 8K240 AV1 encode. **No power figure.**
- **IPU 8.2:** "8.5 W (active processing) / 0.3 W (standby)", up to 201 MP.

## Real reference
- **Whole-laptop video playback:** a Lunar Lake laptop (Lenovo Yoga Slim 7i) plays video for nearly 24 hours ([Tom's Hardware forum thread](https://forums.tomshardware.com/threads/lunar-lake-laptop-seemingly-has-5-hours-longer-battery-life-than-apple-m3-macbook-%E2%80%94-lenovo-yoga-slim-7i-reaches-almost-24-hours-of-video-playback.3855607)). The battery is 65–70 Wh, which forum users dispute, so this is C-grade. That gives about **2.7–2.9 W for the whole system**, panel and Wi-Fi off included, at likely 24 fps local playback.
- No vendor publishes media-engine-only watts.

## Findings (reference only)
1. **MFX at 0.6–1.2 W for the engine alone is believable.** A whole 2024 laptop plays local video at about 3 W including the panel, so a 2028 decode engine at 0.6–0.8 W for 4K is in line. 8K120 AV1/AV2 at 1.0–1.2 W is the bold end: about 16× the pixels per second of 4K30 at under 2× the watts. That is the efficiency-tile story V1 tells.
2. **MFX's 1.2 W AV2 line equals about half of Atom's 2–3 W Performance envelope.** So on Atom, 8K AV2 playback plus the always-on floor (0.84 W) fills it. 4K AV1 would sit comfortably. This is consistent with ATOM-POWER.
3. **The IPU's 8.5 W active is laptop and camera-pro scale** (201 MP RAW). On phones, a camera pipeline at 8.5 W would be 3–4× the Atom envelope (ATOM-POWER). This is the same tile-page-vs-family scaling gap, already under #49.
4. **BionzXR has no power figure.** It is the only media or encode block without one. For 8K240 AV1 encode, a power line would round out the media story. It is noted, not added as a new question; it fits under the precision and labels items.
