# Elementalist V2 vs NVIDIA Rubin (Dec 15)

Francis: "We're at the cusp of Rubin, so compare Elementalist to Rubin and improve where needed."

## Rubin facts used
- **R200 (data centre, shipping 2H 2026, NVIDIA blog):** 224 SMs, 336 B transistors, NVFP4 50 PFLOPS inference (with new Transformer Engine adaptive compression) / 35 PFLOPS dense training, FP32 130 TF, FP64 33 TF vector (200 TF via tensor emulation), 288 GB HBM4 at 22 TB/s, NVLink 6 3.6 TB/s, SFU softmax 2x Blackwell (32 FP32 / 64 FP16 EX2 per clk per SM).
- **RTX 6090 / GR202 (gaming, RUMOUR, RedGamingTech via TweakTown, Mar 2026):** 192 SMs, 512-bit GDDR7, 32 GB, TSMC 3 nm-class, 5th-gen RT cores and 6th-gen Tensor cores, ~2x path tracing and ~1.3-1.35x raster vs RTX 50; launch 2027-28.

## E1080 x4 (V2 Targeted) vs Rubin
| Metric | E1080 x4 | Rubin part | Lead |
|---|---|---|---|
| Raster | ~30x 5090 typical, ~45x peak | RTX 6090 ~1.33x 5090 | ~22x typical, ~34x peak |
| Path-traced RT (effective; raw ~25x) | ~40x 5090 | RTX 6090 ~2x 5090 | ~20x (V1 claimed ~27x over the current flagship) |
| Memory bandwidth | ~42 TB/s ZAM pool | 6090 ~2 TB/s; R200 22 TB/s | ~20x / ~1.9x |
| Memory capacity | 2 TB on-package ZAM (plus optional OEM-fitted external DRAM, up to 2 TB supported on every SKU) | R200 288 GB | ~7x on ZAM alone |
| FP4 | ~67.8 PF dense / ~135.7 PF sparse | R200 35 PF dense / 50 PF sparse (Tom's Hardware spec table labels the 50 PF figure "with sparsity") | ~1.9x dense, ~2.7x sparse |
| FP64 vector | ~1.1 PF (XeAVX-2048 native, 1/2 rate) | R200 33 TF vector (NVIDIA blog); 200 TF via tensor emulation | ~34x vs vector, ~5.6x vs emulated |
| Softmax/SFU | softmax booster (kept) | R200 2x SFU | parity or better |

## Where Rubin narrows the lead
1. **Path tracing:** RTX 6090's ~2x PT halves our lead to ~20x, below V1's ~27x story. RTU5 has no explicit ray/hit sorting unit and only 4 triangle tests per clock.
2. **AI:** CORRECTION (Dec 15): R200's 50 PF is a sparse figure, so the like-for-like lead is ~1.9x dense and ~2.7x sparse, not 1.4x. Sources disagree: NVIDIA's blog frames 50 PF as NVFP4 inference "with adaptive compression", not 2:4 sparsity; the 1.9x/2.7x split rests on Tom's Hardware's "with sparsity" label. Francis still wants ~100-120 PF dense for four tiles: see ai-pf-target.md.
Everything else (raster, memory, capacity, FP64) stays far ahead.

## Proposed fixes (cards to Francis)
- **Ray/hit sorting unit in every RTU5** (grounded: Intel TSU since Alchemist, NVIDIA SER, both shipping): reorders rays by hit shader/material before shading, ~1.5-2x on incoherent path tracing.
- **8 triangle tests per clock per RTU5** (2x; grounded direction, Blackwell doubled triangle rate over Ada; RTU area cost must be weighed, est. +20-30% per RTU, speculative).
- **Neural radiance cache + neural path guiding on XMX5** (research, NVIDIA RTX Kit NRC shipping in SDK): fewer bounces per path for the same quality, ~1.5-2x effective PT.
- **XMX5 adaptive compression for MXFP4/NVFP4-class inference** (grounded: Rubin TE3 ships it): ~1.4x inference throughput, matches R200's trick on top of our 2:4 sparsity.
Combined RT effect (speculative): ~40x -> ~80-120x 5090, i.e. ~40-60x a 6090.

## Decisions (Francis, Dec 15)
- Ray/hit sorting unit in every RTU5: KEPT.
- RTU5 triangle tests doubled to 8 per clock (36 box + 8 tri): KEPT.
- Neural radiance cache + neural path guiding on XMX5: KEPT. All three RT fixes kept: PT target ~80-120x RTX 5090 (~40-60x RTX 6090), speculative.
