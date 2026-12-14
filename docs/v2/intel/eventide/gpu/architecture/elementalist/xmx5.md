# Elementalist V2: XMX5 (Dec 15)

V1 notes to reconcile in the whole-chip pass: XMX5 section says 2x/clock vs XMX4E, 2x vs XMX2 and +340% vs XMX2 (inconsistent); 512 KB AI SRAM per cluster overlaps the kept 1 MB L1/SLM per core.

## Kept (Francis, Dec 15) - LLM/AI batch 1
- Block-scaled microformats (MXFP4/6/8, NVFP4-style per-block scales in the datapath). Grounded (OCP MX, Blackwell).
- FP6 at FP4 rate. Grounded (AMD MI355X).
- Dedicated tensor accumulator SRAM, ~256 KB per Xe5 core, outside the GRF pool. Grounded (Blackwell TMEM).
- Softmax/attention booster: 2x exp throughput + fused online softmax beside XMX5. Grounded (Blackwell Ultra).
- Ternary (1.58-bit) + INT2 weights via lookup-table GEMM. Research (BitNet b1.58, T-MAC).
- FP64 emulation on INT8/FP8 XMX5 (hardware-assisted Ozaki splitting). Grounded (cuBLAS FP64 emulation).

Next: LLM weight streaming (Francis), then gaming-side XMX5.
