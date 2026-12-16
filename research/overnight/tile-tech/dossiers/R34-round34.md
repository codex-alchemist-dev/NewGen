# Round 34: 2D Kanvas Renderer speculation loop against physical limits (proposed, research only; not V2)

Why this tile: 08-2d-kanvas.md was the thinnest dossier I'm allowed to deepen. Elementalist and Druid are decided or Francis's topic, so they are skipped. 2DKR V2 work is paused, so this is product research only.

V1 (GPU/2DKanvas): 16 hardware overlay layers, 8K60 per output, "Peak (all 16 layers, 8K, HDR) ~0.8W", <1 W active, <0.1 W idle; "no high-bandwidth memory to keep warm". V1 Kache Kore = "a 4 GB bLLC"; V1 already pins the BVH in Kache ("Persistent Hierarchy Residency").

## The physical limit is data movement, not ALUs (C92, sims/round34_2dkr.*)
| Case (8K60, + one 8 B/px output write) | GB/s | from ZAM 1.2 pJ/bit | from Kache SRAM ~0.1 | from Kache IGZO ~0.3 |
|---|---|---|---|---|
| V1 peak: 16 full-screen FP16 HDR layers | 271 | 2.6 W | 0.22 W | 0.65 W |
| 16 full-screen 10-bit layers | 143 | 1.4 W | 0.12 W | 0.34 W |
| Typical desktop, 25% cover | 48 | 0.46 W | 0.04 W | 0.12 W |
| + lossless UI compression 2.5x | 29 | 0.28 W | 0.02 W | 0.07 W |
| + damage-only (K4), 5% of lines | 1.4 | 0.01 W | ~0 | ~0 |

- Read from ZAM, V1's peak case would need 2.6 W on memory alone. **V1's ~0.8 W peak is reached by keeping layers in Kache Kore**: 16 FP16 8K layers are 4.2 GB, which fits V1's 4 GB bLLC only with compression, and fits V2's SRAM+IGZO tiers outright. That matches V1's "no high-bandwidth memory to keep warm".
- ALU work is tiny: Glass Unit ~10 mW (K1), vector text ~6 mW (K2).

## Inventions from this loop (all proposed; each with what must come true)
**R34-1 · Kanvas Residency.** The compositor's layer surfaces are pinned in Kache Kore (2DKR already touches Kache in the floorplan), the same idea V1 uses for the BVH, applied to 2D. Needs: Kache allocates ~0.3-4.2 GB to layers; on battery, layers go to the SRAM tier or are compressed into the ≤1 GB live-IGZO rule from R27. Makes V1's 0.8 W true at 16-layer 8K HDR.
**R34-2 · Lossless UI compression in the scanline pipe.** Constant-colour and delta-coded blocks (precedent: Arm AFBC, Intel CCS) at ~2-3x for UI content, decoded inline per scanline. Needs: decode at 2 Gpx/s/layer, fine at scanline width. Also fits V1's 4 GB Kache case.
**R34-3 · Glass window buffer.** For Liquid-Glass-style refraction (K1), a 4 MB local line window covers displacement up to ±16 px at 8K FP16. Larger displacements stream from Kache. Needs ~1.2 mm² SRAM on 14A-E (~12% of the decided 9.6 mm² tile; my estimate).

## Re-test of K1-K6 against limits
- K1 Glass Unit: holds (~10 mW). Refraction needs R34-3.
- K2 Vector Scanline: holds (31 KB accumulator, ~6 mW).
- K3 SDF shapes: holds (a few ALU ops per edge pixel).
- K4 Damage-only: the biggest power lever (~20x on typical desktops).
- K5 Linear FP16: doubles layer bytes. Keep FP16 inside the pipe only and store layers as 10-bit or compressed; protects Puretone, since the hand-off to the Display tile stays FP16.
- K6 Fluid Layer: holds, constant cost.
