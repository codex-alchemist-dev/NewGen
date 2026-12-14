# Xe5 core and XVE for gaming (V2) — XVE complete

- **Kept: Xe5 core layout = 16 XVEs × SIMD32 (512 FP32 lanes).** 16 XMX5 units paired 1:1, one shared L1/SLM with 16 clients. Small-SKU caveat: a 4×-larger core makes E310-class parts coarse-grained.
- **Kept: quad-fragment merging + hardware micro-triangle raster path.** Precedent: quad-fragment merging (SIGGRAPH 2010, cited from memory); Nanite's compute rasterizer.
- **Kept: sampler upgrade, 2× texture rate per shader + in-sampler neural texture decompression.**
- **Kept: unified FP32/INT32 lanes** (precedent: NVIDIA Blackwell).
- **Kept: per-XVE instruction buffer.**
- **Kept: Druid-style per-shader power gating** (sleep in 1 clock, wake in 2) on every XVE.
- **Kept: transcendentals at 1/4 rate, packed FP16 at 1/2, plus polynomial fallback** on the unified FP lanes.
- **Kept: Wave Crossbar** — full-rate cross-lane shuffle, broadcast and reduce.
- **Kept: deeper flag file + deeper send queues.**
- **Kept: split arrive/wait barriers** (precedent: NVIDIA since Ampere).
- **Kept: denser (compacted) instruction encoding.**
- **Kept: ECC on GRF/SLM + hardware context scrubbing** (closes LeftoverLocals-class leaks, CVE-2023-4969).
