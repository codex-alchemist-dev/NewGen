# Deep dive A7: Vision & XR Processing Unit, and why CRT-VR makes it different

## The latency arithmetic
- CRT-VR (NewGen panel, project memory): whole-screen refresh 226 Hz minimum, 800+ Hz aggressive foveation, 2,400-3,000+ Hz in motion (Motion-Adaptive Foveated Rendering). Frame times: 4.4 ms → 1.25 ms → 0.42-0.33 ms.
- Apple Vision Pro / R1 (G): R1 streams new images to the displays within 12 ms of capture; LCoS/OLED panels refresh at 90-100 Hz (10-11 ms frames).
- A conventional pipeline (camera SLAM at 30-60 Hz, pose once per frame) is fine at 90 Hz. At 2,400 Hz it would deliver one pose per ~25-40 frames. **The display would be faster than the tracking.** Head-pose must run at kHz rates to use a CRT-VR-class panel in motion.

## What A7 does at kHz
1. **IMU path at 1-4 kHz** (from A2 sensor hub or headset IMU): integrate angular rate, predict pose 1-3 ms ahead.
2. **Visual path at 60-240 Hz** (headset tracking cameras into IPU front end): feature detect/track, stereo depth, dense optical flow (the merged NVIDIA-OFA idea, B7), drift correction to the IMU pose (VIO).
3. **Late-latch / beam-raced warp (S, strong fit):** CRT-VR is a raster-scanned display. A7 hands the Display Engine a fresh pose per scanline band, and the Display Engine warps that band just before the beam paints it ("racing the beam", Carmack/Oculus latency work 2013-16, G as technique). That is XeLL Pro+'s V1 "input-driven motion warp" taken from per-frame to per-band.
4. **Hand/body keypoints pre-processing** for HNPU/LPNPU (crop, normalise), so the big NPU only runs the network.

## Precedent (G)
Intel Movidius Myriad X (SHAVE vector DSPs + stereo depth engine, ~1 W), Intel RealSense D4 vision processor, Apple R1, Qualcomm XR2 Gen 2 CV engines, Meta's on-headset tracking ASICs, NVIDIA Optical Flow Accelerator.

## Fit
- Node 06E (always-on capable, efficiency-first), next to IPU 8.2 and LPNPU; 4-8 mm² estimate (Myriad X is ~70 mm² on 16 nm including 16 SHAVEs, DDR PHY and I/O; the CV core subset scaled to 06E is far smaller, S on exact number).
- Touches: IPU 8.2 (camera ingest), A2 (IMU), Display Engine (per-band warp), Druid/Elementalist (render with predicted pose), XeLL Pro+ (V1 frame warp), HWTD (kHz deadline class).
- Boundary kept: eye-tracking hardware is its own future page (project rule). A7 only consumes "gaze from the headset" as an input to foveation, the same way the CRT-VR panel does.

## What would have to come true
- Pose prediction error small enough over 1-3 ms horizons (IMU-only prediction is G at these horizons).
- A Display Engine that accepts sub-frame pose updates (V1 Display Engine has "frame-end detection" and VRR; per-band warp is an addition, S).
