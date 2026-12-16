# Elementalist V2: XMX5 (Dec 15)

> XMX5 count SETTLED (Francis card, Dec 16 23:14 PH): 16 full-size XMX5 per core = 3,520 per E1080 tile, run wide-and-slow. AI-mode figures re-derived at the same XMX power in ai-pf-target.md ("16 per core, wide-and-slow"): ~305 PF FP4 dense / ~593 PF sparse on four tiles (pending coordinator check).

V1 notes to reconcile in the whole-chip pass: XMX5 section says 2x/clock vs XMX4E, 2x vs XMX2 and +340% vs XMX2 (inconsistent); 512 KB AI SRAM per cluster overlaps the kept 1 MB L1/SLM per core.

## Kept (Francis, Dec 15) - LLM/AI batch 1
- Block-scaled microformats (MXFP4/6/8, NVFP4-style per-block scales in the datapath). Grounded (OCP MX, Blackwell).
- FP6 at FP4 rate. Grounded (AMD MI355X).
- Dedicated tensor accumulator SRAM, ~256 KB per Xe5 core, outside the GRF pool. Grounded (Blackwell TMEM).
- Softmax/attention booster: 2x exp throughput + fused online softmax beside XMX5. Grounded (Blackwell Ultra).
- Ternary (1.58-bit) + INT2 weights via lookup-table GEMM. Research (BitNet b1.58, T-MAC).
- FP64 emulation on INT8/FP8 XMX5 (hardware-assisted Ozaki splitting). Grounded (cuBLAS FP64 emulation).

## Kept (Francis, Dec 15) - LLM weight streaming
- Hardware weight-stream engine: ZAM -> L3 -> XMX5, layer by layer, double-buffered, no shader involvement. Grounded (Cerebras weight streaming, TMA). X9 at ~20 TB/s streams a 70B FP4 model (~35 GB) ~570x/s.
- Inline lossless weight decompression at line rate (~30% fewer bytes BF16, ~10-20% FP4/FP8). Grounded (DFloat11, ZipNN).
- MoE expert prediction + prefetch (LPNPU or beside XMX5), from ZAM or DDR6/SSD for models larger than ZAM. Research (PreScope, Pre-gated MoE).
- Hardware-paged KV cache (PagedAttention-style page walker) + FP8/FP4 KV quantization. Grounded (vLLM).
- Weight streams bypass caches (no-allocate past a small L3 staging slice) so games keep L3/Kache Kore. Grounded.
- One model sharded across all four tiles; each streams its slice from the shared ZAM pool, only activations cross FOveros 2.0. The pool is shared, so the gain is using the whole pool rate (one tile's link can't absorb it), not 4x bandwidth.

## Kept (Francis, Dec 15) - gaming
- Weight-stationary broadcast buffer: one tiny MLP (neural materials, radiance cache) fed to all lanes of a core. Research (RTX Neural Materials / NRC).
- 2:4 structured weight sparsity (2x), stacking with V1 activation-sparsity skipping. Grounded (NVIDIA since Ampere).
- Temporal tile skipping: per-tile change metrics let XMX5 reuse last frame's upscaler/denoiser output where nothing moved. Research.

## Kept (Francis, Dec 15) - full workload sweep
- Speculative-decoding verify in hardware (tree-attention masks, parallel draft verify; draft heads in real-time slice). Grounded (EAGLE-3, MTP).
- Prefill/decode split across tiles on multi-tile SKUs; KV pages handed over the fabric. Grounded (DistServe, Splitwise).
- Hardware MoE token router/dispatcher (top-k gating, gather/scatter, cross-tile all-to-all), feeding the expert prefetcher. Research.
- On-device FP8/FP4 training: hardware stochastic rounding + block-scaled backward pass (LoRA fine-tuning). Grounded (FP4 All the Way 2025, Graphcore SR).
- Block-sparse attention skipping for diffusion/video. Grounded research (Sliding Tile Attention).
- Sparse-matrix gather mode packing irregular rows into XMX5 tiles (GNN, FEM, sparse solvers). Research (HC-SpMM).
- Hash-grid + embedding lookup engine beside XMX5 (neural radiance caches, NeRF/Gaussians, recommenders). Research (Instant-NGP).
- RTU5 writes hit features straight into XMX5-ready buffers for ray reconstruction. Research.
- Native implicit-GEMM convolution + FFT-as-matmul modes. Grounded (FlashFFTConv).
- **Rubin pass (Dec 15, kept):** doubled FP4/FP6 K-depth per XMX5, own XMX5 clock domain with AI-mode power shift (~3.2 GHz), packed FP4 on XeAVX lanes. Four tiles ~187 PF FP4 dense. See ai-pf-target.md.
