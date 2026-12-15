# 06 · Arc Elementalist (Xe5) · gap check only

The Elementalist V2 thread pinned the design on Dec 15 (Xe5 XVE, IPC, RTU5, XMX5, memory, fabric, clocks, compression, API audit, confidential computing, partitioning, Gaussian splats, L3 shading cache, tile area). Source read: memory `elementalist-v2.md` and docs/v2/.../elementalist/*.md on v2-docs (read only). **Nothing below re-proposes a kept item.** I searched for gaps that sit between tiles, where a single-tile thread would not look.

## V1 baseline (brief)
Xe5, 220 Xe5 cores/tile, 112,640 shaders, XMX5 INT2/FP4…BF16, RTU5 (V1 BVH4, V2 BVH8+OBB), "up to four tiles fused via FOveros 2.0 photonic fabric into one GPU", E1080 ~5× RTX 5090 raster per tile, VR "VRV1 / VRV2 · stereo BVH caching", DirectX 13 / Vulkan 1.4.

## Gaps found (cross-tile)

**E1 · Live GPU Handoff (S).** When AFFINITY changes context (unplug from dock or adapter), a running game moves from E1080 tiles to Druid **at a frame boundary without the app noticing**. Today no OS can move a live D3D/Vulkan device between GPUs (Apple's automatic graphics switching needs app opt-in). Eventide already has the ingredients: one ISA for Druid + Elementalist with ISA-keyed caches (kept), unified coherent memory (V1), and the HWTD's 100–500 ns path-swap machinery (V1, Druid↔2D Kanvas). What is missing:
- a **shared BVH format** (see Druid D2) so ray tracing does not rebuild on handoff;
- a per-context **state snapshot** (descriptor heaps, pipeline state, queues) the driver can re-bind on the other GPU; data stays in place in ZAM/Kache.
- Cost: one frame of reduced quality while XeSS presets step down; no stutter beyond that.

**E2 · Gaze-Stage Render Map (S, NewGen cross-product).** CRT-VR (Sony × NewGen) drives a three-stage foveated raster (full-res core, interlaced mid, low-res edge) and switches the **whole screen to stage 3 during fast motion** (Motion-Adaptive Foveated Rendering). Elementalist's V1 VR support is stereo BVH caching and multi-view; it does not consume the panel's stage map. Proposal: the display tile forwards the per-frame stage map and motion state from the headset to the GPU, and the raster/VRS path renders exactly the resolution each zone will be scanned at. In motion frames, the GPU renders the entire eye buffer at stage-3 density, matching the panel. Rough saving: stage 3 at ~1/9–1/16 the pixel count of stage 1 → motion frames cost roughly a tenth of the pixels, which is what lets render rate track CRT-VR's 2,400+ Hz motion refresh.
- Respects the CRT-VR rule that eye tracking hardware is not described; the GPU only receives a stage map.

**E3 · Frame-deadline DVFS from the Jank Ledger (S).** Elementalist's clocks are HWTD-governed (kept). Feeding the display tile's missed-deadline and input-to-photon samples (02 dossier, A1) into the GPU clock decision lets the HWTD lower clocks whenever frames land early, the same idea as Apple's and Qualcomm's frame-pacing governors, but in hardware. Pure energy gain at equal smoothness.

Everything else searched (work graphs, neural shading, mesh/cluster LOD, OIT, Gaussian splats, compression, latency path) is already kept.
