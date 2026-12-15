# Round 5: latency chains and cross-tile items (all PROPOSED; Francis decides)

## R5-1 · Event Overlay: game events at display rate (check C22)
- **V1 baseline:** XeLL Pro+ warps the finished frame to the newest input, so camera latency drops to ~3 ms even with 4× generation (C22). Game **events** (muzzle flash, hit marker, UI click feedback) still wait for the next rendered frame. Under interpolation that is ~45 ms against 27.6 ms native.
- **Proposal:**
  - Titles register small event sprites or vector glyphs through a new XeLL call.
  - On the input edge, the display tile composites them onto a **direct-scanout overlay plane**, a decided V2 display item, at the next refresh. It uses the decided direct HID-to-warp path.
  - The rendered frame later replaces them.
  - Click-to-feedback becomes ~4 ms at 240 Hz and ~1.5 ms at 1,200 Hz.
- **Precedent:** the hardware cursor plane (why the mouse pointer never lags), and NVIDIA Reflex 2 Frame Warp (camera only).
- **V1 coverage:** extends XeLL Pro+. It doesn't touch the frame-gen choices.
- **Verdict: PROPOSED.**
