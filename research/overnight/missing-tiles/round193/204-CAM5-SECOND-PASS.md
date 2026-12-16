# Round 193: CAM5 second pass (per-pixel night-video denoise)

> **Update (round 247):** Third pass: the CVPR 2026 full paper measures 4K30 raw denoise at 12.91 ms and 244 mA at 5 V (~1.2 W, whole-device vs incremental not stated) on the S25 Plus Hexagon NPU. Latency is firmer; r138's 0.16-0.40 W looks optimistic. No re-rank. See round247/277-CAM5-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 47. Value 0.58 -> **0.62**, conf 0.7 -> **0.75**. Status E (extends V1 IPU Per-Scene Denoising). Morning Q7: IPU neural fabric (default) or LPNPU?

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for night video/mode/sight, low-light and temporal NR/noise/denoise. **Zero hits.** r138 stands: V1 has AI-steered multi-band NR ("Per-Scene Denoising", "Wavelet and frequency-domain denoising") with models "burned into the IPU's on-die neural compute fabric", but no per-pixel neural video denoise and no night-video mode. G.

## New evidence
- **"Efficient Real-Time Raw-to-Raw Denoising for Extreme Low-Light Ultra HD Video on Mobile Devices"** (CVPR 2026 poster 37087):
  - targets UHD (4K/8K) video in extreme low light (<1 lx; low light defined as <10 lx);
  - strict latency <33 ms;
  - power "<250mA for 30fps video" on mobile compute elements.
  - G (abstract). It gives no device or GMAC figure.
- **PocketDVDNet** (arXiv 2601.16780, Jan 2026): a real-camera-noise video denoiser with 0.65 M parameters (-74 % vs FastDVDNet's 2.48 M), 30 % faster, using 5-frame temporal windows. Runtime is only given at 480p (0.105 s on Apple M3 Pro), so it cannot check the 4K figures. G.

## What it changes
- **The 4K30 on-device case is now grounded in research**, at a mobile power budget. At a ~3.8 V pack, 250 mA is ~0.95 W (A), which comfortably holds r138's 0.16-0.40 W estimate.
- **Raw-to-raw** is the key word. The CVPR work denoises *before* the ISP, which is exactly where IPU 8.2's neural fabric sits (V1: models burned into the IPU fabric). That supports the Morning Q7 default (**IPU fabric, not LPNPU**) on a second axis besides LPNPU load.
- 4K60 stays the stretch (r138). 20-50 kOP/px is still A, since neither source publishes per-pixel compute.
- **Re-rank:** conf 0.7 -> 0.75 (documented on the rank_all.py line). Value 0.58 -> 0.62. The rank is unchanged (47, below A7 at 0.70).

## Rule (proposed)
- Ship CAM5 as a raw-domain temporal neural stage in the IPU fabric: 4K30 first, 4K60 as the stretch.
- Motion-gated with the IPU's optical-flow estimate, so fast motion falls back to V1's classic multi-band NR.
- Sony and Intel ship the models in the same annual co-optimisation cycle V1 describes.

## Still open
Per-pixel compute (kOP/px) of a 4K-capable raw video denoiser.
