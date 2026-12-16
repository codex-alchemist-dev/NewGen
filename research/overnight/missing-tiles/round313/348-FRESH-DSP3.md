# 348 · Freshness pass, rank 40: DSP3 (display-pipe scaler/colour engine)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** a scaler and colour (CSC, 3D LUT, HDR tone-map) engine in each Display-tile pipe. Status N with a note: partly covered by the 2DKR overlay pipes. Proposed only; Francis decides.

**Kept-decision check (first):** Francis placed scan-out on the Display tile and kept the late-warp engine and overlay planes there (elementalist/api-feature-audit.md l.54-56). The floorplan's parts-based 2DKR (floorplan-x9.md l.221) has 16 overlay layer pipes, alpha blend, FB compression and line buffers, but **no scan-out** ("V2 puts scan-out on the Display tile") and no stated scaler or colour pipeline; that size is itself still "proposed, awaiting Francis". The 14A-E roster keeps HDMI 2.2 (S6) and the 10G PHY for DisplayPort, which are link layers, not pixel processing. Not covered.

**Freshness:** per-plane scaling, CSC and degamma/regamma LUTs have been standard in display engines for years (e.g. Linux DRM/KMS colour-management properties), which is why DSP3 has low impact (1.0): it is table stakes, listed so the V2 Display tile does not drop it. No new 2026 precedent changes that.

**Trade-off (up front):** the colour engine must be Puretone-safe on RGBMCY panels: no hue moves, and per-primary LUTs rather than an RGB 3x3 matrix. That links DSP3 to XB1 (Puretone mapper, DS1).

**Verdict:** no re-score. DSP3 stays rank 40.

Sources: origin/v2-docs elementalist/api-feature-audit.md l.54-56; packaging/floorplan-x9.md l.221; nodes/14A-E/tech-roster.md S6, l.77
