# Elementalist V2: whole-chip pass, first findings (Dec 15)

Media: the V1 Elementalist page has no media section; encode/decode live on Eventide's BionzXR and MFX tiles, so there is nothing for Elementalist to own. Skipped.

## Raw capability per E1080 tile vs RTX 5090 (21,760 lanes, 2.41 GHz, 176 ROPs, 680 TMUs, 1.79 TB/s)
- Shader lanes x clock: 112,640 x 2.5 GHz = 5.4x (V1's compounding table credits only 2.1x for "raw shader/ROP/clock").
- Pixel fill (8 px/clk/core kept): 4.4 TPix/s = 10.4x. Texture (16 TMU/core at 2x): 17.6 TT/s = 10.7x. Memory per tile ~10.5 TB/s = 5.9x.
- With V1's architectural factors (1.35 x 1.25 x 1.3 x 1.04 = 2.28): ~12x per tile at 2.5 GHz, ~9.3x at 1.9 GHz. V1 target is 5x per tile / 20x for four, so raster is met with a wide margin.

## The real limiter is power (my estimate, speculative)
- 5090 GPU ~480 W on N4. E1080 tile has 5.2x the lanes. Assumed N4 -> 04A energy/op gain ~3.2x (V1: 04A -48% active power vs 14A) and ~1.3x from kept efficiency features (operand reuse, RF cache, compaction, power gating): ~600-780 W per tile at 2.5 GHz, so ~2.4-3.1 kW for four tiles. That exceeds the whole 2,000 W dock.
- Budget: CPU Unleashed ~400-600 W, ZAM 150-320 W, fabric 10-80 W, NPUs/Kache/misc ~100 W leaves ~1,000-1,200 W for GPU, ~250-300 W per tile.
- Power ~ f^3 gives a sustainable 4-tile clock of ~1.7-2.0 GHz (call it ~1.9). One or two tiles can run 2.5 GHz+ with bursts.
- CORRECTION to the clocks decision: the "Unleashed +15% sustained on E1080 (2.9 GHz)" only holds with one or two tiles active. With all four tiles, power caps sustained clock near ~1.9 GHz. Bursts (V8 HyperBOOST) still apply in low-occupancy phases.
- Even at 1.9 GHz: ~9x/tile raster, ~37x for four on paper; memory-bound titles ~6x/tile, ~24x for four. 20x holds.
- RT (V1 4.2x raw / 6.7x eff per tile) must be re-checked at 1.9 GHz.
- Coordinator physics check (Dec 15): holds (575 W x 5.2 x 2.5/2.4 / (3.2 x 1.3) ~ 750 W/tile; (275/700)^(1/3) ~ 0.73 -> ~1.8-1.9 GHz). Nuance: f^3 only holds while voltage scales with f; near V-min power falls ~linearly, so below ~1.5 GHz gains shrink. ~1.9 GHz is near the 4-tile efficiency sweet spot: 'wide and slow wins'.
