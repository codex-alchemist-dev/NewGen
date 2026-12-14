# Elementalist V2 register file (GRF) and GRF-L4

## Register file
- **Kept:** 16 thread slots per XVE (thread slots are cheap; registers are expensive).
- **Kept:** shared dynamic register pool per XVE instead of a fixed per-thread size (precedent: Xe3 VRT, RDNA 4 dynamic VGPRs, Apple M3 Dynamic Caching), with a 512-register logical address space per thread.
- **Kept:** physical first-tier GRF of 128 KB per SIMD32 XVE (2 MB per Xe5 core; Xe2's per-lane density of 4 KB/lane, averaging 64 registers per thread at all 16 slots, with GRF-L4 covering heavier shaders). A literal 512 regs × 16 threads would be 512 KB per XVE, about 16 MB per core.
- **Kept:** a GRF backing tier ("GRF-L4"), hybrid-bonded SRAM stacked on the GPU tile (Rambo Cache / V-Cache lineage), holding parked threads' registers, separate from Kache Kore so CPU traffic can't evict it.

## GRF backing tier (kept: stacked on the GPU tile)
- The first-tier GRF must feed about 3 operand reads + 1 write per lane every cycle (~256 B/cycle per SIMD16 XVE). Only small, banked, close SRAM can do that, so the first tier can't simply grow.
- Capacity beyond the first tier comes from a hierarchy: active registers in the GRF, parked thread contexts in the backing SRAM, and L1 as last-resort spill.
- Precedent: register-file caches and two-level warp scheduling (Gebhart et al., ISCA 2011), GPU register virtualization (Zorua, ISCA 2016), Apple M3 Dynamic Caching, Intel Ponte Vecchio's Rambo Cache, AMD hybrid-bonded V-Cache.
- What has to come true: context swaps must be predicted (swap out on a long-latency load, back in before data returns), and the swap path must move a 32 KB context faster than the memory latency it hides. Answered by register-interval prefetch + LPNPU prediction (see ipc.md).
