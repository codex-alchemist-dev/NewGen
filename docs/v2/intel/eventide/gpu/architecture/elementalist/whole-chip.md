# Elementalist V2: whole-chip pass, first findings (Dec 15)

Media: the V1 Elementalist page has no media section; encode/decode live on Eventide's BionzXR and MFX tiles, so there is nothing for Elementalist to own. Skipped.

## Raw capability per E1080 tile vs RTX 5090 (21,760 lanes, 2.41 GHz, 176 ROPs, 680 TMUs, 1.79 TB/s)
- Shader lanes x clock: 112,640 x 2.5 GHz = 5.4x (V1's compounding table credits only 2.1x for "raw shader/ROP/clock").
- Pixel fill (8 px/clk/core kept): 4.4 TPix/s = 10.4x. Texture (16 TMU/core at 2x): 17.6 TT/s = 10.7x. Memory per tile ~10.5 TB/s = 5.9x.
- With V1's architectural factors (1.35 x 1.25 x 1.3 x 1.04 = 2.28): ~12x per tile at 2.5 GHz, ~9.3x at 1.9 GHz. V1 target is 5x per tile / 20x for four, so raster is met with a wide margin.

## First power estimate (SUPERSEDED Dec 15, kept as the fallback case)
- 5090 GPU ~480 W on N4. E1080 tile has 5.2x the lanes. Assumed N4 -> 04A energy/op gain ~3.2x (V1: 04A -48% active power vs 14A) and ~1.3x from kept efficiency features (operand reuse, RF cache, compaction, power gating): ~600-780 W per tile at 2.5 GHz, so ~2.4-3.1 kW for four tiles. That exceeds the whole 2,000 W dock.
- Budget: CPU Unleashed ~400-600 W, ZAM 150-320 W, fabric 10-80 W, NPUs/Kache/misc ~100 W leaves ~1,000-1,200 W for GPU, ~250-300 W per tile.
- Power ~ f^3 gives a sustainable 4-tile clock of ~1.7-2.0 GHz (call it ~1.9). One or two tiles can run 2.5 GHz+ with bursts.
- CORRECTION to the clocks decision: the "Unleashed +15% sustained on E1080 (2.9 GHz)" only holds with one or two tiles active. With all four tiles, power caps sustained clock near ~1.9 GHz. Bursts (V8 HyperBOOST) still apply in low-occupancy phases.
- Even at 1.9 GHz: ~9x/tile raster, ~37x for four on paper; memory-bound titles ~6x/tile, ~24x for four. 20x holds.
- RT (V1 4.2x raw / 6.7x eff per tile) must be re-checked at 1.9 GHz.
- Coordinator physics check (Dec 15): holds (575 W x 5.2 x 2.5/2.4 / (3.2 x 1.3) ~ 750 W/tile; (275/700)^(1/3) ~ 0.73 -> ~1.8-1.9 GHz). Nuance: f^3 only holds while voltage scales with f; near V-min power falls ~linearly, so below ~1.5 GHz gains shrink. ~1.9 GHz is near the 4-tile efficiency sweet spot: 'wide and slow wins'.

## REVISED (Dec 15): four E1080s at 2.5 GHz inside 2,000 W, as V1 says
Francis reads V1 as all four E1080 tiles at 2.5 GHz inside the 2,000 W dock, together with all the CPU cores and V8 HyperBOOST. The project rule is to make V1's claim true, not to cut clocks. The first estimate credited the kept efficiency features with only ~1.3x. That undercounts them, because most GPU energy goes to moving data (operand fetch, register-file and cache traffic, wires), not to the ALUs, and that movement is exactly what the kept features cut.

Baseline: a 5090-class tile scaled to E1080 (5.2x lanes, 2.5/2.41 GHz) on N4 is ~2.6-3.1 kW (from ~480 W GPU core to 575 W board).

| Factor | Gain vs N4 | Tag |
|---|---|---|
| Intel 04A process (N4 -> N3 -> N2 -> A16 -> 14A -> 04A, ~1.2-1.3x per step; V1: 04A -48% active power vs 14A) | ~3.0-3.2x | speculative (node not yet defined) |
| Register-file cache + operand reuse (Gebhart et al. ISCA 2011: RFC cuts RF energy ~36%; RF is a large share of SM power) + LTRF prefetch | ~1.3-1.4x | grounded (research silicon/sim) |
| Stacked SRAM on logic (512 MB L3, GRF-L4) shortens wires; compression everywhere; LazyGPU zero-skipping; near-memory ZAM logic | ~1.5-1.8x | research |
| Near-threshold-tuned cell libraries + backside power delivery (PowerVia lowers IR drop, so lower guard-band voltage) | ~1.15-1.2x | grounded (PowerVia shipping on 18A) / research (NTV libs) |
| Total | ~8-10x | |

Result: ~300-375 W per tile at 2.5 GHz, so ~1.2-1.5 kW for four tiles.

Dock budget at the same moment:
- GPU, four tiles at 2.5 GHz: 1,200-1,500 W
- CPU: 400-600 W at full Unleashed, shared under V8's rotating boost
- ZAM: ~192 W at the DVFS operating point (CLOSED Dec 15: floorplan now models ~196 W at 20 TB/s, 1.2 pJ/bit)
- Fabric: ~1-10 W (locked FOveros 2.0: 1 Pbps cap at ~9.7 fJ/bit; Dec 16, was 10-80 W)
- NPUs, Kache, misc: ~100 W
- Total: ~1.9-2.5 kW. It fits 2,000 W at the efficient end, and when the CPU and GPU do not both peak at once. That is what V1's Unleashed and V8 rotation already imply: a GPU-bound game does not also max every CPU core.
- When both truly peak together (e.g. a CPU-heavy simulation plus a four-tile render), the arbiter trims whichever side has slack. In the worst case GPU clocks drop toward ~2.2 GHz for that phase.

FALLBACK: if the data-movement factors land at only ~1.3x (first estimate), four tiles hold ~1.9 GHz, and every V1 target is still met (see above).

Unleashed +15% (2.9 GHz) on E1080: power grows ~1.4x for +15% clock (V and f together), so four tiles at 2.9 GHz would be ~1.7-2.1 kW for the GPU alone. That does not fit even with the efficiency route. It holds for one or two tiles.

UPDATE (Francis, Dec 15): no fixed tile-count rule. HW Thread Director allocates the live budget per tile and per Xe5 slice (GPU Turbo Boost, Thermal Velocity Boost, favoured cores, V8 HyperBOOST bursts). Four tiles get a 2.5 GHz floor and climb to ~2.6-2.75 GHz when the CPU is light; one or two busy tiles reach ~2.9 GHz+. See clocks.md.

## Node lock notes (Dec 16)
- 04A's 0.08 energy/op holds only at the 0.35 V floor (04A README §3); the GPU base point sits near ~0.5 V (estimate, clocks pending Francis), so this route keeps its own N4-based 3.2x basis. The "near-threshold libraries" line is now backed by the 04A Vmin Ladder (0.25/0.30/0.35 V) and dual-Vt + dynamic back gate (roster 39, 40): low-occupancy slices, battery tiers and idle drop to those islands. No headline change.
- Per-island regulator draw (~600-750 A per tile): open for the floorplan, see tile-area.md.
