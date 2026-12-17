# MFX · round 3: decode figures for quality per bit and latency · PROPOSED

Status: PROPOSED. Follows V1 (decode-first, AV2 decode ready, 14A-E). Adds figures that connect MFX to the round 3 encode and latency work.

## MX-10. AV2 trade at the decoder

- V1 decode energy: AV2 8K120 at 0.30 nJ/px; AV1 8K120 at 0.25 nJ/px (MX-1). AV2 costs **20% more decode energy per pixel**.
- At equal quality, AV2 carries **29.8% fewer bits** than AV1 (PSNR-YUV, random access; arXiv 2605.15800). With the BionzXR hardware encoder (BX-7), 22.8% fewer.
- Read together: AV2 spends 20% more decode energy per pixel to save 22.8–29.8% of the bits on the network and in storage. If MX-2 is approved (AV2 at 1.0 W), the decode penalty goes to zero and the bit saving remains.

## MX-11. Bitstream read traffic

- Example at fixed quality (illustrative, not a V1 figure): an 8K60 stream at 80 Mb/s in AV1 is about 56.2 Mb/s in AV2 at the AVM reference (−29.8%), or 61.8 Mb/s from BionzXR (BX-7).
- The MFX bitstream read bandwidth falls by the same share. At these rates it is small against the frame-buffer traffic (8K60 output at 10-bit 4:2:0, packed, is about 3.7 GB/s).

## MX-12. Decode in the camera-to-display chain

- MFX decode latency ≤ one frame (MX-7) is the decode line in `../ipu/LATENCY-CAMERA-TO-DISPLAY.md`, case 3: 8.3 ms at 120 fps.

## Source

- arXiv 2605.15800: https://arxiv.org/abs/2605.15800
