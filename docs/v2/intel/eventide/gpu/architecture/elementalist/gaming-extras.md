# Elementalist V2: last gaming innovations (Dec 15)

Francis: "Really no further crazy innovations for gaming?" Constraint: the E1080 tile is ~390-410 mm2, within ~5% of the High-NA field, so these reuse existing blocks. Checked: none are in V1 Elementalist or our notes.

1. **Gaussian splat engine (research, GauRast 2025 / GSCore ASPLOS 2024 / NVIDIA 3DGRT 2024).** Gaussian mode in the raster processing elements (GauRast: +2 adders, 1 multiplier, 1 exp unit per PE, reusing the triangle datapath; ~23x faster splat raster, ~24x energy efficiency, ~0.2% SoC area), per-tile depth sort + alpha blend in the Kachelraster bin buffer, plus ray-traced Gaussians in RTU5 (ellipsoid test beside swept spheres). Lets games mix captured splat scenes and meshes at full rate. Area ~+0.3-0.5% tile.
2. **Hardware shading cache in L3 (research: texture-space / decoupled shading, NVIDIA texel-shading patent US9728002, FastAtlas 2025, reprojection caching Nehab 2007).** Shaded results are cached per surface patch (cluster + texel block) in the 512 MB L3 and reused across frames until lighting, material or view-dependent terms change; the VisBuffer resolve looks them up before running the material shader. Static and slow-moving surfaces shade once every few frames: ~1.5-3x shading throughput, scene-dependent: only where shading is temporally coherent (speculative). Area: tag/lookup logic only (~+0.2%), capacity from L3.
Needs driver/API: splat primitive type (DX/Vulkan extension), shading-cache invalidation hints from the engine.

## DECIDED (Francis cards, Dec 15): both KEPT (splat engine, L3 shading cache). Tile ~+0.5-0.7%, still under the High-NA field.
