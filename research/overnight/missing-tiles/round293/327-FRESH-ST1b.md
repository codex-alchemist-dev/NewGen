# 327 · Freshness pass, rank 24: ST1b (decoder IP for Druid-only SKUs)

**Item:** reuse the kept Elementalist GDeflate/Zstd decompressor IP on SKUs that ship only Druid graphics; P2P path = tile-tech IO4. Proposed only; Francis decides.

**What changed since r252 (DirectStorage 1.4 public preview, Mar 2026):**
- Microsoft made DirectStorage 1.4 and GACL 1.2 final on 1 Dec 2026.
- Zstd now runs on the GPU by default through an open-source compute shader on any DX12 GPU. Some GPUs still fall back to the CPU.
- GACL un-shuffle now covers BC7. GACL BLER cuts texture size by up to 50% at ≥40 dB PSNR.
- Known crash on Radeon RX 9000 with drivers older than Adrenalin 26.11.2.
- No GPU vendor has announced a fixed-function Zstd path.

**Check against kept decisions:** the kept Elementalist game-compression.md (origin/v2-docs, l.14, l.20) already lists GACL un-shuffle for BC1/3/4/5/7, so BC7 is already covered. The final release confirms the kept format set; nothing to add.

**Verdict:** no re-score. ST1b stays rank 24. Druid-only SKUs still lack the engine, and the shader path costs GPU time that a small iGPU can't spare, so reusing the hardware IP stays a differentiator.

Sources: https://hwbusters.com/news/directstorage-1-4-leaves-preview-with-zstd-and-gacl-can-cut-texture-size-by-up-to-half/ ; https://devblogs.microsoft.com/directx/directstorage-1-4-release-adds-support-for-zstandard/
