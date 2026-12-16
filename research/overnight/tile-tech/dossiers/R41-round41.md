# Round 41: XeSS / frame generation memory traffic (proposed, research only; not V2)

V1 read first (hub XeSS 5.0 block; baselines in 09). Dossier 09's Loop 1 already showed compute is not the limit (~2-3% of GPU TOPS). Kept items not re-proposed: XMX5 frame gen (extrapolation + interpolation), display-tile late-warp, HW XeLL, flip metering.

## Result (C99, sims/round41_xess.*); per-pixel bytes are assumptions (2 FP16 sources + motion/depth + FP16 output = 28 B per generated pixel)
| Case | Generated/s | Traffic | From ZAM | From Kache | Slot per output |
|---|---|---|---|---|---|
| 4K@240 from 60 | 180 | 42 GB/s | 0.4 W | 0.03 W | 4.2 ms |
| 4K@1200 from 120 | 1,080 | 251 GB/s | 2.4 W | 0.2 W | 0.83 ms |
| 16K@1200 from 120 (iDP max) | 1,080 | 4.7 TB/s | 45.6 W | 3.8 W | 0.83 ms |
- **At 16K@1200 Hz the limit is memory traffic, not compute:** 4.7 TB/s is ~45% of one tile's ~10.5 TB/s ZAM share.
- V1's "XeSS ~0.5-1.2 ms per frame" on the HNPU fits per rendered frame; at 1,200 Hz each output slot is 0.83 ms, so generation runs pipelined on XMX5 (kept).

## Item (proposed; what must come true)
**R41-1 · Fused multi-output frame generation.** One pass reads the two source frames once per render interval and emits all N in-between frames slice by slice, straight into R36-1's compressed scan-out stream. Traffic per 10 output frames: ~20 B/px read + 9 × ~1.3 B/px compressed writes ≈ 32 B/px, vs ~252 B/px for frame-by-frame. That is ~8x less: 16K@1200 drops to ~0.6 TB/s (5.7 W ZAM, 0.5 W Kache).
- Conflict, stated plainly: generating all N frames ahead loses per-frame input freshness. Resolved by the kept display-tile late-warp / HW XeLL, which applies the latest input per slice at scan-out. So R41-1 makes the frames, late-warp makes them current.
- Must come true: XMX5 frame-gen kernels emit VRV2 slices (R36-1); the late-warp engine decodes only the slices it warps (R36-1 note).
