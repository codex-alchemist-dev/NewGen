# Xe5 API feature audit (DX9 → DX12 Ultimate / SM 6.10 / DXR 2.0, Vulkan 1.4 / Roadmap 2026)

Mirror of the Claude Doc "Xe5 API feature audit" (https://claude.ai/artifact/Bt7GbPQzCYujULin9Dwx2y). Tags: **Candidate** (decision card), **Already kept**, **Driver** (driver thread), **No HW** (emulation is enough).

## 1. Texture filtering, LOD, formats
- Kept (Dec 15): full-rate 16x AF (multiple probes per clock + footprint cache; Xe3 already doubled AF rate).
- Kept (Dec 15): EWA high-quality mode, anisotropy up to 64x (Feline, SIGGRAPH 1999).
- Already kept: hardware stochastic texture filtering.
- Kept (Dec 15): ray-cone LOD in the sampler (Akenine-Möller 2019/2021).
- Kept (Dec 15): native bicubic filtering (EXT_filter_cubic).
- Kept (Dec 15): BC + ASTC LDR/HDR + neural textures in one sampler.
- No HW: DX9 legacy formats (sampler swizzle / driver repack).
- Kept (Dec 15): hardware streaming loop (sampler feedback → decompressor → tiled pages, no shader/CPU round trip).
- Kept (Dec 15): fixed-function GDeflate/Zstd DirectStorage decompressor (PS5 Kraken, Xbox Velocity precedent).

## 2. Raster, depth, pixel back end
- Kept (Dec 15): hardware OIT (k-buffer in the Kachelraster bin buffer; PowerVR/Apple precedent).
- Kept (Dec 15): programmable blending / framebuffer fetch from tile memory.
- Kept (Dec 15): on-chip MSAA resolve in the bin buffer.
- Kept (Dec 15): full-rate stencil, depth bounds, early-Z with discard (Xe3: 2x stencil, 1.9-7.4x depth).
- Kept (Dec 15): fixed-function pyramid unit (Hi-Z, mip chains, bloom downsample; AMD SPD precedent).
- Keep: VRS 3.0 (now in Vulkan Roadmap 2026); conservative raster tier 3.
- Kept (Dec 15): hardware multi-view broadcast for VR (NVIDIA SMP, view instancing tier 3).
- Kept (Dec 15): native wide/smooth/stippled lines for workstation CAD.
- No HW: alpha test, fog, clip planes, point sprites, provoking vertex, quads/fans (prolog/epilog parts).

## 3. Geometry
- Kept (Dec 15): VS/HS/DS/GS compiled into mesh-style shaders (AMD NGG) + small fixed tessellator.
- Already kept: work-graph scheduler (mesh nodes), quad merging, micro-triangle path, visibility-buffer atomic unit.

## 4. Ray tracing
- Already kept: compaction (SER), OMM, clustered geometry, swept spheres, BVH8+OBB, treelets, HSU.
- Kept (Dec 15): vertex positions in BVH leaves (free TriangleObjectPositions / position fetch).
- Kept (Dec 15): motion-blurred acceleration structures (NVIDIA Ampere precedent).

## 5. Shader model / compute
- Kept (Dec 15): SM 6.9 long vectors mapped onto XeAVX-2048.
- Already kept: linalg::Matrix / cooperative vectors (inline XMX5).
- Kept (Dec 15): 1 MB shared L1/SLM per Xe5 core, up to 512 KB per workgroup (V1's 192 KB was a per-lane regression vs Xe2's 256 KB).
- Kept (Dec 15): compute shader derivatives via quad-merge hardware.
- Already kept: 64-bit atomics (extend VisBuffer unit), Wave Crossbar, variable wave width.

## 6. Binding, memory, commands
- Kept (Dec 15): heap-native descriptors + hardware descriptor cache (VK_EXT_descriptor_heap, D3D12 bindless, DXVK/Proton).
- Kept (Dec 15): device-generated commands with pipeline switches (NVIDIA DGC).
- Kept (Dec 15): async clear/fill engines (Agility SDK 1.720 batched clears/fills).
- Kept (Dec 15): range-based cache invalidation for enhanced barriers.
- Already kept: fully dynamic pipeline state.

## 7. Presentation
- Kept (Dec 15): hardware flip metering (NVIDIA Blackwell precedent; EXT_present_timing). Lives on the Eventide display tile, not in Elementalist.

## 7b. Input-to-photon latency
Placement (Francis, Dec 15): Elementalist and Druid have NO display engine. The display engine is its own Eventide tile, shared by all three graphics units (Elementalist, Druid, 2DKR). Scan-out-side hardware below lives on that tile; per-frame compute stays on whichever GPU rendered the frame.

- Kept (Dec 15): late-warp engine on the display tile. Re-projects the finished frame with the newest camera pose right before scan-out (Reflex 2 Frame Warp precedent: 56 to 14 ms in THE FINALS). Research.
- Kept (Dec 15): beam-raced slice warp. The display tile warps band by band as the panel scans out (Meta beam-racing patents precedent). Research.
- Kept (Dec 15): direct input path. Mouse/controller deltas go straight to the display tile's warp unit, bypassing the CPU frame loop. Speculative.
- Kept (Dec 15): frame generation with both extrapolation (Intel GFFE/ExtraSS, no added latency) and interpolation, selectable. XMX5 inference runs on the rendering GPU; pacing on the display tile. XeSS-thread item.
- Kept (Dec 15): hardware XeLL. Frame scheduling (sleep + VSync alignment) moves into hardware on the display tile. Grounded precedent (XeLL, Reflex).
- Kept (Dec 15): direct-scanout overlay planes on the display tile so games skip the compositor. Grounded (MPO precedent).

## 8. ML
- Already kept: inline XMX5, neural texture decode. Driver: Compute Graph Compiler routing XMX5 vs HNPU.

## 9. Legacy
- Driver: Eventide uses the new NewGen Intel driver (one open core, Windows + Linux; DX12 on Linux native). D3D9/D3D11 via one in-core translation path on heap-native descriptors. Driver ideas logged by the coordinator.
- No HW: DX9 fixed-function T&L, fog, palettes.

### 7c. GPU-side latency (in Elementalist itself), all Kept (Dec 15)
- User-mode submission: hardware doorbells + firmware scheduler, no kernel round trip per submit. Grounded (AMD user queues, Windows user-mode work submission).
- Late-latch input registers: draws read the newest camera/input when they execute, fed by the direct input path. Grounded (Oculus late latching); hardware-fed is new.
- Real-time slice: small reserved XVE + XMX5 partition plus instruction-level preemption for frame gen, inpainting and input-critical passes. Grounded (AMD CU reservation for VR timewarp).
- Scan-order sliced rendering: frame finished top to bottom in bands, each streamed to the Eventide display tile when done (pairs with beam-raced warp). Research; saves up to most of one frame.
- Instant clock ramp: microsecond per-core DVFS + frame-start prediction, so frames never start slow after XeLL sleep. Grounded/research (Reflex Boost precedent).
- End-to-end latency timestamps: hardware stamps input, submit, each GPU stage, handoff and scan-out; feeds hardware XeLL, profile-guided recompiles and a latency meter. Grounded (Reflex PC Latency, Latency Analyzer).
