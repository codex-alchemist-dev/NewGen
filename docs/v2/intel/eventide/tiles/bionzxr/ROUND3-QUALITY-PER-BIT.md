# BionzXR · round 3: encoder quality per bit vs AV1/AV2 references · PROPOSED

Status: PROPOSED. Follows V1 (AV2 hardware encode, VRV1/VRV2, 8K240 peak). Adds quality-per-bit figures.

## Reference figures (read this round)

| Comparison | BD-rate (bit saving at equal quality) | Configuration | Source |
|---|---|---|---|
| AV2 (AVM v13.0) vs AV1 | **−29.81%** PSNR-YUV | Random access | arXiv 2605.15800 (abstract) |
| AV2 (AVM v13.0) vs AV1 | **−33.79%** VMAF | Random access | arXiv 2605.15800 (abstract) |
| AV2 vs AV1, press summary | about −30% | Not stated | heise ("AV2 saves 30 percent bitrate compared to AV1") |

These are reference-software results. A hardware encoder gives up some of that gain for speed and area.

## BX-7. Hardware AV2 within 10% of the AVM reference (quality preset)

- Design point: the BionzXR AV2 quality preset lands within **10% BD-rate** of the AVM reference.
- Result against the AV1 reference (relative bits at equal quality):
  - PSNR-YUV: 0.702 × 1.10 = 0.772 → **−22.8% vs AV1**.
  - VMAF: 0.662 × 1.10 = 0.728 → **−27.2% vs AV1**.
- If the encoder lands within 5%: −26.3% (PSNR-YUV) and −30.5% (VMAF).
- The 10% gap is a design figure. The gap between hardware and reference encoders was not read from a source this round.

Example at fixed quality (illustrative bitrate, not a V1 figure): an 8K60 stream at 80 Mb/s in AV1 becomes about 61.8 Mb/s in BionzXR AV2 (−22.8%, PSNR).

## BX-8. Preset ladder

| Preset | Top tier (V1) | Quality per bit |
|---|---|---|
| Quality | 8K60 | BX-7: within 10% of AVM |
| Speed | 8K240 (V1 peak) | Loss vs the quality preset is a figure to measure; not sourced |

- The energy per pixel stays at BX-3 (2.26 nJ/px at the V1 8K240 peak).

## BX-9. VRV2 over VRV1

- VRV2 is built on AV2 (V1). Carrying BX-7 over: VRV2 needs about 22.8% fewer bits than VRV1 at equal PSNR.
- Caveat: the source figure is random access. VRV1 and VRV2 are latency-optimised, so low-delay coding is the relevant case. The low-delay gain was not in the source. Flagged.

## Open items

1. Hardware-vs-reference BD-rate gap (10%) needs a source or a measurement.
2. Low-delay AV2 vs AV1 gain for VRV2.
3. The 80 Mb/s example is illustrative only.

## Sources

- arXiv 2605.15800, "Video Quality Evaluation Methodology and Result of AV2 Compression Performance": https://arxiv.org/abs/2605.15800
- heise: https://heise.de/-11314822
