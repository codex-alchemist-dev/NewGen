# 08 · 2D Kanvas Renderer (2DKR, Intel 14A-E)

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baseline (GPU/2DKanvas + hub)
- "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers." "Modernised Blitter Engine", scanline pipeline ("a single clock cycle per line"), 8 alpha-blend units, **16 hardware overlay layers**, 8K60 per output, <1 W active, <0.1 W idle, ~0.8 W peak (16 layers, 8K, HDR), <0.3 ms frame latency, ~4 mm² (floorplan sized it 9.6 mm² on 14A-E with no scan-out).
- API routing: DirectComposition/DWM, DXGI overlays, Windows.UI.Composition → 2DKR; D3D/Vulkan → Arc.
- Lineage: "a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward", gamma-correct sub-pixel AA.
- Elsewhere: Display is its own tile (no scan-out in 2DKR, Francis); 2DKR touches Kache (floorplan); Atom is "2DKR-first".

## What modern UIs actually draw (scan)
2025–2026 desktop and phone UIs lean on things a pure rectangle blitter does not cover: **background blur** (Windows Mica/Acrylic, macOS vibrancy), Apple's 2025 **Liquid Glass** (blur + refraction + specular), rounded-corner clipping, drop shadows, **vector paths** (icons, SVG, variable fonts), HDR/wide-gamut colour management. Compute-based 2D renderers (Vello's sparse-strip pipeline, Skia Graphite) show these map well onto scanline/strip processing.

## Speculation loops

**K1 · Glass Unit (S, grounded math).** A fixed-function separable blur + displacement sampler in the scanline pipe for frosted/liquid glass. Three box passes with running sums approximate a Gaussian at constant cost per pixel regardless of radius (~6 adds per pixel per channel per axis). Budget check: a full 4K120 blur region = 1 Gpx/s × 4 ch × 2 axes × 6 adds ≈ 48 G adds/s; at ~0.2 pJ per 16-bit add on 14A-E ≈ 10 mW. Real UIs blur only a fraction of the screen. Fits inside V1's <1 W with large margin and keeps "zero shaders" true.

**K2 · Vector Scanline Engine (S, grounded algorithm).** Exact-area anti-aliased fill of lines and Béziers using signed-area accumulation per scanline (the method behind fast font rasterizers and Vello's sparse strips). Glyphs, icons and SVG UI render in the 2DKR instead of waking a GPU. Natural fit for a scanline machine, and it is what "gamma-correct sub-pixel anti-aliasing" needs for text at 8K.

**K3 · Rounded-rect and shadow SDF stage (S).** Analytic signed-distance coverage for rounded corners, borders and soft shadows per layer (one SDF evaluation per pixel near edges). Removes the most common reason desktop compositors fall back to a 3D GPU.

**K4 · Damage-only composition (G).** Track dirty rectangles per layer; recompose and send only changed scanlines, pairing with V1's 0 Hz refresh-on-demand and eDP-style selective update on the Display tile. A blinking cursor then costs a few lines, not a frame.

**K5 · Linear-light FP16 composition (G).** Compose in linear scRGB FP16 and hand the result to the Display tile, which owns the 6-primary (RGB+MCY, iDP 96-bit) conversion. Keeps Puretone integrity: the 2DKR never quantizes to 8-bit sRGB before the panel's primary mapping.

**K6 · Fluid Layer blending (S, NewGen lineage).** A smooth-min (metaball) blend between up to N layer masks so liquid "drip out / drain back" transitions, like NewGen's own Ferrofluid UI, render in hardware at constant cost instead of on a GPU. Cheap: per-pixel smooth-min of a few distance fields.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| K1 | Glass Unit | S (G math) | Strong, modern UIs need it |
| K2 | Vector Scanline Engine | S (G algorithm) | Strong |
| K3 | SDF rounded-rect/shadow | S | Strong |
| K4 | Damage-only composition | G | Strong, cheap |
| K5 | Linear FP16 composition | G | Strong, protects Puretone |
| K6 | Fluid Layer blending | S | Medium, signature feature |
