# Round 247: CAM5 third pass (per-pixel night-video denoise)

Item: CAM5, rank 47, value 0.62, conf 0.75 (raised in r193). Second pass: round193/204.

## Movable assumption
r193 read the CVPR 2026 abstract's "<250 mA" at an assumed ~3.8 V (~0.95 W) and said it "comfortably holds" r138's 0.16-0.40 W estimate. The supply voltage, and whether the current is incremental or whole-device, were not checked.

## Fresh source (G)
Full paper PDF, "Efficient Real-Time Raw-to-Raw Denoising for Extreme Low-Light Ultra HD Video on Mobile Devices" (CVPR 2026, project page lumen-cvpr26), fetched. Samsung Galaxy S25 Plus, Qualcomm Hexagon NPU, **4K30, "5V supply" measurement**:
- Best model BRQ (multi-frame, quantised): **12.91 ms, 244 mA** (PSNR 57.17).
- Model B: 20.53 ms, 503 mA. Model A: 25.32 ms, 621 mA. Unrestructured Model A: 43.54 ms, 1,405 mA.
- Targets: <33 ms and <250 mA. Only BRQ meets both. No GMACs or parameter count are given.

## What it changes
- 4K30 on a phone NPU is now **measured**, not just claimed: 12.9 ms per frame leaves ~60 % of the frame budget spare. G.
- Power is **higher than r193 read**: 244 mA at 5 V is ~1.2 W. If that is whole-device current (not stated; A), the denoise share is lower. If it is incremental, it is ~3x r138's 0.16-0.40 W estimate. Treat r138's figure as optimistic; a fixed-function IPU fabric on 06E should beat a general NPU, but by how much is A.
- Architecture lesson (G): restructuring and quantisation cut current 2.5x (621 -> 244 mA) at similar quality. CAM5's IPU-fabric model should ship quantised and restructured for the fabric.
- No re-rank: latency firmer, power softer, net even. Conf stays 0.75.
- Reliability rule (Francis, 16 Dec): runs only in night-video mode; no runtime cost otherwise. Compliant.
