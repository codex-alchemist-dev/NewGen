# r323 — Freshness pass, rank 45: CAM5 (per-pixel night-video denoise)

**Status:** extension of V1 IPU "Per-Scene Denoising" (IPU 8.2, EVENTIDE-INVENTORY.md l.365). V2 denoisers so far are the GPU ray-tracing ones (XMX5 temporal tile skipping, p-bit denoiser sampling, fabric reductions for denoiser stats), not camera video. IPU is on 06E beside BionzXR (floorplan-x9.md). No V2 decision covers camera night-video denoise, so CAM5 is not a duplicate. Proposed, Francis decides. No re-score (value 0.62; r193 already raised confidence to 0.75 on the CVPR 2026 raw-to-raw UHD paper).

## Trade-off first
Per-pixel neural denoise on 4K30 raw video is a steady load while recording or in a dark video call. Run on the LPNPU it takes about 11-28% of it (r41), which competes with always-on inference. Run inside the IPU it costs IPU area on 06E. The earlier pick stands: a small fixed-function raw-domain block in the IPU, with the LPNPU as fallback for new models.

## What is new (2026)
- **Chips&Media + Visionary.ai (CES, Jan 2026):** pitched as the first fully AI-driven ISP, with neural networks replacing the classic ISP stages, denoise included. It grounds "neural denoise inside the ISP" rather than on a separate NPU.
- **Arm SME2 neural camera denoising (late 2025):** neural denoise on CPU matrix extensions, so phone makers treat it as a standard pipeline stage.
- **Snapdragon new camera pipeline (PetaPixel, Sep 2026):** more pixels through the ISP; the article raises questions about processing, not a new denoise block. Context only.
- The CVPR 2026 raw-to-raw UHD under-1-lux paper (30 fps, <33 ms, <250 mA on mobile) is already counted (r193).

## Effect on CAM5
Unchanged score. Stronger case for putting it in the IPU (AI-ISP precedent) instead of the LPNPU.

Sources: https://petapixel.com/2026/01/18/a-look-at-the-worlds-first-full-ai-based-image-signal-processor ; https://www.securityinfowatch.com/ces-show/news/55341303/visionary-products-chipsmedia-and-visionaryai-introduce-first-fully-ai-driven-image-signal-processor-redefining-camera-pipelines ; https://developer.arm.com/community/arm-community-blogs/b/ai-blog/posts/unlocking-the-power-of-neural-camera-denoising-with-arm-sme2 ; https://petapixel.com/2026/09/29/snapdragons-new-camera-pipeline-has-more-pixels-and-more-questions/ ; https://cvpr.thecvf.com/virtual/2026/poster/37087 ; origin/v2-docs EVENTIDE-INVENTORY.md l.353-365.
