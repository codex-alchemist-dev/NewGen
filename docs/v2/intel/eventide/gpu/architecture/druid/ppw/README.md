# D390 V2 performance-per-watt build-up (proposed)

Francis (Dec 17): "Best and most over engineered? 😁 I'm sure your figures change after the technologies you add anyway." The task is to make the higher V1 headline true: beat both "+58% PPW vs B390" and "RTX 5060M-class raster at 22W".

- **Baseline:** Arc B390 in Cyberpunk 2077 at 1080p Ultra: 47.7 fps with the GPU at about 39 W, so 1.22 fps/W (Notebookcheck B390 analysis).
- **Target:** RTX 5060 Laptop, about 77.5 fps, the same fps at 22 W. That is 3.52 fps/W, 2.88× B390.
- **Files:** `ppw_buildup.py` (assumptions inline), `ppw_buildup.svg` (chart), `table.txt` (output).

| Step | × | Cumulative | fps at 22 W |
|---|---|---|---|
| V1 D390 (+58%) | 1.58 | 1.58 | 42.5 |
| D1 16 MB L2 | 1.08 | 1.71 | 45.9 |
| D4 Kachelraster binning + tile elimination | 1.15 | 1.96 | 52.8 |
| D2 lane-group gating | 1.01 | 1.98 | 53.3 |
| Micro-voltage steps (approved 06E feature) | 1.12 | 2.22 | 59.7 |
| Per-island regulators (approved) | 1.06 | 2.35 | 63.3 |
| **D10 wide-and-slow, 20 cores instead of 14 (new)** | 1.25 | **2.94** | **79.1** |

**Reading.**
- With every V2 technology except D10, D390 reaches about 2.35× B390, about 63 fps at 22 W. That clears V1's +58% easily but falls short of 5060-class.
- D10 closes the gap: about 2.94×, about 79 fps at 22 W against about 77.5 for the 5060 Laptop. That margin is only about 2%.
- Not in the headline, by design: D3 (capped content only), D5/D6 (ray-traced titles), D9 and GPU Blink (idle and low-activity energy). They raise PPW in their own scenarios.
- Every multiplier is an estimate with its assumption stated in the script. The weakest are D4 (overdraw share is title dependent) and D10 (V/f slope of 06E near Vmin is unsized).
- Double counting: D4's bandwidth saving is applied only to the memory share left after D1.

**Proposed headline (awaiting Francis):** D390 at about 2.9× the performance per watt of Arc B390, with RTX 5060 Laptop-class raster at 22 W. This replaces V1's +58% (which then reads as the V1 baseline step).
