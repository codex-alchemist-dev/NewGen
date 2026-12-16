# Round 177: ST1b second pass (decoder IP for the 97 Druid-only SKUs)

> **Update (round 228):** Third pass: DirectStorage 1.4 (Mar 2026) adds Zstd (≤256 KB chunks) + GACL (up to +50 % ratio, BC1/3/4/5 un-shuffle), CPU/GPU tiers only. ST1b exposed as Druid's "GPU path" by the driver. Rank 25 unchanged (round228/252).

Research only; everything here is proposed. Francis decides. ST1b is rank 25 (value 1.33, status N). It is what remains of ST1 after the P2P NVMe/UFS → GPU-queue path merged into tile-tech IO4 (r41). It reuses the kept Elementalist V2 decoder cores (GDeflate/Zstd/LZ4 + GACL, read-only v2-docs game-compression.md) on the 97 SKUs that list only Arc Druid + 2DKanvas.

First audit: r121 (round121/126), which grounded the item on the PS5 Kraken and Xbox decoders. Numbers were re-checked across r10, r19, r41 and r121. This is Question 10 in round 37, still open. Druid is context only.

## V1 check (first)
- r121's grep stands. All 108 "DirectStorage" hits describe "Intel DirectStorage 2.0 — a staged data path from DDR6 through ZAM to the Kache Kore bLLC" with **no decompression stage named** on any SKU.
- In V1, decompression appears only with IAA/QAT on the 6 Xeon 500 pages.
- Not a re-proposal.

## A/S numbers still open
| # | Number | Label after r121 | Status |
|---|---|---|---|
| 1 | 8 pJ/B fixed-function vs 80 pJ/B shader | A | Bounded below (indirect) |
| 2 | **Area 0.6-2 mm²** | A (console order-of-magnitude only) | **Weakest: checked this round** |
| 3 | 2:1 asset ratio | A | Kept |

## Weakest number: area, from licensable-IP synthesis
- **CAST LZ4/Snappy decompressor, ASIC brief:**
  - At **7 nm, 500 MHz**, the 64-bit datapath LZ4 core is **42.6 k gates + 549 kbit SRAM**.
  - The default configuration outputs "up to 7.8 bytes … per clock", which is ≈3.9 GB/s per core.
  - Multiple instances go past 100 Gbps.
- **CAST ZipAccel-D (Deflate/GZIP):** under 200 k gates, ~3 B/clock at 40 nm (>15 Gbps), multi-core above 100 Gbps.
- **Sizing for the Core Ultra case (48 GB/s output):**
  - About 12 LZ4-class cores.
  - That is **0.52 M gates (~0.05 mm²) + 0.84 MB SRAM (~0.2 mm²)**, using r164's ~0.085 µm²/gate and ~0.03 µm²/bit with periphery (both A).
  - Total ≈ **0.25 mm²** at 7 nm-class.
- GDeflate and Zstd add entropy decoding (Huffman/FSE tables), so they are heavier per GB/s than LZ4. A 2-4× factor (A) gives **~0.5-1 mm²** for the full format set. Atom's 14 GB/s needs about a third of that.
- **Result:** #2 tightens to **~0.3-1 mm²** on 06E. It is anchored on synthesis figures (G for the LZ4 core, A for the format scaling), so r121's 0.6-2 mm² was the upper half.
- **Energy (#1) sanity check:** the design is SRAM-dominated (history window read plus output write per byte). That makes a few pJ/B of SRAM traffic plus logic consistent with ~8 pJ/B. It stays A, but its order of magnitude is now supported by the structure.
- **Trade-off up front:** the history-window SRAM (~0.07 MB per core) dominates the area. Sharing it with Kache would save area, but decode would then compete with the GPU for Kache bandwidth. Keep it private (proposed).

## Verdict
- Value stays 1.33, rank 25. Area tightens to ~0.3-1 mm² (lower than r121's 0.6-2), which supports Q10 = yes. Still Francis's call.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- CAST LZ4/Snappy decompressor ASIC brief: https://www.cast-inc.com/pdfs/cast_lz4snp-d-brief-asic.pdf-2 (fetched; 7 nm 500 MHz, 31.9-51.8 k gates, 540-549 kbit, 7.8 B/clk).
- CAST ZipAccel-D ASIC brief: https://www.cast-inc.com/pdfs/cast_zipaccel-d-brief-asic.pdf (fetched; <200 k gates, ~3 B/clk at 40 nm).
- AnandTech console decoders and the kept Elementalist game-compression.md (via r121).
