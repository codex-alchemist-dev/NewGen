# Round 4: second-tool checks and refinements

## R4-1 · V8 Redline holds in the HotSpot grid model (C14)
- The grid model gives +6.7 K overshoot at 1 ms against +6.8 K in the block model. The firing order changes peak temperature by at most 0.8 K. Nothing changes from round 2.

## R4-2 · Kache compression in two levels (refines K6, check C15)
- **Hot SRAM tier:** BDI + zero-value bitmap per 64 B line, at single-cycle decode. Mixed data gives ~1.2–1.5×, and the gain comes mostly from index and sparse buffers.
- **IGZO tiers:** 1 KB-block LZ-class compression, since the cold tiers already pay extra latency. Mixed data gives ~2.8×: code ~1.6×, heaps ~3×, index ~4.7×, sparse buffers ≫10×. Blocks line up with the 2 KB sector pages of K1.
- **Effective capacity:** for compressible game and OS data, the 4 GB looks like ~8–10 GB (indicative). Quantized AI weights stay ~1.0×.
- **Verdict: PROPOSED (refined).** Precedent: BDI (PACT 2012), ZVC, and IBM z15 / Apple memory compression.
