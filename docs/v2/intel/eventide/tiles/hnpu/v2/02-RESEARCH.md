> **REJECTED (Francis, Dec 18 2026):** every proposal in this file is rejected for now, pending the verbatim V1 audit in `V1-AUDIT.md`. Nothing here is decided.

# HNPU V2 (per-tile) — 2. Research: where real NPUs and inference chips are (Dec 2026)

Status: research notes. These are the "based on" lines behind the technologies in `03-TECHNOLOGIES.md`. Every figure here is from the cited source; my own estimates are marked "estimate" and come from `tools/hnpu_v2_model.py`.

## 2.1 The bar today

| Precedent | Real figure | What it tells the HNPU |
|---|---|---|
| Intel NPU 4 (Lunar Lake) | 48 TOPS INT8 (Intel); 120 TOPS is the whole platform | V1's "120 TOPS" baseline is the platform figure. (Real-world note only. V1's "+112% vs 120 TOPS" is restored; the 5.3× default is withdrawn.) 256 ÷ 48 = 5.3× |
| Intel NPU 5 (Panther Lake, 2025–26) | Up to 50 TOPS; native FP8; MAC array doubled per Neural Compute Engine slice with half the back-end units; ~40% more TOPS per area ([HotHardware](https://hothardware.com/reviews/what-we-learned-at-intel-tech-tour-2025-panther-lake-and-18a?page=2)) | Intel's own direction: bigger MAC arrays per slice, fewer back ends, FP8 native. The HNPU's 32 matrix cores follow the same line, scaled |
| Taalas HC1 (Feb 2026) | Llama 3.1 8B hard-wired into a 6 nm, 815 mm², 53 B-transistor chip; ~17,000 tok/s per user (15–16k measured on typical prompts); 3-bit + 6-bit weights; LoRA and configurable context ([CNX Software](https://www.cnx-software.com/2026/02/22/taalas-hc1-hardwired-llama-3-1-8b-ai-accelerator-delivers-up-to-17000-tokens-s/)) | When the weights sit **next to** the MACs at DRAM-class density, an 8B model runs at five figures. The ceiling is set by where the weights live, not by TOPS. Basis for **Model Stack** (moonshot) |
| Inception Mercury 2 (Feb 2026) | Diffusion LLM, 1,009 tok/s on Blackwell; refines whole blocks in parallel ([NYU RITS](https://rits.shanghai.nyu.edu/ai/inception-launches-mercury-2-diffusion-powered-reasoning-at-1000-tokens-per-second/)); Mercury Coder >1,100 tok/s on H100 ([arXiv 2506.17298](https://arxiv.org/abs/2506.17298)) | A second class of fast LLM that emits many tokens per weight read. The HNPU should run both kinds. Basis for **Block Decode** |
| EAGLE-3 (arXiv 2503.01840) | Llama 3.1 8B: τ = 6.23 accepted tokens per verify (T=0, tree 60), 4.92 at T=1 | The single-user speculation anchor. At the 1 TB/s port and tree 60 this gives **~780 tok/s** BF16-acceptance (re-checked in the model: 782) |
| d-Matrix Corsair (Hot Chips 2025) | Digital in-memory compute: MACs inside SRAM arrays, for inference ([ServeTheHome](https://www.servethehome.com/d-matrix-corsair-in-memory-computing-for-ai-inference-at-hot-chips-2025/)) | Weight-stationary compute in SRAM is shipping. Basis for **Compute-in-Scratchpad** for SRAM-resident models (XeSS, edge regen, Copilot+ vision) |
| Digital CIM macros (ISSCC 2024–25, TSMC and others; review arXiv 2411.06079) | Logic-bitcell DCIM macros at advanced nodes | Same as above, at macro level |
| BitNet b1.58 2B4T (arXiv 2504.12285) + bitnet.cpp (arXiv 2410.16144) | Native ternary (−1/0/+1) LLM trained from scratch; lossless fast CPU inference | A ternary weight is 1.58 bits and its MAC is an add. Basis for **Ternary mode** on the INT2 path |
| gpt-oss-20b (OpenAI, 2025) | MoE, ~21 B total, ~3.6 B active per token, shipped in MXFP4 | Real open models now ship block-scaled FP4 and MoE. Basis for **MXFP4/6 modes** and **Expert Streamer** |
| Whisper large-v3-turbo on NPUs (Qualcomm AI Hub, AMD Ryzen AI, WhisperKit arXiv 2507.10860) | AMD XDNA (50 TOPS): Whisper base RTF 0.35, small RTF 1.2 at 30 s, BFP16 ([AMD](https://www.amd.com/en/developer/resources/technical-articles/2025/unlocking-on-device-asr-with-whisper-on-ryzen-ai-npus.html)) | Today's NPUs barely run small Whisper in real time. A 256-TOPS tile with weight streaming can run **large** Whisper at batch |
| SDXL-Turbo on NPUs (AMD/Nexa 2025; Qualcomm sub-second SD 2023; SnapGen CVPR 2025) | One-step image models run on laptop and phone NPUs | Basis for **Instant Image** |
| AMD XDNA spatial partitioning | AIE columns can be split between independent contexts | Basis for **Core Partitions** (several jobs on the 32 cores at once, each isolated) |
| Sparse-Llama-3.1-8B-2of4 (Red Hat) | 98.4% OpenLLM v1 recovery with 2:4 sparsity | Basis for 2:4 sparsity (stretch figure, unchanged from earlier work) |
| Post-training 2-bit Llama 3 8B (arXiv 2404.14047) | Best 2-bit method keeps ~76% of commonsense accuracy; 4-bit keeps 98–99% | Why V1's INT2 rate is used with 4-bit-class weights for chat (W4A8 reading), and INT2 is for models trained for it |
| Purdue p-bits / probabilistic computing (Elementalist V2 quantum-inspired item, sent to this tile) | p-bit hardware samplers | Basis for the **p-bit sampler** block |

## 2.2 What the research says about the HNPU's real limit

1. **An 8B decode is a weight-read problem.** A W4A8 Llama 3.1 8B is 4.04 GB. At the 1 TB/s ZAM Direct port one pass takes 4.04 ms. Without speculation: ~228 tok/s (model). TOPS are not the limit.
2. **The HNPU's compute balance point** is about 45 token-positions per weight read (180 TOPS × 0.7 × 4.04 ms ÷ 16 GOP). Any method that turns one read into many useful tokens (speculation, block diffusion, batching agents) wins until it hits that number.
3. **So there are only three levers:** more useful tokens per read (speculation, Block Decode, batching), fewer bytes per read (W4 → ternary, 2:4, MoE), or a faster read (the port, or weights next to the MACs: Model Stack). V2 pulls all three.
4. **Gaming, Copilot+, transcription and image models are the opposite:** small enough to sit in or near the 32 MB scratchpad, so they are compute- and latency-bound. Here the levers are partitioning cores, hard real-time lanes, band-by-band overlap with the GPU, and compute inside the SRAM.

## 2.3 Facts re-checked from the earlier combined work (kept as material)

| Item | Re-check | Keep? |
|---|---|---|
| 1 TB/s ZAM Direct port | Every HNPU family has on-package ZAM (family pages); the ZAM thread confirms 1 TB/s fits its QoS class | Keep, proposed |
| 780 / 665–745 tok/s at tree 60 | Model reproduces 782 / 665–743 from published τ 6.23 | Keep as the **published-τ floor** |
| "Up to 1,000" at tree 30 | Depends on τ(30)/τ(60) = 0.852, a fit, not a measurement; greedy (T=0) only; T=1 gives 812–907 | Keep as a figure **only with** the must-come-true line; 780 stays the conservative figure |
| 70B ~2,100 tok/s on X9 | That is ZAM In-Stack Decode, an X9/ZAM figure, not the HNPU's | Not an HNPU figure. Kept as a partner line only |
| W4A8 reading of INT4/INT2 rates | Consistent with arXiv 2404.14047 accuracy data | Keep (proposed, Francis list) |
