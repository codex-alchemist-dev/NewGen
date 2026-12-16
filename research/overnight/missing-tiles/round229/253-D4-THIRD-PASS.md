# Round 229: D4 third pass (luminance-only perceptual budgeting)

Rank 26. Research only, proposed; Francis decides. Puretone: no hue moves.

## The assumption that could move
r178 grounded the perceptual budget (~3-4 % mean dimming at ≤0.3 %/deg on a laptop field of view) using OLED-style evidence, where power scales per pixel. Hidden assumption: the Eventide panel actually saves power when individual regions are dimmed. On a global-backlight LCD it would save nothing.

## Check (V1 read, decisive here; no web source needed)
- All 107 Eventide SKU pages list **XCD-LED** as the panel. The Sony XCD-LED page (V1 canon) describes a backlit stack: HC GaN backlight (UV, for the MCY layer) with **"128×64 dimming zones — zone gating is power management only, not contrast control"**, a second RGB backlight layer with its own "128×64 dimming zones, independent from MCY backlight", and a 16K MEMS micro-shutter array for per-pixel black.
- So power scales with **zone backlight level**, not per pixel. On a 34.5 cm wide panel, 128 zones are ~2.7 mm wide, far finer than a %/degree ramp needs, so D4's smooth radial ramp maps cleanly onto zone levels.
- V1's own wording ("zone gating is power management only") is exactly the use D4 makes of the zones: D4 is an extension of that V1 power-management role.

## New requirement (Puretone)
- The RGB and MCY backlight layers have independent zones. D4 must scale **both layers' matching zones by the same factor**, or the RGB/MCY balance (and so hue) would shift inside a zone. With matched scaling, chromaticity is fixed and only Y changes (Puretone-safe).
- Pixel values are left alone (no DPST-style pixel boost), so the MEMS shutter and Puretone subpixel logic are untouched.

## Verdict
- The saving mechanism is now V1-grounded for XCD-LED (zone backlight). Magnitude stays ~3-4 % (r178). Confidence kept at 0.5, rank 26; top 10 unchanged.
