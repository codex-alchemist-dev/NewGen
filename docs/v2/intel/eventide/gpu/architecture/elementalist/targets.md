# V1 target check and feed-gap fixes (Dec 15 2026)

V1 targets: raster ~5× RTX 5090 per tile (20× on 4 tiles); RT 4.2× raw / 6.7× effective per tile (16.8× / ~27× on 4); 2.2× IPC vs Xe2.
Reference RTX 5090: 21,760 lanes, 176 ROPs, 680 TMUs, ~2.41 GHz, 1.79 TB/s.

## Met
- RT: 880 RTUs per tile at 2× Xe2 box rate ≈ 1,760 Xe2-RTU equivalents vs a 5090 worth roughly 80–100 (rough estimate). Bound by shading and memory, not RTUs.
- Shader ALU: 112,640 lanes per tile = 5.2× a 5090 at equal clock.
- 2.2× IPC: met per core (512 vs 128 lanes); per XVE realistic 1.5–1.9×.
- V1 fact fix: V1 says Xe2 has 256 shaders per core; it has 128.

## Gaps and proposed fixes (Proposed — cards out to Francis)
- **Pixel fill** (V1 800 GPix/s/tile ≈ 1.9×; need ~2.1 TPix/s): 8 px/clk per core ≈ 4.4 TPix/s (~10×), with blending inside the 2 MB Kachelraster bin buffer. Plus a hardware visibility-buffer atomic unit (packed 64-bit depth+ID atomicMin) for Feingeometrie (CuRast 2026: compute raster 2–5× faster than Vulkan on dense meshes).
- **Texture** (V1 2,200 GT/s ≈ 1.3×; need ~8.2 TT/s): 16 TMUs per core at 2× ≈ 17.6 TT/s (~10.7×). Plus hardware stochastic texture filtering (1 texel instead of 8 for trilinear; NVIDIA 2024: 2.9×), which enables on-sample neural textures (~85% texture memory cut).
- **Memory** (V1 ~1.4 TB/s per tile; need ~9 TB/s effective): 2 ZAM stacks per tile at HBM4E-class ~3 TB/s each = 6 TB/s raw per tile; Kache Kore 4 GB as multiplier (≈5× effective at an estimated 80% hit rate); 512 MB stacked SRAM L3 per tile; compression everywhere (~1.3×; RDNA 4 ~25% fabric cut); logic in the ZAM base die for blend/BVH refit/ray culling (speculative).
