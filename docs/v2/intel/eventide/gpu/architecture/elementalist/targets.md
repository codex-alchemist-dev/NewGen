# V1 target check and feed-gap fixes (Dec 15 2026)

V1 targets: raster ~5× RTX 5090 per tile (20× on 4 tiles); RT 4.2× raw / 6.7× effective per tile (16.8× / ~27× on 4); 2.2× IPC vs Xe2.
Reference RTX 5090: 21,760 lanes, 176 ROPs, 680 TMUs, ~2.41 GHz, 1.79 TB/s.

## Met
- RT: 880 RTUs per tile at 2× Xe2 box rate ≈ 1,760 Xe2-RTU equivalents vs a 5090 worth roughly 80–100 (rough estimate). Bound by shading and memory, not RTUs.
- Shader ALU: 112,640 lanes per tile = 5.2× a 5090 at equal clock.
- 2.2× IPC: met per core (512 vs 128 lanes); per XVE realistic 1.5–1.9×.
- V1 fact fix: V1 says Xe2 has 256 shaders per core; it has 128.

## Feed-gap fixes (all kept by Francis, Dec 15 2026)
- **Pixel back end:** 8 px/clk per Xe5 core, ~4.4 TPix/s per tile (~10x a 5090; V1 was 800 GPix/s), with blending inside the 2 MB Kachelraster bin buffer so overdraw never reaches memory.
- **Visibility-buffer atomic unit:** ROP slices do packed 64-bit depth + triangle-ID atomicMin at full rate for Feingeometrie (CuRast 2026: compute raster 2-5x faster than Vulkan on dense meshes). Semi-grounded.
- **Texture:** 16 TMUs per core (1 per XVE) at 2x rate, ~17.6 TT/s per tile (~10.7x; V1 was 2,200 GT/s).
- **Stochastic texture filtering** in hardware: 1 texel instead of 8 for trilinear (NVIDIA 2024: 2.9x), enables on-sample neural textures (~85% texture memory cut).
- **512 MB stacked SRAM L3 per GPU tile**, hybrid-bonded, shares the stack with GRF-L4.
- **Lossless compression on every memory path** (~1.3x; RDNA 4 ~25% fabric cut).
- **Logic in the ZAM base die** for blend, BVH refit and ray culling (speculative).

## Memory: ZAM model (Francis) and open pool size
- ZAM is ONE unified pool, interleaved across every chip like dual channel; every client reaches all of it through the memory controller and FOveros, plus the third (external DRAM) controller for optional OEM-fitted RAM. Never split per tile.
- Interleaving fixes access, not total: with all 4 tiles busy, V1's 5-6 TB/s is ~1.4 TB/s each. 20x needs ~9 TB/s effective per tile.
- **Kept (Dec 15), replaces the HBM4E plan: 8 NewGen ZAM stacks with DVFS.** Real Intel/SAIMEMORY ZAM: ~5.3 TB/s per stack (~2.5x HBM4), ~10 GB per stack, ~40% less power than HBM (TrendForce Apr 2026). V1 NewGen ZAM: ~1.2 pJ/bit (75% below GDDR7). 8 stacks = ~42 TB/s peak; about half clock gives ~20 TB/s at ~150-190 W docked, bursts to 30+ TB/s; battery ~2-4 TB/s at 20-40 W. Stacks are never gated (Francis): DVFS keeps the full capacity. Ladder: X9 8, X7/U9/I9 6, mid 4, C/low-U 2, Atom LPDDR. **X9 ZAM capacity: 2 TB (UPDATED Dec 15; Francis "double it" in the floorplan thread: 256 GB/stack x 8; was 1 TB).** External DRAM: external DRAM (DDR, LPDDR, CAMM, LPCAMM) is standard OEM-fitted RAM on the third memory controller, not on-package and fully optional (required only on APUs with no ZAM); the third controller is one fixed unit on every SKU (unlike the optional second ZAM controller), so every SKU down to the cheapest supports up to 2 TB; the board and form factor set what is actually fitted (Francis, Dec 16). Route (speculative, ~2030): monolithic 3D DRAM layers in each stack (NEO 3D X-DRAM ~10x density PoC), ~16 GB/layer x 8 = 128 GB/stack x 8 = 1 TB (superseded: 256 GB/stack, 2 TB); Intel's stated ZAM target is up to 512 GB per chip. NewGen ZAM is ahead of real ZAM: cells on Intel 06E-M (DRAM derivative of low-leakage 06E: long retention, low refresh power; chosen over 04A-M, Dec 15), periphery/controller on an Intel 06E base die bonded under the arrays (CMOS-bonded-array, Xtacking/CBA precedent), 0.4 um ASSI 2.0 hybrid bonding for taller stacks, FOveros 2.0 photonic I/O. Elementalist page's 2 TB on-package ZAM now matches V2.

## Node lock notes (Dec 16)
- Kache Kore (GPU L4): SRAM hot tier on 04A (V1 "4 GB bLLC fabricated on Intel 04A" stays true for it), IGZO 2T0C capacity tiers on 06E (~3-4x SRAM capacity; GPU-visible size is the Kache thread's number), Heat-Aware Refresh. Kache stays central (B6c).
- ZAM: long-retention 06E-M cells (≥10x JEDEC, ≥640 ms) plus active power-down states help the battery tier (2-4 TB/s). No GPU figure changes.
