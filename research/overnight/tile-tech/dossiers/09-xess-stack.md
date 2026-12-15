# 09 · XeSS 5.0 stack (XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+)

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baseline (hub "XeSS 5.0 NEXT IN AI RENDERING")
- XeSS 5.0: "5th-gen AI upscaler powered by HNPU XMX5", "Near-native IQ", "Up to 3.5× framerate", SDK "OpenXeSS 5.0 API".
- XeFG 3.0: interpolation, "Up to 2× per frame", "Up to 7× effective fps" with XeSS, "+60% vs XeFG 2.0" motion quality.
- Xe-MFG 2.0: "Up to 4× frame multiplication", "2–4 per render", "Min native fps 30 fps for quality".
- XeLL Pro+: "Reads mouse and controller input at the hardware level, shifts the completed frame in the direction of motion… then runs an HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders", "Effective latency ≤ native w/ 4× MFG".
- Already kept (Elementalist thread): frame gen extrapolation + interpolation selectable (XMX5 on the rendering GPU; model to the XeSS thread); display-tile late-warp engine, beam-raced slice warp, direct HID-to-warp path, HW XeLL, flip metering; NRC + path guiding in RTU5.
- No V2 XeSS thread exists (Francis deleted the unasked one); this is research only.

## Scan (state of the art, Dec 2026)
| Item | What it does | Link |
|---|---|---|
| NVIDIA DLSS 4.5 (Jan 2026) | 2nd-gen transformer SR (5× compute of gen 1, trained/inferred in linear space, FP8); **Dynamic MFG** ("automatic transmission" keyed to display max refresh); **6× mode** (5 generated per rendered) | [NVIDIA](https://www.nvidia.com/en-us/geforce/news/dlss-4-5-dynamic-multi-frame-gen-6x-2nd-gen-transformer-super-res/) |
| AMD FSR Redstone | ML upscaling, ML frame gen, **Ray Regeneration** (ML denoiser), **Neural Radiance Caching** (preview, production 2026) | [GPUOpen](https://gpuopen.com/learn/amd-fsr-redstone-developers-neural-rendering/) |
| Intel XeSS 3 (2025) | Multi-frame generation up to 4×, enabled on all Arc GPUs, any XeSS 2 title | [Tom's Hardware](https://www.tomshardware.com/pc-components/gpu-drivers/intel-enables-xess-3-multi-frame-generation-in-latest-drivers-expanding-frame-generation-across-arc-gpus-and-core-ultra-igpus-mfg-can-be-enabled-across-any-title-with-xess-2-support) |
| NVIDIA Reflex 2 Frame Warp (2025) | late camera warp + inpainting | real precedent for V1's XeLL Pro+ (V1 got there independently) |

Competitive fact for the coordinator: real-world 6× dynamic MFG (DLSS 4.5) now exceeds V1's 4× Xe-MFG 2.0. Not a flaw in V1 (written earlier), but V2 needs a higher ceiling to keep the "most aggressive" lead.

## Speculation loops

### Loop 1 · How many generated frames can Eventide actually afford?
Rough model: a frame-generation network costs on the order of a few hundred GOPs per 4K output frame (DLSS-class models run in ~1 ms on ~600–700 dense TOPS GPUs). Take 0.3 TOP per generated 4K frame.
- 4K at 1,200 Hz from a 120 fps render = 1,080 generated frames/s ≈ **0.32 POPS**, ~2% of one E1080 tile's ~16,958 TOPS (V1 basis).
- 16K at 1,200 Hz (iDP 1.0 ceiling) = 16× pixels ≈ 5.2 POPS, about 3% of the kept ~187 PF FP4 four-tile figure.
- Conclusion: compute is not the limit. Quality (artifacts grow with multiplier) and latency are.

**X1 · Refresh-locked generation, "XeMFG Infinity" (S).** Dynamic multiplier with no fixed cap: the generator emits exactly as many frames as the active panel can show (V1 iDP up to 1,200 Hz; CRT-VR 2,400+ Hz in motion), chosen per frame by the HWTD from render rate and the display tile's refresh. Precedent: DLSS 4.5 Dynamic MFG; the NewGen step is binding it to panels whose refresh is far above any LCD/OLED.

**X2 · Every generated frame is input-warped (S, extends kept late-warp).** V1 XeLL Pro+ warps the completed frame. Extension: each generated frame is conditioned on the newest HID sample at its own display time (the kept direct HID-to-warp path supplies it), so latency at 8–20× multiplier stays at "≤ native", V1's own promise, instead of drifting with the multiplier.

### Loop 2 · Neural rendering beyond upscaling
**X3 · XeSS Ray Regeneration (G/S).** ML denoiser for path-traced lighting on XMX5 (Druid: XMX4E), the Intel answer to NVIDIA Ray Reconstruction and AMD Ray Regeneration. Complements the kept NRC + path guiding (those reduce noise at source; this cleans what remains).

**X4 · Linear-light, 6-primary-aware upscaling (S, NewGen).** Train and run the upscaler in linear light (DLSS 4.5 shows the quality gain) and keep its output in a wide-gamut linear space so the Display tile's RGB+MCY Puretone mapping receives unclipped colour. Avoids baking sRGB-gamut limits into frames destined for XCD-LED or CRT-VR.

**X5 · Foveation-aware generation (S, NewGen cross-product).** With the Gaze-Stage Render Map (06 dossier E2), generation and upscaling spend network capacity on the stage-1 core and run a cheap path on stage-3 zones.

### Loop 3 · Where it runs
V1 places XeSS on "HNPU XMX5" while the Elementalist thread kept frame gen on XMX5 inside the rendering GPU. Both work physically: a 4K RGBA16F frame is ~66 MB; even 4 buffers at 120 fps ≈ 32 GB/s, a sliver of the photonic fabric. Suggested split for Francis: upscaling + frame gen on the GPU's XMX5 (lowest latency), HNPU runs XeLL edge regeneration and ray regeneration when GPU XMX5 is saturated, XMX4E on battery. This is a reconciliation note, not a ruling.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| — | V1 4× MFG now below DLSS 4.5 6× | finding | Raise ceiling in V2 |
| X1 | Refresh-locked generation | S | Strong |
| X2 | Per-generated-frame input warp | S | Strong, keeps V1 latency promise |
| X3 | XeSS Ray Regeneration | G/S | Strong |
| X4 | Linear 6-primary upscaling | S | Medium, Puretone-protective |
| X5 | Foveation-aware generation | S | Medium |
