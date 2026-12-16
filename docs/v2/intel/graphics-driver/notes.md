# Intel graphics driver V2 — running notes
Home for every driver decision (page will live under Intel, not under Eventide; Eventide, Elementalist and Druid pages will reference it).
Only Kept and Proposed items are listed. Dropped ideas are deleted, not archived.
Tags: Kept (Francis agreed) · Proposed (not yet confirmed) · Open. Evidence: grounded / semi-grounded / speculative.

Status (Dec 14 2026): thread is a holding home. Francis will set details when the driver V2 page starts. No full research or decision cards until then.

## Pillars (Francis, Dec 14)
- Platform-agnostic core driver; per-platform optimisation and packaging only.
- Open source under a strong copyleft licence; ethically sharable with Mesa.
- Truly novel, forward-facing tech; not afraid to lead the industry.
- Many industry firsts, a "CUDA moment" but open.

## Francis's direction (Dec 16 2026, from his Google chat; no work until the page starts)
Source: sources/2026-12-16-francis-google-chat.md. Google's figures in that chat (448 Tbps, 67,830 TOPS, etc.) are unverified; use the V1/V2 docs instead.
- Open: open source under strong copyleft, officially built and maintained by Intel's driver team; oneAPI and Intel's other driver efforts open-sourced too.
- Open: built from the ground up (as Arc was versus Iris), NOT on Mesa. Techniques and fixes may still be ported both ways, especially for Linux.
- Open: platform-agnostic core where the runtimes (DX7/8/9/10/11/12/12U, Vulkan, etc.) are shared code; only packaging and optimisation are per OS. Native DX on Linux means Proton/DXVK may not be needed. (Extends the proposed native-DX12-on-Linux and one-D3D9/10/11-path items below.)
- Open: may stop being only a *graphics* driver and grow, from APO and the CPU drivers, into "the APU driver stack" for every tile (HWTD, cores, 2DKR, LPNPU, HNPU, GNA, Klangkerne/SoRT, Killer S1), because the tiles only work together.
- Kept (Francis, Dec 16, his architecture): ONE unified kernel driver plus ONE modular userspace driver, the **Intel Core Driver**. It is the only userspace driver installed on the OS, apart from libraries such as oneAPI. Every component driver loads into it as a module: Intel Arc open driver, the five core-type drivers, the Intel HWTD driver, the NPU and GNA drivers, the Intel 2D blitter (2DKR) driver, BIONZ, MFX, and others. Why: components ship in many SKUs and update at different rates, and separate userspace drivers would have to talk through each OS's own IPC, which breaks the platform-agnostic core. Modules hot-reload and update with no OS restart. The name still applies on Atom SKUs. Built by Intel's team together with the open-source community.

## Open questions to settle when the page starts
- Which "first" is actually true. Open GPU drivers already exist (Mesa, AMD and Intel Linux stacks, Intel's IGC compiler). Likely accurate claim: first major vendor shipping ONE open, copyleft driver core across Windows (incl. WDDM kernel/user-mode driver), Linux and other OSes.
- Licence choice: GPL vs LGPL vs MPL; interaction with WDDM/Windows kernel, Mesa's MIT licensing, game anti-cheat and DRM.

## Inherited from Elementalist V2 (Kept there; driver-owned)
Source: https://claude.ai/artifact/JAorWjUo6R6KrQ1BhoUSHA
- Shader compiles run as a HW Thread Director job class on Arctic Wolf cores (every SKU incl. Atom/Druid). Caveat: a standalone Arc E card in a non-Eventide PC compiles on the host CPU.
- 3-tier compilation: tier 0 prebuilt uber-shader, tier 1 fast Arctic Wolf compile, tier 2 fully optimised.
- Fully dynamic pipeline state in Xe5 + prolog/epilog shader parts, so PSOs that differ only in state reuse one binary (grounded; Vulkan dynamic state, RADV).
- OoO wave dispatch lets the compiler skip most scheduling and SWSB encoding (grounded).
- One ISA for Druid and Elementalist; caches keyed on ISA version, not driver version; one precompiled database (Intel Precompiled Shaders, Advanced Shader Delivery) covers all E-series SKUs.
- Profile-guided recompile from hardware counters, with XeAPO per-title profiles carrying settings across launches (speculative).
- Compiler emits register-interval marks for GRF-L4 prefetch, reuse hints for the register-file cache, and the affine-warp split (from Xe5 IPC items).
- Open: Francis's private "compile-friendly Arctic Wolf additions" idea (via coordinator).

## Proposed, inherited from the Elementalist V2 API audit (Dec 14; awaiting Francis when the driver page starts)
- Proposed: native DX12 on Linux in the shared core (no vkd3d-proton), built on heap-native descriptor hardware.
- Proposed: D3D9/10/11 on one in-core translation path. Legacy fixed-function (alpha test, fog, clip planes, point sprites, palettes, provoking vertex) handled as prolog/epilog shader parts plus sampler swizzle.
- Proposed: DX11 tessellation, geometry shaders and stream-out compiled into the mesh-style (NGG-like) path plus a small tessellator.
- Proposed: DirectX Compute Graph Compiler / linalg routing between inline XMX5 and the HNPU.
- Proposed: exposure for device-generated commands, work graphs and the hardware streaming loop; Vulkan extensions published as KHR/EXT for Mesa parity.
- Proposed: present-timing support (VK_EXT_present_timing) for hardware flip metering and XeFG / Xe-MFG pacing.
- Proposed (driver-owned plumbing for the Eventide display tile V2): direct-scanout overlay planes (MPO on Windows, KMS planes on Linux) so games skip the compositor.
- Proposed (driver-owned plumbing for the display tile V2): direct input path, HID deltas sent straight to the tile's warp unit through a camera mapping the game registers. Needs driver and OS support.
- Proposed: user-mode work submission (apps write GPU queues directly without a kernel call; precedent AMD user queues on Linux, Windows user-mode scheduling).
- Proposed: end-to-end latency timestamps (input to photon) exposed to games and tools.
- Proposed: a reserved real-time XVE/XMX5 slice with preemption, scheduled and exposed by the driver.
- Proposed: runtime/API exposure for the LLM weight-stream engine and paged KV cache.
- Proposed (Dec 15, synced from Elementalist PR 132, game-compression.md): game asset compression and streaming, aimed at beating NVIDIA Rubin. Hardware formats: GDeflate 1.0, Zstd (DirectStorage 1.4), LZ4, GACL BCn un-shuffle (BC1/3/4/5/7), DGF. Francis kept all four Elementalist compression items (PR 133); engine sized at 100 GB/s storage-in and 1 TB/s per tile. Elementalist owns the hardware. Driver-owned:
  - DirectStorage 1.4 GPU-destination queues routed to the fixed-function decompression engine.
  - Vulkan: VK_EXT_memory_decompression plus a Zstd/GACL method bit, proposed to Khronos as an EXT via Mesa.
  - One hardware decompression queue shared with sampler-feedback streaming.
  - **Kept (firm):** decompress-on-fill with compressed-resident page tables.
  - **Kept (firm):** DGF decode exposed in DXR and Vulkan ray tracing.
  - Peer-to-peer NVMe → GPU transfers.
  - Links to the kept async bulk-load engine, in-sampler neural texture decompression and the LLM weight-stream engine.
- Kept (Francis kept Elementalist's splat engine, PR 136): a Gaussian splat primitive exposed as a D3D/Vulkan extension, for Elementalist's splat engine.
- Kept (Francis kept Elementalist's hardware shading cache, PR 136): shading-cache invalidation hints in the API, for Elementalist's hardware shading cache.
- (Already listed above as Kept via Elementalist: HWTD compile class on Arctic Wolf, 3-tier compile, ISA-keyed caches for Druid + Elementalist, profile-guided recompiles.)

## Driver claims already on V1 pages (to keep consistent)
- Eventide hub: four E1080 tiles present as one render device to drivers and games.
- 2DKanvas: the Eventide driver stack routes 2D overlay surfaces (HUD, Steam overlay, Discord, notifications) to 2DKanvas, 3D to the GPU.
- Elementalist: XeAPO per-title GPU tuning (bin size, VRS 3.0, SBP/KPA residency, occupancy targets) via the LPNPU co-pilot; x4 tiles with "zero driver overhead".
- Hub audio: Intel x B&O Sound API driver stack (audio, not graphics; note only).
